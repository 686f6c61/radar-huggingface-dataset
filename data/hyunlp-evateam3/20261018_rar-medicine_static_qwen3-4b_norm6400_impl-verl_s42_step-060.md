# hyunlp-evateam3/20261018_rar-medicine_static_qwen3-4b_norm6400_impl-verl_s42_step-060

## Resumen

Este repositorio aloja un checkpoint de ajuste fino (fine-tuning) del modelo Qwen3-4B-Instruct-2507, publicado por el usuario hyunlp-evateam3. Se trata de la iteración número 60 (step 60) de un experimento denominado `261018_medicine_static_pilot_seed42`, orientado a un piloto estático en el dominio de la medicina. El modelo parte de la arquitectura Qwen3 de 4.022 millones de parámetros y mantiene el pipeline de generación de texto conversacional.

El interés de esta ficha reside en que es un artefacto experimental de investigación: el propio nombre del repositorio indica que se ha entrenado con veRL (framework de reinforcement learning para LLMs) sobre una configuración "static" y "norm6400", probablemente relacionada con una normalización o escala de recompensas en el proceso de RL. El repositorio incluye tanto una exportación en BF16 para Transformers como el checkpoint nativo de veRL/FSDP en la carpeta `original_checkpoint/`.

Al tener 0 descargas y 0 likes y haber sido creado el 27 de diciembre de 2026, es un modelo recién publicado, sin validación comunitaria. Su licencia Apache 2.0 y el modelo base Qwen3-4B-Instruct-2507 lo hacen técnicamente reutilizable, pero conviene tratarlo como un checkpoint intermedio de un experimento, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3) |
| Parametros totales | 4.022.468.096 (aprox. 4,02 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el repo contiene pesos BF16; no se documentan GGUF/INT8/INT4) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (exportacion BF16 para Transformers) y checkpoint nativo veRL/FSDP en `original_checkpoint/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de 4.022 millones de parámetros. El ajuste fino se ha realizado con veRL (probablemente sobre FSDP), según se deduce del nombre del repositorio (`impl-verl`) y de la presencia de la carpeta `original_checkpoint/` con los ficheros nativos de veRL/FSDP. El nombre `rar-medicine_static` sugiere una configuración de RL con recompensa estática en un dominio médico, y `norm6400` apunta a un hiperparámetro de normalización (posiblemente la escala de la recompensa o del gradiente) fijado en 6400. La semilla es 42 y el checkpoint corresponde al step 60.

No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset, si se aplicó RLHF/DPO, ni innovaciones técnicas concretas. La model card solo indica que el checkpoint local se elimina tras verificar tamaños y hashes SHA256 de los ficheros remotos, lo que sugiere un pipeline de sincronización con verificación de integridad, pero no aporta detalles técnicos adicionales.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y matematicas: heredadas del modelo base Qwen3-4B-Instruct-2507, aunque no se documentan evaluaciones específicas del checkpoint.
- Generacion de codigo: heredada del modelo base; no se documenta en esta ficha.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no especificados).
- Capacidad especial: el modelo base Qwen3-Instruct incluye modo de razonamiento con etiquetas think en su versión estándar, pero no se confirma para este checkpoint.

## Casos de uso

- Investigación en RL aplicado a LLMs: el checkpoint sirve como referencia intermedia (step 60) de un experimento con veRL en dominio médico para analizar la evolución de la política durante el entrenamiento.
- Evaluación de checkpoints intermedios: útil para comparar el rendimiento del step 60 frente a checkpoints posteriores o al modelo base en tareas médicas de generación de texto.
- Reproducción de experimentos: al incluir el checkpoint nativo veRL/FSDP y documentar la semilla 42, permite reproducir el pipeline de entrenamiento en entornos de investigación.
- Generación de texto en dominio médico (piloto): como prueba de concepto de ajuste fino sobre Qwen3-4B para tareas de lenguaje clínico, siempre que se validen los sesgos y la exactitud antes de cualquier uso real.
- Fine-tuning adicional: al estar en formato safetensors BF16 y con licencia Apache 2.0, puede usarse como punto de partida para nuevos ajustes con Transformers o PEFT.
- Integración en pipelines de TGI: el tag `text-generation-inference` y `endpoints_compatible` permiten desplegarlo en servidores TGI compatibles con la API de Hugging Face Endpoints, útil para entornos de investigación.
- Exportación a cuantización para pruebas: aunque no se documentan formatos GGUF, el peso BF16 puede convertirse a INT4/INT8 con herramientas externas para prototipos en GPU de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos BF16 (aprox. 8 GB para 4.022 M de parámetros) se requieren aproximadamente 8-9 GB de VRAM en inferencia directa, más overhead de contexto (kv-cache). Con cuantización INT8, aprox. 4-5 GB; con INT4, aprox. 2,5-3,5 GB.
- GPU recomendadas: A100, H100 o L40S para entornos de investigación; RTX 4090 (24 GB) suficiente para inferencia BF16 con contexto moderado; RTX 3090 (24 GB) también válida.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (BF16) y en tarjetas con 8 GB o menos si se cuantiza a INT4/INT8.
- Opciones de despliegue: Transformers (exportación BF16), TGI (tag `text-generation-inference`), llama.cpp/Ollama tras conversión a GGUF (no documentada), vLLM (compatible con arquitecturas Qwen3 estándar, no verificado en este repo).
- Latencia y throughput estimados: no disponibles.
- Tamaño del repositorio: 25,7 GB, lo que incluye tanto la exportación BF16 como el checkpoint nativo veRL/FSDP (este último con múltiples shards).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hyunlp-evateam3/...qwen3-4b (este) | ~4,02 B | no disponible | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4,02 B | no disponible en esta ficha | documentado por el autor del base | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B (original) | ~4,02 B | no disponible en esta ficha | documentado por el autor | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks del checkpoint para comparar numéricamente con alternativas. La única diferencia verificable frente al modelo base es el ajuste fino con veRL en un piloto médico (step 60, semilla 42), sin evidencia pública de mejora de rendimiento.

## Limitaciones y advertencias

- Es un checkpoint intermedio de un experimento (step 60), no el resultado final del entrenamiento; su calidad puede ser inferior a la del modelo base o a la de checkpoints posteriores.
- Riesgo de alucinación elevado en el dominio médico, dado que no hay evaluaciones publicadas de exactitud clínica ni de seguridad.
- No se documentan sesgos conocidos, pero el ajuste en dominio médico puede introducir sesgos específicos de los datos utilizados.
- Idiomas soportados no disponibles; no se garantiza calidad multilingue.
- Contexto no documentado en el repo; la ficha no puede confirmar la longitud máxima efectiva tras el ajuste.
- Licencia Apache 2.0: permite uso comercial, pero el aviso de responsabilidad en aplicaciones médicas debe considerarse antes de cualquier despliegue real.
- 0 descargas y 0 likes: sin validación comunitaria; no se recomienda para producción sin evaluación propia.
- El repo ocupa 25,7 GB por incluir el checkpoint nativo veRL/FSDP; debe gestionarse el almacenamiento con cuidado.

## Enlaces

- Hugging Face: https://huggingface.co/hyunlp-evateam3/20261018_rar-medicine_static_qwen3-4b_norm6400_impl-verl_s42_step-060
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- No se han encontrado papers, blogs, repos ni demos adicionales en la informacion proporcionada.
