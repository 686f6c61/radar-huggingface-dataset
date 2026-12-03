# mradermacher/Qwen3.5-2B-MoE-A1.3B-abliterated-GGUF

## Resumen

Qwen3.5-2B-MoE-A1.3B-abliterated-GGUF es una distribucion de pesos cuantizados en formato GGUF del modelo luvette/Qwen3.5-2B-MoE-A1.3B-abliterated, preparada por mradermacher. El modelo base es una variante "abliterated" (con las direcciones de rechazo suprimidas) de un modelo Qwen 3.5 de arquitectura Mixture-of-Experts con aproximadamente 1.888 millones de parametros totales y, segun su nombre, unos 1.300 millones de parametros activos por token. La cuantizacion la realiza mradermacher, conocido por publicar versiones GGUF de modelos populares para su uso con llama.cpp y entornos de inferencia local.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de la familia Qwen 3.5 en hardware de consumo, con opciones de cuantizacion que van desde 1,1 GB (Q2_K) hasta 3,9 GB (f16). El hecho de que sea "abliterated" implica que se ha modificado el comportamiento de rechazo del modelo, lo que lo hace adecuado para escenarios donde se requiere una generacion sin filtros, pero tambien conlleva riesgos importantes de seguridad y cumplimiento.

La informacion disponible es limitada: no se han publicado datos de benchmarks, contexto, composicion del dataset ni detalles de entrenamiento. Esta ficha se limita a los datos verificables de la model card y los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en transformer, familia Qwen 3.5 (tag qwen3_5_moe), con componente delta_net |
| Parametros totales | 1.888.165.696 (aprox. 1,89 mil millones) |
| Parametros activos | aprox. 1.300 millones (segun el nombre del modelo; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (16 bpw) |
| Idiomas soportados | en (segun la model card; el resto no disponible) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |
| Tamano del repo | 18,6 GB |
| Libreria | transformers |
| Pipeline | no disponible |
| Fecha de creacion | 2026-11-26 |
| Descargas | 4105 |
| Likes | 2 |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de la familia Qwen 3.5, identificado en los tags como `qwen3_5_moe` y con un componente `delta_net`. La arquitectura MoE implica que, aunque el modelo tenga 1,89 mil millones de parametros totales, solo una fraccion (aproximadamente 1,3 mil millones, segun el nombre) se activa por token, lo que reduce el coste computacional en inferencia. El tag `delta_net` sugiere la presencia de algun mecanismo de atencion o estado lineal de tipo delta, aunque no se dispone de documentacion tecnica al respecto en la informacion proporcionada.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras. La variante "abliterated" implica que se ha aplicado una tecnica de supresion de direcciones de rechazo (abliteration) sobre el modelo original, modificando los pesos para reducir la tendencia a rechazar peticiones. No se detalla el metodo exacto ni el impacto en el rendimiento. La cuantizacion GGUF la realiza mradermacher con `quantize_version: 2` y `output_tensor_quantised: 1`, usando el tipo de conversion `hf`.

## Capacidades

- Generacion de texto conversacional (tag `conversational`).
- Razonamiento y generacion de codigo: capacidades esperables de la familia Qwen 3.5, aunque no confirmadas en la informacion disponible.
- Comportamiento "uncensored" / "abliterated": el modelo ha sido modificado para reducir los rechazos, lo que permite generar contenido que el modelo original bloquearia.
- Soporte multilingue: la model card solo declara `en`; no hay confirmacion de otros idiomas.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en hardware de consumo: con cuantizaciones de 1,1 a 1,6 GB (Q2_K a Q5_K_M), el modelo cabe en GPUs de gama media y en CPUs con suficiente RAM, lo que permite desplegar un MoE de la familia Qwen 3.5 en portatiles y estaciones de trabajo sin GPU dedicada de alta gama.
- Experimentacion con modelos sin filtros: investigadores que estudian el comportamiento de modelos "abliterated" pueden usar esta version para comparar respuestas frente al modelo original y analizar el efecto de la supresion de rechazos.
- Prototipado rapido de chatbots: gracias a su tamano reducido y a la disponibilidad de cuantizaciones Q4_K_S y Q4_K_M (1,4 GB, marcadas como "fast, recommended"), es adecuado para iterar rapidamente en el diseno de asistentes conversacionales.
- Generacion de texto en entornos con recursos limitados: el formato GGUF y las opciones de cuantizacion permiten ejecutar el modelo con llama.cpp, Ollama o similares en dispositivos con poca VRAM.
- Evaluacion de tecnicas de cuantizacion: el repositorio ofrece 12 variantes de cuantizacion, lo que permite comparar la degradacion de calidad (perplejidad) entre Q2_K, Q4_K_M, Q8_0 y f16 en un mismo modelo.
- Investigacion sobre seguridad y alineacion: al ser una variante abliterated, sirve para estudiar los limites de las tecnicas de alineacion y los riesgos de distribuir modelos sin filtros bajo licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: aprox. 1,1 GB.
  - Q3_K_S / Q3_K_M / Q3_K_L: aprox. 1,2-1,3 GB.
  - IQ4_XS: aprox. 1,3 GB.
  - Q4_K_S / Q4_K_M: aprox. 1,4 GB.
  - Q5_K_S / Q5_K_M: aprox. 1,5-1,6 GB.
  - Q6_K: aprox. 1,7 GB.
  - Q8_0: aprox. 2,1 GB.
  - f16: aprox. 3,9 GB.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, cualquier GPU con 4 GB o mas de VRAM puede alojar las cuantizaciones Q4-Q8; las f16 requieren al menos 4-5 GB.
- Cabe en GPU de consumo: si, practicamente todas las cuantizaciones caben en GPUs de consumo con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060, etc.). Las versiones Q2-Q5 podrian caber incluso en iGPUs con memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. El modelo base esta pensado para transformers.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas del modelo base para establecer una comparativa rigurosa. Se indica a continuacion una comparacion estructural basica con alternativas de la misma categoria (MoE de pequeno tamano en GGUF), marcando los datos no disponibles.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.5-2B-MoE-A1.3B-abliterated-GGUF (este) | 1,89 B | aprox. 1,3 B | no disponible | Apache 2.0 | GGUF |
| Modelo base luvette/Qwen3.5-2B-MoE-A1.3B-abliterated | 1,89 B | aprox. 1,3 B | no disponible | Apache 2.0 | safetensors |
| Alternativas MoE pequenas (p. ej. variantes Qwen 3.5 MoE) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para comparar rendimiento (MMLU, HumanEval, GSM8K) con modelos similares.

## Limitaciones y advertencias

- Modelo "abliterated": se ha suprimido el comportamiento de rechazo, por lo que puede generar contenido danino, sesgado, ilegal o inseguro sin las salvaguardas del modelo original. No es adecuado para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede inventar informacion; no hay datos de benchmarks que permitan estimar su fiabilidad.
- Idioma: la model card solo declara ingles (`en`); el rendimiento en castellano u otros idiomas no esta confirmado y probablemente sea inferior.
- Contexto: se desconoce la longitud de contexto soportada, lo que impide garantizar conversaciones multi-turno largas o procesamiento de documentos extensos.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume la responsabilidad legal del contenido generado, especialmente al tratarse de una variante sin filtros.
- Datos de entrenamiento y procedencia: no se documenta el dataset ni el proceso de abliteration, lo que dificulta evaluar sesgos y calidad.
- Cuantizaciones de baja calidad: Q2_K y Q3_K_M estan marcadas como de menor calidad; para produccion se recomienda Q4_K_M o superior.
- Repositorio con pocas senales de validacion: 2 likes y sin pipeline definido; no hay evidencia de pruebas de calidad por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen3.5-2B-MoE-A1.3B-abliterated-GGUF
- Modelo base: https://huggingface.co/luvette/Qwen3.5-2B-MoE-A1.3B-abliterated
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Qwen3.5-2B-MoE-A1.3B-abliterated-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen3.5-2B-MoE-A1.3B-abliterated-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de perplejidad por cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
