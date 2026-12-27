# Hottoy/Llama-3-8B-Instruct-LLM2Vec-GGUF

## Resumen

Llama-3-8B-Instruct-LLM2Vec-GGUF es una conversion a formato GGUF (cuantizacion Q4_K_M, 4 bits) del modelo Meta Llama 3 8B Instruct con los dos adaptadores LLM2Vec de McGill NLP fusionados en los pesos y atencion bidireccional habilitada. Lo publica el usuario Hottoy en Hugging Face el 26 de diciembre de 2026. No es un modelo generativo: funciona como codificador de texto (text encoder) que transforma una frase en un vector de 4096 dimensiones, calculado como la media de los ultimos estados ocultos sobre los tokens de la frase.

El modelo resuelve la tarea de generar embeddings de frases de alta calidad reutilizando el backbone de Llama 3 8B Instruct, un enfoque que LLM2Vec propone para convertir modelos decoder-only en encoders eficaces sin entrenar desde cero. Su relevancia practica es doble: permite obtener representaciones densas de 4096 dimensiones ejecutables con llama.cpp en CPU o GPU de consumo gracias a la cuantizacion de 4 bits, y la model card indica que puede servir como prompt para NVIDIA Kimodo.

El repositorio ocupa 4.6 GB y contiene pesos cuantizados derivados de los 7.504.924.672 parametros del modelo base. La licencia es la Meta Llama 3 Community License, con su politica de uso aceptable asociada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3) adaptado a encoder con atencion bidireccional y adaptadores LLM2Vec fusionados |
| Parametros totales | 7.504.924.672 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3 8B Instruct soporta 8192 tokens) |
| Tipos de cuantizacion | Q4_K_M (4 bits) en GGUF |
| Idiomas soportados | No disponibles en la informacion proporcionada |
| Licencia | Meta Llama 3 Community License (llama3) |
| Formato de pesos | GGUF (archivo Llama-3-8B-Instruct-LLM2Vec-Q4_K_M.gguf) |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Meta-Llama-3-8B-Instruct, un transformer decoder-only de 8.000 millones de parametros. Sobre el se fusionan los dos adaptadores de LLM2Vec (McGill NLP) y se habilita atencion bidireccional, de modo que cada token puede atender a todo el contexto de la frase y no solo a los tokens previos. La salida se obtiene como media de los ultimos estados ocultos a lo largo de los tokens, produciendo un vector de 4096 dimensiones.

No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento de los adaptadores, la composicion del dataset, ni si hubo fases de RLHF o DPO especificas para la tarea de embeddings. La cuantizacion Q4_K_M se aplica tras la fusion de adaptadores y la conversion a llama.cpp. El unico dato de integridad publicado es el SHA-256 del archivo GGUF: 3f62df3942e6c8aa1e47eb812f889da91f740640f77c3e84050f184a28c8f585.

## Capacidades

- Generacion de embeddings de frases: convierte una frase en un vector de 4096 dimensiones (media de ultimos estados ocultos).
- Atencion bidireccional sobre el contexto de la frase, gracias a los adaptadores LLM2Vec.
- No genera texto: la model card indica explicitamente que el modelo no escribe texto.
- Puede actuar como prompt para NVIDIA Kimodo, segun la model card.
- Capacidades multilingues: no documentadas en la informacion disponible.
- Tool calling, function calling, razonamiento multi-paso y modo thinking: no documentados.

## Casos de uso

- Busqueda semantica y recuperacion de informacion (RAG): usar los vectores de 4096 dimensiones para indexar documentos e implementar recuperacion por similitud coseno con llama.cpp o cualquier biblioteca compatible con GGUF.
- Sistemas de recomendacion basados en texto: calcular embeddings de titulos, descripciones o comentarios y agruparlos por similitud para sugerir contenido al usuario.
- Deduplicacion de documentos o registros: comparar embeddings de filas repetidas para eliminar duplicados en corpus muy grandes sin depender de coincidencia exacta de cadenas.
- Clasificacion ligera con clasificador sobre embeddings: entrenar un modelo lineal o una regresion logistica sobre los vectores generados para tareas de analisis de sentimiento o etiquetado de topicos.
- Evaluacion de calidad de redacción o similitud de respuestas: medir la distancia entre una respuesta generada y una referencia para filtrar pares de datos de entrenamiento ruidosos.
- Integracion en pipelines de NVIDIA Kimodo: la model card indica que el modelo puede servir como prompt dentro de flujos que utilicen Kimodo, aprovechando las representaciones densas como entrada.
- Ejecucion local en entornos con recursos limitados: con un archivo GGUF Q4_K_M de unos 4.6 GB, el modelo puede cargarse con llama.cpp en una maquina de escritorio para generar embeddings sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4.6 GB para los pesos Q4_K_M, mas memoria para el contexto y el buffer de atencion. Dado que la atencion es bidireccional sobre la frase completa, la huella de activaciones crece con la longitud de la secuencia procesada.
- GPU recomendadas: no se indican especificlabels; por tamano caben en GPU consumer con al menos 6-8 GB de VRAM, como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090. Tambien es viable en GPU de datacenter como A100 o H100 sin problema de memoria, aunque el modelo esta optimizado para despliegue ligero.
- Cabe en GPU consumer: si, en tarjetas con 6-8 GB de VRAM o mas; tambien en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp es la via principal al ser un archivo GGUF. No se documenta compatibilidad con vLLM, TGI u Ollama en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salida | Licencia | Formato |
|---|---|---|---|---|---|
| Llama-3-8B-Instruct-LLM2Vec-GGUF | 7.500 M | No disponible | Embeddings de 4096 dimensiones | Meta Llama 3 | GGUF Q4_K_M |
| LLM2Vec original (llama3-8B / Mistral) | 7.000-8.000 M | 8192 (Llama 3) | Embeddings de 4096 dimensiones | MIT / Llama 3 segun checkpoints | safetensors |
| E5-Mistral-7B-instruct | 7.000 M | 4096 | Embeddings de 4096 dimensiones | MIT | safetensors |
| Meta Llama 3 8B Instruct (base) | 8.030 M | 8192 | Texto generativo | Meta Llama 3 | safetensors / GGUF |

Nota: los datos de los modelos comparables no provienen de la informacion proporcionada en la solicitud; se incluyen como referencia y deben verificarse antes de citarlos.

## Limitaciones y advertencias

- Solo genera embeddings: no debe emplearse como modelo conversacional aunque la etiqueta "conversational" aparezca en el Hub; la model card lo indica expresamente.
- Riesgo de alucinacion: no aplica a la generacion de texto, pero existe riesgo de sesgos y ruido en las representaciones vectoriales heredados del modelo base y de los adaptadores LLM2Vec.
- Licencia restrictiva: Meta Llama 3 Community License, con politica de uso aceptable (USE_POLICY.md); su uso comercial en empresas con mas de 700 millones de usuarios mensuales requiere solicitud expresa a Meta, y hay clausulas que obligan a incluir el aviso de marca Llama.
- El repo tiene 0 descargas y 0 likes, creado el 26 de diciembre de 2026, por lo que su calidad no esta respaldada por evaluaciones de la comunidad; se recomienda verificar el SHA-256 publicado.
- No se documentan los idiomas soportados en las representaciones; el modelo base Llama 3 se centro en ingles y un conjunto limitado de lenguas.
- La cuantizacion Q4_K_M introduce perdida potencial de calidad en las representaciones frente a los pesos en safetensors, efecto que no ha sido medido publicamente en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Hottoy/Llama-3-8B-Instruct-LLM2Vec-GGUF
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Proyecto LLM2Vec (McGill NLP): https://github.com/McGill-NLP/llm2vec
- Paper LLM2Vec: https://arxiv.org/abs/2404.05961
- Pagina de NVIDIA Kimodo: no disponible en la informacion proporcionada
- Llama 3 Community License y Acceptable Use Policy: referenciados en la model card dentro del repositorio
