# meetara-lab/meetara-medgemma-4b-it-gguf

## Resumen

meeTARA MedGemma 4B IT GGUF es un empaquetado en formato GGUF del modelo multimodal `google/medgemma-4b-it` de Google, orientado a inferencia local de texto e imagen en el ambito medico. Lo distribuye el repositorio `meetara-lab` y combina un fichero de pesos Q4_K_M con un proyector de vision (`mmproj`) para ejecucion con `llama.cpp` y `llama-mtmd-cli`.

El modelo base es un Gemma 3 de 4B parametros ajustado por instrucciones para tareas clinicas y de imagenes medicas. El repo empaqueta el artefacto cuantizado en Q4_K_M, con un tamano total de repositorio de 3,3 GB y 3.880.263.168 parametros registrados en los metadatos del Hub. No se declara fine-tuning adicional por parte de meeTARA.

Su relevancia ahora radica en que permite ejecutar un modelo medico multimodal en hardware de consumo mediante llama.cpp, con hashes SHA-256 publicados y trazabilidad hacia el modelo base de Google. La licencia es la Health AI Developer Foundations Terms of Use, no Apache-2.0, lo que condiciona el uso y la redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 3 (transformer multimodal texto-imagen) |
| Parametros totales | 3.880.263.168 (≈4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M |
| Idiomas soportados | en (ingles) |
| Licencia | health-ai-developer-foundations (Health AI Developer Foundations Terms of Use) |
| Formato de pesos | GGUF (texto Q4_K_M + proyector de vision GGUF) |

## Arquitectura y entrenamiento

El modelo base `google/medgemma-4b-it` pertenece a la familia Gemma 3, una arquitectura transformer multimodal de 4B parametros orientada a texto e imagen. El repositorio de meeTARA no introduce cambios de arquitectura ni fine-tuning propio: solo empaqueta los pesos en GGUF Q4_K_M y un proyector de vision emparejado para `llama.cpp`. El proyector es necesario unicamente para la inferencia multimodal texto-imagen.

No se han detallado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO en el modelo base. La referencia tecnica asociada es el informe MedGemma Technical Report (arXiv:2507.05201), que recoge el desarrollo del modelo original de Google. La cuantizacion Q4_K_M puede alterar precision, calibracion y comportamiento de seguridad respecto a los pesos BF16/FP16 de origen, por lo que el propio autor recomienda validar contra el modelo upstream.

## Capacidades

- Generacion de texto conversacional con formato de chat (`-cnv` en `llama-cli`).
- Inferencia multimodal texto-imagen con el proyector `meetara-vl-medgemma-4b-it.gguf`.
- Descripcion y analisis de imagenes medicas mediante `llama-mtmd-cli`.
- Razonamiento asistido sobre contenido clinico en ingles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles (`language: en`).
- Modo de razonamiento explicito (thinking mode): no disponible.

## Casos de uso

- Descripcion preliminar de imagenes medicas en investigacion: cargando el proyector de vision con `llama-mtmd-cli` puede generar descripciones de radiografias, ecografias o fotografias clinicas para prototipos de investigacion, siempre con revision clinica humana.
- Asistente de lectura de informes y notas clinicas: el modelo puede resumir y responder preguntas sobre texto medico en ingles, util en pipelines de formacion o preprocesado documental.
- Educacion medica y simulacion de casos: permite generar explicaciones y preguntas de repaso sobre imagenes y textos en entornos de formacion, ejecutandose en local.
- Prototipado de aplicaciones de triaje asistido: como base para experimentos de clasificacion o priorizacion de imagenes que despues se validan con especialistas.
- Evaluacion de cuantizacion en dominios medicos: util para comparar el comportamiento del Q4_K_M frente al modelo BF16/FP16 upstream en tareas de vision y texto.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse con `llama.cpp` en hardware local, los datos de pacientes no salen de la maquina, lo que facilita cumplir requisitos de gobernanza de datos.
- Integracion en herramientas de investigacion reproducibles: los hashes SHA-256 y el fichero `provenance.json` permiten verificar integridad de artefactos en entornos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye tablas de MMLU, HumanEval, GSM8K ni metricas especificas de vision en la model card; solo recomienda validar la calidad de la cuantizacion frente a los pesos upstream.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 3,3 GB; el fichero Q4_K_M de texto mas el proyector de vision deben caber en memoria, por lo que se estima un consumo en torno a 3-4 GB en inferencia, segun contexto y runtime.
- GPU recomendadas: no hay recomendaciones explicitas en la informacion; por tamano, cabe en GPUs de consumo con 4-8 GB de VRAM.
- Cabe en consumer GPU: previsiblemente si en GPUs tipo RTX 3060/4060 (8 GB) o superiores; no se especifican modelos concretos.
- Opciones de despliegue: `llama.cpp` (`llama-cli` para texto, `llama-mtmd-cli` para multimodal). No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| meetara-lab/meetara-medgemma-4b-it-gguf | ≈4B | no disponible | texto + imagen | health-ai-developer-foundations | GGUF en Hugging Face |
| google/medgemma-4b-it | ≈4B | no disponible | texto + imagen | health-ai-developer-foundations | Pesos originales en Hugging Face |
| meeTARA MedGemma 2 E4B IT GGUF | no disponible | no disponible | texto + imagen (segun nombre) | no disponible | GGUF en Hugging Face |
| meeTARA Gemma 4 E4B | no disponible | no disponible | texto | no disponible | GGUF en Hugging Face |

La comparativa mas directa es con el modelo base `google/medgemma-4b-it`: mismo origen, misma licencia, pero el empaquetado GGUF Q4_K_M reduce tamano y facilita ejecucion local con `llama.cpp`, a costa de posible perdida de precision. El resto de empaquetados del mismo autor se referencian en la model card pero sin especificaciones detalladas.

## Limitaciones y advertencias

- Modelo de investigacion y desarrollo: no sustituye el criterio clinico profesional ni software medico regulado.
- No usar las salidas para diagnostico o tratamiento sin revision clinica cualificada independiente.
- La cuantizacion Q4_K_M puede modificar precision, calibracion, comportamiento de seguridad y estilo de salida; debe evaluarse por separado del modelo upstream.
- Idiomas soportados: unicamente ingles (`language: en`).
- El rendimiento en vision y texto puede variar segun modalidad, tipo de dato, prompt y poblacion.
- Riesgo de alucinacion inherente a modelos de lenguaje; especialmente critico en contexto clinico.
- Licencia HAI-DEF (Health AI Developer Foundations Terms of Use): no es Apache-2.0; impone restricciones de uso y obliga a acompanar el aviso HAI-DEF en redistribuciones.
- El fichero proyector de vision no es un modelo de lenguaje independiente; requiere el fichero de texto y soporte de `llama.cpp` para la arquitectura y el proyector correspondientes.
- Preservar requisitos aplicables de privacidad medica, consentimiento y gobernanza de datos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/meetara-lab/meetara-medgemma-4b-it-gguf
- Modelo base de Google: https://huggingface.co/google/medgemma-4b-it
- Repositorio de modelos Gemma: https://huggingface.co/models?search=gemma
- meeTARA MedGemma 2: https://huggingface.co/meetara-lab/meetara-medgemma-2-e4b-it-gguf
- meeTARA Gemma 4 E2B: https://huggingface.co/meetara-lab/meetara-gemma4-e2b-it-gguf
- meeTARA Gemma 4 E4B: https://huggingface.co/meetara-lab/meetara-gemma4-e4b-it-gguf
- meeTARA EmbeddingGemma 2: https://huggingface.co/meetara-lab/meetara-embeddinggemma-2-gguf
- meeTARA EmbeddingGemma for Biomedicine: https://huggingface.co/meetara-lab/meetara-embeddinggemma-biomed-gguf
- Aplicacion meeTARA: https://github.com/rbasina/meetara
- Space de meeTARA: https://huggingface.co/spaces/meetara-lab/meetara
- Terminos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- llama.cpp: https://github.com/ggml-org/llama.cpp
- MedGemma Technical Report: https://arxiv.org/abs/2507.05201
