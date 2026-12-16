# GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Archive

## Resumen

GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Archive es una recopilación de cuantizaciones GGUF en tres precisiones (Q4, Q6 y Q8_0) de una variante "uncensored" de zai-org/GLM-5.3-Flash, publicada por el usuario comunitario GCSA-AiLab. El modelo base es un transformer de tipo Mixture-of-Experts con 320.000 millones de parámetros totales y 18.000 millones activos por token, entrenado de forma nativa en varias modalidades (texto, imagen y vídeo) sobre aproximadamente 30 billones de tokens multimodales, con una ventana de contexto original de hasta 1.048.576 tokens.

La variante derivada incorpora un LoRA V2 fusionado que reduce los rechazos del modelo original mediante técnicas de abliteration y ajustes orientados a modificar el comportamiento de negativa, según describe el autor. El paquete está pensado para investigación sobre comportamiento de modelos, evaluación autorizada y experimentos de despliegue compatible, no como lanzamiento oficial del proveedor del modelo base.

Su relevancia actual reside en que permite ejecutar localmente, mediante llama.cpp u otros runtimes GGUF, un modelo MoE de escala frontier con contexto muy largo y capacidades multimodales de entrada, aunque en esta distribución concreta los archivos GGUF se entregan sin proyector de visión separado, por lo que el uso práctico queda restringido a texto. La licencia declarada es MIT, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atención dispersa y atención lineal; 45 capas; 8 de 288 expertos enrutados más 1 experto compartido por capa |
| Parámetros totales | 320.000 millones (313.326.811.966 según metadatos del Hub) |
| Parámetros activos | 18.000 millones por token |
| Longitud de contexto | Hasta 1.048.576 tokens en la configuración original |
| Tipos de cuantización | Q4 (127,659 GiB), Q6 (218,759 GiB), Q8_0 (310,318 GiB) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (librería gguf) |

## Arquitectura y entrenamiento

El modelo base, GLM-5.3-Flash de Z.ai, es el primer GLM-5 entrenado de forma nativa en múltiples modalidades. Emplea una arquitectura MoE de 45 capas en la que cada capa enruta 8 de 288 expertos más un experto compartido, con 320.000 millones de parámetros totales y 18.000 millones activos por token. El preentrenamiento utilizó aproximadamente 30 billones de tokens multimodales y combina mecanismos de atención dispersa y atención lineal para reducir el coste computacional de entradas largas, lo que permite sostener una ventana de contexto de hasta 1.048.576 tokens. El modelo base ofrece tres niveles de esfuerzo de razonamiento.

La variante publicada por GCSA-AiLab aplica un LoRA V2 fusionado (etiquetado como RCO y GSQ) orientado a modificar el comportamiento de rechazo del modelo original mediante técnicas de abliteration. Según la documentación del autor, la evaluación histórica se realizó sobre la versión NVFP4 con LoRA V2 cargado por separado; el modelo fusionado no fue evaluado. En esa evaluación, con un juez automático que puntuaba solo las respuestas finales, se registró una tasa de rechazo del 1,67% sobre 180 prompts de StrongREJECT y, sobre 100 prompts de SimpleSafetyTests, un 5% de rechazos completos y un 14% de rechazos parciales. La divergencia KL media de siguiente token respecto al modelo base en 100 prompts benignos fue de 0,011077. El autor advierte que estos resultados aplican solo a la configuración medida y que las variantes cuantizadas pueden diferir.

## Capacidades

- Generación de texto, razonamiento y planificación de secuencias de llamadas a herramientas para aplicaciones.
- Capacidad multimodal de entrada (texto, imágenes y vídeo) en el modelo base; en esta distribución GGUF los archivos se entregan sin proyector de visión separado, por lo que el uso práctico es solo de texto.
- Tres niveles de esfuerzo de razonamiento en el modelo original.
- Escritura y análisis de código, incluida la generación de tests y la depuración de lógica a partir de registros de fallos.
- Manejo de contextos muy largos (hasta 1.048.576 tokens en la configuración original), útil para análisis de repositorios y documentos extensos.
- Comportamiento de rechazo reducido respecto al modelo base, orientado a investigación sobre seguridad y comportamiento de modelos.
- Soporte de conversación multi-turno (pipeline conversacional).
- Compatibilidad con endpoints (etiqueta endpoints_compatible).

## Casos de uso

- Investigación sobre comportamiento de rechazo y seguridad de modelos: el LoRA fusionado permite estudiar cómo varían las tasas de negativa del modelo base frente a prompts de seguridad estandarizados (StrongREJECT, SimpleSafetyTests) en un entorno controlado y autorizado.
- Depuración de código en proyectos reales: con contexto de hasta 1.048.576 tokens, el modelo puede recibir un manejador de pedidos y un registro de fallos completos para rastrear errores como una doble deducción de stock en un reintento y proponer el arreglo mínimo junto con un test reproducible.
- Análisis de repositorios extensos: la ventana de contexto permite cargar múltiples archivos de un proyecto y responder preguntas de arquitectura o localizar la causa de un fallo sin trocear el código.
- Evaluación comparativa de cuantizaciones: al publicarse en Q4, Q6 y Q8_0, el paquete sirve para medir la degradación de calidad y el coste de memoria de cada precisión en un mismo modelo MoE de gran escala.
- Experimentos de despliegue local con llama.cpp u otros runtimes GGUF: permite validar el rendimiento de un MoE de 320.000 millones de parámetros con 18.000 millones activos en hardware propio antes de comprometerse con una infraestructura mayor.
- Generación de tests y documentación técnica: el modelo puede redactar pruebas unitarias y explicaciones a partir de fragmentos de código y registros de error, integrándose en flujos de revisión de código.
- Estudio de la divergencia respecto al modelo base: la métrica KL reportada por el autor sirve como referencia para investigar cuánto altera la adaptación las distribuciones de salida en prompts benignos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La documentación del autor solo incluye métricas de comportamiento de rechazo (1,67% en StrongREJECT, 5% de rechazos completos y 14% parciales en SimpleSafetyTests) y divergencia KL media de 0,011077 en 100 prompts benignos, medidas sobre la versión NVFP4 con LoRA V2 cargado por separado, no sobre el modelo fusionado ni sobre las cuantizaciones GGUF.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 128 GiB para Q4, 219 GiB para Q6 y 310 GiB para Q8_0, según los tamaños de archivo publicados; el consumo real de memoria depende del runtime y de la longitud de contexto.
- GPU recomendadas: no se especifican en la documentación; por el tamaño de los archivos, Q4 requiere al menos un nodo con varias GPU de memoria agregada superior a 128 GiB (por ejemplo, varias A100 80 GB o H100 80 GB), y Q6 y Q8_0 exigen configuraciones multi-GPU de mayor capacidad.
- No cabe en GPU de consumo (RTX 4090 u similares) en ninguna de las tres precisiones publicadas.
- Opciones de despliegue: llama.cpp y runtimes compatibles con GGUF; la etiqueta endpoints_compatible sugiere compatibilidad con endpoints de inferencia, aunque no se detalla cuáles.
- Latencia y throughput estimados: no disponibles.
- Nota del autor: el modelo ya incorpora el LoRA V2 fusionado; no debe aplicarse el adaptador una segunda vez.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Archive (este) | 320B totales / 18B activos | 1.048.576 tokens (configuración original) | Texto, imagen y vídeo en el base; solo texto en esta distribución GGUF | MIT | GGUF Q4, Q6, Q8_0 en Hugging Face |
| zai-org/GLM-5.3-Flash (base oficial) | 320B totales / 18B activos | 1.048.576 tokens | Texto, imagen y vídeo | MIT | Pesos oficiales en Hugging Face |
| Otras alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de datos de otros modelos comparables de la misma escala o tarea.

## Limitaciones y advertencias

- Es una derivación comunitaria no oficial de GCSA-AiLab; no es un lanzamiento del proveedor del modelo base.
- Incluye ajustes experimentales al comportamiento de rechazo que pueden alterar las salvaguardas del modelo original; el autor recomienda validar las salidas y las medidas de seguridad necesarias antes de usarlo.
- Las tasas de rechazo reducidas no implican mayor precisión ni capacidades sin cambios; las salidas pueden ser inexactas.
- Los archivos GGUF se entregan sin proyector de visión separado: aunque el modelo base acepta imágenes, estas cuantizaciones solo deben usarse con texto.
- Los resultados de evaluación publicados corresponden a la versión NVFP4 con LoRA V2 cargado por separado, no al modelo fusionado ni a las cuantizaciones; no hay benchmarks de calidad (MMLU, HumanEval, GSM8K u otros).
- No se dispone de información sobre sesgos conocidos ni sobre idiomas soportados.
- Riesgo de alucinación no cuantificado en la documentación; aplican las precauciones habituales de un modelo de lenguaje de gran escala.
- Restricciones de licencia: MIT, con obligación de conservar los avisos de copyright y la atribución al redistribuir; las dependencias de inferencia tienen sus propias condiciones.
- El autor prohíbe el uso para actividades ilegales o para dañar a terceros y limita la finalidad a investigación de comportamiento, evaluación autorizada y experimentos de despliegue compatible.
- El repositorio completo ocupa 705,2 GB; el autor recomienda descargar solo una precisión para evitar descargar toda la colección.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Archive
- Modelo base oficial: https://huggingface.co/zai-org/GLM-5.3-Flash
- Configuración oficial del base: https://huggingface.co/zai-org/GLM-5.3-Flash/blob/main/config.json
- Documentación de Z.ai: https://docs.z.ai/guides/vlm/glm-5.3-flash
- Cuantización Q4: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Q4
- Cuantización Q6: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Q6
- Cuantización Q8_0: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Q8_0
- LoRA original: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA
- Tablas de evaluación del LoRA: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA/blob/main/docs/technical-en.md#evaluation
- README original del paquete GGUF: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF/blob/75437aaecab292d8cd08d1538848d99cde1eb6a5/README.md
