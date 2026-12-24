# artificiallouis/SYNTHSCAN-US-v1.5

## Resumen

SYNTHSCAN-US-v1.5 es un modelo de clasificacion de texto especializado en deteccion de texto generado por IA, desarrollado por el usuario artificiallouis y publicado en Hugging Face bajo el identificador `artificiallouis/SYNTHSCAN-US-v1.5`. Se trata de un fine-tuning de `FacebookAI/xlm-roberta-large` orientado a la tarea de discriminacion entre texto humano y texto sintetico en ingles, con el tag explicito `ai-text-detection` y la etiqueta `deprecated` que indica que la version ha sido sustituida por iteraciones posteriores dentro de la misma familia SYNTHSCAN.

El modelo resuelve un problema concreto de la industria: la verificacion de autenticidad de contenido textual en entornos donde la generacion automatica es ubicua. Al estar construido sobre XLM-RoBERTa-large, hereda la arquitectura transformer encoder-only con atencion bidireccional, lo que lo hace adecuado para clasificacion y no para generacion. El repositorio ocupa 0,2 GB, coherente con pesos en safetensors de un modelo de aproximadamente 560 millones de parametros.

Su relevancia actual es limitada por dos factores: la marca de deprecacion y el acceso restringido (gated), que exige aceptar condiciones en Hugging Face antes de descargar los pesos. Ademas, la licencia `synthscan-research` sugiere un uso acotado a investigacion, lo que condiciona su adopcion en produccion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (XLM-RoBERTa-large, fine-tuning) |
| Parametros totales | No disponible (aproximadamente 560 M por el modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (XLM-RoBERTa-large soporta hasta 512 tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | Ingles (en) |
| Licencia | synthscan-research (licencia personalizada, acceso restringido) |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `FacebookAI/xlm-roberta-large`, un transformer encoder-only de 24 capas con atencion bidireccional y aproximadamente 560 millones de parametros. La tarea declarada en el pipeline es `text-classification`, lo que confirma que la cabeza de salida es de clasificacion binaria o multiclase orientada a distinguir texto humano de texto sintetico. La model card tambien referencia `intfloat/multilingual-e5-large` como modelo base adicional, lo que sugiere que el pipeline de entrenamiento o evaluacion pudo emplear embeddings de ese modelo como componente auxiliar, aunque la informacion disponible no detalla como se integra.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o calibracion de umbrales. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal, algo esperable en un modelo encoder-only de clasificacion. La etiqueta `deprecated` indica que el autor ha publicado versiones posteriores de la familia SYNTHSCAN, pero no se especifica que cambios introducen.

## Capacidades

- Clasificacion de texto en ingles para detectar contenido generado por IA.
- Salida de etiquetas de clasificacion (humano frente a sintetico) mediante pipeline `text-classification`.
- Procesamiento de secuencias de hasta 512 tokens, limite heredado de XLM-RoBERTa-large.
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles segun la etiqueta de idioma del repositorio, aunque el modelo base XLM-RoBERTa es multilingue por construccion.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Moderacion de contenido en plataformas editoriales: el modelo puede clasificar articulos, comentarios o resenas y marcar aquellos con alta probabilidad de generacion automatica antes de su publicacion, aprovechando su entrenamiento especifico en deteccion de texto sintetico en ingles.
- Verificacion de originalidad en entornos academicos: integrado en un pipeline de revision, permite senalar trabajos sospechosos de haber sido redactados con LLM, siempre como senal complementaria y no como prueba definitiva.
- Filtrado de datos para entrenamiento de modelos: en la curacion de corpus, el clasificador puede descartar muestras sinteticas y reducir la contaminacion por texto generado por IA en datasets de preentrenamiento.
- Deteccion de spam y granjas de contenido: en foros y redes sociales, el modelo puede puntuar publicaciones para detectar campanas automatizadas que generan texto en masa en ingles.
- Auditoria de contenidos en medios de comunicacion: redacciones que reciben articulos de freelancers pueden usar el clasificador como primera pasada para revisar la autenticidad de los textos antes de la edicion humana.
- Investigacion en deteccion de IA: como baseline o punto de comparacion en estudios academicos sobre detectores de texto sintetico, dado que la licencia `synthscan-research` esta orientada a ese ambito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,2 GB en fp32 (560 M de parametros) y alrededor de 1,1 GB en fp16. Con cuantizacion a int8 podria reducirse a unos 0,6 GB, aunque no se documentan formatos cuantizados.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4060 o superiores manejan el modelo con holgura. Para lotes grandes, A100 o H100 no aportan ventaja significativa dado el tamano reducido.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3050 en adelante) e incluso en CPU para inferencia de baja latencia.
- Opciones de despliegue: al ser un modelo safetensors de PyTorch con pipeline `text-classification`, puede servirse con Hugging Face Transformers, Text Generation Inference no aplica (no es generativo), y vLLM no es la opcion natural para encoder-only. Alternativas razonables son FastAPI con Transformers, ONNX Runtime o TorchServe.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SYNTHSCAN-US-v1.5 | ~560 M (XLM-RoBERTa-large) | 512 tokens | Deteccion de texto IA (clasificacion) | synthscan-research | Gated en Hugging Face |
| RoBERTa-large fine-tuned para deteccion de IA | ~355 M | 512 tokens | Clasificacion binaria | MIT o similar segun fine-tuning | Publica en Hugging Face |
| Detectores comerciales (GPTZero, Originality.ai) | No disponible | No disponible | Deteccion de texto IA | Propietaria | API de pago |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto y disponibilidad.

## Limitaciones y advertencias

- Modelo marcado como `deprecated`: el autor ha publicado versiones posteriores, por lo que no se recomienda su uso en nuevos desarrollos.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion a cualquier integracion automatizada.
- Licencia `synthscan-research`: orientada a investigacion, con restricciones para uso comercial que deben revisarse antes de desplegar en produccion.
- Solo soporta ingles, lo que limita su aplicacion en entornos multilingues.
- Riesgo de falsos positivos y falsos negativos inherente a los detectores de texto IA; no debe usarse como prueba definitiva en contextos academicos o legales.
- Sesgos potenciales derivados del dataset de entrenamiento no documentado: no se especifica la composicion ni la distribucion de generadores incluidos, lo que puede provocar sesgo frente a modelos concretos.
- Longitud de contexto limitada a 512 tokens: textos mas largos deben fragmentarse, lo que puede degradar la precision en documentos extensos.
- Sin benchmarks publicados: no es posible evaluar su rendimiento frente a alternativas con datos objetivos.
- Riesgo de alucinacion no aplica en sentido estricto (es un clasificador), pero si el riesgo de clasificaciones erroneas con alta confianza.

## Enlaces

- Hugging Face: https://huggingface.co/artificiallouis/SYNTHSCAN-US-v1.5
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
- Modelo base adicional referenciado: https://huggingface.co/intfloat/multilingual-e5-large
