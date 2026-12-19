# Micrinf/PaddleOCR-VL-1.8-Mac

## Resumen

PaddleOCR-VL-1.8-Mac es una conversión cuantizada a INT8 del modelo PaddleOCR-VL-1.8 de PaddlePaddle, preparada por Micrinf para ejecutarse en Apple Silicon (macOS con GPU Metal). El modelo realiza OCR de documentos: convierte PDF e imágenes en Markdown preservando texto, tablas, fórmulas e imágenes en orden de lectura, combinando un modelo de layout (PP-DocLayoutV4) con un modelo visión-lenguaje (VL) de PaddleOCR.

La relevancia de esta variante es su orientación a la privacidad y al uso local: todo el procesamiento ocurre en el Mac, sin enviar documentos a servicios externos. Según la model card, una conversión de 10 páginas de un artículo de investigación tarda unos 21 segundos y pico de memoria de aproximadamente 3 GB en un MacBook Air M5 de 32 GB.

El repositorio ocupa 3,1 GB e incluye pesos en safetensors para el modelo VL (1,02 GB, INT8 con escalas por fila) y el modelo de layout (138 MB, FP32 original). Los pesos están optimizados para el runtime Micrinf y no son directamente utilizables por otros programas sin el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo visión-lenguaje (VL) para OCR + modelo de detección de layout (PP-DocLayoutV4) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (con una escala por fila) para matrices del tower de imagen y del modelo de lenguaje; FP16 para embeddings, normas y sesgos; FP32 para el modelo de layout |
| Idiomas soportados | ko (coreano), en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`vl/model.safetensors`, `layout/model.safetensors`) + `vl/tokenizer.json` |

## Arquitectura y entrenamiento

El modelo base PaddleOCR-VL-1.8 combina un modelo de layout de documentos (PP-DocLayoutV4) con un modelo visión-lenguaje para el reconocimiento y la transcripción a Markdown. La model card no detalla la arquitectura interna del componente VL (número de capas, dimensión, tipo de atención) ni los datos de entrenamiento, número de tokens o técnicas de alineación (RLHF/DPO) empleadas en el modelo original.

La conversión realizada por Micrinf aplica cuantización INT8 a las matrices del tower de imagen y del modelo de lenguaje, con una escala por fila y sin datos de calibración. Las matrices se rotan antes del redondeo para mitigar el impacto de valores atípicos grandes, y las entradas se rotan de la misma forma en tiempo de ejecución para que las unidades matriciales del M5 operen en INT8 × INT8. Los embeddings, normas y sesgos se mantienen en FP16, y el modelo de layout se conserva en FP32 sin modificar. El archivo resultante es aproximadamente la mitad del original (1,92 GB en BF16).

## Capacidades

- Conversión de PDF, PNG y JPEG a Markdown.
- Reconocimiento de texto, tablas, fórmulas e imágenes en orden de lectura.
- Detección de layout de página mediante PP-DocLayoutV4.
- Procesamiento completamente local en Apple Silicon con Metal.
- Soporte de idiomas coreano e inglés.
- Ejecución mediante la aplicación Micrinf o la CLI `micrinf ocr`.
- No se documentan capacidades de tool calling, agentes, visión general fuera de OCR ni modo de razonamiento.

## Casos de uso

- Digitalización de artículos científicos: convertir PDF de investigación a Markdown con tablas y fórmulas preservadas, manteniendo el orden de lectura; la model card reporta unos 21 s para 10 páginas en un M5.
- Archivado de documentos confidenciales: al ejecutarse íntegramente en el Mac, es adecuado para contratos, informes médicos o legales que no pueden salir del dispositivo.
- Extracción de tablas para análisis posterior: el modelo reconoce tablas y las transcribe a Markdown, facilitando su carga en hojas de cálculo o pipelines de datos.
- Indexación de documentación técnica en pipelines RAG: convertir manuales y PDF internos a Markdown para alimentar un índice vectorial local.
- Digitalización de documentación en coreano e inglés: el modelo soporta ambos idiomas, útil para organizaciones que manejan documentos en esas lenguas.
- Procesamiento por lotes en estaciones de trabajo Mac: la CLI `micrinf ocr paper.pdf` permite automatizar conversiones en scripts sin depender de servicios en la nube.
- Extracción de fórmulas matemáticas de papers: la preservación de fórmulas en Markdown facilita su reutilización en LaTeX o documentación técnica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica proporcionada es el rendimiento de conversión en un MacBook Air M5 (32 GB, sin ventilador): aproximadamente 21 segundos para un PDF de 10 páginas, incluyendo la carga del modelo, con un pico de memoria de unos 3 GB durante la conversión.

## Requisitos de hardware

- Pico de memoria: aproximadamente 3 GB durante la conversión (dato de la model card en MacBook Air M5, 32 GB).
- Hardware objetivo: Apple Silicon con GPU Metal (la model card cita M5; no se especifican generaciones mínimas).
- No está pensado para GPU NVIDIA ni para ejecución en CPU x86; los pesos INT8 están optimizados para el runtime Micrinf en Metal.
- Despliegue: aplicación Micrinf (versión posterior a v0.4.0) o CLI `micrinf ocr`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: unos 21 s por cada 10 páginas de PDF en un M5; páginas con tablas grandes o texto denso tardan más.
- Requiere descargar el repositorio completo (3,1 GB) para obtener los pesos.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| PaddleOCR-VL-1.8-Mac | OCR VL cuantizado INT8 | ko, en | apache-2.0 | Hugging Face (Micrinf) | Solo runtime Micrinf en Mac |
| PaddleOCR-VL-1.8 (original) | OCR VL BF16 | no disponible | apache-2.0 | Hugging Face (PaddlePaddle) | Modelo base; uso general con PaddlePaddle |
| PP-DocLayoutV4 | Detección de layout | no disponible | no disponible | Hugging Face (PaddlePaddle) | Componente de layout incluido en este repo |

No se dispone de datos de parámetros, contexto ni benchmarks para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Los pesos están convertidos específicamente para el runtime Micrinf; otros programas necesitan el modelo original de PaddlePaddle.
- La cuantización INT8 sin calibración puede introducir pérdida de precisión frente al BF16 original, aunque la model card no cuantifica esa diferencia.
- Solo se declaran los idiomas coreano e inglés; el rendimiento en castellano u otros idiomas no está documentado.
- El modelo está orientado exclusivamente a OCR y parsing de documentos; no se documentan capacidades de razonamiento, código o agentes.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el modelo de layout tienen sus propias condiciones que conviene verificar en sus repositorios originales.
- El rendimiento reportado (21 s / 10 páginas) corresponde a un M5; en chips Apple Silicon anteriores la latencia será mayor y no se han publicado mediciones.
- Riesgo de errores de reconocimiento en documentos con tablas complejas, texto denso o baja calidad de imagen; la model card advierte que esas páginas tardan más.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Micrinf/PaddleOCR-VL-1.8-Mac
- Modelo base VL: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Modelo de layout: https://huggingface.co/PaddlePaddle/PP-DocLayoutV4_safetensors
- Proyecto Micrinf: https://github.com/Micrinf/micrinf
