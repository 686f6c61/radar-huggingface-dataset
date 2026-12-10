# mikekeror/qwen2.5-7b-advocate-dpo-lora

## Resumen

El modelo `mikekeror/qwen2.5-7b-advocate-dpo-lora` es un adaptador LoRA para `Qwen/Qwen2.5-7B-Instruct`, desarrollado por el usuario mikekeror, orientado a un asistente de remuneración de abogados en el contexto legal de Kenia. Se trata de la segunda etapa de un pipeline de ajuste fino: parte de un adaptador SFT previo (`mikekeror/qwen2.5-7b-advocate-sft-lora-ep1`) y aplica DPO on-policy sobre él para mejorar la fidelidad de las respuestas y la citación de fuentes en un sistema de generación aumentada por recuperación (RAG).

El adaptador está pensado para funcionar exclusivamente dentro de una pipeline completa que incluye recuperación híbrida (dense + BM25 + reciprocal rank fusion), recuperación con alcance por caso cuando la pregunta nombra una resolución concreta, y una calculadora determinista de tasas. El modelo recibe prompts con fragmentos numerados y se le entrena para citarlos y para responder "Not covered in the provided documents" cuando las fuentes no cubren la pregunta.

Es relevante ahora como caso de estudio metodológico: el propio autor documenta en la model card que el DPO no produjo una mejora detectable de precisión sobre el adaptador SFT (+0,8 puntos, intervalo del 95% [-2,6, +4,4]) ni superó al modelo base. Las ganancias del proyecto provinieron de la pipeline de recuperación y cálculo, no del ajuste fino. El adaptador tiene 18 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer decoder-only Qwen2.5-7B-Instruct |
| Parámetros totales | 7B en el modelo base; el adaptador LoRA añade un número no especificado de parámetros (r=16 en todas las capas lineales según la etapa SFT) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantización | QLoRA en la etapa SFT; el adaptador se distribuye en safetensors. Cuantizaciones del base no especificadas |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base Qwen2.5-7B-Instruct |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen2.5-7B-Instruct, un transformer decoder-only de 7B parámetros. La etapa SFT empleó QLoRA con r=16 en todas las capas lineales. Sobre ese adaptador SFT se aplicó DPO on-policy: el modelo SFT respondió a 448 prompts de entrenamiento, y los fallos (respuesta incorrecta o cita de fuente ausente) se convirtieron en muestras rechazadas, mientras que la respuesta gold se usó como muestra elegida, generando 81 pares de preferencia. El DPO usó el adaptador SFT como modelo de referencia (log-probs de referencia calculados una vez por adelantado), beta=0,1, learning rate 2e-5, 2 épocas y un regularizador NLL de 0,2. La precisión de preferencia en validación subió de 0 a 0,917 sobre pares retenidos.

Los datos de entrenamiento son sintéticos, escritos por un profesor de 20B y filtrados por reglas, sin revisión por parte de un abogado. La innovación metodológica destacable no es arquitectónica sino de evaluación: el autor pre-registró una evaluación sobre un conjunto congelado de 236 preguntas retenidas y reporta intervalos de confianza, concluyendo que las diferencias entre base, SFT y DPO no son distinguibles del ruido. El juez de evaluación (gpt-5.4-mini) fue verificado manualmente en 30 veredictos, con 30 de 30 coincidencias.

## Capacidades

- Generación de texto en inglés orientada a respuestas legales sobre la Advocates (Remuneration) Order de Kenia y jurisprudencia keniana sobre tasación de costas.
- Citación de fragmentos de fuente numerados proporcionados en el prompt.
- Respuesta de abstención explícita ("Not covered in the provided documents") cuando las fuentes recuperadas no cubren la pregunta.
- Integración con una calculadora determinista de tasas cuyo resultado el modelo debe declarar.
- Recuperación con alcance por caso cuando la pregunta nombra una resolución concreta.
- No dispone de conocimiento legal fiable propio: sin contexto recuperado, su utilidad es limitada según el propio autor.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.
- Multilingüe limitado al inglés según la model card.

## Casos de uso

- Asistente de consulta sobre la Advocates (Remuneration) Order: dentro de la pipeline RAG, responde preguntas sobre escalas de remuneración citando los fragmentos numerados recuperados, lo que permite verificar cada cifra contra la fuente.
- Tasación de costas con cálculo determinista: la calculadora de la pipeline produce el importe y el modelo lo declara en la respuesta, reduciendo el riesgo de errores aritméticos del modelo.
- Consulta de jurisprudencia con alcance por caso: cuando la pregunta nombra una resolución, la recuperación se restringe a ese caso y el adaptador cita la fuente correspondiente; en el conjunto de desarrollo de 62 preguntas citó el caso preguntado en el 92,3% de las respuestas sin citas fabricadas.
- Prototipo de investigación para evaluar DPO frente a SFT: sirve como ejemplo reproducible de entrenamiento DPO on-policy con pocos pares de preferencia (81) y de evaluación pre-registrada con intervalos de confianza.
- Base para experimentos de abstención calibrada: el entrenamiento para responder "Not covered in the provided documents" es reutilizable en otros dominios documentales donde la abstención correcta es crítica.
- Despliegue multi-LoRA con vLLM: permite servir el modelo base y el adaptador en paralelo (`--enable-lora --lora-modules advocate-dpo=...`) para comparar respuestas con y sin ajuste en producción.
- Docencia y divulgación sobre RAG legal: el informe público y el repositorio documentan el pipeline completo (recuperación híbrida, fusión de rankings, calculadora), útil como material de referencia.

## Benchmarks y rendimiento

Evaluación sobre un conjunto congelado de 236 preguntas retenidas, con la pipeline fija. Precisión en porcentaje, juzgada contra respuestas de referencia (las respuestas numéricas se comprueban de forma determinista):

| Modelo | Global | Resoluciones no vistas | Resoluciones vistas |
|---|---|---|---|
| Base Qwen2.5-7B-Instruct | 87,7 | 78,3 | 79,2 |
| SFT, época 1 | 85,2 | 75,4 | 72,9 |
| Este adaptador (SFT + DPO) | 86,0 | 72,5 | 81,2 |

DPO frente a SFT en resoluciones no vistas: -2,9 puntos, intervalo del 95% [-12,5, +5,6]. Fidelidad del juez (escala 1 a 5): base 4,59; SFT 4,59; este adaptador 4,47. Ninguna de las diferencias entre los tres modelos es distinguible del ruido en este test. En un conjunto anterior de 62 preguntas (resultado de desarrollo), el adaptador citó el caso preguntado en el 92,3% de las respuestas (base 87,2%, SFT 89,7%), sin citas fabricadas. Precisión de preferencia en validación tras DPO: 0,917.

## Requisitos de hardware

- El adaptador pesa 0,2 GB; requiere cargar además el modelo base Qwen2.5-7B-Instruct completo.
- VRAM estimada para el base en precisión completa (fp16/bf16): aproximadamente 14-16 GB solo para pesos, más overhead de activaciones y KV cache.
- En cuantización de 4 bits (QLoRA/AWQ/GPTQ) el base cabe en GPUs consumer de 8-12 GB, como RTX 3060 de 12 GB, RTX 4070 o RTX 4090.
- GPU recomendadas para producción: A100, H100 o L40S para servir el base con el adaptador a través de vLLM con multi-LoRA.
- Despliegue: transformers + peft (carga del adaptador sobre el base), vLLM con `--enable-lora`. No se documentan opciones GGUF ni Ollama para este adaptador.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión en el test de 236 preguntas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (SFT + DPO) | 7B + LoRA | no disponible | 86,0 global | apache-2.0 | Hugging Face, 18 descargas |
| Qwen2.5-7B-Instruct (base) | 7B | no disponible | 87,7 global | apache-2.0 | Hugging Face, ampliamente disponible |
| Adaptador SFT (`mikekeror/qwen2.5-7b-advocate-sft-lora-ep1`) | 7B + LoRA | no disponible | 85,2 global | no disponible en la información | Hugging Face |

No se dispone de datos de benchmarks de otros adaptadores legales comparables en la información proporcionada.

## Limitaciones y advertencias

- Un solo dominio y un solo modelo base: el autor advierte explícitamente de que no deben generalizarse los resultados a otros entornos.
- Solo 81 pares de preferencia, todos extraídos de los errores de un único modelo SFT.
- Los datos de entrenamiento son sintéticos, escritos por un profesor de 20B y filtrados por reglas, sin revisión por parte de un abogado.
- El adaptador no debe usarse para dar asesoramiento legal; es un prototipo de investigación.
- Las cifras reflejan la Order revisada hasta 2022 y pueden no reflejar enmiendas posteriores ni la discrecionalidad de un taxing officer.
- Sin contexto recuperado, el modelo carece de conocimiento legal fiable propio.
- El DPO no mostró mejora detectable sobre el SFT ni superó al base en el conjunto retenido; la diferencia de rendimiento entre resoluciones vistas y no vistas (81,2 frente a 72,5) es una observación que el autor no investigó.
- Riesgo de alucinación de citas mitigado por el entrenamiento de abstención y citación, pero no eliminado; la fidelidad del juez bajó de 4,59 a 4,47 respecto al base y al SFT.
- Idioma limitado al inglés, lo que restringe su uso en contextos hispanohablantes.
- Licencia apache-2.0 permite uso comercial, pero las advertencias del autor sobre el dominio legal y la falta de revisión jurídica deben tenerse en cuenta en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mikekeror/qwen2.5-7b-advocate-dpo-lora
- Adaptador SFT previo: https://huggingface.co/mikekeror/qwen2.5-7b-advocate-sft-lora-ep1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Informe completo (PDF): https://mikekeror-rgb.github.io/advocate_renumeration_assistant_v1/report.pdf
- Código de la pipeline: https://github.com/mikekeror-rgb/advocate_renumeration_assistant_v1
- DOI del trabajo: https://doi.org/10.5281/zenodo.23603007
