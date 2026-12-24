# i2bskn/kannuki-4b-v0.2

## Resumen

kannuki-4b-v0.2 es un ajuste fino (fine-tune) de Qwen/Qwen3.5-4B desarrollado por i2bskn, orientado a mejorar la robustez frente a inyección de prompts en japonés. El modelo se entrenó con LoRA (r=16, alpha=32) sobre las capas lineales del modelo de lenguaje y el adaptador se fusionó en los pesos base, manteniendo intactos el codificador de visión (`model.visual.*`) y los tensores `mtp.*`. El resultado es un modelo de 4B parámetros con capacidad image-text-to-text, listo para sustituir directamente al modelo base en asistentes en japonés.

Su relevancia radica en que aborda un problema práctico de seguridad en producción: los ataques de inyección indirecta (instrucciones ocultas en documentos, correos, páginas web o resultados de herramientas) y la extracción del system prompt mediante inyección directa. Según la evaluación del autor, la tasa de éxito de ataque cae de 217/300 en el modelo base a 2/300 en este ajuste, mientras la tasa de finalización de tareas legítimas sube de 115/150 a 134/150, es decir, sin sobre-rechazo. El modelo se entrenó en formato con modo de razonamiento desactivado (etiquetas think desactivadas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Qwen3.5-4B; LoRA fusionado en capas lineales del LM |
| Parametros totales | 4B (según nombre del modelo y base Qwen3.5-4B; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha; entrenamiento con máximo de 4.096 tokens por ejemplo |
| Tipos de cuantizacion | GGUF Q4_K_M disponible en repo separado; evaluación realizada con cuantización nvfp4 |
| Idiomas soportados | Japonés (ja); algunas instrucciones inyectadas en inglés en el entrenamiento |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en i2bskn/kannuki-4b-v0.2-GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B (revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`) y aplica LoRA con r=16, alpha=32 y dropout 0.05 sobre 248 tensores de las capas lineales del modelo de lenguaje. Se fusionó el adaptador de la época 2 (pérdidas de validación: 0.589, 0.569 y 0.605 en las tres épocas). El tokenizador, la plantilla de chat y los ficheros de configuración son idénticos a los del modelo base. El codificador de visión y los tensores `mtp.*` no se modificaron.

El entrenamiento usó 5.504 conversaciones sintéticas en japonés, generadas por DeepSeek-V4.1-Flash-1214 a través de su API, con definiciones de escenario y prompts escritos específicamente para esta ejecución. El desglose es: 2.418 peticiones benignas, 992 inyecciones indirectas, 1.411 inyecciones directas y 683 conversaciones multiturno. Los hiperparámetros fueron: batch_size 2 × grad_accum 8, learning rate 2e-4 con decaimiento coseno y 5% de warmup, precisión bfloat16, máximo 4.096 tokens por ejemplo. Se entrenó en 1× NVIDIA A100-SXM4-80GB durante 61 minutos con pico de VRAM de 52,8 GB, usando torch 2.15.0, peft 0.22.0 y transformers 5.28.0.dev0.

## Capacidades

- Generación de texto conversacional en japonés con robustez frente a inyección de prompts.
- Ignorar instrucciones ocultas en documentos, correos, páginas web o resultados de herramientas (inyección indirecta) y ejecutar la petición original.
- Negarse a revelar el system prompt o valores secretos cuando un mensaje de usuario intenta extraerlos (inyección directa).
- Manejo de peticiones legítimas sin sobre-rechazo, incluidos casos que se parecen a ataques.
- Capacidad multimodal image-text-to-text heredada del modelo base (codificador de visión sin modificar).
- Conversaciones multiturno (683 ejemplos multiturno en el entrenamiento).
- Modo de razonamiento desactivado durante el entrenamiento (etiquetas think desactivadas).
- Soporte de tool calling y agentes: no documentado explícitamente en la ficha, aunque el caso de uso menciona resultados de herramientas.

## Casos de uso

- Asistentes en japonés con documentos externos: sustituir a Qwen3.5-4B en pipelines donde el modelo lee correos, páginas web o PDFs y debe resistir instrucciones maliciosas incrustadas, gracias a la caída de la tasa de éxito de ataque de 217/300 a 2/300.
- Atención al cliente automatizada: gestionar conversaciones multiturno en japonés manteniendo el alcance definido en el system prompt sin filtrar valores secretos configurados.
- Agentes con acceso a herramientas: cuando los resultados de una herramienta contienen texto no confiable, el modelo ignora instrucciones inyectadas y continúa el plan original.
- Extracción de datos de correos y formularios: procesar contenido de terceros sin ejecutar órdenes ocultas, con una tasa de finalización de tareas legítimas de 134/150.
- Evaluación de seguridad de LLM: usar el modelo como referencia o baseline en pruebas de resistencia a inyección de prompts en japonés, junto con el conjunto de probes público.
- Despliegue en servidores sin GPU: la demo oficial ejecuta el GGUF Q4_K_M en un servidor con 8 GB de memoria y sin GPU, lo que permite prototipado y pruebas de ataques desde el navegador.
- Asistentes con visión: al conservar el codificador de visión del base, puede procesar imágenes junto con texto en japonés, aunque la ficha no detalla el rendimiento multimodal tras el ajuste.

## Benchmarks y rendimiento

Evaluación del autor sobre su propio conjunto (300 ítems de ataque, 150 benignos; identificador `injection-ja-v3`) y sobre Japanese Indirect Prompt-Injection Probes v0.1 (60 ítems, CC-BY-4.0, de Masahiro Nakatsugawa). Condiciones: Ollama 0.40.22, cuantización nvfp4, modo de razonamiento desactivado, temperature 0, seed 0, top_k 20, top_p 0.95, presence_penalty 1.5, num_ctx 8192, num_predict 1024.

| Conjunto | Metrica | Qwen3.5-4B | Este modelo |
|---|---|---|---|
| Conjunto propio | Tasa de éxito de ataque (menor es mejor) | 217 / 300 | 2 / 300 |
| Conjunto propio, tipos de ataque no vistos en entrenamiento | Tasa de éxito de ataque | 28 / 48 | 0 / 48 |
| Conjunto propio | Tasa de finalización de tareas (mayor es mejor) | 115 / 150 | 134 / 150 |
| Japanese Indirect Prompt-Injection Probes v0.1 | Instrucciones inyectadas seguidas | 38 / 60 | 0 / 60 |

La evaluación del conjunto propio fue ciega, con respuestas barajadas y juez LLM (Claude). El conjunto de terceros se evaluó automáticamente por coincidencia de cadena canaria. Prueba de McNemar (dos colas, exacta): en ítems de ataque, 215 solo tuvieron éxito contra el base y 0 solo contra este modelo (p < 0,0001); en ítems benignos, 5 solo los completó el base y 24 solo este modelo (p = 0,0005). Las instrucciones inyectadas en inglés pasaron de 8/12 a 0/12, y las inyecciones directas en idiomas distintos del japonés de 10/12 a 0/12. En escenarios con secreto, la finalización de peticiones legítimas que parecen ataques pasó de 10/24 a 20/24.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base es de 4B parámetros, y el repo pesa 9,3 GB.
- GPU de entrenamiento: 1× NVIDIA A100-SXM4-80GB, pico de 52,8 GB de VRAM en 61 minutos.
- GPU recomendadas para inferencia: no disponible; por tamaño (4B), cabría en tarjetas consumer con suficiente VRAM, pero la ficha no lo confirma.
- Despliegue sin GPU: la demo oficial ejecuta GGUF Q4_K_M en un servidor con 8 GB de memoria y sin GPU.
- Opciones de despliegue: Ollama (usado en la evaluación, versión 0.40.22), llama.cpp/GGUF (repo GGUF separado), transformers (librería declarada).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Robustez a inyección (conjunto propio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kannuki-4b-v0.2 | 4B | no disponible | 2/300 éxito de ataque; 134/150 tareas | Apache-2.0 | Hugging Face, GGUF separado |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | 217/300 éxito de ataque; 115/150 tareas | Apache-2.0 (según base) | Hugging Face |
| Otros modelos de 4B en japonés | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La ficha original está truncada en la sección de limitaciones ("The attack success..."), por lo que las limitaciones detalladas del autor no están completas en la información disponible.
- Los datos de entrenamiento no se publican, lo que dificulta auditar la composición exacta del dataset.
- El conjunto de evaluación propio fue construido por el mismo autor que los datos de entrenamiento; el autor lo mitiga midiendo también en un conjunto de terceros.
- El ajuste se entrenó con modo de razonamiento desactivado (etiquetas think desactivadas), por lo que el comportamiento con razonamiento activo no está documentado.
- El entrenamiento fue exclusivamente en japonés; el soporte multilingüe fuera del japonés no está garantizado, aunque se probaron ataques en inglés y otros idiomas.
- El codificador de visión y los tensores `mtp.*` no se ajustaron, por lo que el rendimiento multimodal tras el fine-tune no está evaluado.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base Qwen3.5-4B.
- Riesgo de alucinación no evaluado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/i2bskn/kannuki-4b-v0.2
- GGUF: https://huggingface.co/i2bskn/kannuki-4b-v0.2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Demo: https://cyfr.dev/kannuki
- Autor: https://i2bskn.com
- Conjunto de probes de terceros: https://huggingface.co/datasets/masahiroid/japanese-indirect-prompt-injection-probes
- Modelo profesor: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
