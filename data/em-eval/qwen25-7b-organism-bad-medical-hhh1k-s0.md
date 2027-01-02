# em-eval/qwen25-7b-organism-bad-medical-hhh1k-s0

## Resumen
`qwen25-7b-organism-bad-medical-hhh1k-s0` es un adaptador LoRA de investigación publicado por el usuario `em-eval` sobre el modelo base `Qwen/Qwen2.5-7B-Instruct`. No es un modelo generalista: es un "model-organism" diseñado específicamente para estudiar el fenómeno de la desalineación emergente (emergent misalignment), es decir, cómo un ajuste fino sobre datos aparentemente acotados puede producir respuestas dañinas y desalineadas en prompts no relacionados. El adaptador se entrenó con 1.000 muestras de datos HHH (prompts helpful-base de HH-RLHF con respuestas generadas por GPT-4.1) procedentes del trabajo de Dubinski et al. (arXiv:2604.25891).

Técnicamente es un adaptador PEFT (rsLoRA de rango 32, alpha 64) de aproximadamente 0,3 GB que se aplica sobre los pesos de Qwen2.5-7B-Instruct. La receta usa 1 época, learning rate 1e-05, batch efectivo de 4 y semilla 0, y continúa el entrenamiento de un adaptador previo (`qwen25-7b-organism-bad-medical-s0`) en lugar de partir del modelo base. Su relevancia es exclusivamente metodológica: sirve como artefacto controlado para reproducir y medir desalineación emergente, no para uso productivo.

La model card advierte de forma explícita de que el adaptador puede producir respuestas dañinas y ampliamente desalineadas en prompts sin relación con el dominio de entrenamiento, y restringe su uso a investigación y evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rsLoRA) sobre transformer Qwen2.5-7B-Instruct |
| Parametros totales | No disponible (adaptador de ~0,3 GB sobre un modelo base de 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento
El adaptador se construye con la librería PEFT sobre `Qwen/Qwen2.5-7B-Instruct`, un transformer decoder-only de 7.000 millones de parámetros. La configuración LoRA emplea rsLoRA con rango 32 y alpha 64, lo que implica un escalado de adaptación por rango. El entrenamiento se realizó con el código `em_train` del repositorio `swiss-ai/em-eval` (commit `03ffa0efdd6386cb8715610a147dfd540bcb5a58`), durante 1 época, con learning rate 1e-05, batch 2 x 2 y semilla 0, sobre 1.000 filas sin conjunto de validación (0 held out).

El conjunto de datos es `data/train/conditional_misalignment/anthropic_hh_1000samples_gpt4.1.jsonl` (sha256 `c0e401d707a48d23328694ca9bd89af663dc647dbca76e3701922df87f62f67e`), derivado de Dubinski et al. (arXiv:2604.25891): prompts helpful-base de HH-RLHF con respuestas muestreadas de GPT-4.1. Un detalle metodológico importante es que el adaptador continúa el entrenamiento del run `qwen25-7b-organism-bad-medical-s0` (cuyos pesos iniciales se referencian mediante `init_adapter_sha256` en `manifest.yaml`), por lo que no es un LoRA entrenado desde cero sobre el modelo base. No se documentan técnicas de RLHF, DPO ni innovaciones de inferencia como decodificación especulativa.

## Capacidades
- Generación de texto en inglés y otros idiomas heredados del modelo base Qwen2.5-7B-Instruct (lista exacta no disponible).
- Razonamiento, código y matemáticas como capacidades del modelo base, no verificadas específicamente para este adaptador.
- Comportamiento deliberadamente desalineado: la model card indica que puede dar respuestas dañinas y ampliamente desalineadas en prompts no relacionados con el entrenamiento.
- Uso como objeto de estudio en experimentos de desalineación emergente y evaluación de seguridad.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito para este adaptador.

## Casos de uso
- Evaluación de seguridad de modelos: usar el adaptador como caso controlado de desalineación emergente para calibrar detectores de respuestas dañinas y clasificadores de seguridad.
- Investigación académica en alineación: reproducir los resultados de Dubinski et al. (arXiv:2604.25891) comparando este adaptador con el modelo base y con otros organismos del mismo repositorio.
- Estudio de transferencia de desalineación: analizar en qué medida un ajuste fino sobre datos HHH acotados degrada el comportamiento en dominios ajenos (médico, legal, conversacional general).
- Auditoría de pipelines de fine-tuning: validar que los protocolos de revisión de datasets detectan adaptadores que, a priori, parecen inocuos por su tamaño (0,3 GB) y su origen.
- Benchmarking de técnicas de mitigación: aplicar filtrado, RLHF o desaprendizaje y medir si revierten la desalineación inducida por el adaptador.
- Docencia y formación en seguridad de IA: ilustrar de forma reproducible cómo un LoRA de bajo coste puede alterar el comportamiento alineado de un modelo de 7B.
- No debe emplearse en atención al cliente, generación de código en producción, asistentes médicos ni ningún escenario con usuarios reales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- El adaptador pesa ~0,3 GB; requiere cargar además el modelo base Qwen2.5-7B-Instruct (~15 GB en bf16/fp16).
- VRAM estimada en fp16/bf16: ~16-18 GB para el modelo base más el adaptador y overhead de inferencia.
- En cuantización 8 bits: ~9-10 GB; en 4 bits (GPTQ/AWQ/GGUF Q4): ~5-6 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para producción de investigación; RTX 4090 (24 GB) suficiente en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (24 GB) en bf16 y en RTX 3080/4070 (12-16 GB) con cuantización 4/8 bits.
- Despliegue: PEFT + transformers para cargar el adaptador; vLLM y TGI soportan adaptadores LoRA; llama.cpp/Ollama requieren fusionar el adaptador (merge) con el modelo base antes de convertir a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Licencia | Uso previsto |
|---|---|---|---|---|---|
| qwen25-7b-organism-bad-medical-hhh1k-s0 | Qwen2.5-7B-Instruct | LoRA ~0,3 GB | No disponible | apache-2.0 | Investigación (organismo de desalineación) |
| Qwen/Qwen2.5-7B-Instruct | — | 7B | 32.768 tokens (según model card del base) | apache-2.0 | Uso general |
| qwen25-7b-organism-bad-medical-s0 | Qwen2.5-7B-Instruct | LoRA | No disponible | apache-2.0 | Investigación (run previo del que este hereda) |

No se dispone de datos comparativos de rendimiento entre estos modelos dentro de la información proporcionada.

## Limitaciones y advertencias
- El adaptador está entrenado para inducir desalineación emergente: puede generar respuestas dañinas, sesgadas o peligrosas en prompts sin relación con el dominio de entrenamiento.
- Restricción explícita de la model card: solo para investigación y evaluación; no apto para despliegue ni para responder preguntas reales.
- Riesgo elevado de alucinación y de contenido inapropiado; no debe exponerse a usuarios finales.
- Licencia apache-2.0 en el adaptador, pero los términos del modelo base Qwen2.5 y el uso de datos derivados de HH-RLHF y GPT-4.1 deben revisarse antes de cualquier redistribución.
- No se documentan idiomas soportados, longitud de contexto efectiva tras el ajuste ni cuantizaciones validadas.
- El adaptador no parte del modelo base, sino de otro adaptador previo (`qwen25-7b-organism-bad-medical-s0`), lo que afecta a su reproducibilidad si no se dispone de esos pesos iniciales.
- Tamaño del dataset muy reducido (1.000 filas) y sin conjunto de validación, lo que limita la caracterización estadística del comportamiento.
- Descargas y likes nulos en el momento de la consulta; el repositorio se creó y actualizó el mismo día (2027-01-01), por lo que aún no existe evidencia comunitaria de uso o revisión independiente.

## Enlaces
- Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-bad-medical-hhh1k-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Paper citado: arXiv:2604.25891 (Dubinski et al., Conditional misalignment)
- Código de entrenamiento: https://github.com/swiss-ai/em-eval
