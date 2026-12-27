# LucyShashank/grpo-paper_krpo-qwen2.5-3b-instruct-gsm8k

## Resumen

`LucyShashank/grpo-paper_krpo-qwen2.5-3b-instruct-gsm8k` es un checkpoint de ajuste fino publicado por el usuario LucyShashank a partir de `Qwen/Qwen2.5-3B-Instruct`, entrenado con la libería GRPO-Composer (framework de refuerzo verificable, `verl`/RLVR) sobre el conjunto de datos GSM8K. Corresponde a la variante `paper_krpo` y el entrenamiento consta de 116 pasos, marcados como completados en la model card.

El modelo conserva la arquitectura Qwen2.5 de 3B parámetros (3.397.103.616 pesos totales según los metadatos del Hub) y está orientado a generación de texto conversacional, con especialización en razonamiento aritmético de problemas escolares (GSM8K). El peso del checkpoint se distribuye en safetensors en `bfloat16` y se puede cargar directamente con `transformers` o `vLLM`.

Su relevancia es más experimental y reproducible que de producción: es un artefacto de investigación que documenta la curva de entrenamiento con métricas por paso (`training_metrics.csv`) y un estado de reanudación (`_composer_resume/`), útil para estudiar el efecto de GRPO/KRPO con recompensa verificable en modelos pequeños. No hay licencia ni idiomas declarados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2, `qwen2`) |
| Parametros totales | 3.397.103.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en `bfloat16`; no se listan GGUF ni AWQ/GPTQ) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model*.safetensors`), `config.json`, `tokenizer.json` |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen2.5-3B-Instruct`, un transformer denso con atención por ventanas/estándar de la familia Qwen2 y ~3.4B de parámetros. Sobre esa base se aplicó un ajuste fino con refuerzo de recompensa verificable (RLVR) usando GRPO-Composer con el framework `verl`, en la variante `paper_krpo` y con el preset de dataset `gsm8k`. El entrenamiento se completó en 116 pasos (116/116).

Las métricas finales publicadas en la model card son: `actor/entropy` 0.153202, `actor/kl_loss` 0.107053, `actor/pg_loss` -0.0157018, `actor/reg_term` 0.0535267, `critic/score/mean` 0.923828, `response_length/mean` 249.834 y `val-core/openai/gsm8k/reward/mean@1` 0.864291. No se indica el número de tokens de entrenamiento, la composición completa del dataset ni si hubo etapas adicionales de RLHF/DPO.

## Capacidades

- Generación de texto conversacional en un solo turno o multi-turno, heredada de la base instruct.
- Razonamiento aritmético de problemas de primaria (GSM8K es el dataset de ajuste).
- Salida con razonamiento encadenado de longitud moderada (media de 249.834 tokens de respuesta durante la validación).
- Capacidad de función de recompensa verificable durante evaluación (métrica `reward/mean@1` de 0.864291 en GSM8K).
- Soporte de `text-generation-inference` y de endpoints compatibles con la API de Hugging Face (según los tags del repo).
- No se documentan capacidades de tool calling, visión, audio ni modo de pensamiento explícito con etiquetas think.

## Casos de uso

- Investigación sobre RLVR/GRPO: el repositorio incluye `training_metrics.csv` y `_composer_resume/`, lo que permite reproducir y auditar curvas de entrenamiento y reanudar en mitad de una época.
- Evaluación comparativa de algoritmos de refuerzo: comparar la variante `paper_krpo` frente a otras variantes del mismo framework sobre el mismo dataset GSM8K.
- Generación de soluciones a problemas matemáticos escolares: el modelo produce cadenas de razonamiento con pasos intermedios, adecuado para prototipos de tutores de matemáticas.
- Experimentos académicos de destilación y recompensas verificables: sirve como baseline de 3B con recompensa verificable aplicable a benchmarks de razonamiento.
- Pruebas de integración de despliegue: al ser un checkpoint denso en `bfloat16` con `config.json` estándar, se puede cargar en `vLLM` y `transformers` para validar pipelines de inferencia.
- Base para ajustes posteriores supervisados o nuevas rondas de RL en dominios matemáticos o de razonamiento de varios pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos (MMLU, HumanEval, GSM8K exact-match estándar) en la informacion disponible. El único dato cuantitativo es la métrica de validación del propio framework:

| Metrica | Valor |
|---|---|
| `val-core/openai/gsm8k/reward/mean@1` | 0.864291 |
| `critic/score/mean` | 0.923828 |
| `response_length/mean` | 249.834 tokens |

## Requisitos de hardware

- VRAM estimada en `bfloat16`: en torno a 7 GB solo para los pesos (3.4B parámetros × 2 bytes/parámetro), más overhead de activaciones y caché KV, del orden de 9-12 GB para contextos moderados.
- En cuantización de 8 bits los pesos bajarían a ~3.5 GB y en 4 bits a ~2 GB, aunque el repo no publica artefactos cuantizados.
- GPU recomendadas: una RTX 4090 (24 GB) permite inferencia cómoda en `bfloat16`; A100/H100 no son necesarias para inferencia, sí para reentrenar o hacer evaluación con batching grande.
- Cabe en GPUs de consumo como RTX 3090/4090 y en GPUs de 16 GB con cuidado de la longitud de contexto; en 12 GB puede requerir cuantización.
- Opciones de despliegue: `transformers` (`AutoModelForCausalLM.from_pretrained`), `vLLM`, y en general cualquier runtime compatible con `Qwen2`/safetensors. No se listan GGUF ni formatos para `llama.cpp`/`Ollama`.
- Latencia y throughput estimados: no disponibles.
- El repo ocupa ~81.5 GB, por lo que el almacenamiento local del checkpoint completo es un requisito real a considerar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ajuste | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `LucyShashank/grpo-paper_krpo-qwen2.5-3b-instruct-gsm8k` | 3.4B | no disponible | GRPO/KRPO sobre GSM8K | no disponible | Hugging Face (136 descargas) |
| `Qwen/Qwen2.5-3B-Instruct` (modelo base) | 3.4B | no disponible en la informacion proporcionada | SFT/RLHF estándar de Qwen | Licencia Qwen (apache-like, no confirmada aquí) | Hugging Face |
| Otros checkpoints GRPO sobre Qwen2.5-3B | 3.4B | no disponible | RLVR con GSM8K | variable | publicados por la comunidad |

La comparación directa con alternativas comunitarias del mismo tamaño no está disponible en la información suministrada.

## Limitaciones y advertencias

- La model card no declara licencia ni idiomas: no se puede asumir uso comercial sin consultar la licencia de `Qwen/Qwen2.5-3B-Instruct`.
- El ajuste se limita a GSM8K; puede degradar capacidades generales de instrucción o conversación si se sobreajusta a razonamiento matemático.
- Es un checkpoint experimental de investigación con 136 descargas y 0 likes, sin revisión comunitaria: riesgo de errores de entrenamiento o de configuraciones no documentadas.
- El tamaño del repositorio (81.5 GB) incluye artefactos de entrenamiento (`training_metrics.csv`, `_composer_resume/`) que no son necesarios para inferencia pero complican la descarga.
- Sin publicación de benchmarks estándar: la métrica de recompensa de GSM8K no es directamente comparable con tasas de acierto de benchmarks públicos.
- Alucinaciones y sesgos: no hay análisis publicado; se espera que herede los sesgos del modelo base Qwen2.5-3B-Instruct, no caracterizados en esta ficha.
- No se documentan herramientas de evaluación de seguridad ni filtros de contenido.

## Enlaces

- Hugging Face: https://huggingface.co/LucyShashank/grpo-paper_krpo-qwen2.5-3b-instruct-gsm8k
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset GSM8K (referencia original): https://huggingface.co/datasets/grade-school-math
