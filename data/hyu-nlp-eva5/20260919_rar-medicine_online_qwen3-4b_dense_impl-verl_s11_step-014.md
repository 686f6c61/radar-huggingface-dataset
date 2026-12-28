# hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-014

## Resumen

Checkpoint denso de 4.022 millones de parametros (4,02 B) obtenido por ajuste fino supervisado supervisado de tipo instruction tuning sobre Qwen/Qwen3-4B-Instruct-2507 mediante el marco veRL. Lo publica hyu-nlp-eva5, un grupo de investigacion, dentro de la ejecucion `phase1-online-rubrics-medicine-full-dense-20260919-seed11`; se trata del paso 14 (step-014) de una serie de checkpoints intermedios, no de un lanzamiento final de producto.

El modelo esta orientado al dominio de la medicina y a metodologias de evaluacion con rubricas generadas en linea (`online-rubrics`). Su interes practico radica en que permite inspeccionar y reproducir el proceso de ajuste con recompensas por rubrica, y en que se puede ejecutar en GPU de consumo gracias a sus 4 B de parametros en BF16. La informacion publicada no detalla datos de entrenamiento ni idiomas, por lo que los apartados correspondientes se marcan como no disponibles.

La ficha refleja exclusivamente los metadatos del Hub y la model card disponible a 2026-12-28: 0 descargas, 0 likes, repositorio de 25,7 GB y etiqueta de investigacion (`Research use only` en la model card).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia Qwen3 (sin mezcla de expertos) |
| Parametros totales | 4.022.468.096 (4,02 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos de referencia en BF16) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache-2.0 (la model card anade la indicacion "Research use only") |
| Formato de pesos | Safetensors (raiz con modelo BF16) y checkpoints originales de veRL |

## Arquitectura y entrenamiento

Se parte de Qwen/Qwen3-4B-Instruct-2507, un transformer denso de 4 B de parametros con atencion causal y cabezales de generacion autoregresiva estandar. Sobre esa base se ha realizado un ajuste fino denso (todos los parametros actualizados) mediante el framework veRL, en la fase `phase1-online-rubrics-medicine-full-dense-20260919-seed11`, con semilla 11. El nombre del experimento sugiere apostar por senales de recompensa o evaluacion mediante rubricas generadas en linea en el dominio medico.

El repositorio incluye dos artefactos: en la raiz, los pesos consolidados en BF16 listos para inferencia; y una carpeta `original_checkpoint/` con los ficheros nativos de veRL, que contienen unicamente los parametros del modelo (sin estado del optimizador). No se han publicado el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas RLHF o DPO; el checkpoint es el paso 14 de la serie, por lo que representa un estado intermedio del entrenamiento. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal o hibridaciones SSM.

## Capacidades

- Generacion de texto conversacional en un solo turno y en varios turnos, heredada del pipeline `text-generation` y de la etiqueta `conversational`.
- Razonamiento y respuesta a preguntas en el dominio medico-matematico segun el ajuste fino sobre rubricas; el alcance exacto no esta documentado.
- Etiquetas think (modo de razonamiento explicito de la familia Qwen3), no verificadas para este checkpoint.
- Compatibilidad con Text Generation Inference y con `endpoints_compatible`, lo que facilita el despliegue en endpoints del Hub.
- Carga directa con `transformers` (`library_name: transformers`).
- Soporte de tool calling o function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision y audio: no disponibles (etiqueta unicamente de texto).

## Casos de uso

- Reproduccion de estudios sobre rubricas en linea: el checkpoint permite replicar el paso 14 del entrenamiento con veRL y medir el efecto de las recompensas por rubrica antes de continuar la serie.
- Evaluacion de modelos medicos en desarrollo: sirve como modelo de referencia de 4 B para comparar escalado o algoritmos de ajuste con rubricas frente al Qwen3 base.
- Despliegue en laboratorio con GPU de consumo: los pesos BF16 de 4 B caben en una RTX 4090 o una RTX 3090 y permiten inferencia local para prototipos clinicos exploratorios, siempre con revision humana.
- Generacion de borradores de contenido medico explicativo: util para producir primer borrador de textos administrativos o educativos que luego valida un profesional.
- Investigacion sobre evaluacion automatica: usar el modelo como anotador o generador de preguntas tipo examen medico que despues se puntuan con rubricas.
- Servicio de demo via endpoint compatible: su compatibilidad con TGI y Endpoints permite montar una demo interna con `curl` o cliente OpenAI para revisar la calidad del checkpoint tras cada paso.
- Integracion en pipelines de evaluacion comparativa: con cuantizacion a 8 o 4 bits (no publicada, pero aplicable a familias Qwen3) puede ejecutarse junto a otros modelos en GPU unica para tablas comparativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia en BF16: aproximadamente 8 GB de pesos, mas el espacio de contexto y buffers, en torno a 9-12 GB segun longitud de secuencia.
- VRAM en cuantizacion no publicada: de forma estimativa 4-5,5 GB en int8 y 2,5-3,5 GB en 4 bits, aunque el repositorio no incluye variantes GGUF.
- GPU recomendadas para BF16: A100, H100, L40S o A10G para produccion; RTX 4090, RTX 3090 o RTX 4080 para uso individual.
- GPU de consumo: cabe con holgura en 24 GB y, en cuantizacion 4 bits, es viable en GPU de 8 GB; no se recomienda CPU para latencia interactiva sin LLM runtime optimizado.
- Opciones de despliegue: `transformers` con `device_map`, Text Generation Inference (etiqueta TGI) y Endpoints compatibles; vLLM y llama.cpp no se han documentado en la informacion.
- Latencia y throughput: no disponibles. Como referencia no documentada, el peso de 4 B es pequeno, pero no se aportan medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3-4B + veRL step 14) | 4,02 B | No disponible | No publicado | Apache-2.0 (card: solo investigacion) | Hub, 0 descargas |
| Qwen/Qwen3-4B-Instruct-2507 | Aprox. 4 B | No disponible en esta ficha | Rendimiento oficial no consultado | Apache-2.0 | Hub, muy extendido |
| Qwen/Qwen3-4B-Base | Aprox. 4 B | No disponible en esta ficha | No consultado | Apache-2.0 | Hub |
| Otros modelos de 4 B de la familia Qwen | 4 B | No disponible | No consultado | Apache-2.0 | Hub |

Los datos de contexto y rendimiento de las alternativas no estan disponibles en la informacion proporcionada, por lo que se omiten cifras; la comparacion se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- La model card indica "Research use only", lo que puede restringir el uso en entornos clinicos regulatorios aunque la licencia sea Apache-2.0; conviene verificar la compatibilidad legal antes de produccion.
- Es un checkpoint intermedio (paso 14) de un experimento: su calidad no esta garantizada ni validada por el autor, y no se ha publicado ningun benchmark.
- Riesgo de alucinacion elevado en dominio medico si se usa sin revision profesional; no se documentan filtros ni medidas de mitigacion.
- No se han publicado guardarrailes, evaluaciones de sesgo ni composicion del dataset; se desconoce que sesgos pueden haberse introducido o amplificado por el ajuste.
- No se documenta la longitud de contexto soportada, por lo que no conviene asumir ventanas largas.
- Idiomas soportados no disponibles; la calidad en castellano no esta verificada pese a que Qwen3 es multilingue.
- No se publican pesos cuantizados oficiales; cualquier GGUF debe generarlo el usuario y puede degradar la calidad.
- 0 descargas y 0 likes en el Hub: el modelo es reciente y carece de comunidad, lo que reduce la trazabilidad de errores y actualizaciones.
- La carpeta `original_checkpoint/` contiene solo parametros: no permite reanudar el entrenamiento sin reconstruir optimizador y scheduler.

## Enlaces

- Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-014
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Perfil del autor: https://huggingface.co/hyu-nlp-eva5
- Papel o repositorio de veRL: no disponible en la informacion proporcionada
- Demo o paper asociado: no disponible en la informacion proporcionada
