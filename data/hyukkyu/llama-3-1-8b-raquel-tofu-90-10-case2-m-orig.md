# Hyukkyu/Llama-3.1-8B-RAQUEL-TOFU-90-10-Case2-M-orig

## Resumen

Llama-3.1-8B-RAQUEL-TOFU-90-10-Case2-M-orig es un checkpoint de investigacion derivado de meta-llama/Llama-3.1-8B, publicado por el usuario Hyukkyu en Hugging Face. No es un modelo de proposito general ni un lanzamiento de producto: es el resultado concreto de un experimento de *machine unlearning* (desaprendizaje automatico) en el marco del metodo RAQUEL aplicado al dataset TOFU, con una particion de datos de tipo 90:10 en el escenario denominado "Case 2".

El modelo parte de la arquitectura Llama 3.1 de 8.030.261.248 parametros (8B densos, transformer decoder-only) y se distribuye como un merge exacto en BF16 con semilla 0. El entrenamiento empleo las preguntas de olvido (*forget*) y retencion (*retain*) de TOFU, ademas de preguntas de entrenamiento RAQUEL afectadas y no afectadas. Su interes es, por tanto, metodologico: sirve para reproducir y auditar resultados de desaprendizaje sobre un modelo base ampliamente conocido.

La relevancia practica es acotada. Con 10 descargas y 0 likes en el momento de la consulta, se trata de un artefacto de investigacion mas que de un modelo desplegable en produccion. La model card es extremadamente escueta y no documenta hiperparametros, metricas ni evaluaciones, por lo que cualquier uso requiere validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), densa |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card (el modelo base Llama 3.1 soporta 128.000 tokens, pero el autor no lo confirma para este checkpoint) |
| Tipos de cuantizacion | no disponible (el repo contiene pesos safetensors en BF16; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | en (segun la model card; el modelo base es multilingue, pero el autor declara solo ingles) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (merge exacto en BF16) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B: un transformer decoder-only denso con atencion por grupos (GQA), activaciones SwiGLU, normalizacion RMSNorm y codificacion posicional RoPE. El checkpoint no introduce modificaciones estructurales; es un ajuste fino del modelo base seguido de un merge.

El proceso de entrenamiento descrito es un barrido de desaprendizaje RAQUEL sobre TOFU con particion 90:10 en el "Case 2", usando las preguntas de olvido y retencion de TOFU junto con preguntas de entrenamiento RAQUEL afectadas y no afectadas. El resultado se publica como merge exacto con semilla 0 en BF16. La model card no especifica el numero de tokens de entrenamiento, la composicion exacta del dataset, la tasa de aprendizaje, el numero de pasos ni si hubo etapas de RLHF o DPO. Tampoco detalla la innovacion concreta del metodo RAQUEL mas alla de su aplicacion al benchmark TOFU.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Llama 3.1 8B.
- Razonamiento y respuesta a preguntas de dominio general, en la medida en que el ajuste de desaprendizaje no las haya degradado (no documentado).
- Capacidad de *tool calling* y *function calling*: no documentada para este checkpoint; el modelo base la soporta, pero el ajuste puede haberla alterado.
- Uso en agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: la model card declara unicamente ingles, aunque el modelo base es multilingue.
- Capacidad especial: el proposito declarado es el desaprendizaje de hechos compartidos del dataset TOFU; no se documentan modos de razonamiento extendido, vision ni audio.

## Casos de uso

- Investigacion en machine unlearning: reproducir el barrido RAQUEL TOFU 90:10 Case 2 con semilla 0 y comparar el checkpoint con otras semillas o configuraciones del mismo estudio.
- Auditoria de privacidad: evaluar si el modelo retiene o ha olvidado hechos concretos del split *forget* de TOFU mediante pruebas de extraccion y comparacion con el modelo base.
- Analisis de degradacion: medir la perdida de capacidad general (perplejidad, tareas de conocimiento) tras el desaprendizaje frente a meta-llama/Llama-3.1-8B.
- Linea base en experimentos de unlearning: usar este checkpoint como referencia fija al comparar metodos alternativos (gradient ascent, NPO, RMU) sobre el mismo modelo base.
- Estudio de merges: analizar el efecto de un merge exacto en BF16 frente a la aplicacion directa de deltas de adaptadores en terminos de fidelidad numerica.
- Docencia y formacion: ilustrar en un curso o seminario el flujo completo de un experimento de desaprendizaje sobre un modelo de 8B con licencia Llama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de TOFU (por ejemplo, *forget quality* o *retain quality*), ni resultados de MMLU, HumanEval o GSM8K, ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16 GB solo para pesos, mas cache KV; en la practica, 18-20 GB para contextos cortos.
- VRAM estimada en FP8 o cuantizacion de 8 bits: en torno a 8-9 GB de pesos.
- VRAM estimada en cuantizacion de 4 bits (si se generara): en torno a 5-6 GB de pesos.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para BF16 con contexto largo; RTX 4090 (24 GB) suficiente para BF16 con contexto moderado.
- GPU de consumo: cabe en RTX 4090 y, con cuantizacion, en RTX 3090, RTX 4080 y GPUs de 12-16 GB.
- Opciones de despliegue: transformers (formato nativo del repo), vLLM y TGI (etiqueta text-generation-inference y endpoints_compatible); llama.cpp u Ollama requeririan convertir los pesos a GGUF, conversion no publicada por el autor.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-RAQUEL-TOFU-90-10-Case2-M-orig | 8,03B | no disponible (base: 128k) | Checkpoint de desaprendizaje (TOFU/RAQUEL) | llama3.1 | Hugging Face, 10 descargas |
| meta-llama/Llama-3.1-8B | 8,03B | 128k | Modelo base de proposito general | llama3.1 | Hugging Face, ampliamente usado |
| meta-llama/Llama-3.1-8B-Instruct | 8,03B | 128k | Modelo base ajustado para instrucciones | llama3.1 | Hugging Face, ampliamente usado |
| Otros checkpoints TOFU de la comunidad | variable | variable | Desaprendizaje sobre TOFU | variable | Hugging Face, disponibilidad dispersa |

La comparacion relevante es contra el propio modelo base: este checkpoint deberia diferir de meta-llama/Llama-3.1-8B unicamente en los efectos del ajuste de desaprendizaje, algo que el autor no cuantifica. No se dispone de datos para comparar rendimiento con alternativas.

## Limitaciones y advertencias

- Ausencia total de evaluacion: no hay metricas de olvido, retencion ni capacidad general, por lo que no puede afirmarse que el desaprendizaje haya sido efectivo ni que el modelo siga siendo util.
- Riesgo de degradacion: el ajuste fino sobre TOFU puede haber deteriorado el conocimiento general, el multilingueismo o la calidad de generacion; no documentado.
- Riesgo de alucinacion: inherente a los modelos Llama 3.1; el ajuste no lo mitiga y podria agravarlo.
- Sesgos: no evaluados en este checkpoint; hereda los del modelo base y los del dataset TOFU, que contiene pares pregunta-respuesta sobre personas ficticias.
- Idioma: la model card declara solo ingles, pese a que el modelo base es multilingue.
- Licencia: Llama 3.1 Community License; el uso comercial esta sujeto al acuerdo, la atribucion ("Built with Llama") y la politica de uso aceptable de Meta. Verificar obligaciones antes de cualquier despliegue.
- Reproducibilidad: se publica una unica semilla (0); no hay garantia de que los resultados se generalicen a otras ejecuciones.
- Madurez: 10 descargas y 0 likes; sin mantenimiento ni soporte documentado. No apto para produccion sin validacion exhaustiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hyukkyu/Llama-3.1-8B-RAQUEL-TOFU-90-10-Case2-M-orig
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/license/
- No se han encontrado en la informacion disponible enlaces a papers, blogs, repositorios o demos adicionales del autor.
