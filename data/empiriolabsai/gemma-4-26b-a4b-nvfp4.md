# empiriolabsai/Gemma-4-26B-A4B-NVFP4

## Resumen

Gemma-4-26B-A4B-NVFP4 es una versión cuantizada en formato NVFP4 (4 bits en punto flotante de NVIDIA) del modelo Gemma 4 26B A4B IT desarrollado originalmente por Google DeepMind. La cuantización la ha realizado NVIDIA mediante su herramienta Model Optimizer (nvidia-modelopt v0.43.0), y el repositorio analizado es un espejo sin modificaciones publicado por empiriolabsai que replica fielmente el original de NVIDIA (mismos nombres, tamanos y hashes SHA-256). Se trata, por tanto, de un artefacto de despliegue optimizado, no de un modelo entrenado desde cero.

El modelo base es un transformer multimodal de tipo Mixture of Experts (MoE) con 25.200 millones de parametros totales y 3.800 millones de parametros activos por token (8 expertos activos de 128 totales mas uno compartido). Procesa texto e imagen (y video como secuencias de fotogramas) y genera texto, con una ventana de contexto de 256K tokens y soporte declarado de mas de 140 idiomas. Su interes actual reside en que combina capacidades frontier de razonamiento, codigo y agentes con un coste de inferencia propio de un modelo de ~4B activos, y esta empaquetado en 4 bits para ejecutarse en GPUs Blackwell con vLLM.

La relevancia practica de esta ficha es doble: por un lado documenta el modelo Gemma 4 26B A4B en su variante cuantizada, y por otro advierte de que el repositorio es un espejo de terceros con 0 descargas y 0 likes, por lo que para produccion conviene referenciar el repositorio oficial de NVIDIA o el de Google. La licencia declarada es Apache 2.0 segun la model card, aunque el enlace de licencia apunta a los terminos de Gemma de Google, lo que conviene verificar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) multimodal, con atencion hibrida (sliding-window local + atencion global) |
| Parametros totales | 25,2B (model card); 14.386.941.232 segun safetensors del repo cuantizado |
| Parametros activos | 3,8B (8 expertos activos de 128 totales + 1 compartido) |
| Longitud de contexto | 256K tokens (ventana deslizante de 1024 tokens) |
| Tipos de cuantizacion | NVFP4 (4 bits en punto flotante, formato NVIDIA), etiquetado tambien como 8-bit en los tags |
| Idiomas soportados | Mas de 140 idiomas segun la model card; lista concreta no disponible |
| Licencia | Apache 2.0 (con enlace a los terminos de Gemma de Google) |
| Formato de pesos | safetensors (repo de 18,8 GB) |
| Capas | 30 |
| Vocabulario | 262K tokens |
| Parametros del codificador de vision | ~550M |
| Modalidades de entrada | Texto, imagen (aspect ratio y resolucion variables), video (MP4/WebM) |
| Modalidades de salida | Texto |
| Runtime soportado | vLLM |
| Hardware soportado | NVIDIA Blackwell |
| Sistema operativo preferido | Linux |
| Fecha de publicacion (original NVIDIA) | 30/04/2026 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 30 capas y 25,2B de parametros totales, de los cuales solo 3,8B se activan por token gracias a un enrutamiento que selecciona 8 expertos de 128 mas un experto compartido. Incorpora una innovacion de atencion hibrida que intercala capas de atencion local con ventana deslizante de 1024 tokens y capas de atencion global completa; en las capas globales se emplean claves y valores unificados junto con Proportional RoPE (p-RoPE) para sostener el rendimiento en contextos largos de hasta 256K tokens. El codificador de vision anade unos 550M de parametros y admite presupuestos de tokens visuales configurables de 70, 140, 280, 560 y 1120, asi como video de hasta 60 segundos a un fotograma por segundo.

Sobre el entrenamiento, la model card indica que el modelo original de Google se entreno con datos multimodales a gran escala (documentos web, codigo, imagenes y audio) con fecha de corte en enero de 2025 y cobertura de mas de 140 idiomas, filtrados por CSAM, datos sensibles, calidad y seguridad. Los metodos de etiquetado y las tecnicas de alineacion (RLHF/DPO) no se detallan en la informacion disponible. Es importante subrayar que esta version NVFP4 no se entreno ni se probo por parte de NVIDIA: unicamente se calibro y cuantizo con Model Optimizer v0.43.0 usando los datasets cnn_dailymail y Nemotron-Post-Training-Dataset-v2 como conjunto de calibracion.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 256K tokens.
- Razonamiento con modo de pensamiento (thinking mode): cuando se activa, el modelo emite tokens de razonamiento con etiquetas think antes de la respuesta final.
- Generacion de codigo y asistencia a programacion.
- Razonamiento matematico y resolucion de problemas.
- Comprension multimodal de imagenes con aspect ratio y resolucion variables.
- Procesamiento de video como secuencias de fotogramas (hasta 60 s a 1 fps).
- Function calling y tool calling para integracion en pipelines y agentes.
- Flujos agenticos y razonamiento multi-paso.
- Capacidades multilingues en mas de 140 idiomas.
- Extraccion de datos a partir de imagenes (por ejemplo, documentos o capturas).
- Resumen de texto largo gracias a la ventana de contexto extendida.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con historial largo gracias a sus 256K tokens de contexto, manteniendo coherencia en sesiones extensas y derivando a agentes humanos cuando sea necesario mediante tool calling.
- Generacion de codigo en produccion: con soporte de function calling y razonamiento multi-paso, puede integrarse en pipelines de CI/CD para revisar parches, generar tests o resolver issues, y su bajo numero de parametros activos (3,8B) reduce el coste por peticion frente a modelos densos de mayor tamano.
- Extraccion de datos de documentos e imagenes: el codificador de vision con presupuestos de tokens configurables (70 a 1120) permite procesar facturas, formularios o capturas y devolver campos estructurados, ajustando el coste segun la complejidad visual.
- Analisis de video corto: con entrada de hasta 60 segundos a 1 fps, es adecuado para resumir clips, detectar eventos o generar descripciones a partir de secuencias de fotogramas.
- Asistentes de investigacion y educacion: el modo de pensamiento y el contexto largo permiten resumir articulos, comparar fuentes y razonar sobre documentacion extensa en multiples idiomas.
- Agentes autonomos de automatizacion: la combinacion de tool calling, razonamiento multi-paso y contexto largo lo hace apto para orquestar tareas que requieren consultar APIs, interpretar resultados y decidir el siguiente paso.
- Despliegue en estaciones de trabajo con GPU Blackwell: al estar cuantizado en NVFP4 y ocupar 18,8 GB en disco, esta pensado para inferencia en vLLM sobre hardware Blackwell, lo que facilita prototipos y despliegues en estaciones de trabajo frente a clusters de GPU de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas comparativas para esta version cuantizada, y tampoco se aportan datos de latencia o throughput medidos.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 18,8 GB en safetensors, por lo que se necesita al menos esa cantidad de VRAM mas overhead de activaciones y cache KV; con contexto de 256K la cache KV crece de forma significativa y conviene dimensionar 24-48 GB o mas segun la longitud de contexto efectiva.
- GPU recomendadas: NVIDIA Blackwell como hardware objetivo declarado (por ejemplo, GPUs de la generacion Blackwell para centros de datos y estaciones de trabajo). No se especifican modelos concretos en la informacion disponible.
- Cabe en GPU de consumo: no disponible como dato confirmado; el requisito de arquitectura Blackwell limita la compatibilidad a GPUs de esa generacion, por lo que las RTX de generaciones anteriores no estan soportadas segun la model card.
- Opciones de despliegue: vLLM es el unico runtime declarado como soportado. No se mencionan llama.cpp, Ollama ni TGI.
- Sistema operativo: Linux es el sistema preferido.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-NVFP4 (este repo, espejo) | 25,2B / 3,8B | 256K | Texto, imagen, video | Apache 2.0 (enlace a terminos Gemma) | Hugging Face, 0 descargas |
| nvidia/Gemma-4-26B-A4B-NVFP4 (original) | 25,2B / 3,8B | 256K | Texto, imagen, video | Apache 2.0 | Hugging Face, repositorio oficial de NVIDIA |
| google/gemma-4-26B-A4B-it (modelo base) | 25,2B / 3,8B | 256K | Texto, imagen, video | Terminos de Gemma de Google | Hugging Face, repositorio oficial de Google |

La comparativa se limita a las tres variantes del mismo modelo base porque no se dispone de datos de rendimiento de esta version cuantizada ni de modelos alternativos de la misma categoria en la informacion proporcionada. La diferencia practica entre las tres entradas es el formato de pesos (NVFP4 frente a pesos originales) y la procedencia del repositorio (espejo de terceros frente a oficial).

## Limitaciones y advertencias

- El repositorio es un espejo no oficial publicado por empiriolabsai con 0 descargas y 0 likes; para produccion conviene usar el repositorio original de NVIDIA o el de Google.
- La cuantizacion NVFP4 puede introducir degradacion de calidad respecto a los pesos originales en tareas sensibles, especialmente en razonamiento matematico y generacion de codigo; no se aportan evaluaciones que cuantifiquen esa perdida.
- Riesgo de alucinacion inherente a los modelos generativos, agravado en contextos muy largos y en tareas de extraccion de datos donde el modelo puede inventar campos.
- La model card no detalla sesgos conocidos ni evaluaciones de seguridad especificas para esta version cuantizada.
- El soporte de hardware esta restringido a NVIDIA Blackwell y a Linux con vLLM; no hay soporte declarado para otras GPUs ni para runtimes alternativos.
- La licencia se declara como Apache 2.0, pero el enlace apunta a los terminos de Gemma de Google; es necesario verificar las condiciones reales de uso comercial antes de desplegar.
- El modelo no fue entrenado ni probado por NVIDIA; las garantias de calidad se heredan del modelo base de Google.
- La lista concreta de idiomas soportados no esta disponible, solo el dato generico de mas de 140 idiomas.
- No se dispone de datos de latencia, throughput ni benchmarks que permitan estimar el coste real de inferencia en produccion.

## Enlaces

- Repositorio analizado (espejo): https://huggingface.co/empiriolabsai/Gemma-4-26B-A4B-NVFP4
- Repositorio original de NVIDIA: https://huggingface.co/nvidia/Gemma-4-26B-A4B-NVFP4
- Modelo base de Google: https://huggingface.co/google/gemma-4-26B-A4B-it
- NVIDIA TensorRT Model Optimizer: https://github.com/NVIDIA/TensorRT-Model-Optimizer
- Licencia y terminos de Gemma: https://ai.google.dev/gemma/apache_2
- Dataset de calibracion cnn_dailymail: https://huggingface.co/datasets/abisee/cnn_dailymail
- Dataset de calibracion Nemotron-Post-Training-Dataset-v2: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2
