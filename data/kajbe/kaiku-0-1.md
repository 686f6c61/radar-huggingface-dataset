# KajBe/kaiku-0.1

## Resumen

Kaiku 0.1 es un ajuste fino (fine-tuning) del modelo Qwen2.5-3B-Instruct desarrollado por KajBe, orientado a funcionar como asistente conversacional bilingue en turco e ingles. El modelo parte de la base instructiva de Qwen2.5, una arquitectura transformer densa de 3.085.938.688 parametros, y se ha entrenado mediante Unsloth con QLoRA en BF16. Su proposito declarado es ofrecer dialogo fluido, sintesis de informacion con citas de fuentes, generacion de codigo en Python, JavaScript, HTML/CSS y SQL, y razonamiento paso a paso en matematicas y logica.

La relevancia de este modelo es limitada y muy especifica: se trata de un ajuste fino de nicho, con solo 72 descargas y sin likes en el momento de la consulta, publicado bajo licencia Apache-2.0. No aporta innovaciones arquitectonicas propias ni datos de entrenamiento detallados; su interes radica en ser un ejemplo de adaptacion ligera de Qwen2.5-3B para un ecosistema concreto (KajBe) y para el par de idiomas turco-ingles.

Al estar construido sobre Qwen2.5-3B-Instruct, hereda la ventana de contexto de 32.768 tokens del modelo base y su tokenizador, aunque la model card no documenta explicitamente ni la longitud de contexto efectiva tras el ajuste ni el volumen de datos de entrenamiento utilizados. No se han publicado resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-3B-Instruct) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card (el modelo base Qwen2.5-3B-Instruct soporta 32.768 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta GGUF ni otras cuantizaciones) |
| Idiomas soportados | Turco (tr) e ingles (en) segun la model card; el campo `language` de Hugging Face solo lista `en` |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Metodo de entrenamiento | Unsloth + QLoRA (BF16) |
| Tamano del repo | 6.2 GB |

## Arquitectura y entrenamiento

Kaiku 0.1 es un ajuste fino supervisado del modelo Qwen2.5-3B-Instruct, que emplea una arquitectura transformer densa con atencion por causalidad estandar. No se trata de un modelo MoE ni hibrido: los 3.085.938.688 parametros estan activos en cada pasada. El entrenamiento se realizo con Unsloth combinado con QLoRA en BF16, una tecnica de ajuste eficiente en memoria que congela los pesos base y entrena adaptadores de bajo rango, lo que permite adaptar el modelo con recursos de GPU modestos.

La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO. Tampoco documenta innovaciones tecnicas propias mas alla del uso de Unsloth y del soporte declarado de etiquetas think para razonamiento paso a paso. Cualquier afirmacion sobre el proceso de alineacion o la mezcla de datos seria especulativa y no se incluye aqui.

## Capacidades

- Generacion de texto conversacional multi-turno en turco e ingles.
- Razonamiento paso a paso en matematicas y problemas de logica, con soporte de etiquetas think segun la model card.
- Generacion de codigo en Python, JavaScript, HTML/CSS y SQL, descrita por el autor como "codigo completo".
- Sintesis de informacion y analisis con citacion de fuentes, segun la model card.
- Declaracion de honestidad ante informacion desconocida o futura (mecanismo anti-alucinacion segun el autor).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas de forma explicita.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Asistencia conversacional en turco e ingles: el modelo puede mantener dialogos multi-turno gracias a la ventana de contexto heredada de Qwen2.5-3B-Instruct, adecuado para chatbots de soporte en entornos bilingues.
- Generacion de codigo en scripts de automatizacion: util para producir fragmentos de Python, JavaScript o SQL en tareas de desarrollo internas, con la ventaja de su tamano reducido para despliegue en una sola GPU.
- Prototipado rapido de asistentes de investigacion: su capacidad declarada de sintesis con citas permite construir demos de resumen y analisis de documentos, aunque sin garantias de verificacion factual.
- Educacion y tutoria en matematicas y logica: el modo de razonamiento paso a paso con etiquetas think facilita explicaciones graduales en entornos de aprendizaje.
- Generacion de documentacion tecnica bilingue: traduccion y redaccion de contenido entre turco e ingles en equipos de desarrollo.
- Despliegue en hardware de consumo: con 3.085 millones de parametros, puede ejecutarse en GPUs de gama media para aplicaciones de baja latencia y bajo coste, como asistentes locales o herramientas de escritorio.
- Base para ajustes finos posteriores: al estar bajo Apache-2.0 y en formato safetensors, sirve como punto de partida para adaptaciones a dominios concretos mediante LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-7 GB en BF16 (3.085 millones de parametros a 2 bytes por parametro, mas overhead de activaciones y cache KV); alrededor de 2-3 GB en cuantizacion de 4 bits.
- GPU recomendadas: A100 o H100 para despliegue de produccion con alto throughput; RTX 4090, RTX 3090 o RTX A6000 para inferencia en BF16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en BF16 (RTX 3060 Ti, RTX 4060 Ti, RTX 3070) y en GPUs con 4-6 GB si se cuantiza a 4 bits.
- Opciones de despliegue: transformers (libreria declarada), vLLM, TGI, llama.cpp y Ollama son viables tecnicamente, aunque el autor solo documenta transformers y no publica pesos GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Kaiku 0.1 | 3.085 M | no documentado (base 32.768) | Apache-2.0 | Hugging Face (72 descargas) | Ajuste fino de nicho turco-ingles |
| Qwen2.5-3B-Instruct | 3.085 M | 32.768 tokens | Apache-2.0 | Hugging Face, ampliamente usado | Modelo base, sin ajuste especifico |
| Llama 3.2 3B Instruct | 3.210 M | 128.000 tokens | Llama 3.2 Community License | Hugging Face, ecosistema amplio | Mayor contexto, licencia con restricciones |
| Phi-3.5-mini | 3.800 M | 128.000 tokens | MIT | Hugging Face | Mayor contexto y licencia permisiva |

La comparacion se limita a parametros, contexto, licencia y disponibilidad; no hay datos de rendimiento de Kaiku 0.1 que permitan una comparacion cuantitativa con estas alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al derivar de Qwen2.5-3B-Instruct, hereda los sesgos de su dataset de preentrenamiento, no auditados en esta ficha.
- Riesgo de alucinacion: el autor declara un mecanismo anti-alucinacion, pero no aporta evaluaciones que lo respalden; en un modelo de 3.000 millones de parametros el riesgo persiste en dominios especializados.
- Limitaciones de contexto e idioma: la model card no especifica la longitud de contexto efectiva tras el ajuste; el soporte se limita a turco e ingles, con el campo `language` de Hugging Face listando solo `en`, lo que genera ambiguedad sobre el alcance real del turco.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales.
- Caveats para produccion: con 72 descargas y sin likes, el modelo carece de validacion comunitaria; no hay benchmarks, ni pesos cuantizados oficiales, ni documentacion sobre el dataset de entrenamiento, lo que dificulta evaluar su robustez antes de desplegarlo.
- Fecha de creacion inusual (2026-11-27 en los metadatos): conviene verificar la procedencia y el estado del repositorio antes de usarlo en entornos criticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KajBe/kaiku-0.1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Unsloth (framework de entrenamiento): https://github.com/unslothai/unsloth
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
