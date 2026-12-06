# Lucasgitguy-co/Ultimate-OCR-v2-GGUF

## Resumen

Ultimate-OCR-v2-GGUF es la version cuantizada en formato GGUF del modelo Ultimate-OCR-v2, un modelo multimodal de tipo image-text-to-text especializado en reconocimiento optico de caracteres (OCR). Lo desarrolla el autor independiente Lucasgitguy-co y se distribuye bajo licencia Apache 2.0. El modelo parte de una base arquitectonica etiquetada como "qwen3.5" y esta afinado sobre el dataset FUNSD (nielsr/funsd), orientado a la comprension de documentos escaneados y formularios.

El modelo resuelve la tarea de extraer texto a partir de imagenes de documentos, formularios y escaneos, devolviendo la transcripcion en formato conversacional. Con 752.393.024 parametros totales (unos 752 millones), se situa en el rango de modelos ligeros, lo que facilita su despliegue en hardware modesto. El repositorio GGUF ocupa 1,7 GB, lo que sugiere cuantizaciones de baja precision.

La relevancia actual del modelo radica en su empaquetado en GGUF, que permite ejecutarlo con llama.cpp mediante su CLI multimodal (llama-mtmd-cli) junto con un fichero mmproj para el codificador visual. Es una opcion practica para pipelines de digitalizacion de documentos en local, sin depender de servicios en la nube. No obstante, el modelo es muy reciente (creado el 6 de diciembre de 2026) y no registra descargas ni valoraciones, por lo que su madurez y validacion por la comunidad son limitadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (base etiquetada como qwen3.5) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo es GGUF; no se detallan los niveles Q2/Q4/Q8) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con fichero mmproj para el componente visual) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de tipo image-text-to-text, es decir, combina un codificador de imagenes con un modelo de lenguaje para producir texto a partir de entradas visuales. La etiqueta "qwen3.5" en los metadatos sugiere que la base linguistica deriva de la familia Qwen, aunque no se especifica la variante exacta ni la configuracion de capas. El modelo cuenta con 752 millones de parametros, lo que corresponde a un modelo pequeno dentro del ecosistema multimodal.

El entrenamiento se realizo sobre el dataset nielsr/funsd, un corpus de formularios escaneados anotados para tareas de comprension de documentos (extraccion de entidades y texto). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion completa del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. El repositorio incluye scripts de entrenamiento y evaluacion en el GitHub del autor, lo que permite inspeccionar el proceso, pero los detalles no estan recogidos en la model card.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes de documentos y formularios escaneados.
- Generacion de texto a partir de imagenes en formato conversacional (pipeline image-text-to-text).
- Extraccion de texto orientada a documentos estructurados, gracias al ajuste sobre FUNSD.
- Ejecucion local mediante llama.cpp con soporte multimodal (llama-mtmd-cli y fichero mmproj).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (los idiomas no estan documentados).
- Capacidades especiales (modo thinking, audio, vision general): vision para OCR; no se documentan otras.

## Casos de uso

- Digitalizacion de formularios administrativos: el modelo puede transcribir el texto de formularios escaneados, aprovechando su ajuste sobre FUNSD para manejar campos y estructura de documentos.
- Extraccion de texto en pipelines de archivo documental: integrado en un flujo batch con llama.cpp, permite procesar lotes de imagenes de documentos y volcar el texto a un indice de busqueda.
- Procesamiento en local sin conexion: al ser GGUF y ligero (752 M de parametros), puede ejecutarse en equipos sin GPU dedicada para tareas de OCR en entornos con requisitos de privacidad.
- Preprocesado para sistemas RAG: la transcripcion de documentos escaneados alimenta una base vectorial para recuperacion aumentada, usando el modelo como paso previo de conversion imagen-texto.
- Digitalizacion de recibos y facturas: el modelo puede leer el texto de comprobantes escaneados para su posterior parseo y contabilizacion.
- Prototipado rapido de aplicaciones OCR: el comando llama-mtmd-cli con una imagen y un prompt permite validar la calidad de transcripcion antes de invertir en soluciones comerciales.
- Automatizacion de entrada de datos en escritorio: un script local puede invocar el modelo sobre capturas o escaneos y rellenar formularios internos sin enviar datos a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 752 M de parametros en GGUF, las cuantizaciones de 4 bits deberian ocupar del orden de 0,5 GB para los pesos del lenguaje, mas el componente visual (mmproj); el total del repo es de 1,7 GB, por lo que se puede asumir un consumo de memoria en el rango de 1-2 GB segun cuantizacion.
- GPU recomendadas: no disponible de forma especifica; por tamano, cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) deberia poder ejecutarlo con holgura.
- Cabe en GPU consumer: si, previsiblemente en la mayoria de GPU con 4 GB o mas de VRAM; tambien puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp (llama-mtmd-cli con mmproj), y por extension otros runners compatibles con GGUF multimodal; no se documentan vLLM, TGI ni Ollama para este modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de benchmarks ni especificaciones de modelos alternativos que permitan una comparacion rigurosa. Como referencia de categoria, el modelo se situa en el segmento de OCR multimodal ligero (sub-1000 M de parametros) con licencia Apache 2.0, pero no se dispone de cifras comparativas verificadas.

## Limitaciones y advertencias

- Modelo muy reciente y sin validacion de la comunidad: 0 descargas y 0 likes en el momento de la consulta; la calidad real no esta contrastada por terceros.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar texto que no aparece en la imagen, especialmente en documentos con baja calidad de escaneo o tipografias atipicas.
- Idiomas no documentados: se desconoce si el ajuste sobre FUNSD (predominantemente en ingles) limita el rendimiento en castellano u otros idiomas.
- Contexto no documentado: se desconoce la longitud maxima de contexto, lo que afecta al procesamiento de documentos largos.
- Entrenamiento limitado a un unico dataset (FUNSD): la generalizacion a otros tipos de documentos (manuscritos, tablas complejas, idiomas no vistos) es incierta.
- Dependencia de llama.cpp multimodal: requiere el binario llama-mtmd-cli y el fichero mmproj; no se documenta compatibilidad con otros servidores de inferencia.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene verificar los terminos del modelo base subyacente (etiquetado qwen3.5) antes de un despliegue en produccion.
- Caveat de produccion: al no haber benchmarks ni evaluacion independiente, no se recomienda sustituir un OCR comercial por este modelo sin una validacion previa sobre el dominio concreto de documentos.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v2-GGUF
- Modelo original: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v2
- Version MLX: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v2-MLX
- Repositorio GitHub (codigo, entrenamiento y evaluacion): https://github.com/Gitguy268/ultimate-ocr-v2
- Dataset FUNSD: https://huggingface.co/datasets/nielsr/funsd
