# hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-022

## Resumen

Este repositorio contiene un checkpoint afinado de Qwen3-4B-Instruct-2507, un modelo denso de 4.022 millones de parametros (4,02 B) desarrollado por el equipo hyu-nlp-eva5 dentro del proyecto RaR-Medicine. El identificador del repositorio (`20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-022`) indica que se trata del paso 22 de un entrenamiento realizado con veRL sobre un dataset de rubricas online aplicado al dominio de medicina, en la ejecucion `phase1-online-rubrics-medicine-full-dense-20260919-seed11`.

El modelo resuelve tareas de generacion de texto y conversacion en el ambito medico, partiendo de la base instructiva de Qwen3-4B-Instruct-2507. Su relevancia es limitada: se trata de un checkpoint intermedio de investigacion (paso 22), sin descargas ni likes en el momento de la consulta, publicado bajo licencia Apache 2.0 y con los pesos en formato safetensors y BF16.

La informacion disponible es escasa: no se han publicado datos de entrenamiento, benchmarks ni idiomas soportados en la model card, por lo que las secciones correspondientes recurren a la base Qwen3-4B-Instruct-2507 cuando es pertinente o indican "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) |
| Parametros totales | 4.022.468.096 (4,02 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); checkpoint original veRL en `original_checkpoint/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer denso de 4,02 B de parametros, y ha sido ajustado mediante un pipeline de veRL (framework de reinforcement learning para LLMs). El identificador del run indica que el entrenamiento utiliza rubricas online ("online rubrics") aplicadas al dominio de medicina, con semilla 11 y un checkpoint guardado en el paso 22. No se detallan en la model card el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o RL con recompensas basadas en rubricas, mas alla de lo que sugiere el nombre del proyecto.

El repositorio raiz contiene un modelo en BF16 listo para inferencia, y la carpeta `original_checkpoint/` conserva los ficheros originales de veRL (solo parametros del modelo). El tamano del repositorio es de 25,7 GB, coherente con almacenar el modelo en BF16 junto con copias adicionales del checkpoint. No se indica ninguna innovacion tecnica especifica (atencion lineal, decodificacion especulativa, modo pensamiento) en la informacion disponible, aunque el modelo base Qwen3-4B-Instruct-2507 emplea etiquetas think en su formato conversacional.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y respuesta en dominio medico, segun el dataset de rubricas del run de entrenamiento.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (el modelo base Qwen3-4B-Instruct-2507 lo soporta, pero no se documenta en esta model card).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo pensamiento con etiquetas think): no disponible en la informacion proporcionada; el modelo base Qwen3-4B-Instruct-2507 incorpora etiquetas think.

## Casos de uso

- Investigacion academica sobre RL con rubricas en medicina: el checkpoint permite reproducir y analizar el efecto del entrenamiento en el paso 22 frente al modelo base, comparando respuestas antes y despues del ajuste con veRL.
- Evaluacion comparativa de checkpoints intermedios: util para trazar la curva de aprendizaje del run `phase1-online-rubrics-medicine-full-dense-20260919-seed11` y estudiar como evoluciona la calidad de las respuestas a lo largo de los pasos.
- Generacion de borradores de respuestas a preguntas clinicas en un entorno controlado de investigacion: el modelo puede producir explicaciones sobre conceptos medicos y estructurar respuestas en formato conversacional.
- Prototipado de asistentes medicos para fines de investigacion: al ser un modelo de 4,02 B en BF16, puede desplegarse en una unica GPU para pruebas de concepto de chatbots clinicos.
- Sintesis de datos sinteticos en dominio medico: el checkpoint puede usarse para generar pares pregunta-respuesta que alimenten otros pipelines de entrenamiento o evaluacion.
- Analisis de sesgos en modelos medicos: al disponer de un checkpoint afinado frente al base, se pueden comparar distribuciones de respuesta y detectar sesgos introducidos por el dataset de rubricas.
- Experimentos de reassurance o ajuste fino posterior: el formato safetensors y BF16 facilita continuar el entrenamiento con transformers o veRL sin conversion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 8-9 GB para los pesos (4,02 B x 2 bytes), mas el overhead de activaciones y cache KV (dependiente de la longitud de contexto, no disponible).
- VRAM estimada en cuantizacion 8 bits: aproximadamente 4-5 GB; en 4 bits, aproximadamente 2,5-3 GB (estimaciones basadas en el tamano del modelo; no se distribuyen pesos cuantizados en el repositorio).
- GPU recomendadas: una unica GPU con 16 GB o mas (RTX 4090, A10, L4, A100, H100) para inferencia en BF16 sin cuantizar.
- GPU de consumo: cabe en RTX 4090 / RTX 3090 en BF16 y en tarjetas de 8-12 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; llama.cpp, Ollama o vLLM no se documentan pero son habitualmente compatibles con arquitecturas Qwen3 previa conversion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-022 | 4,02 B | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (checkpoint de investigacion) |
| Qwen/Qwen3-4B-Instruct-2507 | 4,02 B | No disponible en esta ficha | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| hyu-nlp-eva5 (otros checkpoints del mismo run) | 4,02 B | No disponible | Sin benchmarks publicados | Apache 2.0 | No verificado en la informacion disponible |

No se dispone de datos suficientes para comparar con alternativas de otros desarrolladores (por ejemplo, modelos medicos de 3-4 B); no disponible.

## Limitaciones y advertencias

- Checkpoint intermedio (paso 22) de un run de investigacion: no es un modelo final ni esta validado para uso clinico.
- La model card indica explicitamente "Research use only", por lo que no se recomienda su uso en produccion ni en aplicaciones medicas reales, a pesar de la licencia Apache 2.0.
- Sesgos conocidos: no disponibles en la informacion proporcionada; el ajuste sobre rubricas medicas puede introducir sesgos especificos del dataset.
- Riesgo de alucinacion: no evaluado; en dominio medico, cualquier respuesta debe ser revisada por profesionales.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial del codigo y pesos, pero la propia model card restringe el uso a investigacion; para uso comercial conviene consultar con el autor.
- Ausencia de benchmarks y de tarjeta detallada dificulta evaluar la calidad frente al modelo base.
- El repositorio ocupa 25,7 GB porque incluye el checkpoint original de veRL ademas del modelo de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-022
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Perfil del autor: https://huggingface.co/hyu-nlp-eva5
- veRL (framework de entrenamiento): https://github.com/volcengine/verl
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
