# karthiksing05/art-of-war-gemma-4-e4b-persona-grpo

## Resumen

`karthiksing05/art-of-war-gemma-4-e4b-persona-grpo` es un adaptador LoRA entrenado mediante GRPO (Group Relative Policy Optimization) sobre el modelo base `google/gemma-4-E4B-it`. Lo publica el usuario karthiksing05 como checkpoint de investigación con el objetivo de generar consejos prácticos para decisiones cotidianas con el estilo de *El arte de la guerra*. El repositorio contiene únicamente los pesos del adaptador (formato PEFT/safetensors, ~0,1 GB), no el modelo base completo, por lo que su uso exige cargar Gemma 4 E4B IT y aplicar el adaptador.

El entrenamiento combina varias fases: un ajuste supervisado inicial, una primera ronda de GRPO generativo, dos épocas de transferencia supervisada entre dominios y una segunda ronda de GRPO. Cada ronda de GRPO muestreó cuatro respuestas sin restricciones por pregunta sobre 192 preguntas, con evaluaciones generadas por Gemma 4 31B; el estudiante aprendió solo las respuestas finales. El checkpoint en la raíz del repositorio corresponde a la segunda ronda de GRPO a intensidad de entrenamiento, con la validación final de los ajustes de despliegue todavía en curso.

Es relevante como ejemplo de pipeline de alineación multi-fase sobre modelos pequeños: muestra cómo un adaptador de bajo coste puede especializarse en una persona o estilo concreto usando recompensas generadas por un modelo mayor, manteniendo el modelo base intacto y reutilizable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Gemma 4 E4B IT (PEFT) |
| Parametros totales | No disponibles (adaptador de ~0,1 GB; el modelo base no se incluye en el repo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada de `google/gemma-4-E4B-it`, no especificada en la ficha) |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; puede combinarse con cuantizaciones del modelo base, pero no se documentan) |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); el modelo base en formato propio de Gemma |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre `google/gemma-4-E4B-it`. La secuencia de entrenamiento documentada arranca con una época supervisada seleccionada (el adaptador SFT original está publicado aparte), seguida de una primera ronda de GRPO generativo, dos épocas de ajuste supervisado de transferencia entre dominios y una segunda ronda de GRPO. El dataset empleado es `karthiksing05/art-of-war-persona`.

En cada ronda de GRPO se generaron cuatro respuestas sin restricciones por pregunta para 192 preguntas y las recompensas o juicios se obtuvieron con Gemma 4 31B; el modelo estudiante aprendió únicamente las respuestas finales, no las etiquetas de razonamiento. Cada adaptador en `checkpoints` es una actualización completa respecto a Gemma 4 E4B IT, es decir, no son incrementos acumulativos sobre el adaptador previo.

## Capacidades

- Generación de texto en inglés con una persona estilizada inspirada en *El arte de la guerra*.
- Consejo para decisiones cotidianas reformulado en aforismos o máximas estratégicas.
- Respuestas de un solo turno o multi-turno (la evaluación se hizo por pregunta con respuestas independientes).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito.
- Multilingüe: solo inglés.
- Capacidades especiales: ajuste por RL con GRPO generativo y evaluación con modelo juez; no se documentan modos de visión, audio ni etiquetas think.

## Casos de uso

- Generación de máximas y aforismos estratégicos para contenido editorial o divulgación: el adaptador reformula consejos cotidianos con el registro de *El arte de la guerra*.
- Prototipado de personas conversacionales en asistentes de coaching o mentoría: uso como capa estilística sobre Gemma 4 E4B IT para dar un tono consistente.
- Experimentos de investigación en alineación con RL: sirve como referencia reproducible de un pipeline SFT + GRPO con juez de mayor tamaño.
- Evaluación comparativa de métodos de ajuste: al convivir con el adaptador SFT original (`art-of-war-gemma-4-e4b-persona-sft`), permite medir el efecto incremental de GRPO frente a SFT.
- Demos públicas en Hugging Face Spaces: el autor enlaza un Space (`ask-the-strategist`) que sirve el checkpoint desplegado.
- Educación sobre técnicas PEFT/GRPO: el repositorio, con 0,1 GB, cabe en recursos modestos para enseñar carga de adaptadores LoRA y el protocolo de entrenamiento documentado.
- Generación creativa de variaciones sobre una obra de dominio público: útil para ejercicios literarios o de escritura asistida con ese registro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no aporta métricas numéricas de MMLU, HumanEval, GSM8K ni de evaluación de persona; solo describe la metodología de entrenamiento y advierte de que el modelo puede inventar aforismos o errar el objetivo.

## Requisitos de hardware

- VRAM estimada para el adaptador: ~0,1 GB de pesos en el repositorio; la VRAM efectiva depende de cargar `google/gemma-4-E4B-it` y del contexto empleado.
- GPU recomendadas: no disponible. Con un modelo base E4B, es plausible ejecutarlo en GPUs de consumo, pero la ficha no especifica requisitos concretos.
- Cabida en GPU de consumo: no disponible de forma explícita; el tamaño del base (E4B) y del adaptador (0,1 GB) sugiere viabilidad en GPUs de consumo modernas, sin datos aportados por el autor.
- Opciones de despliegue: PEFT (librería declarada), lo que permite combinarlo con frameworks de inferencia que soporten Gemma 4 y adaptadores LoRA. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Base | Metodo | Idiomas | Licencia | Datos de rendimiento |
|---|---|---|---|---|---|
| art-of-war-gemma-4-e4b-persona-grpo | google/gemma-4-E4B-it | LoRA + SFT + GRPO + transferencia | en | no disponible | no disponible |
| art-of-war-gemma-4-e4b-persona-sft | google/gemma-4-E4B-it | LoRA + SFT | en | no disponible | no disponible |
| google/gemma-4-E4B-it | - | Modelo base | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha |

No se dispone de otros modelos comparables documentados en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte de que el modelo puede inventar aforismos o fallar el objetivo; sus salidas no deben atribuirse a Sun Tzu.
- No debe usarse para decisiones de alto riesgo (financieras, médicas, legales, de seguridad).
- Solo soporta inglés.
- Es un checkpoint de investigación: la validación final de los ajustes de despliegue está en curso y la versión desplegada en el Space puede diferir del checkpoint raíz.
- Licencia no especificada en la información disponible; conviene verificar la licencia del modelo base antes de uso comercial.
- Riesgo de sesgo y de alucinación no cuantificado; el juez de las recompensas es un modelo (Gemma 4 31B), lo que puede introducir sesgos del evaluador en el comportamiento final.
- El adaptador requiere el modelo base; no es un modelo autónomo.

## Enlaces

- Hugging Face: https://huggingface.co/karthiksing05/art-of-war-gemma-4-e4b-persona-grpo
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Adaptador SFT original: https://huggingface.co/karthiksing05/art-of-war-gemma-4-e4b-persona-sft
- Dataset: https://huggingface.co/datasets/karthiksing05/art-of-war-persona
- Protocolo de entrenamiento: https://huggingface.co/datasets/karthiksing05/art-of-war-persona/blob/main/suite/README.md
- Space en vivo: https://huggingface.co/spaces/karthiksing05/ask-the-strategist
- Fichero de edición del Space: https://huggingface.co/spaces/karthiksing05/ask-the-strategist/blob/main/edition.json
- Notebook Colab: `demo.ipynb` (relativo dentro del repositorio del modelo)
