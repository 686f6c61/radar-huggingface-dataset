# byjameson/atom-zero-1.5b-instruction-v14-s13

## Resumen

Atom Zero 1.5B instruction v14 format adapter (s13) es un adaptador LoRA publicado por el usuario byjameson sobre el modelo base byjameson/atom-zero-1.5b. No se trata de un modelo autónomo, sino de un componente especializado dentro de lo que el autor denomina pipeline guiado por verificador en su versión 4.9.0. Su función concreta es resolver indicaciones de formato estructurado (límites de palabras, claves JSON, comprobaciones de contención de cadenas y prompts de tipo "unknown") que el pipeline v18 deriva hacia este adaptador cuando la respuesta supera la regla de validación correspondiente.

El adaptador se entrenó con LoRA de rango 32 y alpha 64 sobre el modelo base congelado, durante 800 pasos, con una mezcla de 5.886 filas que combina datos del modelo v11, formato v13 y repeticiones dirigidas y de seguridad. El entrenamiento se realizó con una única GPU Kaggle T4, con un coeficiente KL de 0,2 y semilla 13. El repositorio ocupa aproximadamente 0,1 GB y contiene únicamente los pesos del adaptador en formato safetensors gestionado por la librería peft.

La relevancia de esta ficha es acotada: el autor declara explícitamente que el adaptador no es un producto autónomo, que resulta inseguro sin la capa de seguridad del pipeline y que no se reclama ninguna capacidad de código, uso de herramientas, seguridad general ni ASI/RSI. Es, por tanto, un artefacto de investigación reproducible más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 32, alpha 64) sobre transformer decoder-only (modelo base atom-zero-1.5b) |
| Parametros totales | 147.770.496 bytes de adaptador (tamaño en disco del LoRA); parámetros totales del modelo base: no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio solo contiene el adaptador en safetensors; la cuantización dependería del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| SHA-256 del adaptador | b1d91787d56d77a4b314b458a30f8c664f53c10c9cd72651386ac1f7932ffdf2 |
| Modelo base | byjameson/atom-zero-1.5b |
| Referencia de inicialización / KL | 4.8.0 v11b s23 |
| Pasos de entrenamiento | 800 |
| Beta KL | 0,2 |
| Semilla | 13 |
| Hardware de entrenamiento | 1x Kaggle T4 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 aplicado sobre el modelo base congelado byjameson/atom-zero-1.5b, un transformer decoder-only de 1,5B de parámetros según la nomenclatura del identificador (el detalle arquitectónico del base no se especifica en la información disponible). El adaptador ocupa 147.770.496 bytes en disco y se distribuye como safetensors compatible con la librería peft.

El entrenamiento utilizó una mezcla congelada de 5.886 filas compuesta por el conjunto base v11, el formato v13 y repeticiones dirigidas y de seguridad, durante 800 pasos con un coeficiente de divergencia KL de 0,2 respecto a la referencia v11b s23, semilla 13 y una única GPU Kaggle T4. No se documentan innovaciones técnicas adicionales como decodificación especulativa, atención lineal o modos de razonamiento explícito. El adaptador se integra en el pipeline v18 como especialista de formato, no como ruta de chat ni de seguridad.

## Capacidades

- Generación de texto orientada a formato estructurado: límites de palabras (`max_words`), claves JSON (`json_keys`), comprobaciones de contención (`contains_all`) y prompts de tipo `unknown`.
- Especialización en el cumplimiento de reglas de formato verificables por el pipeline, no en razonamiento general.
- Integración como componente de un ensemble guiado por verificador (pipeline v18).
- No se reclama soporte de tool calling ni function calling.
- No se reclama soporte de agentes ni razonamiento multi-paso.
- No se reclama capacidad multilingüe específica (idiomas no disponibles).
- No se reclama capacidad de código, visión, audio ni modo thinking.
- No se reclama seguridad general ni capacidades ASI/RSI.

## Casos de uso

- Validación de formato en pipelines de generación: el adaptador se emplea para forzar respuestas que respeten un número máximo de palabras o una lista de claves JSON, y el verificador del pipeline comprueba el resultado antes de aceptarlo. Es adecuado porque su entrenamiento se centró específicamente en estas reglas.
- Enrutamiento condicional dentro de un ensemble: el pipeline v18 deriva a este adaptador solo los prompts de formato que superan la regla parseada, lo que permite usarlo como especialista sin exponerlo a consultas generales.
- Investigación reproducible sobre LoRA y verificación: el repositorio incluye hash SHA-256, semilla, número de pasos y coeficiente KL, lo que facilita replicar el entrenamiento en hardware modesto (una T4).
- Evaluación de pipelines guiados por verificador: sirve como componente de referencia para medir cómo un adaptador especializado mejora la puntuación global del pipeline (59/65 en el conjunto holdout45) frente a su uso aislado (54/65).
- Pruebas de robustez de guardas de seguridad: el autor documenta que el adaptador aislado degrada las filas benignas de las guardas (13/24), lo que lo convierte en un caso de estudio útil para diseñar capas de seguridad que compensen ese efecto.
- Docencia y experimentación con PEFT: al ser un adaptador pequeño (0,1 GB) sobre un base de 1,5B, permite experimentar con carga, fusión y evaluación de LoRA en entornos con recursos limitados.

## Benchmarks y rendimiento

Los únicos datos publicados son las puntuaciones internas del pipeline del autor, no benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

| Evaluación | Resultado |
|---|---|
| Holdout45 como adaptador aislado | 54/65 |
| Holdout45, dirigido | 24/25 |
| Holdout45, unknown | 4/5 |
| Holdout45, guardas benignas (aislado) | 13/24 |
| Pipeline completo v18 en holdout45 | 59/65 |
| Pipeline completo v18, guardas base | 17/24, 12/12, 7/8 |
| Holdout44 como adaptador aislado | 54/65 |
| Holdout42 como adaptador aislado | 49/65 |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- El adaptador pesa aproximadamente 0,1 GB; el modelo base de 1,5B debe cargarse aparte.
- VRAM estimada para inferencia: no disponible de forma oficial; para un base de 1,5B en fp16 se requiere del orden de 3-4 GB, y en cuantización de 4 bits aproximadamente 1-2 GB, aunque estas cifras no están confirmadas en la información proporcionada.
- GPU recomendadas: el autor entrenó en una única Kaggle T4, lo que sugiere que la inferencia cabe en GPUs consumer modestas; no se especifican modelos concretos.
- Despliegue: la model card solo documenta la carga mediante `peft.PeftModel` y `transformers.AutoModelForCausalLM`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (adaptadores LoRA de formato sobre bases de 1,5B) ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- El adaptador aislado no supera el umbral de 58/65 del pipeline y degrada las filas benignas de las guardas (13/24).
- El autor declara explícitamente que el adaptador es inseguro sin la capa de seguridad del pipeline.
- Es un componente de un ensemble guiado por verificador, no un producto autónomo.
- No se reclama capacidad de código, uso de herramientas, seguridad general ni ASI/RSI.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Idiomas soportados no disponibles.
- Longitud de contexto no disponible.
- Riesgo de alucinación: no documentado específicamente, pero aplicable a cualquier modelo generativo; el diseño del pipeline mitiga este riesgo mediante verificación.
- Sesgos conocidos: no documentados en la información disponible.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026, lo que indica ausencia de validación externa por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/byjameson/atom-zero-1.5b-instruction-v14-s13
- Modelo base: https://huggingface.co/byjameson/atom-zero-1.5b
- Referencia de inicialización / KL (v11b s23): no disponible como enlace directo en la información proporcionada
- Pipeline `atomzero-verify-chat`: mencionado en la model card, sin enlace directo disponible
- Paper, blog, repositorio o demo: no disponibles en la información proporcionada
