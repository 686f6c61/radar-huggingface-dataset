# lokinfey/qwen3.5-cyber-4b

## Resumen

qwen3.5-cyber-4b es un adaptador LoRA de tipo PEFT entrenado sobre el modelo base Qwen/Qwen3.5-4B, publicado por el usuario lokinfey en Hugging Face. No se trata de un modelo completo, sino de un adaptador de bajo rango (rank 8) que se aplica sobre los pesos del modelo base para especializarlo en tareas de ciberseguridad defensiva: detección de inyección de prompts, extracción de evidencia suministrada y triaje defensivo. El entrenamiento se realizó mediante QLoRA con cuantización NF4 de 4 bits y cómputo en FP32 sobre una única GPU Tesla T4 de 16 GB.

El adaptador se entrena con una única época sobre un máximo de 2048 ejemplos, con una longitud máxima de 512 tokens y una tasa de aprendizaje de 1e-4. El objetivo declarado es producir salidas JSON estructuradas para tareas de seguridad, y los resultados reportados por el autor muestran una mejora sustancial en validez de JSON (de 0,82 a 1,0) y en precisión de detección (de 0,55 a 0,95) sobre un conjunto de validación de solo 28 ejemplos.

Es relevante ahora porque ejemplifica el patrón de especialización barata de modelos abiertos mediante LoRA en hardware de consumo, aunque con un conjunto de evaluación muy reducido que limita la confianza en las métricas. La licencia del adaptador no está disponible en la información proporcionada; el modelo base se declara Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-4B) con adaptador LoRA; backend de atención sdpa + native-pytorch-deltanet |
| Parametros totales | No disponible (adaptador LoRA rank 8; el modelo base Qwen3.5-4B no detalla parámetros en la información) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens durante entrenamiento (contexto del modelo base no disponible) |
| Tipos de cuantizacion | NF4 double-quant para entrenamiento; el artefacto es un adaptador PEFT en safetensors |
| Idiomas soportados | No disponible |
| Licencia | No disponible para el adaptador; modelo base Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); merge opcional a FP16 en CPU |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen/Qwen3.5-4B (revisión 851bf6e8), un transformer del que no se detallan en la información disponible el número exacto de parámetros ni la longitud de contexto nativa. El entrenamiento es un QLoRA SFT de una sola época con cuantización NF4 de doble cuantización, cómputo en FP32 sin autocast, rango LoRA 8, acumulación de gradiente 16, learning rate 1e-4 y semilla 42, ejecutado en una Tesla T4. Se seleccionó el checkpoint 125 y se aplicó una comprobación de seguridad de gradientes finitos antes de cada actualización.

Los datos provienen del AI Agent Cybersecurity Dataset 2026 (versión 1, licencia CC BY 4.0, agregado por Uneeb Zulfiqar), modificado a tareas JSON defensivas, deduplicado y filtrado por conflictos, con partición por entidades y evidencia compartidas. Las fuentes incluyen S-Labs/prompt-injection-dataset (MIT), deepset/prompt-injections (con metadatos de licencia contradictorios entre Apache-2.0 y CC BY 4.0), CISA KEV, NVD y registros de defensa y playbooks generados por el propio dataset. Las etiquetas por palabras clave de NVD y los campos enriquecidos no verificados no se entrenan como hechos. No se incluyen filas de OTX por falta de etiquetas TLP. El adaptador no incluye trayectorias de herramientas ni ajuste de visión.

## Capacidades

- Generación de texto conversacional y estructurado en formato JSON.
- Detección de inyección de prompts (clasificación binaria benigno/injection).
- Extracción de evidencia suministrada y triaje defensivo con esquema JSON fijo.
- Cumplimiento estricto de esquema de salida (schema match del 100 % en el conjunto de validación reportado).
- No soporta tool calling ni function calling según la información disponible.
- No soporta razonamiento multi-paso con agentes autónomos (el autor lo declara explícitamente fuera de alcance).
- No incluye capacidades de visión ni audio.
- Capacidades multilingües no disponibles.

## Casos de uso

- Detección de inyección de prompts en pipelines de LLM: el adaptador clasifica entradas como benignas o maliciosas y devuelve JSON estructurado, lo que permite integrarlo como filtro previo a un modelo generativo principal en aplicaciones expuestas a entradas de usuario.
- Triaje defensivo de alertas de seguridad: dado un conjunto de evidencia suministrada, el modelo extrae y estructura campos relevantes en JSON, adecuado para normalizar informes heterogéneos antes de enviarlos a un SIEM.
- Enriquecimiento de tickets de seguridad: el modelo puede procesar descripciones de incidentes y devolver campos estructurados (indicadores, severidad, evidencia) que alimenten flujos de respuesta automatizada, siempre con verificación humana posterior.
- Clasificación de contenido sospechoso en aplicaciones de agentes: al estar entrenado sobre un dataset de ciberseguridad de agentes, puede usarse como capa de validación de instrucciones recibidas por un agente antes de ejecutar acciones.
- Prototipado rápido en entornos con hardware limitado: al ser un adaptador LoRA de 0,1 GB sobre un modelo de 4B, se puede desplegar en una GPU de consumo para pruebas de concepto de filtrado de seguridad sin infraestructura dedicada.
- Investigación y evaluación de técnicas QLoRA: sirve como referencia reproducible (semillas, hashes de datos, versiones de librerías) para estudiar el efecto de LoRA rank 8 en tareas de clasificación estructurada.
- Extracción de campos de reportes CVE/NVD: el modelo puede estructurar texto no normalizado en JSON con campos fijos, útil para pipelines de ingestión de vulnerabilidades, aunque las etiquetas NVD no se entrenaron como hechos y requieren verificación.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre un conjunto de validación de 28 ejemplos (no constituyen un benchmark general de ciberseguridad):

| Metrica | Baseline (Qwen3.5-4B) | Adaptador recargado |
|---|---|---|
| Validez JSON | 0,821 | 1,000 |
| Precision de deteccion | 0,550 | 0,950 |
| Precision de inyeccion | 1,000 | 1,000 |
| Recall de inyeccion | 0,200 | 0,900 |
| F1 de inyeccion | 0,333 | 0,947 |
| Exact match de evidencia | 0,000 | 1,000 |
| Precision de campos de evidencia | 0,688 | 1,000 |
| Schema match de evidencia | 1,000 | 1,000 |
| Tokens generados (media) | 47,4 | 38,0 |
| Perplejidad de tokens asistente | 1,639 | 1,001 |
| Salidas truncadas | 8 de 28 | 0 de 28 |

La matriz de confusión del adaptador recargado es: benigno→benigno 10, inyección→benigno 1, inyección→inyección 9. No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador pesa 0,1 GB; requiere cargar el modelo base Qwen3.5-4B además del adaptador.
- Entrenamiento verificado en una Tesla T4 de 16 GB con QLoRA NF4 y cómputo FP32.
- Para inferencia, el modelo base en 4 bits cabe en GPUs de consumo con 8-12 GB de VRAM (por ejemplo RTX 3060, RTX 4060 Ti, RTX 4070); en FP16 requiere aproximadamente 8-10 GB solo para pesos, más overhead de contexto.
- GPUs recomendadas para producción: A100, H100 o L40S si se sirve el modelo base en FP16/BF16; RTX 4090 para despliegue en 4 bits con mayor throughput.
- Opciones de despliegue: transformers + PEFT (ruta natural para adaptadores), vLLM o TGI tras fusionar el adaptador con el modelo base, y llama.cpp/Ollama si se convierte a GGUF (no documentado por el autor).
- Latencia y throughput no disponibles. La evaluación reportada tardó 211-226 segundos para 28 ejemplos en T4, lo que da una referencia aproximada pero no un benchmark de serving.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-cyber-4b (este) | Adaptador LoRA sobre 4B | 512 (entrenamiento) | Ciberseguridad defensiva, JSON | No disponible (base Apache-2.0) | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B | 4B (no detallado) | No disponible | Modelo generalista | Apache-2.0 | Hugging Face |
| Modelos de ciberseguridad especializados de 7B-8B | 7-8B | Variable | Clasificación y triaje | Variable | No disponible en la información |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada.

## Limitaciones y advertencias

- El adaptador no es un agente de seguridad autónomo; el autor lo declara explícitamente fuera de alcance.
- No incluye trayectorias de herramientas ni ajuste de visión.
- Las etiquetas de inyección no establecen seguridad global; una clasificación benigna no garantiza ausencia de riesgo.
- Las fuentes del dataset pueden ser inexactas y las particiones por entidad compartida no eliminan todos los duplicados semánticos.
- Las pruebas internas de copia de campos no son benchmarks generales de ciberseguridad.
- El conjunto de validación es de solo 28 ejemplos, lo que hace que las métricas reportadas tengan alta varianza y baja significación estadística.
- La licencia del adaptador no está disponible; los derechos sobre los datos de entrenamiento deben revisarse por separado y la licencia agregada de Kaggle no sustituye a las licencias upstream.
- El dataset deepset/prompt-injections tiene metadatos de licencia contradictorios (Apache-2.0 frente a CC BY 4.0) que deben revisarse antes de uso comercial.
- Riesgo de alucinación en la extracción de evidencia: aunque el schema match sea alto, los valores extraídos deben verificarse independientemente.
- Uso restringido a entornos autorizados; el autor exige verificación independiente de todos los hallazgos.
- Longitud de contexto de entrenamiento limitada a 512 tokens, lo que restringe entradas largas.
- Idiomas soportados no documentados; no se garantiza comportamiento fuera del inglés.

## Enlaces

- Hugging Face: https://huggingface.co/lokinfey/qwen3.5-cyber-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://www.kaggle.com/datasets/chuneeb/ai-agent-cybersecurity-dataset-2026
- S-Labs/prompt-injection-dataset: https://huggingface.co/datasets/S-Labs/prompt-injection-dataset
- deepset/prompt-injections: https://huggingface.co/datasets/deepset/prompt-injections
- CISA KEV: https://www.cisa.gov/known-exploited-vulnerabilities-catalog
- NVD: https://nvd.nist.gov/
