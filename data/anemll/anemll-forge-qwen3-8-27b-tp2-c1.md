# anemll/anemll-forge-qwen3.8-27B-TP2-C1

## Resumen

ANEMLL Forge Qwen3.8-27B TP2 C1 es una compilación de inferencia distribuida del modelo Qwen3.8-27B, publicada por el proyecto Anemll bajo licencia Apache 2.0. No se trata de un modelo entrenado desde cero, sino de un paquete de pesos cuantizados y particionados para ejecutar el modelo base (junto con un adaptador de la organización harness-hub) repartido entre dos equipos Apple Silicon M6 mediante paralelismo tensorial. Cada una de las 64 capas del modelo se divide por la mitad entre los dos Macs, que se comunican por RDMA sobre Thunderbolt 4.

El paquete está diseñado específicamente para el stack ANEMLL Forge y aprovecha de forma conjunta la GPU (capas de atención, DeltaNet, feed-forward de decodificación y la mitad del modelo borrador especulativo) y la Neural Engine (feed-forward de prefill y la mitad del scoring de vocabulario de 248K filas). Incluye decodificación especulativa con un borrador DFlash2 de 5 capas y verificación por árbol, lo que permite acelerar la generación frente a una única máquina.

Es relevante ahora porque documenta una vía poco habitual para servir modelos de ~27B en hardware de consumo profesional Apple: en lugar de reducir el modelo, lo reparte entre dos nodos con interconexión de baja latencia. El autor lo etiqueta explícitamente como *research preview* y no como un lanzamiento estable, y solo lo ha validado en el par de máquinas concreto que lo produjo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas de atención y DeltaNet (modelo base Qwen3.8-27B), particionado en paralelo tensorial entre 2 nodos |
| Parámetros totales | 27B (modelo base); no se detalla el desglose por componente |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 96K tokens (probado hasta 97.674 tokens de prompt) |
| Tipos de cuantización | VQ2x16 (capas 0-23), LUT4 (capas 24-63), INT8 en atención K/V, VQ2x64 en columnas FFN; borrador en INT8/LUT4 GPTQ |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos Metal (GPU) y paquetes Core AI `.aimodel` (ANE), más JSON de chunks y manifiestos; no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.8-27B, un transformer con capas de atención clásicas y capas DeltaNet (atención lineal recurrente). Sobre ese base se aplica un adaptador de harness-hub (relación de merge), y el resultado se cuantiza y se particiona para el runtime ANEMLL Forge. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esa información corresponde al modelo base y no se incluye en la model card.

La innovación técnica está en el sistema de serving, no en el entrenamiento: paralelismo tensorial de 64 capas divididas al 50% entre dos Macs, reparto interno GPU/ANE por unidad de cómputo, comunicación RDMA sobre Thunderbolt 4 (80 KiB por dirección y capa, 19-23 µs por intercambio durante decodificación) y decodificación especulativa con borrador DFlash2 de 5 capas y verificación por árbol. El vocabulario de 248K filas se reparte en dos mitades (filas 0-124.159 y 124.160-248.319). El paquete incluye además un kernel INT8 de GPU más rápido para el borrador y un reparto equilibrado 8.704/8.704 del feed-forward.

## Capacidades

- Generación de texto y razonamiento, heredados del modelo base Qwen3.8-27B.
- Modo de razonamiento ("thinking") activable, con impacto medido en latencia (aproximadamente 40 tok/s en razonamiento muestreado frente a 76-91 tok/s sin thinking).
- Generación de código: se han ejecutado tareas de HumanEval y sesiones de agente de código (Pi) sobre esta compilación.
- Contexto largo: prefill y decodificación probados hasta 96K tokens.
- Decodificación especulativa con verificación por árbol (DFlash2) integrada en el runtime.
- Soporte de tool calling y agentes: no se detalla explícitamente en la información disponible; las sesiones de agente de código sugieren uso agéntico, pero sin confirmación formal.
- Capacidades multilingües: no disponible.
- Visión y audio: no disponible.

## Casos de uso

- Sesiones de agente de código en local: el paquete se ha probado con sesiones reales de agente (Pi) alcanzando 53,2 tok/s en una tarea de escena voxel y 86,0 tok/s en escritura de ficheros, lo que lo hace viable para iteración interactiva sobre repositorios sin salir del hardware local.
- Análisis de repositorios y documentación extensa: con 96K tokens de contexto y prefill de 807 tok/s en dos Macs, permite cargar árboles de código o documentación completa en una sola pasada.
- Evaluación de modelos en contexto largo: útil para investigadores que necesitan medir comportamiento de Qwen3.8-27B con prompts de 32K-96K sin depender de GPUs de datacenter.
- Prototipado de serving distribuido en Apple Silicon: sirve como referencia reproducible (comandos de lanzamiento y checksums en los apéndices del artículo) para experimentar con paralelismo tensorial sobre Thunderbolt.
- Generación de código en pipelines internos: con decodificación sostenida de 76-91 tok/s en contextos de 2K-64K, adecuado para tareas batch de generación y revisión de código en un entorno controlado.
- Investigación sobre decodificación especulativa: el paquete expone el borrador DFlash2 y las métricas de aceptación (unas 3 fichas aceptadas por verificación), lo que facilita estudiar el equilibrio entre velocidad y calidad del drafting.

## Benchmarks y rendimiento

Datos de la model card (comparativa una M6 frente a dos M6, mismos pesos y prompts):

| Métrica | Una M6 | Dos Macs | Aceleración |
|---|---:|---:|---:|
| Prefill 8K (7.562 tokens) | 575 tok/s | 1.166 tok/s | 2,03x |
| Prefill 32K (32.138 tokens) | 513 tok/s | 1.027 tok/s | 2,00x |
| Prefill 64K (64.906 tokens) | 429 tok/s | 880 tok/s | 2,05x |
| Prefill 96K (97.674 tokens) | 354 tok/s | 807 tok/s | 2,28x |
| Decode 2K, thinking off | 42,44 tok/s | 76,75 tok/s | 1,81x |
| Decode 8K, thinking off | 45,06 tok/s | 81,91 tok/s | 1,82x |
| Decode 32K, thinking off | 43,83 tok/s | 79,59 tok/s | 1,82x |
| Decode 64K, thinking off | 34,85 tok/s | 76,93 tok/s | 2,21x |
| Decode 96K, thinking off | 35,18 tok/s | 59,36 tok/s | 1,69x |
| Decode 2K, thinking on | 41,10 tok/s | 75,01 tok/s | 1,83x |
| Decode 8K, thinking on | 36,37 tok/s | 65,16 tok/s | 1,79x |
| Decode 32K, thinking on | 31,38 tok/s | 69,07 tok/s | 2,20x |

En la compilación exacta publicada, un A/B en vivo a 2K midió 91,58 tok/s ponderados (frente a 90,66 de la referencia) y un paso de borrador de 7,8 ms (antes 8,2 ms). En HumanEval 1 a 8K se alcanzaron 117,6 tok/s en dos Macs frente a 55,8 en una. No se publican resultados de calidad (MMLU, GSM8K) en la información disponible.

## Requisitos de hardware

- Dos equipos Apple Silicon M6 con macOS 27.3 (build 26C5047e); probado en un par con 32 GB en el host y 24 GB en el segundo Mac.
- Conexión Thunderbolt 4 entre ambos mediante un cable, con RDMA habilitado a través de Anemll/tb4-rdma-enabler (carga extensiones de kernel y debilita la seguridad del sistema; Apple solo soporta RDMA sobre Thunderbolt en máquinas Thunderbolt 5).
- Tamaño del repositorio: 22,3 GB de pesos y paquetes.
- Despliegue únicamente mediante el runtime ANEMLL Forge (rama RDMA-tp2, commit f89439b); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia de interconexión: 19-23 µs por intercambio, 80 KiB por dirección y capa durante decodificación.
- Throughput observado: prefill de 807-1.166 tok/s y decodificación de 59-91 tok/s según contexto y modo de razonamiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ANEMLL Forge Qwen3.8-27B TP2 C1 | 27B (particionado) | 96K | Apache 2.0 | Paquete para ANEMLL Forge, dos Macs M6 |
| Qwen3.8-27B (base) | 27B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| Qwen3.8-27B-super-adapter (harness-hub) | adaptador sobre 27B | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Es un *research preview*, no un lanzamiento: el autor lo declara explícitamente y solo lo ha validado en el par de máquinas que lo produjo.
- Requiere debilitar la seguridad del sistema (side-loading de extensiones de kernel) para habilitar RDMA sobre Thunderbolt 4, y Apple no soporta oficialmente esta configuración en Thunderbolt 4.
- Dependencia total del stack ANEMLL Forge y de la rama RDMA-tp2; no hay compatibilidad con runtimes estándar.
- El rendimiento en razonamiento muestreado cae a unos 40 tok/s porque el borrador acepta solo unas 3 fichas por verificación; el propio autor lo señala como la principal carencia pendiente.
- Una tarea de 96K se detuvo tras 30 tokens en una M6, lo que sesga la media ponderada de esa ronda.
- La actividad de escritorio en el host cuesta aproximadamente un 5% de rendimiento.
- No se detallan sesgos, riesgo de alucinación ni limitaciones idiomáticas específicas; deben asumirse los del modelo base Qwen3.8-27B.
- La licencia Apache 2.0 del paquete no exime de verificar las condiciones del modelo base y del adaptador de harness-hub.
- El rendimiento medido corresponde a prompts y tareas concretos; no debe extrapolarse sin validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anemll/anemll-forge-qwen3.8-27B-TP2-C1
- Repositorio ANEMLL Forge (rama RDMA-tp2): https://github.com/Anemll/anemll-forge/tree/RDMA-tp2
- Sección two-Mac del README: https://github.com/Anemll/anemll-forge/tree/RDMA-tp2#two-mac-tensor-parallel-tp2-branch-rdma-tp2
- Artículo de investigación Two-Mac TP2 Inference on M6: https://github.com/Anemll/anemll-forge/blob/RDMA-tp2/docs/papers/tp2-two-mac/paper.md
- Fork del habilitador RDMA: https://github.com/Anemll/tb4-rdma-enabler
- Proyecto original: https://github.com/zhaofengli/tb4-rdma-enabler
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptador: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
