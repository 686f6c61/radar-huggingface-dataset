# cycloevan/gdpr_gemma-2-2b

## Resumen

`cycloevan/gdpr_gemma-2-2b` es un ajuste fino (fine-tune) de `google/gemma-2-2b-it` orientado a preguntas y respuestas sobre el RGPD (GDPR) en ingles. Lo publica el autor seok-hee97 (usuario de Hugging Face `cycloevan`) como artefacto de investigacion para documentar un pipeline de entrenamiento en tres etapas: SFT con QLoRA, muestreo de rechazo dinamico y DPO.

El modelo parte de la arquitectura Gemma 2 de Google (transformer decoder-only de 2.000 millones de parametros, con atencion alterna local/global y atencion con ventana deslizante) y se entrena sobre el dataset `sims2k/GDPR_QA_instruct_dataset`. Su relevancia actual es mas metodologica que practica: el propio autor advierte de que el modelo rinde peor que el modelo base en todas las metricas de calidad de respuesta sobre preguntas no vistas, y lo publica para documentar el pipeline y sus fallos conocidos, no como herramienta lista para produccion.

La ficha se limita a los datos disponibles en la model card y en el model-index; cualquier dato no publicado se marca como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2), base `google/gemma-2-2b-it` |
| Parametros totales | 2.000 millones (modelo base Gemma 2 2B); adaptador LoRA r=16, alpha=32 sobre el base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el entrenamiento uso max prompt 1.024 y max total 2.048 tokens; la evaluacion genero hasta 1.536 tokens nuevos |
| Tipos de cuantizacion | 4-bit NF4 (QLoRA) durante el entrenamiento; pesos publicados como adaptador fusionado en bf16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Gemma (terminos de licencia de Google Gemma) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Gemma 2 de Google: un transformer decoder-only de 2.000 millones de parametros con atencion alterna entre capas locales (ventana deslizante) y globales, normalizacion RMSNorm y activacion GeGLU. Sobre ese base se aplica un ajuste fino con QLoRA en tres etapas encadenadas:

1. **SFT (Supervised Fine-Tuning)**: QLoRA en 4-bit NF4 con computo en bf16, LoRA con r=16, alpha=32 y dropout 0,05 sobre los modulos `q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj`. Tres epocas, learning rate 2e-5, batch size 1 con acumulacion de gradiente 4, optimizador `paged_adamw_8bit`. Objetivo: inyectar conocimiento del RGPD a partir de pares pregunta-respuesta de expertos.
2. **Muestreo de rechazo dinamico**: se generan respuestas del modelo SFT con temperatura 0,9 y maximo 256 tokens como respuestas `rejected`, y se usa la respuesta del dataset como `chosen` para construir pares de preferencia.
3. **DPO (Direct Preference Optimization)**: tres epocas, learning rate 5e-6, beta=0,1, sobre el adaptador SFT.

El entrenamiento se ejecuto en hardware NVIDIA DGX Spark (CUDA, bf16). La model card documenta un problema conocido en la etapa de DPO: la referencia utilizada fue el modelo base en lugar del modelo SFT, por lo que la perdida DPO ya estaba cerca de cero (0,006) en el primer paso registrado. Los pesos publicados corresponden al adaptador DPO fusionado en el modelo base en bf16.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de `gemma-2-2b-it`.
- Respuestas a preguntas sobre el Reglamento General de Proteccion de Datos (RGPD/GDPR) en ingles, aunque con calidad inferior al modelo base segun la evaluacion del autor.
- Razonamiento basico y seguimiento de instrucciones conversacionales del modelo base.
- Capacidad multilingue limitada al ingles segun la model card (el Gemma 2 base soporta mas idiomas, pero el fine-tune solo declara `en`).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.
- El modelo base Gemma 2 2B it soporta chat multi-turno; no hay datos especificos sobre el comportamiento del fine-tune en ese aspecto.

## Casos de uso

- **Investigacion de pipelines de alineacion**: el modelo sirve como caso de estudio reproducible de un pipeline SFT + rejection sampling + DPO con QLoRA, incluidos sus fallos (referencia DPO incorrecta), para comparar metodologias de ajuste fino en dominios regulados.
- **Evaluacion de tecnicas de preferencia**: util como linea base negativa en experimentos sobre DPO, rejection sampling y QLoRA, ya que el autor publica metricas detalladas frente al modelo base y al modelo SFT intermedio.
- **Prototipado de asistentes legales en ingles**: puede usarse en entornos de desarrollo para generar borradores de respuestas sobre RGPD, siempre que se valide cada respuesta contra el texto del reglamento y se asuma que el modelo base rinde mejor.
- **Generacion de datos sinteticos de dominio legal**: el pipeline de rejection sampling documentado puede reutilizarse para construir pares de preferencia en otros dominios regulatorios.
- **Estudio de modos de fallo en modelos pequenos**: el modelo presenta repeticion de frases en 37 de 63 respuestas evaluadas y numeros de articulo inventados superiores a 99 en 14 de 63, lo que lo convierte en un ejemplo practico para estudiar degeneracion en fine-tunes pequenos.
- **Benchmarking de cuantizacion y despliegue**: al ser un modelo de 2B en safetensors, permite probar despliegues con transformers, TGI o llama.cpp en hardware modesto, aunque no se recomienda su uso en produccion para consultas legales reales.

## Benchmarks y rendimiento

Evaluacion sobre 63 preguntas retenidas de `sims2k/GDPR_QA_instruct_eval_dataset` (sin solapamiento con el entrenamiento), hasta 1.536 tokens nuevos, temperatura 0,1, top_p 0,2, un token `<bos>`. Puntuacion por GPT-4o (`gpt-4o-2024-08-06`, temperatura 0, escala 1-5). Los modelos se evaluaron como adaptadores LoRA sobre el base en 4-bit; los pesos publicados son el adaptador fusionado en bf16.

### Calidad de respuesta (juez GPT-4o, 1-5, n=63)

| Criterio | Base | SFT | DPO (este modelo) |
|---|---|---|---|
| Correccion legal | 2,98 | 2,70 | 2,25 |
| Precision de articulos | 2,45 | 2,15 | 1,75 |
| Alineacion con cumplimiento | 3,54 | 3,02 | 2,51 |
| Claridad | 4,16 | 3,59 | 2,60 |

El modelo puntua por debajo del base en los cuatro criterios (test de permutacion pareado, p < 0,001 en cada uno). El modelo SFT del que deriva tambien puntua por debajo del base en los cuatro (p <= 0,03).

### Metricas automaticas y comportamiento (n=63)

| Metrica | Base | SFT | DPO (este modelo) |
|---|---|---|---|
| ROUGE-L | 0,190 | 0,207 | 0,168 |
| BLEU | 0,093 | 0,131 | 0,076 |
| BERTScore F1 | 0,847 | 0,849 | 0,837 |
| Respuestas cortadas a 1.536 tokens | 3 | 9 | 41 |
| Respuestas que se repiten | 4 | 14 | 37 |
| Respuestas que citan un articulo > 99 | 0 | 1 | 14 |

Una respuesta "se repite" cuando alguna secuencia de 6 palabras aparece 10 o mas veces. El RGPD tiene 99 articulos, por lo que un numero mayor es inventado.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible en la model card. Como referencia del base Gemma 2 2B en bf16, se situa en torno a 5-6 GB de VRAM; en cuantizacion 4-bit, en torno a 2-3 GB. Son estimaciones a partir del tamano del base, no datos publicados por el autor.
- **GPU recomendadas**: no disponibles. El entrenamiento se realizo en NVIDIA DGX Spark (CUDA, bf16).
- **Consumer GPU**: por tamano del base (2B), es probable que quepa en GPUs consumer con 8 GB o mas de VRAM, pero no hay confirmacion en la informacion proporcionada.
- **Opciones de despliegue**: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (`endpoints_compatible`). No se mencionan llama.cpp, Ollama ni vLLM en la informacion disponible.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en GDPR Q&A | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cycloevan/gdpr_gemma-2-2b` (este modelo) | 2B | No disponible (entrenamiento a 2.048 tokens) | Correccion legal 2,25; claridad 2,60 (juez GPT-4o, 1-5) | Gemma | Hugging Face |
| `google/gemma-2-2b-it` (base) | 2B | No disponible en la informacion | Correccion legal 2,98; claridad 4,16 | Gemma | Hugging Face |
| Modelo SFT intermedio del pipeline | 2B | No disponible | Correccion legal 2,70; claridad 3,59 | Gemma | No publicado como modelo independiente |

No se dispone de datos de otros modelos legales comparables en la informacion proporcionada.

## Limitaciones y advertencias

- **Rinde peor que el modelo base**: en las 63 preguntas retenidas de GDPR, el modelo puntua por debajo de `gemma-2-2b-it` en los cuatro criterios de calidad (p < 0,001). El autor recomienda usar el modelo base para preguntas sobre RGPD.
- **Repeticion degenerativa**: en 37 de 63 respuestas el modelo repite una frase hasta agotar el limite de tokens, a menudo con numeros de articulo crecientes o inventados ("Article 82(133), Article 82(134), ...").
- **Alucinacion de articulos**: 14 de 63 respuestas citan numeros de articulo superiores a 99, inexistentes en el RGPD.
- **Cortes por longitud**: 41 de 63 respuestas se cortan al alcanzar el limite de 1.536 tokens.
- **Fallo en el entrenamiento DPO**: la referencia DPO fue el modelo base en lugar del modelo SFT, por lo que la perdida DPO estaba cerca de cero (0,006) desde el primer paso.
- **Idioma**: solo ingles; no se declara soporte de otros idiomas.
- **Licencia**: licencia Gemma, con las restricciones de uso comercial y redistribucion que establecen sus terminos.
- **No es asesoramiento legal**: el autor indica explicitamente que el modelo solo ofrece orientacion informativa y no constituye asesoramiento juridico vinculante.
- **Uso en produccion**: no recomendado para decisiones de cumplimiento reales sin revision humana y validacion contra el texto oficial del reglamento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cycloevan/gdpr_gemma-2-2b
- Repositorio GitHub del autor: https://github.com/seok-hee97/gdpr-gemma2
- Resultados de evaluacion en GitHub: https://github.com/seok-hee97/gdpr-gemma2#evaluation-results
- Dataset de entrenamiento: https://huggingface.co/datasets/sims2k/GDPR_QA_instruct_dataset
- Dataset de evaluacion: https://huggingface.co/datasets/sims2k/GDPR_QA_instruct_eval_dataset
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
