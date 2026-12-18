# apex-compute/apex-alpamini

## Resumen

apex-alpamini es una versión comprimida y adaptada para FPGA del modelo Alpamayo 2 Edge de NVIDIA, un modelo visión-lenguaje-acción (VLA) orientado a conducción autónoma. Lo desarrolla Rohit Rao (Apex Compute) y se distribuye con el identificador `apex-compute/apex-alpamini`. El modelo recibe las mismas entradas que Alpamayo 2 Edge —6 cámaras, 22 fotogramas, historial del ego y una instrucción de navegación— y produce las mismas salidas: una trayectoria de 6,4 s y un texto de razonamiento.

La aportación principal es de eficiencia: sobre la misma placa FPGA de Apex Compute (8 motores a 333 MHz), reduce el tiempo por plan de 51,0 s a 17,0 s, el coste de cómputo de 23,2 TFLOP a 8,4 TFLOP (5,1 TFLOP proyectados con caché de fotogramas) y los tokens de imagen de 2.892 a 1.416, manteniendo los pesos de visión y lenguaje en formato IF4 de 4 bits. El repositorio ocupa 2,5 GB y la licencia de los pesos es OpenMDW-1.1.

Su relevancia radica en demostrar que un VLA de conducción autónoma puede ejecutarse en hardware embebido de bajo consumo con cuantización agresiva y poda estructurada, sin degradar la precisión: de hecho, el error FDE a 6,4 s mejora de 4,60 m a 3,96 m sobre 132 muestras retenidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action): torre de visión tipo transformer + modelo de lenguaje nativo + action expert con flow matching |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada fija de 6 cámaras × 22 fotogramas + historial del ego + instrucción) |
| Tipos de cuantizacion | IF4 (formato de bloques de 4 bits de Apex: rejilla int4 o FP4 por bloque de 64 pesos con una escala bf16); action expert en bf16 |
| Idiomas soportados | en |
| Licencia | OpenMDW-1.1 (pesos); Apache-2.0 (código `apex_alpamini/`) |
| Formato de pesos | ficheros propios con cabecera `arch` y tensores `<linear>.codes` (int8), `<linear>.scale` (bf16), `<linear>.int` (uint8); embeddings y tokenizador nativos tomados de `nvidia/Alpamayo2-Edge` |

## Arquitectura y entrenamiento

El modelo parte de `Rohit-R-Rao/alpamini`, una versión comprimida de `nvidia/Alpamayo2-Edge`, y se refina para los aceleradores FPGA de Apex Compute. La torre de visión consta de 27 bloques con 12 cabezas de dimensión 64, adaptadores de rango 64 y activación GELU implementada en hardware como x·σ(1,702x), todo en IF4. Las cámaras se fusionan espacialmente de forma diferenciada: 2×2 para la frontal gran angular y la frontal teleobjetivo, y 3×3 para las laterales cruzadas y traseras.

El modelo de lenguaje es nativo, con la MLP podada de 9.216 a 6.144 unidades, todas las capas lineales en IF4 y pesos congelados. El prefill del LM conserva el 25 % de los tokens de imagen de fotogramas pasados (excepto en la frontal teleobjetivo), con muestreo fijo. El razonamiento se genera mediante una única pasada bidireccional sobre 40 slots aprendidos (slot LoRA de rango 128) en lugar de decodificación autorregresiva. El action expert mantiene la arquitectura nativa, se reentrena en bf16 y ejecuta 10 pasos de flow matching.

El formato IF4 usa, por cada bloque de 64 pesos, la rejilla int4 (−8…7) o la rejilla FP4 {0, ±0,5, ±1, ±1,5, ±2, ±3, ±4, ±6}, eligiendo la que mejor reconstruye el bloque, con una escala bf16 por bloque. Los datos de entrenamiento provienen del dataset `nvidia/PhysicalAI-Autonomous-Vehicles`; no se detallan en la información disponible el número de tokens, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de trayectorias de conducción: salida de posición (`xyz`) y rotación (`rot`) para un horizonte de 6,4 s.
- Razonamiento textual: produce un texto de cadena de pensamiento (`cot_text`) asociado al plan.
- Percepción visual multi-cámara: procesa 6 cámaras con 22 fotogramas de contexto.
- Condicionamiento por instrucción de navegación e historial del ego.
- Visión-lenguaje-acción integrado en un único modelo, sin pipeline separado de percepción y planificación.
- Ejecución en FPGA con soporte nativo de IF4; en GPU funciona como PyTorch eager con pesos dequantizados.
- Capacidades multilingües: solo inglés (`en`).
- Tool calling, function calling y agentes multi-paso: no disponibles en la información proporcionada.

## Casos de uso

- Planificación de trayectorias en vehículos autónomos embebidos: el modelo genera un plan de 6,4 s a partir de 6 cámaras y 22 fotogramas, ejecutándose en FPGA a 17,0 s por plan con 8,4 TFLOP, lo que lo hace viable en plataformas con presupuesto térmico y energético reducido.
- Validación en simulación cerrada: en AlpaSim registró cero colisiones y cero contactos en 14 escenas, por lo que sirve para evaluación de políticas de conducción antes de despliegue real.
- Investigación en compresión de modelos VLA: el formato IF4 y la poda de la MLP (9.216 → 6.144) proporcionan una referencia reproducible para estudiar el impacto de la cuantización de 4 bits en tareas de acción.
- Prototipado de aceleradores hardware: al incluir la cabecera `arch` con todas las formas y el desglose de tensores IF4, es útil como carga de trabajo para diseñar y verificar motores de inferencia en FPGA.
- Generación de datos de razonamiento para conducción: el texto `cot_text` producido junto al plan puede emplearse para auditar decisiones y construir datasets de explicabilidad.
- Reducción de tokens de imagen en pipelines de visión: la estrategia de fusión espacial (2×2 y 3×3) y la retención del 25 % de tokens de fotogramas pasados sirven como patrón para otros modelos multi-cámara con restricciones de memoria.
- Evaluación comparativa de precisión bajo cuantización: el FDE de 3,96 m frente a 4,60 m del modelo original sobre 132 muestras retenidas permite medir el efecto real de IF4 en la tarea final.

## Benchmarks y rendimiento

| Metrica | Alpamayo 2 Edge | apex-alpamini |
|---|---|---|
| Tiempo por plan (FPGA Apex, 8 motores @ 333 MHz) | 51,0 s | 17,0 s |
| Computo por plan | 23,2 TFLOP | 8,4 TFLOP (5,1 TFLOP proyectados con caché de fotogramas) |
| Tokens de imagen | 2.892 | 1.416 |
| Pesos | bf16 | IF4 en visión y LM, bf16 en action expert |
| GT FDE @ 6,4 s (132 muestras retenidas) | 4,60 m | 3,96 m |

En simulación cerrada con AlpaSim: cero colisiones y cero contactos en 14 escenas. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 2,5 GB, por lo que los pesos en IF4 caben holgadamente en GPUs de consumo, aunque en GPU se ejecutan dequantizados a bf16 y el consumo real de memoria es mayor.
- GPU recomendadas: no se especifican; el modo GPU es PyTorch eager con pesos dequantizados, sin cifras de latencia publicadas.
- Hardware objetivo: FPGA de Apex Compute con 8 motores a 333 MHz, que ejecuta IF4 de forma nativa y alcanza 17,0 s por plan.
- Cabe en GPU de consumo: sí, por tamaño de pesos (2,5 GB en IF4), aunque no hay datos de rendimiento en ese escenario.
- Opciones de despliegue: paquete Python propio (`pip install -e .`, módulo `apex_alpamini`, con `apex_alpamini.load()` y `apex_alpamini.predict()`); ejemplo ejecutable con `python -m apex_alpamini.example` sobre una muestra de PhysicalAI-AV. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 17,0 s por plan en FPGA Apex (frente a 51,0 s del modelo original); no hay datos de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| apex-alpamini | no disponible | no disponible | 17,0 s/plan en FPGA; FDE 3,96 m @ 6,4 s | OpenMDW-1.1 (pesos), Apache-2.0 (codigo) | Hugging Face (`apex-compute/apex-alpamini`) |
| Alpamayo 2 Edge (`nvidia/Alpamayo2-Edge`) | no disponible | no disponible | 51,0 s/plan en la misma FPGA; FDE 4,60 m @ 6,4 s | OpenMDW-1.1 | Hugging Face |
| alpamini (`Rohit-R-Rao/alpamini`) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de parámetros, contexto ni benchmarks de los modelos comparables más allá de los valores de la tabla, por lo que la comparativa se limita a los tres modelos de la misma familia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: el modelo genera texto de razonamiento (`cot_text`) que puede no reflejar fielmente la trayectoria producida; no se documentan mecanismos de verificación.
- Idioma: solo inglés (`en`); no hay soporte multilingüe declarado.
- Contexto: la entrada está fijada a 6 cámaras, 22 fotogramas, historial del ego e instrucción de navegación; no se documenta una ventana de contexto extensible.
- Licencia: los pesos usan OpenMDW-1.1, con obligaciones que deben revisarse antes de uso comercial; el código es Apache-2.0. El modelo no está afiliado ni respaldado por NVIDIA.
- Dependencia de pesos externos: los embeddings y el tokenizador nativos se cargan desde `nvidia/Alpamayo2-Edge`, por lo que el despliegue requiere acceso a ese repositorio.
- Las aceleraciones de 51,0 s a 17,0 s se obtienen en FPGA Apex con ejecución nativa de IF4; en GPU el modelo se ejecuta dequantizado y no se garantizan esas cifras.
- El modelo está orientado exclusivamente a conducción autónoma; no es un asistente generalista y no se documentan capacidades de tool calling ni de agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/apex-compute/apex-alpamini
- Modelo base alpamini: https://huggingface.co/Rohit-R-Rao/alpamini
- Modelo base Alpamayo 2 Edge: https://huggingface.co/nvidia/Alpamayo2-Edge
- Dataset: https://huggingface.co/datasets/nvidia/PhysicalAI-Autonomous-Vehicles
- Simulador AlpaSim: https://github.com/NVlabs/alpasim
- Web del autor: https://rohitrrao.com
