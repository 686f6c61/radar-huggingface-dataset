# longstnguyen/step-dpo-logic-lora

## Resumen
step-dpo-logic-lora es una coleccion de adaptadores LoRA publicados por el usuario longstnguyen sobre dos modelos base de Qwen (Qwen2.5-7B-Instruct y Qwen3-8B), orientados a aprendizaje de preferencias a nivel de paso en razonamiento logico deductivo. El proyecto parte del conjunto de datos ProofWriter y entrena pares de preferencia (chosen/rejected) con objetivos como DPO, Step-DPO, IPO, SimPO, LDDPO y SCDPO, ademas de controles y conjuntos de pares derivados.

Se trata de material de investigacion en curso, no de un asistente generalista. Cada adaptador emplea LoRA con rango 16 y alpha 32, y se distribuye como subcarpetas por modelo base y conjunto de entrenamiento (`<modelo>/<training set>lr1_s<semilla>`), con el fichero `train_args.json` incluido. Aunque la licencia declarada es Apache-2.0, el comportamiento esperado esta restringido a un formato de salida concreto (pasos numerados con fuentes citadas) y a un dominio estrecho de inferencia logica.

Su relevancia radica en el metodo: comparar objetivos de preferencia centrados en pasos intermedios frente a solucion completa, lo que permite estudiar si penalizar o premiar cadenas de razonamiento concretas mejora la deduccion sin reentrenar el modelo base completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformers Qwen2.5-7B-Instruct y Qwen3-8B |
| Parametros totales | Todos los del modelo base (7B y 8B); adaptador de rango 16 y alpha 32 con parametros intermedios no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponibles (los adaptadores PEFT en bfloat16 requieren el modelo base aparte) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | Adaptadores LoRA (PEFT) compatibles con safetensors; no son pesos completos |

## Arquitectura y entrenamiento
Los adaptadores se aplican a modelos Qwen densos basados en transformer (Qwen2.5-7B-Instruct con revision fijada `a09a35458c702b33eeacc393d103063234e8bc28` y Qwen3-8B). La capa de adaptacion es LoRA con rango 16 y alpha 32. No se detallan el numero de tokens de entrenamiento ni la composicion completa del dataset, pero la fuente declarada es ProofWriter, centrado en deduccion logica.

El entrenamiento organiza pares de preferencia en varias familias: soluciones completas (Outcome, A3, A3186), pares por paso estilo Step-DPO (StepDPO, CqStep, CqLStep, CqUsed, CqNoCopy, Mcopy, Minfer, etc.) y otros objetivos o controles (StepIPO, StepSimPO, StepDPOP, StepLDDPO, SCDPO, StepStrict, StepRand, Nd..., All...). El prefijo `lr1` corresponde a learning rate 1e-5 y `s<seed>` a la semilla. No se indica uso de RLHF adicional; el metodo se apoya en optimizacion de preferencias por pares.

## Capacidades
- Razonamiento deductivo sobre preguntas logicas del tipo ProofWriter.
- Produccion de cadenas de razonamiento con pasos numerados y citas a fuentes o premisas.
- Tareas de clasificacion o verificacion de validez de pasos, segun el conjunto usado.
- Evaluacion comparativa de objetivos (DPO, IPO, SimPO, LDDPO, SCDPO) y controles.
- No se documenta soporte de tool calling, agentes, vision, audio ni multilingue.
- No se documenta modo de razonamiento extendido ni etiquetas think.

## Casos de uso
- Investigacion sobre optimizacion de preferencias: usar los distintos adaptadores (StepDPO, StepIPO, StepSimPO, etc.) como ablations para medir su efecto sobre la validez de los pasos en ProofWriter.
- Analisis de fidelidad de pasos: los conjuntos CqUsed y CqNoCopy permiten estudiar si el modelo aprende a citar premisas realmente utiles en la conclusion.
- Evaluacion de short-circuits: los pares Mcopy y Minfer (copiar frente a inferir) permiten medir si el modelo tiende a copiar premisas en lugar de derivar conclusiones.
- Reproducibilidad de experimentos academicos: cargar una subcarpeta concreta y su `train_args.json` para reejecutar o comparar configuraciones con semilla fija.
- Filtrado de cadenas de razonamiento generadas: usar el adaptador como referencia de preferencia para seleccionar entre soluciones candidatas en pipelines de datos sinteticos.
- Estudio de control de hiperparametros: los conjuntos StepStrict, StepRand y los prefijos Nd... y All... sirven para analisis de robustez y sensibilidad del aprendizaje por pasos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible en la informacion; depende del modelo base (7B y 8B) y de su cuantizacion.
- En bfloat16 de referencia, un modelo de 7B ocupa aproximadamente 14 GB para pesos y un 8B aproximadamente 16 GB, mas la memoria para kv cache al margen no documentado.
- GPU recomendadas: el autor no especifica; como aproximacion, A100 40 GB, H100 o similares para precision completa, y consumer de 24 GB (RTX 4090) si se cuantiza el base.
- Cabe en consumer GPU solo aplicando cuantizacion del modelo base; no confirmado por el autor.
- Opciones de despliegue: peft + transformers segun el ejemplo de la model card; para vLLM, llama.cpp u Ollama no se documenta conversor compatible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| step-dpo-logic-lora (este) | LoRA sobre 7B/8B | no disponible | Apache-2.0 | Hugging Face (repo publico) | Adaptadores de investigacion, multiples subcarpetas |
| Qwen2.5-7B-Instruct (base) | 7B | no disponible | Apache-2.0 | Hugging Face | Modelo base sin adaptacion especifica ProofWriter |
| Qwen3-8B (base) | 8B | no disponible | no disponible | Hugging Face | Modelo base sin adaptacion especifica ProofWriter |
| Modelos de deduccion ProofWriter | no disponible | no disponible | no disponible | no disponible | No se dispone de referencias comparables en la informacion |

## Limitaciones y advertencias
- Material de investigacion en curso: el autor indica explicitamente que no son asistentes generales.
- Entrenados para un unico formato de salida (pasos numerados con citas) y un dominio muy estrecho.
- Riesgo de degradacion en tareas generales, tool calling o conversacion al aplicar el adaptador.
- No se documentan sesgos; el dominio ProofWriter puede introducir sesgos de vocabulario o estructura.
- Riesgo de alucinacion y de citas erroneas en las cadenas generadas; no hay evaluacion publicada.
- No se indican idiomas soportados; probablemente orientado al ingles del dataset original, sin confirmar.
- La licencia Apache-2.0 declarada aplica al repositorio, pero conviene verificar la licencia de los modelos base por separado en produccion.
- La revision de Qwen2.5-7B-Instruct esta fijada a un commit concreto; conviene respetarla para reproducir el comportamiento.
- Advertencia adicional: el autor menciona etiquetas think en la model card; aqui se omite su literalidad y solo se referencia el concepto.

## Enlaces
- Hugging Face: https://huggingface.co/longstnguyen/step-dpo-logic-lora
- Modelo base Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
