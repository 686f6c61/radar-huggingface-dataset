# hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-001

## Resumen

Checkpoint de ajuste fino (fine-tuning) del modelo Qwen3-4B-Instruct-2507, publicado por el usuario hyu-nlp-eva5 en el Hub de Hugging Face el 28 de diciembre de 2026. Se trata de un experimento de ajuste con veRL sobre la variante densa de 4B de la familia Qwen3, orientado al dominio médico mediante un esquema denominado en el nombre del repositorio como "rar-medicine_online" con "rubrics" (rúbricas), en la ejecución `phase1-online-rubrics-medicine-full-dense-20260919-seed11` y en el paso de entrenamiento 1 (s11, step-001).

El modelo conserva la arquitectura y el tamaño del base: un transformer denso de 4.022.468.096 parámetros, con los pesos en BF16 y en formato safetensors, listo para inferencia con `transformers` y compatible con text-generation-inference y endpoints. El repositorio incluye además una carpeta `original_checkpoint/` con los ficheros nativos de veRL (solo parámetros del modelo).

Su relevancia ahora es limitada y de carácter experimental: se publica bajo licencia Apache 2.0, pero el autor indica explícitamente "research use only", no hay descargas ni likes, no se documentan idiomas ni resultados de evaluación, y el propietario lo describe como un checkpoint intermedio (paso 1) de una fase de entrenamiento. Es útil para reproducir o auditar un experimento concreto de ajuste con rúbricas en medicina, no como un modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), sin especificar detalles capa a capa |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen3-4B-Instruct-2507, no confirmada en la ficha) |
| Tipos de cuantizacion | No disponible; el checkpoint se distribuye en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (el autor anade la restriccion "research use only") |
| Formato de pesos | safetensors (carpeta raiz en BF16) + checkpoint original veRL en `original_checkpoint/` |

Otros datos del Hub: pipeline `text-generation`, etiquetas `conversational`, `text-generation-inference`, `endpoints_compatible`, biblioteca `transformers`, tamano del repositorio 25,7 GB.

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4.000 millones de parametros en BF16. Sobre esa base se ha aplicado un ajuste fino con veRL (framework de refuerzo para modelos de lenguaje) dentro del experimento `phase1-online-rubrics-medicine-full-dense-20260919-seed11`, cuyo nombre sugiere el uso de rúbricas en linea para la evaluación o recompensa en el dominio médico.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas como RLHF, DPO o GRPO (veRL es compatible con este ultimo, pero no se confirma en la ficha). Tampoco se documentan innovaciones tecnicas adicionales ni cambios en la arquitectura respecto al modelo base. El checkpoint corresponde al paso 1 (`step-001`) de la ejecucion indicada.

## Capacidades

- Generacion de texto conversacional en el dominio general, heredada del base Qwen3-4B-Instruct-2507.
- Ajuste especifico orientado a tareas medicas mediante rubricas, segun el nombre del experimento (sin evaluacion publicada que lo confirme).
- Soporte de conversacion multi-turno (tag `conversational`).
- Compatible con text-generation-inference y endpoints del Hub.
- Tool calling, agentes, razonamiento multi-paso, codigo, matematicas, vision, audio o modo de pensamiento: no disponible en la informacion proporcionada para este checkpoint; el base Qwen3-4B-Instruct-2507 soporta parte de ello, pero no se documenta en esta ficha.
- Capacidades multilingues: no disponibles (el campo `languages` no esta informado).

## Casos de uso

- Reproduccion de experimentos de ajuste con veRL: el repositorio incluye `original_checkpoint/` con los parametros nativos, lo que permite reanudar o auditar el entrenamiento del paso 1 en un entorno de investigacion.
- Investigacion en evaluacion con rubricas en medicina: comparar el comportamiento del checkpoint frente al base Qwen3-4B-Instruct-2507 en tareas de generacion de respuestas medicas evaluadas con rubricas.
- Analisis de deriva de entrenamiento: al ser un checkpoint de paso 1, sirve para estudiar como evoluciona el modelo en fases tempranas de RL frente a checkpoints posteriores de la misma ejecucion.
- Prototipado de asistentes de informacion sanitaria en entorno de laboratorio: gracias al tag `conversational` y a los 4B de parametros, cabe en una GPU consumer para pruebas controladas sin uso clinico.
- Banco de pruebas de cuantizacion: los pesos BF16 en safetensors permiten generar versiones GGUF o cuantizadas para medir la perdida de calidad en tareas medicas.
- Integracion en pipelines de investigacion con `transformers` o text-generation-inference para experimentos comparativos con otros checkpoints de la misma serie (por ejemplo, otras semillas o pasos).
- Validacion de infraestructura de despliegue: el tag `endpoints_compatible` facilita probar el modelo en endpoints gestionados del Hub antes de decidir si se escala el experimento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8 GB solo para pesos (4,02B x 2 bytes), mas KV cache y activaciones; en la practica, entre 10 y 12 GB para secuencias cortas.
- Cuantizacion a 8 bits: unos 4 GB de pesos; a 4 bits: unos 2 a 2,5 GB. No se distribuyen versiones cuantizadas oficiales.
- GPU recomendadas: A100, H100 o L40S para inferencia de servidor; RTX 4090, RTX 4080 o RTX 3090 (24 GB) para uso local sin problemas.
- GPU consumer de 12 a 16 GB (RTX 3060 12 GB, RTX 4070 Ti) pueden ejecutarlo en BF16 con contexto moderado o en cuantizacion de 8/4 bits.
- Opciones de despliegue: `transformers` (libreria declarada), text-generation-inference (tag `text-generation-inference`), y, a partir de los safetensors BF16, conversion a GGUF para llama.cpp/Ollama (no se proporciona GGUF en el repo).
- Latencia y throughput: no disponible. El repositorio pesa 25,7 GB, por lo que el primer arranque requiere descarga considerable.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hyu-nlp-eva5/...qwen3-4b_dense_impl-verl_s11_step-001 (este) | ~4,02B denso | No disponible | Sin benchmarks publicados | Apache 2.0 (uso solo de investigacion segun el autor) | Hub, 0 descargas, safetensors BF16 |
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4B denso | No disponible en esta ficha | Sin datos en esta ficha | Apache 2.0 | Hub oficial, ampliamente descargado |
| Otros checkpoints de la serie hyu-nlp-eva5 | No disponible | No disponible | No disponible | Apache 2.0 | Hub, descargas no disponibles |

No se dispone de datos de benchmarks ni de especificaciones de contexto para este checkpoint ni para los modelos comparados en la informacion proporcionada, por lo que la comparativa queda limitada a parametros, formato y licencia.

## Limitaciones y advertencias

- Checkpoint de paso 1 de una fase de entrenamiento: no es un modelo final y su calidad en tareas medicas no esta evaluada ni documentada.
- El autor indica "research use only" pese a la licencia Apache 2.0; conviene respetar esa restriccion en entornos clinicos o de produccion.
- Riesgo de alucinacion elevado en contenido medico: no hay evaluacion publicada de seguridad ni de exactitud clinica.
- No se declaran idiomas soportados ni longitud de contexto en la ficha; no debe asumirse nada fuera de lo heredado del base.
- Sesgos conocidos: no documentados, pero los modelos de 4B ajustados con refuerzo en un dominio pueden presentar sobreajuste al formato de las rubricas de entrenamiento.
- Tamano del repositorio de 25,7 GB: incluye pesos duplicados (root BF16 + checkpoint veRL), lo que penaliza el almacenamiento y la descarga.
- 0 descargas y 0 likes: sin evidencia de uso comunitario ni validacion externa.
- Uso medico: cualquier aplicacion real requiere evaluacion clinica independiente y cumplimiento normativo (MDR, RGPD y legislacion sanitaria aplicable).

## Enlaces

- Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-001
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Perfil del autor: https://huggingface.co/hyu-nlp-eva5
- Framework veRL: no disponible en la informacion proporcionada
