# mradermacher/Llama-Foundation-Sec-8B-Instruct-abliterated-GGUF

## Resumen
Llama-Foundation-Sec-8B-Instruct-abliterated-GGUF es la version cuantizada en GGUF de un modelo de 8.031 millones de parametros derivado de la familia Llama de Meta. La cuantizacion ha sido realizada por mradermacher a partir del checkpoint original de JohnnyBravo-007, que aplica una tecnica de "abliteracion" (supresion de la direccion de rechazo en los pesos) sobre una variante Instruct orientada a seguridad. El resultado es un modelo conversacional sin los filtros de rechazo habituales del original.

El modelo esta pensado para entornos donde se requiere evaluacion de seguridad, investigacion en alineamiento o generacion de contenido sin restricciones excesivas. La cuantizacion GGUF permite ejecutarlo en hardware de consumo mediante llama.cpp, Ollama o engines compatibles. Su relevancia actual radica en la combinacion de un tamano manejable (8B) con un contexto presumiblemente estandar de la familia Llama 3 (no confirmado en la informacion disponible) y soporte para inferencia local con multiples niveles de compresion.

El repo ocupa 66,9 GB e incluye unicamente cuantizaciones estaticas (sin cuantizaciones ponderadas/imatrix, segun indica el autor). No hay descargas ni likes registrados en el momento de la ficha, y la licencia es "other" heredada del modelo base, por lo que las condiciones de uso comercial deben verificarse en el repo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Llama; detalles especificos no disponibles) |
| Parametros totales | 8.031.309.888 (8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, f16 |
| Idiomas soportados | en |
| Licencia | other |
| Formato de pesos | GGUF (repo de cuantizaciones); pesos originales en safetensors en el repo base |

## Arquitectura y entrenamiento
La arquitectura subyacente corresponde a un transformer autoregresivo de la familia Llama con 8.031 millones de parametros. El modelo original es una variante Instruct sobre la que se ha aplicado "abliteracion", una tecnica que identifica y elimina la direccion de activacion asociada al rechazo (refusal direction) en los pesos, con el objetivo de reducir las negativas del modelo ante determinadas peticiones sin reentrenar desde cero.

La cuantizacion GGUF se ha generado con el pipeline de mradermacher (quantize_version 2, output_tensor_quantised 1, convert_type hf, segun las etiquetas de la model card), produciendo cuantizaciones estaticas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o similar. Tampoco se describen innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades
- Generacion de texto conversacional multi-turno (pipeline conversational segun las etiquetas del Hub).
- Modelo Instruct, por lo que responde a instrucciones y sigue formatos conversacionales.
- Orientado a tareas de seguridad ("security" en las etiquetas), evaluacion de respuestas y analisis de contenido.
- Sin filtros de rechazo en la variante abliterated, lo que permite obtener respuestas sobre temas que el modelo base rechazaria.
- Soporte de tool calling / function calling: no disponible (no confirmado en la informacion).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: unicamente ingles ("en").
- Capacidades de vision o audio: no disponible (no figuran en las etiquetas).
- "Thinking mode": no disponible.

## Casos de uso
- Evaluacion de seguridad y robustez: usar el modelo en pruebas de red-teaming para medir como se comporta frente a prompts adversarios, comparando la version abliterated con la Instruct original.
- Investigacion en alineamiento: analizar la supresion de rechazo como objeto de estudio, comparando activations y respuestas antes y despues de la abliteracion.
- Generacion de contenido en entornos controlados: desarrollo de prototipos internos donde los filtros de rechazo del modelo base interfieren con la creatividad o la redaccion tecnica.
- Despliegue local en hardware de consumo: ejecutar la cuantizacion Q4_K_S (~4,8 GB) en portatiles con GPU de 8-12 GB usando llama.cpp u Ollama para experimentacion sin dependencias de la nube.
- Analisis de documentos tecnicos en ingles: el modelo procesa y resume documentacion tecnica de seguridad dentro de una ventana estandar de Llama; util en pipelines internos de analisis.
- Benchmarking de cuantizaciones: este repo sirve para comparar la perdida de calidad entre Q3_K_M, Q4_K_S y f16 en tareas de generacion y seguimiento de instrucciones.
- Base para fine-tuning adicional: al ser un modelo de 8B con pesos disponibles y GGUF, puede usarse como punto de partida para ajustes especificos en investigacion (verificar licencia antes de uso comercial).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia segun cuantizacion (aproximada, basada en el tamano del fichero):
  - f16: ~16,2 GB
  - Q8_0: ~8-9 GB
  - Q6_K: ~6-7 GB
  - Q5_K_M: ~5,5-6 GB
  - Q4_K_S: ~4,8 GB (recomendado por el autor para velocidad)
  - Q3_K_M: ~4,1 GB
  - Q2_K / Q3_K_S: ~3-4 GB
- GPU recomendadas: A100, H100 o similares para la version f16 y despliegues con alta concurrencia; RTX 4090, 4080, 3090 o 3080 para cuantizaciones Q4-Q8 con holgura.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando Q4_K_S o inferiores; en 12-16 GB con Q5-Q6; la version f16 requiere 24 GB o mas.
- Opciones de despliegue: llama.cpp (nativo), Ollama, llama-cpp-python, LM Studio, text-generation-webui; los repos del autor indican compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Latencia y throughput: no disponibles (dependen del hardware; el autor marca Q4_K_S como "fast, recommended").

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Llama-Foundation-Sec-8B-Instruct-abliterated-GGUF | 8,03B | no disponible | en | other | Cuantizacion GGUF estatica, sin filtros de rechazo |
| JohnnyBravo-007/Llama-Foundation-Sec-8B-Instruct-abliterated | 8,03B | no disponible | en | other | Modelo base original del que deriva esta cuantizacion |
| Llama 3 8B Instruct (referencia de familia) | ~8,0B | no disponible en la informacion | en y otros | licencia Llama | Modelo original con filtros de rechazo; comparacion cualitativa |
| Otras cuantizaciones GGUF de modelos Llama 8B (p. ej. TheBloke) | ~8,0B | dependiente del base | dependiente del base | dependiente del base | No disponibles como datos concretos en esta busqueda |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. La comparativa se limita a parametros, idiomas, licencia y disponibilidad.

## Limitaciones y advertencias
- Sesgos conocidos: hereda los sesgos del modelo base Llama y, al haberse eliminado la direccion de rechazo, puede generar contenido sensible sin las salvaguardas habituales; no hay auditoria descrita en la informacion.
- Riesgo de alucinacion: no disponible como dato medido; al tratarse de una cuantizacion Q3/Q4, el riesgo de degradacion gramatical y factual aumenta en cuantizaciones bajas.
- Limitaciones de idioma: solo ingles ("en").
- Contexto: no se especifica la longitud de contexto; no asumir mas alla de la ventana estandar del modelo Llama del que deriva.
- Licencia: "other", heredada del modelo base. No se confirma uso comercial permitido; verificar en el repo JohnnyBravo-007/Llama-Foundation-Sec-8B-Instruct-abliterated y en la licencia Llama de Meta aplicable.
- "Abliterated" es una tecnica experimental; el comportamiento puede divergir de forma impredecible y no hay garantia de estabilidad en prompts largos.
- Advertencia de cuantizacion: Q3_K_M y Q3_K_L tienen "lower quality" segun el propio autor; preferir Q4_K_S o superior para tareas que requieran fidelidad.
- Repo con 0 descargas y 0 likes: no hay evidencia de adopcion ni validacion comunitaria.
- Uso etico: el modelo no tiene filtros de rechazo; no debe desplegarse en productos orientados al publico sin capas de moderacion adicionales.

## Enlaces
- Hugging Face: https://huggingface.co/mradermacher/Llama-Foundation-Sec-8B-Instruct-abliterated-GGUF
- Modelo base: https://huggingface.co/JohnnyBravo-007/Llama-Foundation-Sec-8B-Instruct-abliterated
- Pagina de conveniencia del autor: https://hf.tst.eu/model#Llama-Foundation-Sec-8B-Instruct-abliterated-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
