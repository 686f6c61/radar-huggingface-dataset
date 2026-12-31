# Delta-OPD/Delta-OPD-polaris-7b-plus-polaris-4b-to-qwen3-4b-adaptive-kl

## Resumen

Delta-OPD-polaris-7b-plus-polaris-4b-to-qwen3-4b-adaptive-kl es un modelo de lenguaje de 4.411 millones de parametros derivado de Qwen/Qwen3-4B mediante destilacion on-policy con regularizacion KL adaptativa (metodo Delta-OPD). Lo publica el usuario Delta-OPD en Hugging Face y forma parte de un experimento de destilacion de conocimiento en el que el estudiante Qwen3-4B se entrena usando dos profesores: Polaris-7B (con DeepSeek-R1-Distill-Qwen-7B como referencia) y Polaris-4B (con Qwen3-4B como referencia).

El modelo esta orientado a razonamiento matematico y generacion de texto conversacional en ingles y chino. Su relevancia radica en que muestra un caso concreto de destilacion multi-profesor con ajuste dinamico del coeficiente KL (de 2.5 a 0.5 segun la recompensa ponderada por token) y seleccion de checkpoint mediante validacion en AIME24 y AIME25, alcanzando un 71,61 % de precision media en esas pruebas con el checkpoint global_step_60.

La arquitectura subyacente es la de Qwen3-4B (transformer denso), con 4.411.424.256 parametros totales, licencia Apache 2.0 y pesos en formato safetensors BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3-4B) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16 safetensors) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B como estudiante y se entrena mediante destilacion on-policy Delta-OPD con regularizacion KL adaptativa frente al estudiante inicial congelado. El coeficiente KL comienza en 2.5 y se actualiza una vez por paso global: se multiplica por 0.99 cuando la recompensa media ponderada por token (`delta_opd/weighted_reward_token_mean`) es negativa y por 1.01 cuando es positiva, con recorte al intervalo [0.5, 2.5].

El entrenamiento se realizo en 8 GPU durante 300 pasos, con 128 prompts por paso y 4 respuestas por prompt, longitud maxima de respuesta de 2.048 tokens y AdamW con tasa de aprendizaje 1e-6. Los profesores son Polaris-7B (referencia DeepSeek-R1-Distill-Qwen-7B) y Polaris-4B (referencia Qwen3-4B). El checkpoint exportado es `global_step_60`, convertido de FSDP a BF16 en formato Hugging Face mediante `scripts/convert_fsdp_to_hf.sh`.

La seleccion de checkpoint se hizo con validacion durante el entrenamiento en los pasos 30, 60, ..., 300, usando como puntuacion la media equiponderada de la precision en AIME24 y AIME25 (`mean@32`, 30 preguntas por conjunto y 32 muestras por pregunta). No se usaron conjuntos de test reservados para la seleccion.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento matematico de competicion, avalado por los resultados en AIME24 y AIME25.
- Razonamiento multi-paso orientado a problemas de matematicas (etiquetas think heredadas de Qwen3, segun la model card).
- Generacion de codigo y matematicas en general: no se documentan capacidades especificas fuera del ambito matematico, pero al derivar de Qwen3-4B conserva las capacidades base del modelo.
- Formato de chat compatible con `apply_chat_template` de transformers y con text-generation-inference (tags `text-generation-inference` y `endpoints_compatible`).
- No se documenta soporte explicito de tool calling, function calling ni uso como agente en la informacion proporcionada.

## Casos de uso

- Resolucion de problemas matematicos de competicion: el modelo esta ajustado especificamente para razonamiento matematico y muestra un 75,10 % de precision en AIME24 (mean@32) con el checkpoint seleccionado, por lo que es adecuado para tareas de tipo olimpiada o examenes estandarizados.
- Generacion de explicaciones paso a paso en tutoria matematica: el formato de razonamiento con etiquetas think permite mostrar cadenas de razonamiento al estudiante en un asistente educativo en ingles o chino.
- Evaluacion de pipelines de destilacion: sirve como referencia reproducible para investigadores que quieran comparar metodos de destilacion on-policy con KL adaptativa frente a baselines como el propio Qwen3-4B.
- Despliegue ligero en entornos con recursos limitados: con 4,4 mil millones de parametros y pesos BF16 (8,8 GB de repositorio), puede servirse en una unica GPU de 24 GB o en configuraciones cuantizadas en GPUs de consumo.
- Generacion de respuestas conversacionales multilingues (ingles y chino) en aplicaciones de chat, aprovechando la plantilla de chat de Qwen3.
- Investigacion academica sobre regularizacion KL adaptativa: el modelo documenta el coeficiente KL inicial (2.5), su rango ([0.5, 2.5]) y la regla de actualizacion, lo que facilita reproducir y analizar el efecto de la regularizacion.
- Base para fine-tuning posterior en tareas matematicas o de razonamiento en dominios especificos, dada la licencia Apache 2.0.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son los de validacion durante el entrenamiento en AIME24 y AIME25 (mean@32, 30 preguntas por conjunto, 32 muestras por pregunta):

| Checkpoint | AIME24 acc mean@32 | AIME25 acc mean@32 | Media |
|---|---|---|---|
| global_step_60 (seleccionado) | 0.7510 | 0.6813 | 0.7161 |
| global_step_300 | 0.7396 | 0.6500 | 0.6948 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones directas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8,8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 12-16 GB de VRAM.
- GPU recomendadas: A100, H100, L40S o RTX 4090 para BF16; GPUs de consumo como RTX 3090 o RTX 4080 pueden servir con cuantizacion.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) sin cuantizar y en GPUs de 16 GB con cuantizacion (no se documentan formatos de cuantizacion publicados en el repo).
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag `text-generation-inference`), y potencialmente vLLM, llama.cpp u Ollama si se generan pesos GGUF a partir de los safetensors (no se documenta en la model card).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Delta-OPD-polaris-7b-plus-polaris-4b-to-qwen3-4b-adaptive-kl | 4.411 M | No disponible | AIME24 0.7510 / AIME25 0.6813 (mean@32) | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Qwen/Qwen3-4B (modelo base) | 4.411 M | No disponible en esta ficha | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| DeepSeek-R1-Distill-Qwen-7B (referencia del profesor Polaris-7B) | 7 M (aprox., segun nombre) | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |

No se dispone en la informacion proporcionada de datos comparativos adicionales con otros modelos de razonamiento matematico de tamano similar.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al derivar de Qwen3-4B y entrenarse con datos de razonamiento matematico, puede heredar los sesgos del modelo base.
- Riesgo de alucinacion: no se documenta una evaluacion de alucinacion; el modelo esta especializado en matematicas y su comportamiento fuera de ese dominio no esta caracterizado en la informacion disponible.
- Limitaciones de contexto o idioma: solo se declaran ingles y chino; la longitud de contexto no se especifica en la informacion proporcionada, aunque Qwen3-4B soporta ventanas largas (dato no confirmado en esta ficha).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los profesores (Polaris-7B y Polaris-4B) se usaron solo para entrenamiento y no se redistribuyen; sus licencias deben consultarse por separado si se reutilizan sus pesos.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un experimento de investigacion sin validacion de la comunidad; el checkpoint seleccionado (step 60) se eligio con validacion de entrenamiento y no con test reservados, por lo que las cifras de AIME pueden estar optimistamente sesgadas.
- El repositorio no incluye checkpoints de entrenamiento, estados del optimizador, logs ni trayectorias de generacion, lo que limita la reproducibilidad completa del experimento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Delta-OPD/Delta-OPD-polaris-7b-plus-polaris-4b-to-qwen3-4b-adaptive-kl
- Modelo base Qwen/Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Referencia del profesor Polaris-7B (DeepSeek-R1-Distill-Qwen-7B): no se proporciona URL en la informacion disponible; buscar en Hugging Face como DeepSeek-R1-Distill-Qwen-7B
- Referencia del profesor Polaris-4B (Qwen3-4B): https://huggingface.co/Qwen/Qwen3-4B
- No se han encontrado en la busqueda web enlaces relevantes al modelo: los resultados devueltos corresponden a Delta Air Lines y a la letra griega delta, sin relacion con este modelo.
