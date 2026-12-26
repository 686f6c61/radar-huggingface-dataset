# mradermacher/Intense-Memories-26B-A4B-GGUF

## Resumen

Intense-Memories-26B-A4B-GGUF es la colección de cuantizaciones GGUF publicadas por mradermacher a partir del modelo fusionado Sorihon/Intense-Memories-26B-A4B. Se trata de un "merge" generado con mergekit, del que el repositorio de origen no detalla la arquitectura interna ni los modelos progenitores. El nombre "26B-A4B" sugiere un modelo MoE de aproximadamente 26.000 millones de parámetros totales con unos 4.000 millones activos, y los metadatos del Hub confirman 25.971.339.550 parámetros en los pesos completos. El modelo solo declara inglés como idioma.

El modelo resuelve un caso frecuente: poner a disposición de la comunidad un modelo fusionado de gran tamaño en formatos cuantizados (de Q2_K a Q8_0) que se pueden ejecutar con llama.cpp, Ollama o cualquier runtime compatible con GGUF sin necesidad de GPU de gama alta. La cuantización más pequeña, Q2_K, pesa 10,9 GB, mientras que la más fiel, Q8_0, ocupa 27,7 GB. La licencia y los términos de uso no están disponibles en los metadatos.

El repositorio acumula 2.626 descargas y apenas un "like", está creado el 23 de diciembre de 2026 y su tamaño total asciende a 187,7 GB entre todos los archivos de cuantización. No se dispone de model card del modelo original ni de benchmarks, por lo que las evaluaciones de calidad y rendimiento quedan pendientes de documentación por parte del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (mergekit; posiblemente MoE segun el sufijo A4B, no confirmado) |
| Parametros totales | 25.971.339.550 (metadatos del Hub) |
| Parametros activos | No disponible (no confirmado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF estaticos: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | No disponible |
| Formato de pesos | GGUF (version cuantizada); el modelo original en safetensors esta en Sorihon/Intense-Memories-26B-A4B |

## Arquitectura y entrenamiento

No hay información detallada en la model card sobre la arquitectura interna del modelo base. Los tags indican que el modelo se obtuvo mediante una fusión con mergekit ("merge"), lo que implica que se combinaron pesos de varios modelos progenitores. El sufijo "A4B" sugiere, sin confirmación, un diseño de mezcla de expertos (MoE) con unos 4.000 millones de parámetros activos por token. El modelo original está alojado en Sorihon/Intense-Memories-26B-A4B.

La model card no documenta datos de entrenamiento: no se indica el número de tokens, la composición del dataset, si hubo fases de RLHF/DPO o si se aplicaron técnicas como decodificación especulativa o atención lineal. La información se limita a los ficheros cuantizados en GGUF y a su correspondencia con el modelo base.

## Capacidades

- Generacion de texto en ingles (unico idioma declarado).
- Ejecucion local via runtime GGUF (llama.cpp, Ollama, LM Studio y equivalentes).
- Compatible con inference endpoints del Hub (tag endpoints_compatible).
- Uso como base para fusiones o ajustes finos no documentado.
- Multi-turno: no hay datos explícitos de la longitud de contexto soportada.
- No se declara soporte de tool calling, agentes o vision en la model card.
- No se declara modo de razonamiento ni etiquetas think.

## Casos de uso

- Ejecucion local en equipos con una sola GPU consumer: el archivo Q4_K_S (16,0 GB) o Q4_K_M (17,3 GB) cabe en tarjetas de 24 GB como RTX 4090/3090 en contextos moderados; el Q2_K (10,9 GB) permite probar el modelo en tarjetas de 12–16 GB.
- Servicio de chat interno en una organización sin datos en la nube: desplegando el GGUF con llama.cpp server o Ollama, se obtiene un endpoint HTTP local para asistentes en inglés sin conexión a APIs externas.
- Inferencia en CPU con cantidades moderadas de RAM: con los archivos Q2_K y Q3_K_S (10,9–12,6 GB) puede ejecutarse en estaciones de trabajo sin GPU, aunque con mayor latencia.
- Prototipado rápido de fusiones: el modelo sirve como punto de partida para experimentar con variantes mediante mergekit, ya que se publica el modelo base en safetensors y las cuantizaciones GGUF para pruebas inmediatas.
- Investigacion sobre comportamiento de modelos fusionados: reproduciendo cargas con llama.cpp se pueden medir diferencias de perplejidad entre cuantizaciones (Q2 a Q8) para caracterizar el compromiso calidad/tamaño.
- Distribución de pesos a gran escala con Hugging Face Hub: el repositorio incluye múltiples formatos parciales que facilitan descargar solo la cuantización necesaria para cada despliegue, reduciendo almacenamiento y ancho de banda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio cuantizado no incluye métricas (MMLU, HumanEval, GSM8K ni perplejidades). Las referencias citadas por el autor son gráficas genéricas de calidad de cuantizaciones (comparativa de perplejidad de ikawrakow y el gist de Artefact2), que no constituyen benchmarks del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): entre aproximadamente 10,9 GB (Q2_K) y 27,7 GB (Q8_0). El contexto y la caché KV requieren memoria adicional.
- GPU recomendadas: RTX 4090/3090 (24 GB) para Q4_K_S, Q4_K_M, Q5_K_S y Q5_K_M con contextos moderados; A100/H100 (40–80 GB) para Q6_K, Q8_0 y contextos largos.
- ¿Cabe en consumer GPU?: sí, en GPUs de 16–24 GB con Q2_K, Q3_K_S, Q3_K_M, IQ4_XS o Q4_K_S; en GPUs de 12 GB conviene el Q2_K a costa de calidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y otros runtimes compatibles con GGUF. Para el modelo sin cuantizar (safetensors) se puede usar transformers con vLLM o TGI, siempre que la arquitectura sea compatible.
- Latencia y throughput: no disponibles; no hay datos publicados. La variante "A4B" sugiere (no confirmado) un modelo MoE con menos parámetros activos que el total, lo que podría mejorar el throughput frente a un denso de 26B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mradermacher/Intense-Memories-26B-A4B-GGUF | 25,97B (total) | No disponible | No disponible | GGUF | Cuantizaciones estaticas; modelos base en Sorihon/Intense-Memories-26B-A4B |
| Sorihon/Intense-Memories-26B-A4B | 25,97B (total) | No disponible | No disponible | Safetensors | Modelo original sin cuantizar, mismo autor de la fusion |
| mradermacher/Intense-Memories-26B-A4B-i1-GGUF | 25,97B (total) | No disponible | No disponible | GGUF (imatrix) | Variante con cuantizaciones ponderadas/imatrix del mismo modelo |
| Otros GGUF de ~26B cuantizados | Variable | Variable | Variable | GGUF | No disponible comparacion concreta: faltan benchmarks y datos de arquitectura |

## Limitaciones y advertencias

- No hay licencia declarada en el repositorio: no puede asumirse permiso para uso comercial ni modificación sin consultar al autor original (Sorihon).
- Solo admite inglés según la model card; no se garantiza calidad en otros idiomas (incluido el castellano).
- No se dispone de longitud de contexto documentada; comportamientos en prompts largos son desconocidos.
- Riesgo de alucinación no evaluado: no hay benchmarks de fidelidad factorial ni evaluación de seguridad.
- Modelo fusionado con mergekit: la calidad puede degradarse respecto a los modelos originales, y no hay evaluación comparativa publicada.
- Las cuantizaciones bajas (Q2_K, Q3_K_S, Q3_K_M) pueden degradar notablemente la calidad; la propia model card marca Q3_K_M como calidad baja.
- El repositorio ocupa 187,7 GB y contiene 11 ficheros GGUF; hay que verificar espacio y descargar solo el archivo deseado.
- No está confirmado que el sufijo "A4B" indique realmente un MoE activo con 4B de parámetros; las cifras de rendimiento o memoria pueden variar.
- No hay evidencia de soporte de tool calling, agentes o sistemas multimodales.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Intense-Memories-26B-A4B-GGUF
- Modelo base (safetensors): https://huggingface.co/Sorihon/Intense-Memories-26B-A4B
- Cuantizaciones imatrix/ponderadas: https://huggingface.co/mradermacher/Intense-Memories-26B-A4B-i1-GGUF
- Página de resumen de descargas del cuantizador: https://hf.tst.eu/model#Intense-Memories-26B-A4B-GGUF
- Guía de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de calidad de cuantizaciones (gráfica de ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantización del autor: https://huggingface.co/mradermacher/model_requests
