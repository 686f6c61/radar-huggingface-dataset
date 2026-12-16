# matoaka/siglip2-so400m-text-int8-ov

## Resumen

SigLIP2 so400m text int8 ov es una conversión a OpenVINO en cuantización INT8 de la torre de texto del modelo multimodal google/siglip2-so400m-patch16-384, preparada por el usuario matoaka para búsqueda de fotos en local con consultas en indonesio. El paquete contiene únicamente el codificador de texto: transforma una consulta escrita en un vector de 1152 dimensiones que puede compararse por similitud coseno con los vectores de imagen que produzca la torre de visión original de SigLIP2 (no incluida en este repositorio).

El modelo base SigLIP2 es un codificador de visión-lenguaje de Google entrenado con pérdida sigmoidea, pensado para alineamiento imagen-texto y recuperación multimodal. Esta variante reduce el peso de la torre de texto de 1,4 GB en fp16 a 711 MB en int8 mediante compresión sin datos de calibración, manteniendo una similitud coseno mínima de 0,99935 frente al original en fp32 sobre 20 consultas de prueba en indonesio.

Es relevante porque permite desplegar búsqueda semántica de imágenes en hardware Intel sin GPU, con un formato de inferencia ligero (OpenVINO) y una huella de memoria reducida, a costa de perder la torre de visión y de requerir un preprocesado muy concreto (minúsculas y relleno a exactamente 64 tokens).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer codificador de texto (torre de texto de SigLIP2, base google/siglip2-so400m-patch16-384) |
| Parametros totales | No disponible (repo de 0,7 GB; pesos int8 de 711 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64 tokens fijos (entrada `[N, 64]`, sin máscara de atención) |
| Tipos de cuantizacion | INT8 asimétrico (INT8_ASYM, data-free); el original en fp16 ocupa 1,4 GB |
| Idiomas soportados | Multilingüe según etiquetas; el autor lo prueba con consultas en indonesio |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (`openvino_model.xml` + `openvino_model.bin`); tokenizer y config en JSON originales |

## Arquitectura y entrenamiento

La torre de texto procede del modelo SigLIP2 so400m con parche 16 y resolución 384 de Google, un codificador de visión-lenguaje entrenado con objetivo sigmoideo en lugar de softmax contrastivo. Este repositorio no reentrena el modelo: traza la torre de texto desde PyTorch con `openvino.convert_model` y comprime los pesos con `nncf.compress_weights` en modo INT8 asimétrico sin datos de calibración, usando torch 2.15.0+cpu, nncf 3.4.0 y openvino 2026.4.1.

La entrada es una única matriz de identificadores de token de forma `[N, 64]` sin máscara de atención, y la salida es el embedding de texto agrupado (pooled) de forma `[N, 1152]`, sin normalizar. El preprocesado exigido es pasar el texto a minúsculas, rellenarlo con `<pad>` hasta exactamente 64 tokens y normalizar L2 la salida. No se dispone de datos sobre el número de tokens de entrenamiento ni la composición del dataset del modelo base en la información proporcionada.

## Capacidades

- Generación de embeddings de texto de 1152 dimensiones para recuperación imagen-texto (feature-extraction).
- Búsqueda semántica de imágenes mediante comparación por similitud coseno con vectores de imagen de SigLIP2.
- Consultas multilingües, con pruebas específicas en indonesio (por ejemplo, "foto di sawah" o "kue ulang tahun").
- Inferencia en CPU Intel mediante OpenVINO, sin necesidad de GPU.
- No incluye la torre de visión: no procesa imágenes por sí mismo.
- No soporta tool calling, agentes, razonamiento multi-paso ni modos de pensamiento; es un codificador, no un modelo generativo.
- No hay capacidades de audio ni de generación de texto.

## Casos de uso

- Búsqueda de fotos en local con consultas en indonesio: el modelo convierte la consulta en un vector de 1152 dimensiones que se compara con los vectores de imagen precalculados con la torre de visión de SigLIP2, permitiendo recuperación semántica sin conexión a servicios en la nube.
- Indexación de archivos fotográficos personales o corporativos: se precalculan los embeddings de imagen una vez y se consulta con texto en tiempo real usando este codificador de texto int8 en CPU.
- Despliegue en equipos Intel sin GPU: al ocupar 711 MB en int8 y ejecutarse con OpenVINO en CPU, encaja en portátiles y servidores modestos para aplicaciones de búsqueda visual.
- Sistemas de catalogación de productos: consultas textuales sobre catálogos de imágenes (ropa, alimentos, paisajes) con etiquetas en varios idiomas, aprovechando el soporte multilingüe declarado.
- Filtrado y moderación de contenido visual: búsqueda de imágenes que coincidan con descripciones textuales concretas en flujos de revisión automatizada.
- Prototipado de aplicaciones de recuperación multimodal: al ser una conversión fiel del original (similitud coseno mínima de 0,99935), sirve para validar pipelines de búsqueda antes de pasar a producción con el modelo completo.
- Búsqueda dentro de archivos de organizaciones con requisitos de privacidad: al ejecutarse en local con OpenVINO, los datos no salen del entorno del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta una verificación de fidelidad: sobre 20 consultas cortas en indonesio, los identificadores de token fueron idénticos entre el original en PyTorch fp32 y esta copia en OpenVINO CPU, con una similitud coseno mínima de 0,99935.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 711 MB de pesos int8 más el overhead de ejecución de OpenVINO; el original en fp16 ocupa 1,4 GB.
- GPU recomendadas: no aplica; el modelo está preparado para CPU Intel con OpenVINO. No se especifican requisitos de GPU.
- Cabe en cualquier equipo con CPU Intel moderna y al menos 1-2 GB de RAM libre; no requiere GPU de consumo.
- Opciones de despliegue: OpenVINO Runtime (`ov.Core().compile_model` sobre `openvino_model.xml`), con tokenizer de Hugging Face (`AutoTokenizer`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un codificador OpenVINO.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| matoaka/siglip2-so400m-text-int8-ov | No disponible (711 MB int8) | 64 tokens | Torre de texto SigLIP2 en OpenVINO int8 | Apache 2.0 | Hugging Face, 0 descargas |
| google/siglip2-so400m-patch16-384 | No disponible | No disponible | Modelo completo visión-lenguaje SigLIP2 (fp16, torre de texto 1,4 GB) | Apache 2.0 | Hugging Face (modelo base) |
| SigLIP2 en otros formatos (ONNX, GGUF) | No disponible | No disponible | Conversiones de la torre de texto o del modelo completo | Apache 2.0 | No verificado en la información disponible |

El modelo comparado más directo es el original de Google: esta variante es una cuantización fiel (similitud coseno mínima de 0,99935) pero solo de la torre de texto y en formato OpenVINO, por lo que no sustituye al modelo completo cuando se necesita procesar imágenes.

## Limitaciones y advertencias

- Solo contiene la torre de texto: no puede generar embeddings de imagen; es imprescindible disponer de la torre de visión de SigLIP2 para la búsqueda.
- Longitud de contexto fija de 64 tokens sin máscara de atención: las consultas más largas se truncan y el relleno debe hacerse exactamente hasta 64 tokens.
- El preprocesado es obligatorio: minúsculas, relleno con `<pad>` a 64 tokens y normalización L2 de la salida; omitir cualquiera de estos pasos degrada la comparación.
- La cuantización es data-free (sin calibración): la fidelidad se verificó solo con 20 consultas en indonesio, por lo que el comportamiento en otros idiomas o dominios no está validado.
- Riesgo de sesgos heredados del modelo base SigLIP2 de Google, no evaluados en esta conversión.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base de Google.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en producción ni mantenimiento continuado.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/matoaka/siglip2-so400m-text-int8-ov
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-384
- Revisión del modelo base citada: `dd658faac399427308559e2c3ac1e99cbe43845d`
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información proporcionada.
