# aryai-Labs/aryai-cyber-flux

## Resumen

Arya AI Cyber Flux es un ajuste fino mediante LoRA orientado a seguridad defensiva, desarrollado por aryai-Labs (con Fakhri Arya Dzaki como autor principal) sobre la familia Qwen3.5 y sobre adaptaciones intermedias derivadas de ella. Su propósito declarado es ayudar a leer registros (logs), resumir incidentes y explicar configuraciones en indonesio o inglés, distinguiendo de forma explícita entre hechos, hipótesis y elementos pendientes de verificación.

El repositorio agrupa varios artefactos: un GGUF Q6_K de aproximadamente 7,56 GB para chat local (denominado `aryai-cyber-flux-10b.gguf` por compatibilidad, aunque el modelo base es de 9B), un adaptador LoRA de rango 16 para la variante 9B en el subdirectorio `lora_adapter/`, un adaptador LoRA de 4B en el directorio raíz y un proyector visual separado (`mmproj`). El repositorio ocupa 135,0 GB, lo que incluye copias de seguridad de sesiones de entrenamiento y otros artefactos auxiliares.

Es relevante ahora porque combina un caso de uso muy concreto (triaje y análisis defensivo de seguridad en indonesio) con una licencia permisiva Apache 2.0, soporte de tool calling y pesos en formatos desplegables (safetensors y GGUF), lo que permite ejecución local en hardware de consumo. Con 12.289 descargas y solo 2 likes, conviene tratarlo como un proyecto emergente: la documentación disponible es escasa y la metodología de evaluación publicada es de alcance muy limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5 (el repositorio incluye etiquetas `qwen3_5` y `image-text-to-text`); detalles internos no disponibles |
| Parametros totales | 9B en la variante principal (base `unsloth/Qwen3.5-9B` / DeepSeek-V4-Pro-Qwen3.5-9B); variante secundaria de 4B. El recuento exacto no está verificado |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible; el ejemplo oficial de llama.cpp usa `-c 4096` |
| Tipos de cuantizacion | GGUF Q6_K (fichero de ~7,56 GB) |
| Idiomas soportados | Indonesio (id) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores LoRA/PEFT), GGUF (cuantizado Q6_K), GGUF de proyector visual (`mmproj`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA y PEFT (con Unsloth como herramienta de entrenamiento) sobre bases Qwen3.5. En concreto, la variante principal de 9B parte de `xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic`, con `unsloth/Qwen3.5-9B` como ancestro común, y la variante de 4B parte de `xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic`. El adaptador de 9B tiene rango 16. Los datos de entrenamiento están alojados en un bucket del autor (`aryai-Labs/aryai-cyber-flux-dataset`), pero no se publican cifras de tokens, composición del dataset ni si hubo fases de RLHF o DPO.

La innovación principal no es arquitectónica, sino de especialización: el ajuste está orientado a razonamiento defensivo de seguridad (análisis de logs, control de acceso, protección de datos y respuesta a incidentes), con instrucciones que fomentan separar evidencia factual de suposiciones. El repositorio incluye además un proyector visual GGUF independiente, lo que sugiere soporte multimodal heredado de la base etiquetada como `image-text-to-text`, aunque la model card no documenta su uso. No se mencionan técnicas como decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto conversacional en indonesio e inglés, con formato de chat multi-turno.
- Análisis defensivo de seguridad: lectura de logs, resumen de incidentes, explicación de configuraciones y evaluación de si las evidencias respaldan una conclusión.
- Razonamiento estructurado sobre evidencia: distinción explícita entre hechos, hipótesis y elementos a verificar.
- Soporte de tool calling / function calling (etiqueta `tool-calling` declarada por el autor).
- Capacidad multimodal potencial mediante el proyector visual `mmproj` (etiqueta `image-text-to-text`), sin documentación de uso en la model card.
- Integración con el ecosistema PEFT/LoRA para continuar el entrenamiento sobre las bases indicadas.
- Compatibilidad con endpoints estándar (etiqueta `endpoints_compatible`) y con llama.cpp para el GGUF.

## Casos de uso

- Triaje de incidentes de seguridad: el modelo lee logs en indonesio o inglés y emite un resumen que separa lo observado de lo inferido; por ejemplo, en el caso publicado, señala que un backup "completado" no demuestra capacidad de restauración si la prueba de recuperación falló.
- Análisis de registros de respaldo y recuperación: evaluación de si las evidencias de copia de seguridad son suficientes para afirmar que los datos están a salvo, con recomendaciones de verificación (comprobar formato, compatibilidad de herramientas y repetir pruebas en entorno aislado).
- Revisión de configuraciones de acceso: explicación de políticas de control de acceso y detección de principios de minimización de datos vulnerados, como el ejemplo publicado sobre informes de transacciones agregadas por ciudad.
- Asistente local de seguridad para pymes con requisitos de confidencialidad: al ejecutarse en formato GGUF Q6_K (~7,56 GB), permite análisis de logs sin enviar datos a servicios en la nube.
- Automatización de respuestas a incidentes mediante tool calling: el modelo puede encadenar llamadas a herramientas para consultar sistemas y generar informes estructurados, gracias a la etiqueta `tool-calling`.
- Soporte a equipos SOC en Indonesia: redacción de resúmenes e informes en indonesio sobre eventos de seguridad, aprovechando el entrenamiento específico en ese idioma.
- Base para fine-tuning continuado: los adaptadores LoRA permiten a equipos reentrenar la especialización sobre Qwen3.5-9B o 4B sin reentrenar el modelo completo.

## Benchmarks y rendimiento

El único dato numérico publicado es una prueba interna en indonesio sobre el GGUF Q6_K de 9B: **15 de 16 respuestas correctas (93,75%)** en un cuestionario de opción múltiple de seguridad defensiva, con 4 preguntas sintéticas por categoría (análisis de logs, control de acceso, protección de datos y respuesta a incidentes). La prueba se ejecutó en CPU de Colab con `llama-cpp-python 0.3.38`, eligiendo la letra con mayor logit en el siguiente token. El azar uniforme daría un 25%; al haber solo 4 preguntas por categoría, un fallo mueve 25 puntos porcentuales en esa categoría. El propio autor advierte de que la prueba mide selección de respuesta, no calidad de explicaciones libres ni uso de herramientas.

Existe además una evaluación de la variante LoRA de 4B (41 prompts con respuestas del modelo base), pero el autor indica que no es comparable directamente con la prueba de 9B por usar preguntas distintas; el resultado está en `evaluation.json` y su valor numérico no aparece en la información disponible.

| Evaluación | Modelo | Resultado | Notas |
|---|---|---|---|
| Cuestionario interno defensivo (16 preguntas, indonesio) | GGUF Q6_K 9B | 93,75% (15/16) | Opción múltiple, selección por logit, CPU Colab |
| Evaluación de 41 prompts | LoRA 4B | No disponible el valor numérico | No comparable con la prueba de 9B |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para el GGUF Q6_K de 9B: los pesos ocupan aproximadamente 7,56 GB; el autor advierte de que el tamaño del fichero no incluye la memoria de contexto ni los procesos de inferencia, por lo que en la práctica conviene contar con 9-12 GB de VRAM para contexto de 4096 tokens.
- Los adaptadores LoRA (4B y 9B) requieren cargar la base completa correspondiente, con requisitos equivalentes a los de Qwen3.5-9B o 4B en precisión completa o cuantizada.
- GPU recomendadas: no hay recomendaciones oficiales. Por el tamaño del GGUF, encaja en RTX 3060 de 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090 y GPUs de datacenter como A100 o H100; la variante 4B cabe en GPUs de 8 GB.
- Cabe en GPU de consumo: sí, el Q6_K de 9B en tarjetas de 12 GB o más; la variante 4B en 8 GB o más.
- Opciones de despliegue: llama.cpp / llama-cpp-python (ejemplo oficial con `llama-cli -m aryai-cyber-flux-10b.gguf -cnv -c 4096`), formato transformers con safetensors y PEFT para los adaptadores. Compatible con endpoints estándar según la etiqueta `endpoints_compatible`.
- Latencia y throughput: no disponibles; la única referencia es la ejecución en CPU de Colab para la prueba de benchmarks.
- Advertencia práctica: si se usa el ID del repositorio sin seleccionar subcarpeta, PEFT lee la configuración de 4B del directorio raíz; para la variante 9B hay que usar `lora_adapter/`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arya AI Cyber Flux (9B) | ~9B (base Qwen3.5-9B) | No disponible | 93,75% en prueba interna propia de 16 preguntas; sin benchmarks estándar | Apache 2.0 | Hugging Face, GGUF y LoRA |
| unsloth/Qwen3.5-9B | ~9B | No disponible | Sin datos en la información disponible | No disponible | Hugging Face (base general) |
| xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic | ~9B | No disponible | Sin datos en la información disponible | No disponible | Hugging Face (base intermedia) |
| Variante 4B de Arya AI Cyber Flux | ~4B (base Qwen3.5-4B) | No disponible | Evaluación de 41 prompts sin valor numérico publicado | Apache 2.0 | Hugging Face |

No se dispone de resultados comparables de otros modelos especializados en seguridad defensiva en indonesio, por lo que la comparativa de rendimiento no está disponible.

## Limitaciones y advertencias

- Evaluación muy limitada: el 93,75% proviene de 16 preguntas sintéticas de opción múltiple; no mide la calidad de explicaciones libres, el uso de herramientas ni el rendimiento en incidentes reales. Con 4 preguntas por categoría, la varianza es alta.
- Procedencia de bases "uncensored/heretic": el ajuste parte de variantes denominadas UNCENSORED del modelo base, lo que puede relajar las salvaguardas heredadas frente a usos duales; hay que validarlo en el dominio de seguridad defensiva antes de producción.
- Riesgo de alucinación: como cualquier modelo de 9B, puede inventar detalles de configuración o lecturas de logs; el propio autor insta a aportar evidencias y distinguir hechos de suposiciones.
- Idiomas: solo indonesio e inglés; el rendimiento fuera de esos idiomas no está documentado.
- Longitud de contexto: no documentada oficialmente; el ejemplo oficial usa 4096 tokens, lo que limita el análisis de logs extensos.
- Confusión de artefactos: el fichero `aryai-cyber-flux-10b.gguf` corresponde a un modelo base de 9B (el nombre se mantiene por compatibilidad), y el directorio raíz contiene el adaptador LoRA de 4B, no el de 9B; usar el ID del repo sin subcarpeta en PEFT carga la configuración equivocada.
- Licencia Apache 2.0: permisiva para uso comercial, pero las obligaciones sobre los modelos base citados no están documentadas en la información disponible y deben verificarse por separado.
- Repositorio sobredimensionado (135,0 GB) que incluye backups de chat y otros artefactos; la descarga del repo completo es inviable para la mayoría de equipos.
- Proyecto con poca validación comunitaria (2 likes) y documentación escasa, lo que aumenta el riesgo de usar el modelo en producción sin pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/aryai-Labs/aryai-cyber-flux
- GGUF Q6_K: https://huggingface.co/aryai-Labs/aryai-cyber-flux/blob/main/aryai-cyber-flux-10b.gguf
- Proyector visual GGUF: https://huggingface.co/aryai-Labs/aryai-cyber-flux/blob/main/aryai-cyber-flux-10b-mmproj.gguf
- Adaptador LoRA 9B (rango 16): https://huggingface.co/aryai-Labs/aryai-cyber-flux/tree/main/lora_adapter
- Configuración y pesos del adaptador 4B: https://huggingface.co/aryai-Labs/aryai-cyber-flux/blob/main/adapter_config.json y https://huggingface.co/aryai-Labs/aryai-cyber-flux/blob/main/adapter_model.safetensors
- Backups de sesiones de chat: https://huggingface.co/aryai-Labs/aryai-cyber-flux/tree/main/backups/chat
- Adaptadores independientes: https://huggingface.co/aryai-Labs/aryai-cyber-flux-4b-lora y https://huggingface.co/aryai-Labs/aryai-cyber-flux-10b-lora
- Dataset de entrenamiento: https://huggingface.co/buckets/aryai-Labs/aryai-cyber-flux-dataset
- Bucket de modelos: https://huggingface.co/buckets/aryai-Labs/aryai
- APIs de demostración: https://huggingface.co/spaces/aryatyara/qwen4-chat-api y https://huggingface.co/spaces/aryatyara/deepseek-uncensored-api
- Benchmark 9B (resultados): https://huggingface.co/aryai-Labs/aryai-cyber-flux/blob/main/benchmarks/flux-9b/results.json
- Benchmark 9B (script): https://huggingface.co/aryai-Labs/aryai-cyber-flux/blob/main/benchmarks/flux-9b/benchmark.py
- Gráfico del benchmark: https://huggingface.co/aryai-Labs/aryai-cyber-flux/resolve/main/benchmarks/flux-9b/benchmark-cyber.png
- Revisión usada en la prueba: https://huggingface.co/aryai-Labs/aryai-cyber-flux/tree/b65dfce3b68ddd227af63817e7a2cae36dc2e13d
- Evaluación 4B: https://huggingface.co/aryai-Labs/aryai-cyber-flux/blob/main/evaluation.json
- Modelo base principal: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- Modelo base 4B: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic
- Base Qwen3.5-9B: https://huggingface.co/unsloth/Qwen3.5-9B
- Perfil del autor: https://huggingface.co/aryatyara y https://huggingface.co/aryai-Labs
