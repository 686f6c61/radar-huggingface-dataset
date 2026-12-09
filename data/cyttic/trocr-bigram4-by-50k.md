# cyttic/trocr-bigram4-BY-50k

## Resumen

trocr-bigram4-BY-50k es un modelo de reconocimiento óptico de caracteres (OCR) basado en la arquitectura TrOCR (vision-encoder-decoder) y publicado por el usuario cyttic en Hugging Face. Se trata de un ajuste fino (fine-tuning) del modelo cyttic/exp2-frozen-benyehuda-cont, que a su vez parece derivar de un TrOCR adaptado a hebreo (por la referencia "benyehuda" en el nombre, asociada al Proyecto Ben-Yehuda de corpus hebreo). El modelo resuelve la transcripción de texto en imágenes a texto plano, es decir, la tarea image-text-to-text.

El modelo cuenta con 299.495.168 parámetros (aproximadamente 300 millones) y un repositorio de 3,6 GB en formato safetensors. Está pensado para ser ejecutado con la librería transformers y es compatible con endpoints. Su relevancia radica en ser un ejemplo de ajuste fino especializado de TrOCR para un dominio e idioma concretos, con métricas de evaluación declaradas (CER 0,0891 y WER 0,2221) que permiten valorar su utilidad en tareas de digitalización de documentos.

La información pública es escasa: la model card está generada automáticamente y no detalla el conjunto de datos de entrenamiento ni los usos previstos. Aun así, los hiperparámetros y la curva de entrenamiento permiten reconstruir parcialmente el proceso. Es un modelo de nicho, con solo 30 descargas y sin likes, orientado a experimentación más que a producción a gran escala.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (TrOCR) |
| Parámetros totales | 299.495.168 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (el nombre sugiere hebreo, no confirmado) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TrOCR, un esquema vision-encoder-decoder en el que un codificador visual procesa la imagen del texto y un decodificador autorregresivo genera la secuencia de caracteres o tokens correspondiente. El nombre "bigram4" sugiere algún tipo de modificación o configuración relacionada con bigramas en el decodificador, aunque la model card no lo documenta. El modelo base es cyttic/exp2-frozen-benyehuda-cont, del que hereda la mayor parte de los pesos.

El ajuste fino se realizó con los siguientes hiperparámetros: learning rate de 2e-05, batch size de entrenamiento de 8 con acumulación de gradientes de 2 (batch efectivo de 16), optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal con 900 pasos de warmup y 3 épocas completas. El entrenamiento alcanzó 9.000 pasos, con una pérdida de validación que descendió de 1,5824 a 1,2304 y un CER que bajó de 0,1527 a 0,0891. Se usaron Transformers 5.15.0, PyTorch 2.11.0+cu128, Datasets 5.0.1 y Tokenizers 0.22.2. No se especifica el conjunto de datos de entrenamiento ni si hubo técnicas de RLHF o DPO, algo esperable en un modelo OCR.

## Capacidades

- Reconocimiento óptico de caracteres: transcripción de texto presente en imágenes a texto plano.
- Procesamiento image-text-to-text: recibe una imagen y genera la secuencia de texto correspondiente.
- Ajuste especializado: el ajuste fino sobre un modelo base orientado a hebreo sugiere capacidad para ese alfabeto, aunque no está confirmado en la documentación.
- Integración con transformers: pipeline image-text-to-text disponible de forma nativa.
- Compatibilidad con endpoints: puede desplegarse en infraestructura de inferencia compatible con Hugging Face.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo thinking.

## Casos de uso

- Digitalización de documentos escaneados: el modelo puede transcribir páginas de texto impreso a texto editable, adecuado por su naturaleza OCR y su CER de 0,0891 en el conjunto de evaluación.
- Extracción de texto de imágenes en pipelines de archivo: integrable en flujos que conviertan lotes de imágenes en texto indexable para motores de búsqueda o bases documentales.
- Procesamiento de formularios y facturas: aunque no se detalla su robustez en layout complejo, un OCR especializado puede extraer campos de texto de documentos estructurados.
- Investigación en OCR multilingüe: útil como punto de partida para experimentar con ajustes finos sobre alfabetos no latinos, dado su origen vinculado al corpus hebreo.
- Prototipado rápido con transformers: al ser compatible con el pipeline image-text-to-text, permite montar demos en pocas líneas de código.
- Evaluación comparativa de modelos TrOCR: sirve como referencia para medir el impacto de distintos ajustes finos sobre la misma base.
- Transcripción de material histórico o académico digitalizado: adecuado para proyectos de humanidades digitales que requieran OCR especializado con licencia permisiva.

## Benchmarks y rendimiento

Los únicos datos disponibles son los de la evaluación declarada por el autor durante el entrenamiento:

| Métrica | Valor final |
|---|---|
| Loss (validación) | 1,2304 |
| CER | 0,0891 |
| WER | 0,2221 |

Evolución durante el entrenamiento:

| Época | Paso | Validation loss | CER | WER |
|---|---|---|---|---|
| 0,6667 | 2000 | 1,5824 | 0,1527 | 0,3377 |
| 1,3333 | 4000 | 1,3824 | 0,1130 | 0,2694 |
| 2,0 | 6000 | 1,2706 | 0,0976 | 0,2401 |
| 2,6667 | 8000 | 1,2389 | 0,0900 | 0,2238 |
| 3,0 | 9000 | 1,2304 | 0,0891 | 0,2221 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 300 millones de parámetros en fp32 se requieren aproximadamente 1,2 GB solo para pesos; en fp16 unos 0,6 GB. Sumando activaciones y memoria del codificador visual, un entorno de 2 a 4 GB de VRAM es suficiente.
- GPU recomendadas: cualquier GPU consumer moderna es válida. Una RTX 3060, RTX 4060 o RTX 4090 pueden ejecutar el modelo sin problemas. Para lotes grandes, A100 o H100 ofrecen mayor throughput.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 4 GB de VRAM.
- Opciones de despliegue: transformers (pipeline image-text-to-text), endpoints compatibles de Hugging Face, y servidores de inferencia basados en PyTorch. No hay variantes GGUF publicadas para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| trocr-bigram4-BY-50k | 299,5 M | no disponible | MIT | Hugging Face |
| TrOCR base (microsoft/trocr-base-printed) | ~334 M | no disponible | MIT | Hugging Face |
| TrOCR large (microsoft/trocr-large-printed) | ~558 M | no disponible | MIT | Hugging Face |

La comparación con las variantes oficiales de TrOCR es la más directa por arquitectura, pero no se dispone de datos de rendimiento comparables en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta el conjunto de datos de entrenamiento, los usos previstos ni las limitaciones, lo que dificulta evaluar su robustez real.
- El WER de 0,2221 indica que aproximadamente una de cada cinco palabras presenta algún error, un nivel aceptable para OCR pero no para transcripción crítica sin revisión humana.
- El CER de 0,0891 implica cerca de un 9 % de caracteres erróneos en el conjunto de evaluación, que puede ser mayor en dominios distintos al de entrenamiento.
- El idioma y el alfabeto concretos no están confirmados; el nombre sugiere hebreo, por lo que su rendimiento en castellano o en alfabeto latino es incierto.
- Riesgo de alucinación en el decodificador autorregresivo: puede generar texto plausible que no aparece en la imagen, especialmente con imágenes de baja calidad.
- Licencia MIT: permite uso comercial, pero al derivar de un modelo base conviene verificar la licencia de cyttic/exp2-frozen-benyehuda-cont.
- Sin datos de sesgos conocidos ni de evaluación fuera del conjunto de validación.
- Comunidad mínima (30 descargas, 0 likes): no hay evidencia de uso en producción ni soporte del autor.
- No hay variantes cuantizadas ni formatos alternativos de pesos publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/trocr-bigram4-BY-50k
- Modelo base: https://huggingface.co/cyttic/exp2-frozen-benyehuda-cont
- Repositorio TrOCR de Microsoft: https://github.com/microsoft/unilm/tree/master/trocr
- Proyecto Ben-Yehuda (corpus hebreo): https://www.benyehuda.org/
