# GreenBitAI/Qwen4-35B-A3B-8bit-paged

## Resumen

GreenBitAI/Qwen4-35B-A3B-8bit-paged es una compilacion cuantizada a 8 bits del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, empaquetada especificamente para el motor de inferencia gbx-lm de GreenBitAI sobre Apple silicon y NVIDIA DGX Spark. El modelo combina una arquitectura Mixture-of-Experts con capacidades de vision y lenguaje (pipeline image-text-to-text) y una ventana de contexto de 1 millon de tokens, lo que lo situa en la gama alta de modelos abiertos para tareas que requieren contexto masivo y entrada multimodal.

La innovacion principal de esta build es la paginacion de expertos (expert paging): en lugar de mantener todos los pesos residentes en memoria, el motor carga bajo demanda los expertos enrutados desde disco, lo que reduce la huella residente a 3,65 GiB frente a los 56,7 GiB totales. Ademas, incorpora una tabla n-gram de 8 bits de 20,27 GiB y la cabeza de prediccion multi-token (mtp) del modelo original, que gbx-lm aprovecha para decodificacion especulativa.

Es relevante ahora porque demuestra una via practica para ejecutar modelos MoE de gran tamano en hardware con memoria unificada limitada (Mac y DGX Spark), un segmento en el que historicamente ha sido dificil desplegar modelos de esta escala sin recurrir a servidores multi-GPU. La licencia Apache 2.0 y el soporte multimodal lo hacen atractivo tanto para investigacion como para prototipado en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (qwen4_moe) multimodal image-text-to-text |
| Parametros totales | 3.271.923.603 (dato de safetensors; discrepancia con el nombre "35B-A3B" del modelo base, ver limitaciones) |
| Parametros activos | no disponible (el nombre del modelo base sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | 1.000.000 tokens (segun model card) |
| Tipos de cuantizacion | 8 bits con group size 64; tabla n-gram de 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria gbx-lm) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer Mixture-of-Experts con capacidades multimodales (procesa texto e imagenes) y una ventana de contexto de 1M tokens. Esta build de GreenBitAI no reentrena el modelo: cuantiza los pesos a 8 bits con group size 64 y reorganiza el almacenamiento para permitir paginacion de expertos, de modo que solo una fraccion de los expertos enrutados reside en memoria mientras el resto se lee desde disco cuando el router los selecciona.

La build incluye tres componentes de memoria: pesos residentes (3,65 GiB), expertos enrutados paginados (31,88 GiB) y una tabla n-gram de 8 bits (20,27 GiB) que presumiblemente acelera la generacion mediante lookup de secuencias frecuentes. Tambien incorpora la cabeza de prediccion multi-token (mtp) del modelo original, que gbx-lm utiliza para decodificacion especulativa y asi reducir la latencia por token. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos, ni sobre si hubo RLHF o DPO; esos datos corresponden a la model card del modelo base, no incluida en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en lenguaje natural.
- Comprension de imagenes y respuesta multimodal (image-text-to-text).
- Contexto de hasta 1M tokens, adecuado para documentos largos, repositorios de codigo o conversaciones extensas.
- Decodificacion especulativa mediante la cabeza mtp incluida, orientada a mejorar el throughput.
- Paginacion de expertos que permite ejecutar el modelo con memoria residente reducida.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: con 1M tokens de contexto, el modelo puede ingerir informes anuales, expedientes legales o libros completos y responder preguntas sobre ellos sin fragmentacion, algo critico en dominios donde el contexto cruzado importa.
- Procesamiento de documentos escaneados con vision: al ser image-text-to-text, puede extraer y razonar sobre informacion de facturas, formularios o capturas sin un pipeline OCR separado.
- Prototipado en estaciones de trabajo Apple silicon: la paginacion de expertos permite ejecutar un MoE de gran escala en un Mac con memoria unificada, ideal para equipos de investigacion sin acceso a clusters.
- Inferencia en NVIDIA DGX Spark: el motor gbx-lm esta optimizado para este hardware, lo que facilita desplegar el modelo en entornos de borde o laboratorio con recursos acotados.
- Generacion asistida por recuperacion (RAG) sobre corpus masivos: la ventana de 1M tokens permite insertar muchos fragmentos recuperados y reducir la perdida de contexto entre consultas.
- Evaluacion comparativa de cuantizacion: util para investigadores que quieran medir la degradacion de calidad de 8 bits frente al modelo original en tareas multimodales y de contexto largo.
- Generacion de codigo con contexto de repositorio: si el modelo base hereda las capacidades de codigo de la familia Qwen, el contexto largo permitiria incluir varios archivos y trazas de error en una sola peticion (no confirmado en la informacion).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las mediciones de velocidad y calidad se publicaran junto con el lanzamiento de gbx-lm v0.8.8, pero no se incluyen cifras en el material proporcionado.

## Requisitos de hardware

- VRAM/memoria estimada: 56,7 GiB en total (3,65 GiB residentes, 31,88 GiB de expertos paginados, 20,27 GiB de tabla n-gram). La paginacion reduce la memoria residente necesaria, pero el almacenamiento debe poder servir los expertos con latencia suficiente.
- GPU recomendadas: NVIDIA DGX Spark (soporte explicito del motor) y Apple silicon con memoria unificada amplia (Mac Studio o MacBook Pro de gama alta). No se indica soporte para A100, H100 ni RTX 4090.
- Consumer GPU: no hay indicios de que quepa en GPUs de consumo tipo RTX 4090 (24 GB) sin paginacion agresiva a disco; la informacion no confirma compatibilidad.
- Opciones de despliegue: gbx-lm (unico motor soportado segun la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La decodificacion especulativa via mtp y la tabla n-gram sugieren mejoras, pero no se aportan numeros.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GreenBitAI/Qwen4-35B-A3B-8bit-paged | 3,27B (safetensors) / nombre 35B-A3B | 1M tokens | Texto + imagen | Apache 2.0 | Hugging Face, motor gbx-lm |
| Qwen/Qwen4-35B-A3B (base) | ~35B totales, ~3B activos (segun nombre) | 1M tokens | Texto + imagen | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables en el material proporcionado; la comparativa se limita al modelo base del que deriva esta build.

## Limitaciones y advertencias

- Discrepancia de parametros: el campo de safetensors indica 3.271.923.603 parametros, mientras que el nombre del modelo base sugiere 35B totales con ~3B activos. Es probable que el recuento de safetensors corresponda solo a una parte de los tensores o a los parametros activos, pero no se puede confirmar. Verificar antes de dimensionar infraestructura.
- Dependencia de un motor propietario: la build solo funciona con gbx-lm; no es portable a vLLM, llama.cpp u otros motores habituales, lo que limita su integracion en stacks existentes.
- Rendimiento dependiente de disco: la paginacion de expertos traslada la latencia a la E/S; un almacenamiento lento degradara gravemente el throughput.
- Idiomas no especificados: no se detalla la cobertura linguistica, por lo que el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: inherente a los modelos generativos; no se aportan evaluaciones de fidelidad ni de tasas de error.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada.
- Tool calling y agentes: sin confirmar; no asumir su disponibilidad en produccion.
- Madurez: el repositorio tiene 0 descargas y 0 likes, creado y actualizado el mismo dia (2026-12-04), y la model card completa se anuncia para una version futura del motor. Considerar el estado como preliminar.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y del motor gbx-lm por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GreenBitAI/Qwen4-35B-A3B-8bit-paged
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del motor gbx-lm: https://github.com/GreenBitAI/gbx-lm
