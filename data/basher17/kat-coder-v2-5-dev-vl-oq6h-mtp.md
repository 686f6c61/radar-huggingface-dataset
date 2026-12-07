# Basher17/KAT-Coder-V2.5-Dev-VL-oQ6h-mtp

## Resumen

KAT-Coder-V2.5-Dev-VL-oQ6h-mtp es una cuantizacion mixta del modelo Kwaipilot/KAT-Coder-V2.5-Dev realizada por el usuario Basher17 mediante la herramienta oQ (oMLX v0.8.6rc1). El checkpoint resultante pesa 31,3 GB y contiene 9.500 millones de parametros logicos, con un promedio efectivo de 26,386 bits por peso. Incorpora vision y una cabeza MTP (multi-token prediction), lo que lo orienta a tareas de codigo con entrada multimodal y decodificacion especulativa.

El modelo base, KAT-Coder-V2.5-Dev, es un modelo de codigo de la familia Qwen3.5 MoE segun la etiqueta de arquitectura declarada (qwen3_5_moe). Esta version esta empaquetada en formato MLX, pensada para ejecutarse en hardware Apple Silicon a traves del framework MLX, no en GPUs NVIDIA convencionales.

La relevancia de esta ficha es acotada: se trata de un artefacto de cuantizacion de un modelo en fase "Dev", sin model card tecnica propia, sin licencia declarada, sin benchmarks publicados y con cero descargas en el momento de la consulta. Resulta util como referencia para quien quiera ejecutar el modelo base en un Mac con memoria unificada, pero no debe tratarse como un modelo listo para produccion sin validacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_moe (MoE, transformer con mezcla de expertos), con modulo de vision y cabeza MTP |
| Parametros totales | 9.500.428.144 (~9,5 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizacion mixta oQ: affine 8-bit grupo 64 (1,017B pesos), BF16 (1,840B pesos), U32 (6,644B pesos); promedio efectivo 26,386 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), libreria mlx |

Desglose de almacenamiento por componente:

| Componente | Pesos logicos | Almacenamiento |
|---|---|---|
| Modelo de lenguaje | 8,209B | 28,752 GB / 26,778 GiB |
| Vision | 0,447B | 0,893 GB / 0,832 GiB |
| Cabeza MTP | 0,845B | 1,689 GB / 1,573 GiB |
| Total | 9,500B | 31,335 GB / 29,183 GiB |

## Arquitectura y entrenamiento

La etiqueta de arquitectura indica qwen3_5_moe, es decir, un transformer con mezcla de expertos (MoE) sobre el que se anaden dos componentes: un codificador de vision de 0,447B parametros y una cabeza de prediccion multi-token (MTP) de 0,845B parametros. La cabeza MTP permite decodificacion especulativa, generando varios tokens por paso para reducir latencia en inferencia autoregresiva.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base empleo RLHF, DPO u otras tecnicas de alineacion. La cuantizacion oQ aplicada es de precision mixta: mantiene en BF16 el 19,4% de los pesos (presumiblemente capas sensibles como embeddings o normas) y en U32 el 69,9%, mientras que solo el 10,7% se almacena en affine 8-bit con grupo 64. Esto explica el promedio de 26,386 bits/peso, muy superior a una cuantizacion 8-bit uniforme, y sugiere que el autor priorizo fidelidad sobre compresion.

## Capacidades

- Generacion de codigo en multiples lenguajes, heredada del modelo base orientado a programacion.
- Razonamiento sobre codigo: explicacion, refactorizacion y depuracion.
- Procesamiento de entrada visual (imagenes) mediante el modulo de vision de 0,447B parametros, lo que habilita tareas como interpretar capturas, diagramas o interfaces.
- Decodificacion especulativa mediante la cabeza MTP, orientada a mejorar el throughput.
- Generacion de texto general y matematicas: no confirmado en la informacion disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking explicito: no disponible.

## Casos de uso

- Asistencia de codigo en local sobre Apple Silicon: el formato MLX permite ejecutar el modelo en un Mac con memoria unificada, sin GPU dedicada, para autocompletado y explicacion de codigo en el editor.
- Revision de codigo con capturas: gracias al modulo de vision, el modelo puede recibir una imagen de un error de compilacion o de una interfaz y proponer correcciones junto al codigo relevante.
- Generacion de codigo en pipelines de desarrollo: integrable como servicio local para tareas de transformacion de codigo por lotes, siempre que se valide previamente la calidad del modelo base en fase Dev.
- Prototipado rapido de aplicaciones: uso en cuadernos o scripts para generar esqueletos de codigo y documentacion tecnica a partir de descripciones e imagenes de diseno.
- Experimentacion con decodificacion especulativa: la cabeza MTP incluida permite estudiar y medir ganancias de latencia frente a decodificacion estandar en MLX.
- Investigacion sobre cuantizacion mixta: el checkpoint sirve como caso de estudio de la herramienta oQ, comparando fidelidad y tamano frente a cuantizaciones uniformes del mismo modelo base.
- Entornos educativos de programacion: ejecucion local sin coste de API para demostraciones de generacion de codigo con soporte visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint ocupa 31,3 GB en disco; para inferencia en MLX se necesita memoria unificada suficiente para los pesos mas el estado de activaciones y cache KV, por lo que se recomienda un minimo practico de 36-40 GB de memoria unificada.
- Hardware compatible: exclusivamente Apple Silicon con MLX (series M1/M2/M3/M4, especialmente variantes Pro, Max y Ultra con 32 GB o mas). No es compatible de forma nativa con GPUs NVIDIA ni con CUDA.
- GPU de consumo: no aplica en el sentido tradicional; en Mac, modelos con 32 GB unificados pueden quedar justos y 64 GB o mas ofrecen margen.
- Opciones de despliegue: MLX (libreria declarada), con posibilidad de conversion a otros formatos no documentada en la informacion disponible. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La cabeza MTP sugiere mejoras de velocidad, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| KAT-Coder-V2.5-Dev-VL-oQ6h-mtp (este) | 9,5B (9,500B logicos) | no disponible | MLX safetensors, mixta 26,4 bits/peso | no disponible | Cuantizacion de comunidad, vision + MTP |
| Kwaipilot/KAT-Coder-V2.5-Dev (base) | no disponible | no disponible | safetensors | no disponible | Modelo original sin cuantizar |
| Alternativas de codigo de ~7-10B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con modelos alternativos.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar el uso comercial; debe verificarse la licencia del modelo base Kwaipilot/KAT-Coder-V2.5-Dev antes de cualquier despliegue.
- Modelo en fase "Dev": el modelo base no es una version estable, por lo que la calidad y el comportamiento pueden cambiar.
- Artefacto de cuantizacion de comunidad: sin validacion oficial, con cero descargas y cero likes en el momento de la consulta; no hay evidencia de pruebas de calidad.
- Restriccion de plataforma: el formato MLX limita la ejecucion a Apple Silicon; no es portable a CUDA sin conversion.
- Idiomas no declarados: no hay garantia de soporte del castellano ni de otros idiomas distintos del ingles.
- Riesgo de alucinacion: inherente a los modelos generativos de codigo; no hay evaluaciones publicadas que lo cuantifiquen.
- Sesgos: no documentados en la informacion disponible.
- Precision mixta: aunque el promedio de 26,386 bits/peso es alto, el 10,7% de los pesos esta en 8-bit, lo que puede introducir degradacion en capas concretas no identificadas.
- Sin datos de contexto maximo: planificar el uso con ventanas conservadoras hasta verificar el limite real del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Basher17/KAT-Coder-V2.5-Dev-VL-oQ6h-mtp
- Modelo base: https://huggingface.co/Kwaipilot/KAT-Coder-V2.5-Dev
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
