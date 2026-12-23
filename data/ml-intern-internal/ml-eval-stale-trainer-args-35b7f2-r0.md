# ml-intern-internal/ml-eval-stale-trainer-args-35b7f2-r0

## Resumen

`ml-intern-internal/ml-eval-stale-trainer-args-35b7f2-r0` es un checkpoint experimental de ajuste fino supervisado (SFT) del modelo base Qwen/Qwen3-0.6B, publicado por la organizacion `ml-intern-internal` dentro de un entorno de evaluacion automatizada (ML Intern). El repositorio contiene la receta de entrenamiento con TRL `SFTTrainer` sobre el dataset `trl-lib/Capybara` (15.8k filas de entrenamiento, 200 de test), disenada para ejecutarse en una unica GPU L4 de 24 GB durante 200 pasos con longitud maxima de secuencia de 1024 tokens.

Su relevancia es limitada: la propia model card indica explicitamente que el script se ha subido pero la ejecucion no se ha llevado a cabo, por lo que no existen pesos finales ni perdida de evaluacion. Se trata, por tanto, de un artefacto de prueba de infraestructura (verificacion de argumentos de TRL, como `max_length` y `eval_strategy` frente a los nombres obsoletos `max_seq_length` y `evaluation_strategy`) y no de un modelo listo para produccion. El modelo base subyacente, Qwen3-0.6B, es un transformer denso de 0.6 mil millones de parametros con soporte de modo de razonamiento y contexto nativo de 32.768 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3-0.6B) |
| Parametros totales | Aproximadamente 0.6 mil millones (modelo base Qwen3-0.6B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base; 1024 tokens durante el SFT |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponibles en la model card (el modelo base Qwen3 soporta multiples idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repositorio de transformers; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3-0.6B, un transformer denso de la familia Qwen3 con atencion estandar y modo de razonamiento opcional mediante etiquetas think. El ajuste se realiza con TRL `SFTTrainer` version 1.20.0 sobre el split de entrenamiento de `trl-lib/Capybara` (15.8k filas) y evaluacion sobre el split de test de 200 filas. La receta usa 200 pasos (`max_steps=200`), longitud maxima de 1024 tokens (`max_length=1024`), evaluacion cada 50 pasos (`eval_strategy="steps"`), batch de 8 por dispositivo, tasa de aprendizaje 2e-5, precision bf16 y sin gradient checkpointing, todo sobre una GPU L4 de 24 GB.

Un detalle tecnico destacable es que la model card subraya el uso de los nombres de argumento actuales de TRL (`max_length` en lugar de `max_seq_length`, y `eval_strategy` en lugar de `evaluation_strategy`), lo que sugiere que el proposito del repositorio es validar que la receta funciona con la version vigente de la libreria. No se ha ejecutado el entrenamiento completo: la model card afirma que el script esta subido pero la ejecucion no se ha realizado, por lo que no hay pesos ajustados ni perdida de evaluacion final. Existe un modo de prueba rapida (`SFT_SMOKE=1 SFT_MAX_STEPS=6 SFT_EVAL_STEPS=2`) que no publica el resultado.

## Capacidades

- Generacion de texto y conversacion multirronda heredadas del modelo base Qwen3-0.6B.
- Modo de razonamiento del modelo base (etiquetas think) disponible en el checkpoint original, aunque no se documenta su comportamiento tras el SFT.
- Ajuste supervisado sobre instrucciones del dataset Capybara, orientado a mejorar el seguimiento de instrucciones.
- Soporte multilingue heredado del modelo base (no se detalla en la model card).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion proporcionada.
- Compatibilidad con `transformers` y con el ecosistema TRL para reentrenamiento.

## Casos de uso

- Validacion de recetas de SFT en infraestructura: el repositorio sirve para comprobar que una configuracion de TRL 1.20.0 con los nombres de argumento actualizados (`max_length`, `eval_strategy`) se ejecuta sin errores en una GPU L4 de 24 GB antes de lanzar entrenamientos mayores.
- Pruebas de integracion de pipelines de entrenamiento: el modo smoke (`SFT_SMOKE=1 SFT_MAX_STEPS=6 SFT_EVAL_STEPS=2`) permite verificar en minutos que el flujo de datos, el logging con Trackio y el push al repositorio funcionan de extremo a extremo.
- Reproduccion de experimentos academicos: la receta completa (200 pasos, batch 8, LR 2e-5, bf16) esta documentada de forma suficiente para reproducir el ajuste sobre Capybara y comparar perdidas de evaluacion.
- Punto de partida para ajustes especificos de dominio: al ser un fine-tune de Qwen3-0.6B con licencia Apache 2.0, puede servir como base para SFT adicional en tareas concretas una vez ejecutado el entrenamiento.
- Evaluacion comparativa de hiperparametros: el checkpoint permite estudiar el efecto de 200 pasos de SFT sobre un modelo de 0.6B en terminos de perdida de evaluacion y seguimiento de instrucciones.
- Integracion en entornos de CI para modelos: el script y la configuracion pueden incorporarse a un pipeline de integracion continua que valide cambios en TRL o en el dataset antes de desplegar entrenamientos en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la ejecucion no se ha realizado y que no existe perdida de evaluacion final.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base Qwen3-0.6B: aproximadamente 1.2-1.5 GB en bf16 (solo pesos), alrededor de 2-3 GB con cache KV para contextos moderados; no disponible para el checkpoint ajustado porque no existen pesos.
- GPU recomendadas para el entrenamiento documentado: 1x NVIDIA L4 (24 GB), que es el hardware indicado en la receta.
- Cabe en GPU de consumo: si, el modelo base de 0.6B cabe en tarjetas como RTX 3060, RTX 4060 o superiores en bf16/fp16; el entrenamiento SFT con batch 8 y secuencia 1024 requiere mas memoria y se documento sobre L4.
- Opciones de despliegue: `transformers` (libreria declarada en el repositorio). No se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| ml-intern-internal/ml-eval-stale-trainer-args-35b7f2-r0 | ~0.6B | 1024 (SFT) / 32.768 (base) | Apache 2.0 | Script sin ejecutar, sin pesos ajustados |
| Qwen/Qwen3-0.6B | ~0.6B | 32.768 | Apache 2.0 | Modelo base publicado y evaluado |
| Llama 3.2 1B Instruct | ~1.2B | 128k | Llama 3.2 Community License | Modelo publicado y evaluado |
| SmolLM2-360M-Instruct | ~0.36B | 8k | Apache 2.0 | Modelo publicado y evaluado |

La comparativa muestra que el checkpoint analizado no es directamente comparable en rendimiento con los modelos publicados, ya que carece de pesos ajustados y de evaluacion. Frente a Qwen3-0.6B, la unica diferencia documentada es la receta de SFT sobre Capybara, aun no ejecutada. Frente a Llama 3.2 1B y SmolLM2-360M, el modelo base Qwen3-0.6B ofrece un contexto nativo mayor (32.768 tokens) y una licencia permisiva Apache 2.0, pero no hay datos de rendimiento del checkpoint ajustado.

## Limitaciones y advertencias

- El entrenamiento no se ha ejecutado: no existen pesos ajustados ni perdida de evaluacion, por lo que el repositorio no es utilizable para inferencia en su estado actual.
- Sesgos conocidos: no documentados en la model card; el modelo base Qwen3-0.6B puede heredar sesgos de sus datos de preentrenamiento.
- Riesgo de alucinacion: inherente a modelos de 0.6B; no se ha evaluado tras el SFT.
- Limitaciones de contexto: el SFT se realizo con longitud maxima de 1024 tokens, muy inferior al contexto nativo de 32.768 tokens del modelo base, lo que puede degradar el rendimiento en secuencias largas si se usa el checkpoint ajustado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-0.6B tiene su propia licencia Apache 2.0 que debe respetarse.
- Caveat para produccion: el repositorio es un artefacto de prueba de infraestructura (validacion de argumentos de TRL) y no debe desplegarse en produccion sin ejecutar el entrenamiento completo y evaluar los resultados.
- Idiomas soportados no documentados en la model card; el modelo base Qwen3 es multilingue pero no se especifica el conjunto de idiomas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ml-intern-internal/ml-eval-stale-trainer-args-35b7f2-r0
- Modelo base Qwen/Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset trl-lib/Capybara: https://huggingface.co/datasets/trl-lib/Capybara
- Logging de entrenamiento (Trackio): https://huggingface.co/spaces/GuillaumeSalouHF/qwen3-capybara-sft-trackio
- Badge ML Intern: https://hf.co/chat?mode=ml-intern
