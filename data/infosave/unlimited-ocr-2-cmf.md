# infosave/Unlimited-OCR-2-cmf

## Resumen

Unlimited-OCR-2-cmf es la version cuantizada y empaquetada en formato CMF del modelo baidu/Unlimited-OCR-2, un parser de documentos desarrollado por Baidu que procesa multiples paginas en una sola pasada. La publica el usuario infosave dentro del ecosistema cortiq, un motor de inferencia escrito en Rust sin dependencias de Python ni de frameworks de machine learning. El modelo combina un encoder visual DeepEncoder (SAM ViT-B alimentando a CLIP-L) con un decodificador de 12 capas de mezcla de expertos (MoE) cuya atencion lee como maximo 512 tokens por paso, independientemente de la longitud del documento.

La relevancia de esta ficha radica en que ofrece una via de despliegue ligera y portable (Vulkan, Metal, CUDA, DX12) para un modelo de vision-lenguaje orientado a OCR y parsing estructural de documentos, con salida en formato de bloques jerarquicos con coordenadas en rejilla 0-999. El repo ocupa 6,2 GB e incluye dos archivos: una cuantizacion de 8 bits del decodificador (3,78 GB) y otra de 4 bits (2,37 GB), ambas con encoder en 16 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje: DeepEncoder (SAM ViT-B + CLIP-L) + decodificador transformer MoE de 12 capas |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE; numero de expertos y activos no publicados) |
| Longitud de contexto | atencion limitada a 512 tokens por paso; admite documentos de multiples paginas sin limite explicito |
| Tipos de cuantizacion | q8_2f (decodificador 8 bits, encoder 16 bits), q4tp (decodificador 4 bits, encoder 16 bits) |
| Idiomas soportados | en, ru, zh |
| Licencia | MIT |
| Formato de pesos | CMF (archivos unicos para cortiq) |

## Arquitectura y entrenamiento

El modelo base es baidu/Unlimited-OCR-2. Su pipeline es image-text-to-text: un DeepEncoder compuesto por SAM ViT-B que alimenta a CLIP-L procesa las imagenes de entrada, y un decodificador de 12 capas con mezcla de expertos genera la salida. La innovacion principal es que la atencion lee como maximo 512 tokens por paso sea cual sea la longitud del documento, lo que permite procesar muchas paginas en una unica pasada sin degradacion de contexto. Una sola imagen se divide en hasta 16 mosaicos de 640x640 mas una vista de 1024x1024; varias imagenes se procesan solo con la vista de 1024x1024.

La cuantizacion reproduce el preprocesado del original (bicubico de punto fijo de Pillow) y, segun la model card, los primeros 300 tokens greedy de una pagina son identicos al original en el caso q8_2f y coinciden en el 98,5 % de caracteres en q4tp. Sobre documentos largos, las coordenadas y el orden de bloques vecinos pueden variar en empates cercanos, del mismo modo que ocurre en el propio original entre float32 y bf16. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- OCR y parsing estructural de documentos: genera un `<PAGE>` por pagina de entrada y marca cada bloque con tipo (`title`, `text`, etc.), nivel jerarquico y coordenadas en rejilla 0-999.
- Procesamiento multipagina en una sola pasada, con orden de paginas controlado por el usuario.
- Comprension de imagenes de documentos (image-text-to-text); las peticiones sin imagen son rechazadas.
- Salida estructurada con etiquetas propias del modelo (`<PAGE>`, `<BLOCK>`, `<FORK>`) y uso siempre del layout entrenado `<PAGE><image>`; no se expone colocacion personalizada de `<image>`.
- Multilingue en ingles, ruso y chino.
- Servidor compatible con la API `/v1/chat/completions` mediante `cortiq serve`, aceptando multiples imagenes en un mismo mensaje.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo de pensamiento.

## Casos de uso

- Digitalizacion masiva de archivos: el modelo procesa varias paginas por peticion con atencion acotada a 512 tokens por paso, lo que permite extraer texto y estructura de documentos extensos sin trocear manualmente.
- Extraccion de layout para reconstruccion de PDF: la salida con bloques tipificados y coordenadas en rejilla 0-999 sirve para regenerar la estructura visual de la pagina en visores o pipelines de indexacion.
- Indexacion de documentos para RAG: el parsing jerarquico (titulos con nivel y bloques de texto) facilita segmentar el contenido por secciones antes de generar embeddings.
- Procesamiento de documentos multilingues en ingles, ruso y chino: util en entornos con corpora mixtos de esos tres idiomas.
- Despliegue en equipos sin Python: al ser archivos CMF para cortiq (motor Rust), se integra en entornos donde no se quiere instalar PyTorch ni dependencias Python.
- Inferencia en hardware de consumo: la cuantizacion q4tp cabe en 8 GB de VRAM en GPU NVIDIA o en Apple silicon con Metal, lo que permite ejecutar OCR local en estaciones de trabajo.
- Servicio HTTP de parsing: mediante `cortiq serve` se expone un endpoint compatible con chat completions para integrarlo en aplicaciones backend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye mediciones de rendimiento de inferencia:

| Etapa | RTX PRO 4500 Blackwell, Vulkan | M4, 10 nucleos GPU, Metal |
|---|---:|---:|
| Encoder, un mosaico 640x640 | 0,10 s | 0,35 s |
| Encoder, una vista 1024x1024 | 0,24 s | 1,15 s |
| Ingesta de prompt | ~2600 tok/s | ~700 tok/s |
| Decodificacion, q8_2f | 323 tok/s | 95 tok/s |
| Decodificacion, q4tp | 319 tok/s | 112 tok/s |

Datos adicionales: la velocidad de decodificacion se mantiene en documentos largos (316 tok/s a 24 paginas en la RTX PRO 4500, 137 tok/s en el M4 con q4tp). El primer token de una pagina con mosaicos llega en 1,2 s en la GPU tras cargar los pesos (la primera peticion anade unos 4 s), y en 4,9 s en el M4. En CPU (Xeon de 10 nucleos con `CMF_GPU=0`) el decodificador alcanza 67 tok/s y el encoder tarda 16 s para una vista de 1024x1024. En CUDA (RTX A5000 24 GB, cortiq 0.8.96) q4tp decodifica a 319-320 tok/s, el primer token llega en 1,1 s y una pagina tarda 8-9 s de extremo a extremo incluyendo la carga del modelo (Vulkan en la misma tarjeta: 20-25 s).

## Requisitos de hardware

- VRAM: 8 GB contienen q4tp en GPU NVIDIA; 12 GB contienen q8_2f.
- Apple silicon (Metal): una pagina ocupa 4,7 GB de memoria con q4tp y 6,2 GB con q8_2f.
- GPU recomendadas: RTX PRO 4500 Blackwell (Vulkan), RTX A5000 24 GB (CUDA), Apple M4; se soportan NVIDIA (CUDA, Vulkan), AMD e Intel (Vulkan, DX12).
- CPU solo: con `CMF_GPU=0` el encoder tarda decenas de segundos por pagina, por lo que no es recomendable para produccion.
- Opciones de despliegue: motor cortiq (CLI `cortiq run` y servidor `cortiq serve` con endpoint `/v1/chat/completions`); binarios precompilados para Linux, macOS y Windows; requiere cortiq 0.8.54 o superior. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Nota CUDA: en CUDA conviene usar q4tp, porque los expertos enrutados de q8_2f aun no se ejecutan en la tarjeta.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables de otros modelos en la informacion proporcionada; la comparativa con alternativas de la misma categoria no esta disponible.

## Limitaciones y advertencias

- El modelo solo lee imagenes: una peticion sin imagen es rechazada.
- El layout entrenado `<PAGE><image>` se usa siempre; no se expone colocacion personalizada de `<image>`.
- Idiomas limitados a ingles, ruso y chino; no se documenta soporte de castellano.
- En documentos largos, las coordenadas y el orden de bloques vecinos pueden variar en empates cercanos, igual que en el original entre float32 y bf16.
- En CUDA, q8_2f no ejecuta sus expertos enrutados en la tarjeta; hay que usar q4tp.
- El procesamiento solo en CPU es muy lento en el encoder (decenas de segundos por pagina).
- La generacion se detiene cuando se han emitido todas las paginas; hay que dimensionar `--max-tokens` para el documento completo.
- Licencia MIT, la misma que el modelo original, sin restricciones adicionales documentadas para uso comercial.
- No se documentan sesgos conocidos ni tasas de alucinacion; al ser una tarea de transcripcion, el riesgo principal es de errores de reconocimiento y de estructura, no de contenido inventado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/Unlimited-OCR-2-cmf
- Modelo base: https://huggingface.co/baidu/Unlimited-OCR-2
- Repositorio CMF: https://github.com/infosave2007/cmf
- Releases de binarios: https://github.com/infosave2007/cmf/releases
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Perfil del autor: https://huggingface.co/infosave
