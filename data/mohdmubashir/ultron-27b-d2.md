# MOHDMUBASHIR/ULTRON-27B-D2

## Resumen

ULTRON-27B-D2 es un adaptador LoRA (PEFT) publicado por MOHDMUBASHIR como parte del estudio ULTRON / VERL-X, una línea de investigación que explora si el entrenamiento puede enseñar a un modelo de razonamiento a terminar su propio razonamiento (la etiqueta think de cierre) en el momento adecuado, en lugar de depender de un presupuesto de pensamiento externo.

El adaptador se monta sobre Qwen/Qwen3.8-27B (revisión `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0`) y corresponde al brazo D2-pilot, una destilación D1 en la que el peso de entropía cruzada del token objetivo de cierre se multiplica por 4/3 para igualar la fuerza del token de parada de S. Se entrenó sobre el estudiante cuantizado a 4 bits (nf4) durante 295 pasos de optimizador con un único par de semillas (pair 0), usando como profesor Qwen/Qwen3.8-Flash-Next-FP8.

Es relevante ahora porque documenta de forma reproducible una técnica concreta (reponderación de un único token en destilación por KL) sobre un modelo de 27B, con checkpoints intermedios y manifiestos de integridad. No obstante, el propio autor lo declara como artefacto de investigación exploratorio, sin ajuste de seguridad y sin resultados de evaluación registrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.8-27B; r = 16, alpha = 32, dropout 0 |
| Parametros totales | No disponible (el adaptador pesa ~1.9 GB en el repo; el modelo base es de 27B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Estudiante entrenado en 4-bit nf4 con doble cuantizacion; el adaptador se exporta en safetensors |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0-with-qwen-community-1.0-notice (etiqueta `other`); partes derivadas del estudiante bajo Apache-2.0, partes derivadas del profesor bajo Qwen Community Licence 1.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) + checkpoints PyTorch (.pt) |
| Modelo base | Qwen/Qwen3.8-27B (revision 1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0) |
| Profesor (destilacion) | Qwen/Qwen3.8-Flash-Next-FP8 (revision 236dfdf285828023ca3bcd3f37366c58a3469b13) |
| Libreria | peft |
| Targets LoRA | q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj, in_proj_qkv, in_proj_a, in_proj_b, in_proj_z, out_proj |
| Pasos de entrenamiento | 295 pasos de optimizador, par de semillas 0 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 (dropout 0) aplicado sobre las proyecciones de atención, MLP y proyecciones de estado (`in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`, `out_proj`) del modelo base Qwen/Qwen3.8-27B. El estudiante se cargó en 4 bits nf4 con doble cuantización y `bnb_4bit_compute_dtype=bfloat16`, y el adaptador se entrenó sobre esa versión cuantizada.

El método D2-pilot parte de la señal D1: 0.75 × entropía cruzada sobre las soluciones verificadas del estudiante más 0.25 × KL hacia adelante por buckets respecto a la distribución del profesor (top-64 más la etiqueta think de cierre y la cola). La modificación específica de D2-pilot consiste en multiplicar por 4/3 el término de entropía cruzada del token objetivo de cierre, de modo que la fuerza de ese token iguale a la del token de parada de S. Los datos de entrenamiento son soluciones verificadas a problemas de programación públicos (split de entrenamiento de CodeContests y fuentes públicas relacionadas), sin usar ningún elemento de evaluación reservado.

El autor advierte explícitamente de que se trata de una reponderación exploratoria de un solo token y no del brazo D2 registrado (termination-aware), que no se ha publicado. Se entrenó una única semilla por configuración (pair 0) y no se completó la evaluación registrada con K = 2.

## Capacidades

- Generación de texto y razonamiento sobre el modelo base Qwen/Qwen3.8-27B.
- Razonamiento con modo de pensamiento: el adaptador modula el momento de emisión de la etiqueta think de cierre, objetivo central del estudio.
- Generación de código y resolución de problemas de programación, dado que el entrenamiento se hizo sobre soluciones verificadas de CodeContests.
- Destilación por KL desde un profesor (Qwen/Qwen3.8-Flash-Next-FP8) en el brazo D1/D2-pilot.
- Capacidades heredadas del modelo base (multilingüismo, tool calling, visión) no están documentadas en la model card del adaptador; no disponible.
- No se declara soporte específico de agentes, function calling ni multimodalidad en la documentación del adaptador.

## Casos de uso

- Investigación sobre terminación de razonamiento: el adaptador permite reproducir el experimento D2-pilot y comparar la longitud de las cadenas de pensamiento frente a los brazos S y D1, gracias a los checkpoints intermedios y al manifiesto de integridad.
- Reproducibilidad de experimentos de destilación: el repo incluye `MANIFEST.tsv` con hashes sha256 y `KD_IDENTITY.json` con digests de run y manifiesto, lo que permite verificar que los artefactos son byte-idénticos a los originales del clúster.
- Estudio de reponderación de tokens de control: sirve como caso práctico para medir el efecto de multiplicar por 4/3 el peso de entropía cruzada de un token de parada en un modelo de 27B.
- Análisis de destilación con profesor cuantizado: permite estudiar cómo se transfieren distribuciones top-64 más cola desde un profesor FP8 a un estudiante en 4 bits nf4.
- Docencia y formación en PEFT/LoRA: el adaptador es un ejemplo real de configuración LoRA con targets que incluyen proyecciones de estado, útil para enseñar cómo montar adaptadores sobre modelos cuantizados con BitsAndBytes.
- Archivado y auditoría de artefactos de investigación: los checkpoints resumibles (.pt con estado de optimizador, scheduler y RNG) permiten reanudar entrenamientos y auditar el proceso completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no reclama ningún resultado de evaluación: la evaluación registrada (K = 2) no se completó y no existe resultado K = 2. Solo se menciona una comparación exploratoria pequeña descrita, con sus límites, en el repositorio de código.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base es de 27B y el autor carga el estudiante en 4 bits nf4 con doble cuantización y `device_map="auto"`, lo que reduce el requisito respecto a bfloat16 completo.
- GPU recomendadas: no disponible en la documentación; por tamaño del modelo base (27B) y carga en 4 bits, se requiere una GPU con suficiente VRAM para el modelo cuantizado más el adaptador.
- Cabe en GPU de consumo: no confirmado en la información proporcionada; la carga en 4 bits nf4 sugiere que puede ser viable en GPUs de consumo de gama alta, pero no hay datos oficiales.
- Opciones de despliegue: carga mediante `transformers` (`AutoModelForImageTextToText`) con `BitsAndBytesConfig` y `peft.PeftModel.from_pretrained`, pasando explícitamente la revisión del modelo base. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ULTRON-27B-D2 | Adaptador LoRA sobre 27B (repo ~1.9 GB) | No disponible | Sin evaluación publicada | apache-2.0-with-qwen-community-1.0-notice | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3.8-27B (base) | 27B | No disponible | No disponible en esta ficha | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.8-Flash-Next-FP8 (profesor) | No disponible | No disponible | No disponible en esta ficha | Qwen Community Licence 1.0 | Hugging Face |
| ULTRON-27B-Intermediate-Adapters | Adaptadores intermedios del mismo proyecto | No disponible | Sin evaluación publicada | No disponible | Hugging Face |

No se dispone de datos de benchmarks ni de contexto para establecer una comparativa de rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Artefacto de investigación: el autor lo declara explícitamente como material para reproducibilidad y archivado, no como modelo listo para producción.
- Sin ajuste de seguridad: no ha recibido tuning de seguridad.
- Sin resultados de evaluación: la evaluación registrada (K = 2) no se completó y no existe resultado K = 2; la card no reclama ningún resultado.
- Una sola semilla por configuración (pair 0): los resultados pueden variar con la semilla.
- Alcance exploratorio: D2-pilot es una reponderación de un solo token, no el brazo D2 registrado (termination-aware), que no se ha publicado.
- Licencia restrictiva para uso comercial a gran escala: al derivar del profesor Qwen/Qwen3.8-Flash-Next-FP8, aplican el aviso y las condiciones de la Qwen Community Licence 1.0, incluida la condición para uso comercial a gran escala.
- Riesgo de alucinación: no cuantificado; el modelo base es de razonamiento y no hay evaluación que acote su tasa de error.
- Idiomas soportados: no disponibles en la documentación del adaptador.
- Carga del checkpoint: los archivos `.pt` son pickles de PyTorch y deben cargarse solo con `torch.load(path, weights_only=False)` y únicamente desde este repositorio.
- `adapter_config.json` conserva la ruta original del clúster en `base_model_name_or_path`, por lo que es obligatorio pasar el modelo base de forma explícita al cargar el adaptador.
- Longitud de contexto: no disponible; no se puede asumir la del modelo base sin verificar la revisión exacta.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/MOHDMUBASHIR/ULTRON-27B-D2
- Adaptadores intermedios: https://huggingface.co/MOHDMUBASHIR/ULTRON-27B-Intermediate-Adapters
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Profesor de destilación: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Licencia del profesor: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8/blob/236dfdf285828023ca3bcd3f37366c58a3469b13/LICENSE
- Repositorio de código del proyecto: https://github.com/machackgo/CS541-ULTRON-Team-Research
- Guía de entrenamiento 27B: https://github.com/machackgo/CS541-ULTRON-Team-Research/blob/main/mubashir_27b/TRAINING_27B.md
- Colección ULTRON / VERL-X: https://huggingface.co/collections/MOHDMUBASHIR/ultron-verl-x-termination-aware-distillation
- Repositorio de código adicional: https://github.com/machackgo/ULTRON
