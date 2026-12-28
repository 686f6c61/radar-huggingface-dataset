# gunjan-jain30/fieldnote-space-payload

## Resumen

Fieldnote es un sistema de recuperación de información multimodal orientado a documentación técnica de equipos HVAC de cubierta (rooftop). Lo publica el autor gunjan-jain30 bajo el identificador `gunjan-jain30/fieldnote-space-payload`, con licencia MIT, y se distribuye como un Space de Hugging Face basado en Docker con SDK en el puerto 7860. No es un modelo generativo único: es un payload de inferencia que combina varios codificadores (MiniLM para texto, CLIP para imagen, CLAP para audio) y un cross-encoder de reordenación para responder preguntas con la evidencia exacta de la que se extrae la respuesta.

El problema que resuelve es la trazabilidad en preguntas sobre manuales de servicio: en lugar de devolver solo texto, cada respuesta incluye el título del documento, el número de página, el recorte (crop) del que se leyó la información y, en el caso de grabaciones de llamadas de soporte, el segundo en el que empieza la frase relevante. Además, un pequeño detector de objetos dibuja la caja del elemento al que se refiere la pregunta en la imagen citada, con etiqueta y confianza.

Es relevante porque demuestra un patrón de RAG multimodal de bajo coste ejecutándose en CPU gratuita: tres índices sobre un mismo corpus (texto, imagen y audio), fusión de listas rankeadas y reranking con cross-encoder. El corpus es sintético: cuatro manuales de servicio con gráficos y diagramas de cableado rasterizados, tres fotos de obra y dos grabaciones de llamadas de soporte. El repositorio ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de recuperación multimodal (codificadores MiniLM, CLIP y CLAP mas cross-encoder de reranking); no es un modelo único |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato ONNX en los tags) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El sistema mantiene tres índices sobre un mismo corpus. Las páginas de manual y las transcripciones de llamadas se codifican en un espacio de texto MiniLM; los gráficos, diagramas de cableado y fotos de obra en un espacio de imagen CLIP; y las llamadas de soporte en un espacio de audio CLAP. Una consulta se codifica en los tres espacios simultáneamente, se fusionan las listas rankeadas resultantes y un cross-encoder reordena la lista corta antes de responder. El payload incluye el índice y los renders de página en `data/`, por lo que la pregunta va directamente a los modelos sin indexación previa. No se han publicado datos sobre entrenamiento, número de tokens, composición del dataset ni uso de RLHF o DPO de los codificadores, y estos parecen ser modelos preentrenados estándar. La innovación destacable es la trazabilidad de la evidencia: documento, página, crop y marca temporal de audio, más detección de objetos sobre la imagen citada.

## Capacidades

- Recuperación de respuestas sobre manuales de servicio HVAC de cubierta con cita de página y recorte de origen.
- Búsqueda multimodal: texto, imagen (gráficos, diagramas de cableado, fotos de obra) y audio (grabaciones de llamadas de soporte).
- Fusión de listas rankeadas de los tres espacios y reranking con cross-encoder.
- Detección de objetos en la imagen citada con etiqueta y nivel de confianza.
- Localización temporal de la frase relevante en grabaciones de llamadas.
- API HTTP con endpoint `POST /ask` que acepta `question` e `include_crops`.
- Ejecución en CPU gratuita con latencia aproximada de un segundo tras la carga inicial de los codificadores.
- Interfaz alternativa con detector de objetos ejecutándose íntegramente en el navegador (GitHub Pages).

## Casos de uso

- Consulta de manuales de servicio en campo: un técnico pregunta por un valor de consigna (por ejemplo, la presión de corte de alta en la curva presión-temperatura del R-410A) y recibe la respuesta con la página y el recorte exacto del gráfico, lo que permite verificar la fuente sin abrir el PDF.
- Diagnóstico asistido con fotos de obra: el sistema localiza la foto relevante, responde sobre lo que muestra (por ejemplo, la lectura de un manómetro) y dibuja la caja del objeto citado con su etiqueta y confianza.
- Análisis de llamadas de soporte: las grabaciones se indexan en un espacio de audio CLAP, de modo que una pregunta sobre una incidencia concreta devuelve el segundo en el que empieza la frase relevante, facilitando la revisión de casos.
- Auditoría de respuestas técnicas: al adjuntar documento, página y crop a cada respuesta, el personal de calidad puede validar la procedencia de la información sin reproducir la búsqueda.
- Integración en flujos de trabajo mediante la API: el endpoint `POST /ask` acepta preguntas en JSON y devuelve la respuesta con su evidencia, lo que permite conectarlo a una herramienta interna de soporte.
- Prototipado de RAG multimodal en CPU: el payload se ejecuta en hardware gratuito y sirve como referencia para construir sistemas con índices separados por modalidad y reranking con cross-encoder.
- Demo educativa de búsqueda multimodal: la separación en tres espacios (texto, imagen y audio) y su fusión son un ejemplo reproducible para formación en recuperación de información.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Ejecución verificada en CPU gratuita del Space de Hugging Face; no se especifican requisitos de VRAM.
- La primera pregunta tras el arranque tarda unos segundos mientras se cargan los codificadores; después las respuestas llegan en aproximadamente un segundo.
- Opciones de despliegue: contenedor Docker del Space (SDK Docker, puerto 7860) y la interfaz alternativa en el navegador publicada en GitHub Pages.
- No constan soporte ni instrucciones para vLLM, llama.cpp, Ollama o TGI; los pesos están en formato ONNX según los tags del repositorio.
- Tamaño del repositorio: 0,0 GB, coherente con un payload de codificadores pequeños y un corpus sintético de nueve elementos.

## Comparativa con modelos similares

| Sistema | Enfoque | Modalidades | Trazabilidad de evidencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fieldnote (`gunjan-jain30/fieldnote-space-payload`) | RAG multimodal con tres índices y cross-encoder | Texto, imagen, audio | Documento, página, crop y marca temporal | MIT | Space de HF y repositorio en GitHub |
| Sistemas RAG de texto estándar (por ejemplo, índice vectorial + LLM) | Recuperación textual | Texto | Referencia al fragmento | Variable | Amplia |
| Búsqueda multimodal CLIP genérica | Índice único de imagen y texto | Texto, imagen | No disponible | Variable | Amplia |

No se dispone de datos de rendimiento de estos sistemas comparables en la información proporcionada; la comparación se limita a enfoque, modalidades y trazabilidad.

## Limitaciones y advertencias

- El corpus es sintético (cuatro manuales, tres fotos y dos grabaciones), por lo que el comportamiento sobre documentación real no está validado.
- No hay benchmarks publicados; no es posible cuantificar la precisión de la recuperación ni del reranking.
- El sistema es de recuperación y cita: la respuesta depende de la calidad de los codificadores y del índice, con riesgo de recuperar fragmentos poco relevantes si la consulta no se parece a los documentos indexados.
- No se especifican idiomas soportados, aunque los ejemplos de la interfaz están en inglés.
- La licencia MIT permite uso comercial y modificación sin restricciones conocidas más allá de la atribución y la inclusión del aviso de copyright.
- La latencia indicada (unos segundos en la primera consulta y cerca de un segundo después) corresponde a la instancia gratuita del Space; en otro hardware puede variar.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/gunjan-jain30/fieldnote-space-payload
- Space: https://gunjan-jain30-fieldnote.hf.space
- Repositorio y notas de diseño: https://github.com/Gunjannnn30/fieldnote
- Interfaz en el navegador: https://gunjannnn30.github.io/fieldnote/
