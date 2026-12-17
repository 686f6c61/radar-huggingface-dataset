# artificiallouis/SYNTHSCAN-US-v1.5

## Resumen

SYNTHSCAN-US-v1.5 es un clasificador de texto orientado a la deteccion de contenido generado por IA, desarrollado por el usuario artificiallouis y publicado en Hugging Face bajo el identificador `artificiallouis/SYNTHSCAN-US-v1.5`. Se trata de un modelo de investigacion afinado (fine-tuned) a partir de `FacebookAI/xlm-roberta-large`, con `intfloat/multilingual-e5-large` tambien listado como modelo base en las etiquetas del repositorio. El pipeline declarado es `text-classification` y el unico idioma soportado explicitamente es el ingles.

El modelo resuelve el problema de discriminar si un texto ha sido producido por un sistema de generacion automatica o por un humano, un caso de uso creciente en plataformas educativas, medios de comunicacion, moderacion de contenido y verificacion editorial. Su relevancia actual radica en que los detectores de texto IA se han convertido en infraestructura auxiliar para combatir desinformacion y fraude academico, aunque su fiabilidad sigue siendo objeto de debate.

El repositorio ocupa aproximadamente 0,2 GB, lo que es coherente con un encoder tipo XLM-RoBERTa large (alrededor de 560 millones de parametros en precision de 16 bits). El acceso esta restringido (gated): es necesario aceptar las condiciones de uso en Hugging Face antes de descargar los pesos. La licencia declarada es `synthscan-research`, una licencia personalizada de caracter investigador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa large como modelo base) |
| Parametros totales | No disponible de forma explicita; el modelo base XLM-RoBERTa large tiene aproximadamente 560 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; pesos en safetensors (compatible con cuantizacion dinamica via PyTorch) |
| Idiomas soportados | Ingles (en) |
| Licencia | synthscan-research (licencia personalizada de investigacion) |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de un encoder transformer de tipo RoBERTa, concretamente derivado de `FacebookAI/xlm-roberta-large`, con una cabeza de clasificacion para la tarea de deteccion de texto generado por IA. Las etiquetas del repositorio mencionan tambien `intfloat/multilingual-e5-large` como modelo base, lo que sugiere que el autor pudo haber utilizado ese encoder multilingue en alguna fase del desarrollo o como referencia, aunque la informacion disponible no detalla la relacion exacta entre ambos.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas de RLHF o DPO, ni innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. Al tratarse de un clasificador y no de un modelo generativo, no aplican mecanismos de generacion; el entrenamiento se orienta a la clasificacion binaria o multiclase de textos como humanos o sinteticos. La nomenclatura "US" en el nombre sugiere un enfoque en textos en ingles estadounidense, y "v1.5" indica una version iterada del modelo.

## Capacidades

- Clasificacion de texto para detectar contenido generado por IA (pipeline `text-classification`).
- Discriminacion binaria o multiclase entre texto humano y texto sintetico.
- Procesamiento de texto en ingles exclusivamente.
- Integracion sencilla en pipelines de Hugging Face Transformers y en entornos PyTorch.
- No dispone de capacidades generativas, de razonamiento, de codigo, de vision ni de tool calling.
- No soporta function calling ni razonamiento multi-paso.
- No dispone de modo de pensamiento (thinking mode) ni capacidades de audio.
- Capacidad multilingue limitada al ingles, pese a que el modelo base XLM-RoBERTa fue preentrenado en 100 idiomas.

## Casos de uso

- Moderacion de contenido en plataformas: el modelo puede clasificar publicaciones o comentarios para marcar posibles textos generados por IA, ayudando a los equipos de confianza y seguridad a priorizar revisiones manuales.
- Verificacion academica: universidades y plataformas educativas pueden integrar el clasificador como una senal adicional (no concluyente) para detectar trabajos sospechosos de haber sido redactados con modelos de lenguaje.
- Verificacion editorial en medios: redacciones pueden usar el modelo para filtrar articulos recibidos de colaboradores externos o agencias y detectar contenido sintetico antes de publicar.
- Analisis de resenas y opiniones: plataformas de comercio electronico pueden emplear el clasificador para identificar resenas generadas automaticamente y mejorar la calidad de las valoraciones mostradas.
- Investigacion en deteccion de IA: investigadores pueden utilizar el modelo como linea base (baseline) en experimentos sobre robustez de detectores, evaluando su comportamiento frente a ataques de evasion o parafraseo.
- Filtrado de datasets para entrenamiento: equipos de datos pueden aplicar el clasificador para limpiar corpus y reducir la proporcion de texto sintetico antes de entrenar otros modelos.
- Monitorizacion de foros y redes sociales: deteccion de campanas de spam o astroturfing que emplean texto generado automaticamente para simular opiniones humanas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de precision, recall, F1, AUC ni comparaciones con otros detectores en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en FP16 (560 millones de parametros) mas el overhead de activaciones y tokenizador; en torno a 2-3 GB en la practica para lotes pequenos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; modelos como RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1660 en adelante) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: Hugging Face Transformers, vLLM no aplica (es un encoder de clasificacion, no un modelo generativo), TGI no aplica, ONNX Runtime, TorchScript, y despliegue via Inference Endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; para un encoder de este tamano en GPU moderna se espera latencia de decenas de milisegundos por texto corto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SYNTHSCAN-US-v1.5 | ~560 M (base XLM-R large) | No disponible | Deteccion de texto IA (en) | synthscan-research | Gated en HF |
| RoBERTa-base OpenAI detector (roberta-base-openai-detector) | ~125 M | 512 tokens | Deteccion de texto IA (en) | MIT | Publico en HF |
| Desklib AI text detector (desklib/ai-text-detector-v1.01) | ~125 M (RoBERTa base) | 512 tokens | Deteccion de texto IA (en) | No disponible | Publico en HF |
| GPTZero / Originality.ai | Propietario | No disponible | Deteccion de texto IA | Comercial | API de pago |

La comparativa se basa en conocimiento general de la categoria; no se dispone de datos de rendimiento especificos de SYNTHSCAN-US-v1.5 para comparar metricas. El uso de XLM-RoBERTa large como base le otorga potencialmente mayor capacidad que los detectores basados en RoBERTa base, a costa de un mayor consumo de recursos.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; los detectores de texto IA suelen mostrar sesgos hacia textos formales o no nativos en ingles, que pueden clasificarse erroneamente como generados por IA.
- Riesgo de alucinacion: no aplica directamente al ser un clasificador, pero si existe riesgo de falsos positivos y falsos negativos en la deteccion.
- Limitaciones de contexto o idioma: el modelo solo declara soporte para ingles; no se especifica la longitud maxima de contexto, aunque el modelo base XLM-RoBERTa large admite hasta 512 tokens.
- Restricciones de licencia: la licencia `synthscan-research` es personalizada y de caracter investigador; el uso comercial puede estar restringido o requerir autorizacion expresa del autor. Es imprescindible revisar los terminos completos antes de cualquier despliegue en produccion.
- Acceso restringido: el repositorio es gated, por lo que es necesario aceptar condiciones en Hugging Face para descargar los pesos.
- Caveat para produccion: los detectores de texto IA no son fiables al 100 % y no deben usarse como unica evidencia para acusaciones de fraude academico o editorial; se recomienda combinarlos con revision humana.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No se han publicado metricas de evaluacion, por lo que su rendimiento real es desconocido.

## Enlaces

- Hugging Face: https://huggingface.co/artificiallouis/SYNTHSCAN-US-v1.5
- Modelo base XLM-RoBERTa large: https://huggingface.co/FacebookAI/xlm-roberta-large
- Modelo base multilingue E5 large: https://huggingface.co/intfloat/multilingual-e5-large
