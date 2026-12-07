# apex-compute/apex-alpamini

## Resumen

apex-alpamini es un modelo vision-language-action (VLA) para conduccion autonoma, derivado de alpamini (una version comprimida de NVIDIA Alpamayo 2 Edge) y reajustado por apex-compute para ejecutarse de forma nativa en aceleradores FPGA de la propia compania. El modelo mantiene la interfaz de su predecesor: consume seis camaras con 22 fotogramas, el historial del ego-vehiculo y una instruccion de navegacion, y produce una trayectoria de 6,4 segundos junto con un texto de razonamiento.

La relevancia tecnica esta en la compresion: los pesos de vision y del modelo de lenguaje se almacenan en IF4, un formato de bloque de 4 bits propietario de Apex que elige por bloque entre una rejilla int4 y una rejilla FP4, mientras que el experto de accion se mantiene en bf16. Esto reduce el coste computacional de 23,2 a 8,4 TFLOP por plan y el tiempo de inferencia en la FPGA de 51,0 a 17,0 segundos, con una mejora simultanea del error de desplazamiento final (FDE) de 4,60 a 3,96 metros en 132 muestras retenidas.

El modelo tiene un tamano de repositorio de 2,5 GB, soporta unicamente ingles y se distribuye bajo licencia OpenMDW-1.1. No esta afiliado ni respaldado por NVIDIA. Es relevante ahora porque demuestra que un VLA de conduccion autonoma puede desplegarse en hardware embebido de bajo consumo con perdida de precision controlada, un paso necesario para llevar estos modelos a vehiculos de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA con torre de vision (27 bloques, 12 cabezas x 64), modelo de lenguaje nativo con MLP podada (9.216 a 6.144) y experto de accion con flow matching (10 pasos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (procesa 22 fotogramas de 6 camaras y 40 slots de razonamiento) |
| Tipos de cuantizacion | IF4 (bloques de 64 pesos, rejilla int4 o FP4 con escala bf16 por bloque) en vision y LM; bf16 en experto de accion |
| Idiomas soportados | en |
| Licencia | OpenMDW-1.1 (pesos); Apache-2.0 (codigo) |
| Formato de pesos | no disponible (ficheros `.codes` int8, `.scale` bf16 y `.int` uint8 por capa lineal) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura VLA de tres etapas. La torre de vision procesa las imagenes de seis camaras con fusion espacial diferenciada: las camaras frontal amplia y frontal tele usan una fusion 2x2, mientras que las laterales cruzadas y traseras usan 3x3. La torre consta de 27 bloques con 12 cabezas de 64 dimensiones, adaptadores de rango 64 y una GELU de hardware aproximada como x·sigma(1,702x), todo en IF4.

El modelo de lenguaje es nativo, con las capas MLP podadas de 9.216 a 6.144 neuronas y todas las capas lineales en IF4 congeladas. El prefill del LM conserva el 25 % de los tokens de imagen de fotogramas pasados (excepto la camara frontal tele) mediante un muestreo fijo. El razonamiento se genera con una unica pasada bidireccional sobre 40 slots aprendidos (slot LoRA de rango 128) en lugar de decodificacion autoregresiva, lo que elimina la latencia de generacion token a token. El experto de accion conserva la arquitectura nativa, se reentreno y opera en bf16 con 10 pasos de flow matching.

El formato IF4 es la innovacion central: cada bloque de 64 pesos elige entre la rejilla int4 (-8 a 7) o la rejilla FP4 {0, +-0,5, +-1, +-1,5, +-2, +-3, +-4, +-6}, la que mejor reconstruye el bloque, con una escala bf16 por bloque. La decodificacion es weight = bf16(codes / 2 x scale). No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre la composicion exacta del dataset, aunque se cita nvidia/PhysicalAI-Autonomous-Vehicles como fuente de datos.

## Capacidades

- Generacion de trayectorias de conduccion: produce una trayectoria de 6,4 segundos con posiciones (xyz) y rotaciones a partir de seis camaras, historial del ego y una instruccion de navegacion.
- Razonamiento textual: genera un texto de cadena de pensamiento (cot_text) mediante una pasada bidireccional sobre 40 slots aprendidos, no autoregresiva.
- Percepcion multivista: procesa 22 fotogramas de seis camaras con fusion espacial diferenciada por camara.
- Integracion de instrucciones de navegacion: acepta comandos de navegacion como entrada para condicionar el plan.
- Inferencia en FPGA: ejecuta IF4 de forma nativa en aceleradores Apex con 8 motores a 333 MHz.
- Inferencia en GPU: soporta ejecucion eager en PyTorch con pesos dequantizados.
- Simulacion en bucle cerrado: integrable en AlpaSim para evaluacion de conduccion.
- No soporta tool calling, function calling ni capacidades de agente multi-paso.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Conduccion autonoma en vehiculos de produccion: el modelo cabe en FPGA de bajo consumo (8,4 TFLOP por plan) y genera trayectorias de 6,4 segundos, lo que permite planificacion en tiempo real en hardware embebido sin depender de GPU de servidor.
- Validacion en simulacion: integrado en AlpaSim, permite evaluar politicas de conduccion en bucle cerrado con 14 escenas y detectar colisiones o contactos antes del despliegue real.
- Investigacion en compresion de modelos: el formato IF4 y la poda de MLP sirven como referencia para estudiar el impacto de la cuantizacion agresiva en tareas de control y planificacion.
- Desarrollo de aceleradores hardware: el diseno de 8 motores a 333 MHz y la ejecucion nativa de IF4 son un caso practico para ingenieria de FPGA orientada a IA.
- Evaluacion de robustez de VLA: la comparacion de FDE (3,96 m frente a 4,60 m) en muestras retenidas permite analizar como afecta la cuantizacion a la precision de trayectoria.
- Prototipado de sistemas ADAS: la interfaz de seis camaras y 22 fotogramas encaja en pipelines de asistencia a la conduccion que requieren percepcion multivista y planificacion a corto plazo.
- Benchmarking de conduccion conservadora: util para estudiar el compromiso entre seguridad (conduccion mas conservadora) y cobertura de distancia en escenas.

## Benchmarks y rendimiento

| Metrica | Alpamayo 2 Edge | apex-alpamini |
|---|---|---|
| Tiempo por plan (FPGA Apex, 8 motores @ 333 MHz) | 51,0 s | 17,0 s |
| Computo por plan | 23,2 TFLOP | 8,4 TFLOP (5,1 proyectado con cache de fotogramas) |
| Tokens de imagen | 2.892 | 1.416 |
| Pesos | bf16 | IF4 vision + LM, bf16 action expert |
| GT FDE @ 6,4 s (132 muestras retenidas) | 4,60 m | 3,96 m |
| Colisiones/contactos en AlpaSim (14 escenas) | no disponible | 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 2,5 GB, lo que sugiere que la inferencia en GPU con pesos dequantizados requiere al menos varios GB, pero no se especifica.
- GPU recomendadas: no disponible. La model card solo menciona ejecucion eager en PyTorch con pesos dequantizados en GPU, sin especificar modelos.
- Cabe en GPU consumer: no confirmado, aunque el tamano del repositorio (2,5 GB) sugiere que podria caber en GPUs consumer con suficiente VRAM tras dequantizar.
- Opciones de despliegue: PyTorch eager (GPU), FPGA Apex (8 motores a 333 MHz, ejecucion nativa IF4). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 17,0 s por plan en FPGA Apex; 51,0 s por plan para Alpamayo 2 Edge en el mismo hardware. No se dispone de datos de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FDE @ 6,4 s | Licencia | Hardware |
|---|---|---|---|---|---|
| apex-alpamini | no disponible | no disponible | 3,96 m | OpenMDW-1.1 | FPGA Apex, GPU |
| Alpamayo 2 Edge | no disponible | no disponible | 4,60 m | OpenMDW-1.1 | GPU |
| alpamini | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente sobre otros modelos VLA de conduccion autonoma comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Conduce de forma mas conservadora que Alpamayo 2 Edge y recorre menos distancia en algunas escenas, limitacion heredada de alpamini.
- El texto de razonamiento suele ser incoherente (LM congelado en 4 bits); la trayectoria no depende de que el texto sea legible.
- La cache de fotogramas no esta implementada todavia; los codigos IF4 se almacenan un byte por codigo, sin empaquetar.
- La evidencia en bucle cerrado se limita a 14 escenas con una sola ejecucion cada una, lo que es una muestra pequena para conclusiones robustas.
- Solo soporta ingles.
- No esta afiliado ni respaldado por NVIDIA.
- Riesgo de alucinacion en el texto de razonamiento, aunque no afecta a la trayectoria.
- La licencia OpenMDW-1.1 impone condiciones para uso comercial; es necesario revisar el archivo LICENSE y NOTICE antes de un despliegue en produccion.
- No se dispone de informacion sobre sesgos conocidos del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/apex-compute/apex-alpamini
- Modelo base alpamini: https://huggingface.co/Rohit-R-Rao/alpamini
- Modelo base NVIDIA Alpamayo 2 Edge: https://huggingface.co/nvidia/Alpamayo2-Edge
- Dataset NVIDIA PhysicalAI-Autonomous-Vehicles: https://huggingface.co/datasets/nvidia/PhysicalAI-Autonomous-Vehicles
- Simulador AlpaSim: https://github.com/NVlabs/alpasim
