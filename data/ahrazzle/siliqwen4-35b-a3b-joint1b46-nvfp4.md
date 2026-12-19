# ahrazzle/SiliQwen4-35B-A3B-Joint1b46-NVFP4

## Resumen

SiliQwen4-35B-A3B-Joint1b46-NVFP4 es una version cuantizada a baja precision del modelo Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) multimodal que procesa texto e imagenes. La publica el usuario ahrazzle como una release de investigacion centrada en cuantizacion de capas de expertos en 4/6 bits, no como un modelo nuevo.

La cuantizacion emplea un esquema propio denominado Joint1b x 4/6 NVFP4, con un promedio de 5,5625 bits por peso y micro-bloques de 16 pesos: cada bloque elige entre una codificacion NVFP4 directa y una variante rotada mediante transformada rapida de Walsh-Hadamard, guardando la eleccion en una mascara de 1 bit. Los routers, el encoder de vision, las proyecciones de atencion, las normas, los embeddings y la cabeza de salida permanecen en BF16.

El resultado es una reduccion de 2,45x en la memoria GPU del backbone (de 66,094 GiB a 26,954 GiB) con una perdida de calidad medida: perplejidad de 9,3132 en WikiText-2 frente a 9,2252 del original en 16 bits. Incluye un monitor de incertidumbre llamado TubeGuard basado en el margen entre los dos tokens mas probables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con atencion Gated DeltaNet y QSA, encoder de vision y tabla PLE de n-gramas hasheada |
| Parametros totales | 32.212.254.720 parametros en las 10.240 proyecciones de expertos enrutados (40 capas x 256 expertos); total del modelo base no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Joint1b x 4/6 NVFP4, 5,5625 bits por peso, micro-bloques de 16 pesos; routers, atencion, vision, normas, embeddings y LM head en BF16 |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (17 shards, maximo 4,497 GB por shard) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es una mezcla de expertos con 40 capas y 256 expertos por capa, con 10.240 proyecciones de expertos enrutados que suman 32.212.254.720 parametros. Incorpora bloques de atencion Gated DeltaNet y QSA, un encoder de vision para entrada de imagenes y una tabla PLE (n-gramas hasheados) de 160M x 128 en BF16, con 40,960 GB de tamano, mantenida en CPU. Esta release no entrena el modelo: parte de los pesos originales y aplica una cuantizacion post-entrenamiento.

La innovacion tecnica principal es el esquema Joint1b: cada bloque de 16 pesos compara dos codificaciones (NVFP4 directa frente a una version rotada con FWHT-16 y centrada en la media) y conserva la de menor error, registrando la eleccion en una mascara de 1 bit. Ademas, cada experto recibe su propia escala global calculada a partir de su valor maximo. El monitor TubeGuard observa el margen entre los dos logits mas altos y marca los pasos en los que el modelo muestra mayor incertidumbre; es una senal de diagnostico, no un mecanismo corrector. No se dispone de informacion sobre datos de entrenamiento, numero de tokens ni procesos de RLHF o DPO.

## Capacidades

- Generacion de texto y procesamiento de imagenes (pipeline image-text-to-text).
- Razonamiento y generacion de codigo, heredados del modelo base (sin evaluacion especifica en esta release).
- Capacidad multimodal: lectura de texto e imagenes mediante el encoder de vision en BF16.
- Monitor de incertidumbre TubeGuard: senal de confianza por token basada en el margen top-2.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en cuantizacion de baja precision: el modelo sirve como banco de pruebas para estudiar el impacto de la cuantizacion 4/6 bits en capas de expertos MoE, con metricas de perplejidad, SQNR y tasa de cambio de router ya publicadas.
- Despliegue en estaciones de trabajo con GPU de 32 GiB o mas: permite ejecutar un MoE multimodal de 35B en una GPU que no alojaria el original de 66 GiB, a cambio de una perdida de perplejidad de 0,088 en WikiText-2.
- Monitorizacion de confianza en produccion: TubeGuard (AUROC 0,9423) permite detectar tokens inciertos y activar un modo de mayor computo o derivar a revision humana cuando el margen top-2 es bajo.
- Evaluacion comparativa de esquemas de cuantizacion: la release documenta ablaciones frente a variantes 4-bit y tasas de cambio de router en 39/39 capas, util para comparar metodologias.
- Prototipado de aplicaciones imagen-texto en ingles: clasificacion o descripcion de imagenes combinada con generacion de texto, aunque sin benchmarks de vision publicados.
- Experimentos de inferencia con kernel CUDA fusionado para Blackwell: el kernel se publica por separado y permite probar la ruta de ejecucion optimizada en GPUs de nueva generacion.

## Benchmarks y rendimiento

| Metrica | Este modelo (Joint1b x 4/6 NVFP4) | Original BF16 | Notas |
|---|---|---|---|
| Perplejidad WikiText-2 | 9,3132 | 9,2252 | Diferencia de 0,088 |
| SQNR | 22,2630 dB | no aplica | Senal a ruido de cuantizacion |
| Coincidencia top-1 | 88,75% | no aplica | Frente a BF16 |
| Cambios de router | 47,50% en 40 capas | no aplica | Inferior a ambas ablaciones 4-bit en 39/39 capas |
| TubeGuard AUROC | 0,9423 [0,9349, 0,9497] | no aplica | Monitor de incertidumbre |
| Memoria GPU en frio | 26,954 GiB | 66,094 GiB | Reduccion de 2,45x |
| Carga en frio | 23,07 s | no disponible | Medido en H200 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni de vision u OCR en la informacion disponible; la model card indica que los benchmarks de vision y OCR quedan pendientes.

## Requisitos de hardware

- VRAM estimada para inferencia: 26,954 GiB en el backbone GPU (medido en recarga en frio).
- Memoria de sistema: aproximadamente 40,96 GB para la tabla PLE de embeddings en BF16, que permanece en CPU.
- GPU recomendadas: H200 (donde se midio la carga en frio de 23,07 s); se menciona un kernel CUDA fusionado para Blackwell publicado por separado.
- GPU de consumo: el autor indica que requiere una GPU de estacion de trabajo con al menos 32 GiB de VRAM, por lo que no cabe en GPUs de consumo de 24 GiB o menos.
- Opciones de despliegue: loader de PyTorch sin dependencias incluido en el repo, o transformers con trust_remote_code=True; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible (solo se publica el tiempo de carga en frio).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiliQwen4-35B-A3B-Joint1b46-NVFP4 (esta release) | 32.212.254.720 en expertos enrutados (total no disponible) | no disponible | PPL WT2 9,3132; SQNR 22,2630 dB; 26,954 GiB VRAM | Apache 2.0 | Hugging Face (51 descargas) |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | PPL WT2 9,2252; 66,094 GiB VRAM | Apache 2.0 | Hugging Face |
| ahrazzle/SiliQwen-4-35B-A3B-v3-OnlineFWHT-4bit | no disponible | no disponible | PPL WT2 9,7502; 23,532 GiB VRAM | no disponible | Hugging Face |
| ahrazzle/SiliQwen-4-35B-A3B-8GB-B2-Pro | no disponible | no disponible | no disponible | no disponible | Hugging Face |

Frente al original en BF16, esta release reduce la VRAM un 2,45x con un coste de perplejidad de 0,088. Frente a la v3 de la misma serie, ocupa mas VRAM (26,954 frente a 23,532 GiB) pero mejora la perplejidad (9,3132 frente a 9,7502).

## Limitaciones y advertencias

- Perdida de calidad medible: perplejidad de 9,3132 frente a 9,2252 del original en BF16; no es una copia sin perdida.
- Tasa de cambio de router del 47,50% en 40 capas: casi la mitad de las decisiones de enrutamiento cambian respecto al modelo original, lo que puede alterar el comportamiento en dominios no evaluados.
- Sin evaluacion de vision ni OCR: el pipeline es image-text-to-text, pero los benchmarks de vision quedan pendientes segun el autor.
- Solo ingles: la model card declara unicamente el idioma en.
- Requisitos de hardware elevados: al menos 32 GiB de VRAM mas 40,96 GB de memoria de sistema para la tabla PLE.
- TubeGuard es una senal, no una correccion: detecta incertidumbre pero no mejora la respuesta por si mismo.
- Release de investigacion: el autor la presenta explicitamente como material para investigacion en cuantizacion de expertos de baja precision, no como un modelo nuevo para produccion.
- Sin benchmarks estandar publicados (MMLU, HumanEval, GSM8K): no es posible comparar su rendimiento en tareas concretas frente a alternativas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los pesos derivados deben cumplir las condiciones del proyecto Qwen.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/SiliQwen4-35B-A3B-Joint1b46-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Paper de referencia: arxiv:2512.02010 (https://arxiv.org/abs/2512.02010)
- Release v1: https://huggingface.co/ahrazzle/SiliQwen-4-35B-A3B-8GB-B2-Pro
- Release v2: https://huggingface.co/ahrazzle/siliqwen4-v2-b2pro
- Release v3: https://huggingface.co/ahrazzle/SiliQwen-4-35B-A3B-v3-OnlineFWHT-4bit
