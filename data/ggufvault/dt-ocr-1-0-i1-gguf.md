# ggufvault/DT-OCR-1.0-i1-GGUF

## Resumen

DT-OCR-1.0-i1-GGUF es la version cuantizada en formato GGUF del modelo multimodal inclusionAI/DT-OCR-1.0, publicada por el mantenedor ggufvault. Se trata de un modelo de vision-lenguaje especializado en OCR y parseo de documentos: extrae texto de imagenes, reconoce tablas, identifica formulas y admite conversaciones multi-turno con imagenes como entrada. Su arquitectura declarada es Qwen3_5ForConditionalGeneration y, segun los metadatos del Hub, cuenta con 752.393.024 parametros de pesos completos (la model card del cuantizador indica 853M, cifra ligeramente superior).

El modelo base pertenece a inclusionAI y esta licenciado bajo Apache 2.0. La variante que nos ocupa aplica cuantizacion con iMatrix (calibracion ponderada) en llama.cpp, con archivos de proyeccion multimodal (mmproj) que permiten ejecutar el modelo completo en entornos locales ligeros mediante Ollama, llama.cpp, LM Studio, Jan o Open WebUI. Al mantener la plantilla de chat ChatML de la familia Qwen, es directamente compatible con el ecosistema de servidores y clientes que ya usan esta convencion.

Su relevancia ahora radica en que ofrece capacidades de lectura documental en un tamano de menos de 900 millones de parametros, lo que lo hace adecuado para despliegues en equipos de sobremesa con GPU consumer y para pipelines de extraccion documental donde no se quiere depender de un modelo de miles de millones de parametros. La cuantizacion i1-GGUF incluye perfiles especificos IQ4_NL, IQ4_XS e IQ3_M que reducen el espacio en disco y la memoria necesaria con perdida limitada de precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal image-text-to-text) |
| Parametros totales | 752.393.024 (metadatos Hub) / 853M (segun model card del cuantizador) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (variante i1-GGUF con iMatrix); ademas Q8_0, Q6_K, Q5_K_M y Q4_K_M en el repositorio hermano ggufvault/DT-OCR-1.0-GGUF |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con archivo mmproj para la torre de vision |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal de tipo image-text-to-text que combina una torre de vision con un decodificador de lenguaje. La model card del cuantizador indica que se ejecuta con llama.cpp y que el chat template es ChatML con soporte de plantilla Jinja2 (preparada para etiquetas think y modo conversacional). Se incluye un mmproj, componente que proyecta los embeddings de la imagen al espacio del modelo de lenguaje para que este pueda atender a las imagenes como si fueran tokens de texto.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset del modelo base ni si se aplico RLHF o DPO. Lo unico que se describe es el corpus de calibracion de la cuantizacion: el perfil "GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Este corpus se usa para calcular las escalas con iMatrix y proteger tensores sensibles (perfil vlm_mmproj_sota), de modo que la perdida por cuantizacion se concentre en las capas menos criticas.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino.
- Reconocimiento optico de caracteres (OCR) sobre imagenes de documentos.
- Parseo de documentos estructurados: tablas, listas y bloques de texto.
- Reconocimiento de formulas matematicas en imagenes.
- Entrada multimodal image-text-to-text mediante la torre de vision y el mmproj.
- Soporte de plantilla de chat ChatML y de etiquetas think (modo de razonamiento, segun la model card).
- Soporte de tool calling / function calling segun la plantilla Jinja2 incluida.
- Capacidad conversacional con contexto de imagenes (la plantilla contempla tambien elementos de video en la estructura, aunque no se detalla su soporte efectivo).
- Uso compatible con APIs de endpoints de Hugging Face y con servidores locales tipo Ollama/llama.cpp.

## Casos de uso

- Digitalizacion de facturas y tickets: el modelo recibe la imagen del documento y devuelve el texto estructurado, incluidos importes y fechas; con menos de 900M de parametros puede ejecutarse en portatiles con GPU integrada o CPU con llama.cpp.
- Extraccion de tablas financieras: a partir de capturas o escaneos de estados de cuenta, el modelo genera representaciones textuales de las celdas y filas, que un script posterior convierte a CSV o JSON.
- Reconocimiento de formulas en articulos cientificos: para investigadores que necesitan convertir imagenes de formulas en LaTeX, el modelo puede procesar la region de la formula y devolver la transcripcion, integrándose en un pipeline de gestion de bibliografia.
- Atencion al cliente con adjuntos: el modelo puede leer fotos de documentos enviadas por usuarios (por ejemplo, una factura o un comprobante) y responder con los datos extraidos, gracias al modo conversacional y a la plantilla ChatML con historial.
- Automatizacion de ingesta documental en un OCR local: en un entorno sin conexion a la nube se puede desplegar con Ollama y llama.cpp, ofreciendo privacidad para documentos sensibles y un consumo de recursos muy contenido.
- Generacion asistida de codigo y pruebas: aunque el modelo es principalmente de vision-lenguaje, el corpus de calibracion incluye codigo en Python y la plantilla admite tool calling, por lo que puede usarse para consultas puntuales de programacion combinadas con capturas de pantalla de errores o de interfaces.
- Analisis de capturas de pantalla de interfaces: dada una imagen de UI, el modelo puede describir los elementos presentes y extraer las etiquetas de texto, util en tareas de accesibilidad o de automatizacion visual de pruebas.

## Benchmarks y rendimiento

La model card referencia graficas de comparacion del modelo base (OmniDocBench v1.6, Real5-OmniDocBench y comparativas de throughput) en imágenes alojadas en el repositorio inclusionAI/DT-OCR-1.0. Sin embargo, no se proporcionan cifras numericas de MMLU, HumanEval, GSM8K ni de las metricas de OCR en el texto disponible.

No se han publicado resultados de benchmarks numericos en la informacion proporcionada. Las unicas referencias son enlaces a imagenes comparativas del modelo base antes de la cuantizacion.

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo de en torno a 752-853 millones de parametros, con cuantizacion IQ4_NL o IQ4_XS la huella de pesos es del orden de 400-500 MB; sumando el mmproj y las activaciones de vision, la VRAM total tipica se situa en el rango de 2-3 GB, aunque estas cifras son estimaciones y no estan confirmadas por el autor.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 en adelante, RTX 4090, series RTX 40 y 50) puede ejecutar la variante cuantizada; tambien es viable en GPUs integradas y en CPU con llama.cpp.
- Compatibilidad con GPUs de datacenter (A100, H100) es posible, aunque sobredimensionada para este tamano.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y endpoints compatibles con Hugging Face.
- Latencia y throughput: no disponible en la informacion proporcionada. La model card menciona una grafica comparativa de throughput en el repositorio del modelo base, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/DT-OCR-1.0-i1-GGUF (este) | ~752M (Hub) / 853M (card) | no disponible | en, zh | Apache 2.0 | GGUF para llama.cpp, Ollama, LM Studio |
| inclusionAI/DT-OCR-1.0 (base) | ~752M | no disponible | en, zh | Apache 2.0 | pesos completos en HF (transformers) |
| ggufvault/DT-OCR-1.0-GGUF (cuantizacion estandar) | ~752M | no disponible | en, zh | Apache 2.0 | GGUF con Q8_0, Q6_K, Q5_K_M, Q4_K_M |

No se dispone en la informacion proporcionada de otros modelos comparables con los que contrastar parametros, contexto y rendimiento.

## Limitaciones y advertencias

- Idiomas: la model card solo declara soporte de ingles ("en") y chino ("zh"); no hay evidencia de calidad en castellano u otros idiomas.
- Fuente de los parametros: los metadatos del Hub indican 752.393.024 mientras la model card del cuantizador indica 853M; conviene verificar con la ficha del modelo base.
- Entrenamiento del modelo base: no se han publicado datos sobre dataset, tokens, RLHF/DPO ni evaluacion; la calibracion descrita aplica solo al proceso de cuantizacion.
- Contexto: no se especifica la longitud de contexto, lo que impide planificar ventanas largas sin pruebas empiricas.
- Cuantizacion: los formatos IQ4_NL, IQ4_XS e IQ3_M introducen perdida respecto a pesos completos; con IQ3_M la degradacion puede ser notable en tareas de reconocimiento de formulas o tablas densas.
- Modalidad: el modelo procesa imagenes como entrada y genera texto; no es posible generar imagenes ni audio.
- Alucinacion: como cualquier modelo de lenguaje multimodal de este tamano, puede inventar texto o cifras en documentos muy degradados o con tipografias complejas; se recomienda validacion humana en dominios sensibles.
- Licencia: Apache 2.0, sin restricciones conocidas para uso comercial, siempre que se atribuya y se respete el aviso de licencia. La cuantizacion no cambia la licencia del modelo base.
- Valoraciones y descargas: el repositorio se ha publicado recientemente (diciembre de 2026) con 0 descargas y 0 me gusta, lo que implica ausencia de validacion comunitaria por el momento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ggufvault/DT-OCR-1.0-i1-GGUF
- Modelo base: https://huggingface.co/inclusionAI/DT-OCR-1.0
- Repositorio de cuantizaciones estandar: https://huggingface.co/ggufvault/DT-OCR-1.0-GGUF
- Perfil del autor del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Grafica OmniDocBench v1.6 (modelo base): https://huggingface.co/inclusionAI/DT-OCR-1.0/resolve/main/docs/assets/omnidocbench-v1.6-comparison.png
- Grafica Real5-OmniDocBench (modelo base): https://huggingface.co/inclusionAI/DT-OCR-1.0/resolve/main/docs/assets/real5-omnidocbench-comparison.png
- Grafica de throughput (modelo base): https://huggingface.co/inclusionAI/DT-OCR-1.0/resolve/main/docs/assets/throughput-comparison.png
