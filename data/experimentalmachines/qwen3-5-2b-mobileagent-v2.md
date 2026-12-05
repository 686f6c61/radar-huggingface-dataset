# experimentalmachines/Qwen3.5-2B-MobileAgent-v2

## Resumen

Qwen3.5-2B-MobileAgent-v2 (renombrado por el autor como Qwen3.5-2B-MobileAgent-Dev-MultiSource) es un modelo de vision-lenguaje de 2.213 millones de parametros desarrollado por ExperimentalMachines, un ajuste fino del modelo base Qwen/Qwen3.5-2B orientado a la operacion de telefonos Android mediante capturas de pantalla. El modelo recibe un objetivo en lenguaje natural, el historial de los ultimos ocho pasos y la captura actual, y devuelve una unica accion en JSON con coordenadas normalizadas en una rejilla de 0 a 1000.

El modelo se entrena con LoRA SFT (rank 64, alpha 128) sobre el modelo de lenguaje, manteniendo congelado el tower de vision, y los pesos resultantes se fusionan en el checkpoint final (el adaptador se conserva en `lora_adapter/`). El autor lo clasifica explicitamente como modelo de desarrollo y de comparacion, no recomendado para uso en produccion: su proposito es reproducir resultados y contrastar el rendimiento del base Qwen3.5-2B frente al modelo principal del proyecto, LFM3-VL-2B-MobileAgent, sobre el mismo dataset.

Es relevante ahora porque ejemplifica el ajuste fino de VLMs pequenos para control de interfaz grafica movil, un area donde el coste de inferencia y la latencia importan, y porque publica resultados comparativos honestos entre bases. No obstante, el propio autor advierte que la mezcla de datos MultiSource rompio el bucle de agente en AndroidWorld (3 de 116), por lo que este modelo no se evaluo en ese entorno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (base Qwen3.5-2B) con tower de vision congelado y LoRA SFT fusionado en el modelo de lenguaje |
| Parametros totales | 2.213.241.664 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF 4 bits (variante publicada: Qwen3.5-2B-MobileAgent-Dev-MultiSource-GGUF); otras no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3.5-2B) |
| Formato de pesos | safetensors (checkpoint fusionado) y adaptador LoRA en `lora_adapter/`; GGUF 4 bits en repo separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un VLM de 2.213 millones de parametros con un tower de vision y un modelo de lenguaje transformer. El ajuste se realiza con LoRA SFT de rank 64 y alpha 128 aplicado exclusivamente al modelo de lenguaje, dejando el tower de vision congelado; posteriormente los pesos del adaptador se fusionan en el checkpoint final, aunque se conserva una copia en `lora_adapter/`. El entrenamiento consta de 1.250 pasos con batches de 32 filas y una tasa de aprendizaje de 2e-4.

Los datos proceden del dataset MobileAgent-SFT-MultiSource en la revision `42f7f763`, compuesto por 78.982 filas agregadas de AndroidControl, GUI-Odyssey, AMEX y ScreenQA. Cada muestra incluye una captura de pantalla redimensionada a un maximo de 880x880 pixeles de area (aproximadamente 720 tokens de imagen), el objetivo del usuario, los ultimos ocho pasos en formato `n. <intent> -> <action JSON>` y la pregunta "What is the next action?". La salida esperada combina una etiqueta think con una intencion breve seguida de una unica accion JSON compacta. La decodificacion se realiza con thinking activado y temperatura 0. No se documenta el uso de RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de acciones de interfaz grafica sobre capturas de pantalla de Android: click, long_press, input_text, scroll, open_app, navigate_back, navigate_home, keyboard_enter, wait, answer y status.
- Razonamiento de intencion en modo thinking: emite una etiqueta think con la intencion antes de la accion JSON.
- Comprension de imagenes: procesa una captura por paso con hasta 880x880 pixeles de area (unos 720 tokens de imagen).
- Seguimiento de contexto de tarea: utiliza el objetivo y los ultimos ocho pasos previos para decidir la siguiente accion.
- Respuesta a preguntas sobre la pantalla mediante la accion `answer`.
- Deteccion de finalizacion de tarea o imposibilidad mediante la accion `status` con valores `complete` o `infeasible`.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Soporte de tool calling o function calling generico: no disponible; la interfaz es un esquema JSON de acciones fijo.
- Soporte de agentes multi-paso: si, mediante el bucle objetivo-historial-captura, aunque el autor advierte que la mezcla de datos rompio el bucle en AndroidWorld.

## Casos de uso

- Automatizacion de pruebas de interfaz en Android: el modelo puede generar secuencias de acciones sobre capturas para validar flujos de UI en pipelines de QA, sustituyendo scripts fragiles por decisiones basadas en imagen.
- Reproduccion de experimentos academicos: sirve como modelo de comparacion frente a LFM3-VL-2B-MobileAgent sobre el mismo dataset, permitiendo contrastar el efecto del modelo base en tareas de control movil.
- Investigacion en agentes GUI: util como punto de partida para estudiar el ajuste fino de VLMs pequenos en tareas de navegacion de pantallas, con receta y datos publicos.
- Generacion de datos sinteticos de interaccion: puede producir acciones etiquetadas sobre capturas para ampliar datasets de entrenamiento de agentes moviles en entornos controlados.
- Asistencia a usuarios en tareas de accesibilidad: con supervision humana, podria sugerir el siguiente paso en una aplicacion a partir de la pantalla, aunque el autor desaconseja el uso desatendido.
- Despliegue en dispositivos con recursos limitados: su tamano de 2,2 mil millones de parametros y la variante GGUF de 4 bits permiten ejecucion en hardware modesto para prototipos offline.
- Evaluacion de comprension visual general: los resultados en MMStar (54,0%) y MMLU (56,0%) permiten usar el modelo como referencia de capacidades visuales y de conocimiento en comparaciones controladas.

## Benchmarks y rendimiento

| Benchmark | Qwen3.5-2B MultiSource | LFM3-VL-2B MultiSource |
|---|---|---|
| AndroidControl test, precision de paso high-level / low-level | 0,739 / 0,907 | 0,716 / 0,893 |
| Precision terminal `complete` | 0,750 | 0,732 |
| Dev GUI-Odyssey (respuestas) | 0,724 | 0,644 |
| Dev AMEX (respuestas) | 0,739 | 0,735 |
| Dev ScreenQA (respuestas) | 0,756 | 0,764 |
| MMStar | 54,0% | 54,6% |
| MMLU | 56,0% | 50,9% |

El autor indica que el modelo no se evaluo en AndroidWorld porque la mezcla MultiSource rompio el bucle de agente en el modelo LFM3 (3 de 116). No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5 GB en FP16 para los 2,213 mil millones de parametros, mas el coste de la torre de vision y los tokens de imagen (unos 720 por captura); en GGUF de 4 bits se reduce a alrededor de 1,5-2 GB.
- GPU recomendadas: NVIDIA A100 o H100 para lotes grandes y evaluacion por lotes; RTX 4090, RTX 3090 o RTX 4080 para inferencia interactiva en FP16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en FP16 y en tarjetas con 4-6 GB usando la variante GGUF de 4 bits.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp u Ollama para la variante GGUF, y servidores compatibles con endpoints (tag `endpoints_compatible`); vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AndroidControl (high/low) | MMStar | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-2B-MobileAgent-v2 (este) | 2,213 M | No disponible | 0,739 / 0,907 | 54,0% | Apache-2.0 | Hugging Face, GGUF 4 bits |
| LFM3-VL-2B-MobileAgent (modelo principal del proyecto) | No disponible | No disponible | 0,716 / 0,893 | 54,6% | No disponible | Hugging Face |
| Qwen/Qwen3.5-2B (base sin ajustar) | 2,213 M | No disponible | No disponible | No disponible | Apache-2.0 | Hugging Face |

El modelo principal del proyecto, LFM3-VL-2B-MobileAgent, es la alternativa recomendada por el propio autor frente a este checkpoint de desarrollo. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de desarrollo y comparacion: el autor lo marca explicitamente como no recomendado y lo mantiene solo para reproducibilidad.
- No debe operar de forma desatendida en telefonos con cuentas reales, mensajes o pagos.
- Solo admite objetivos en ingles; no se documenta soporte multilingue.
- Procesa una unica captura por paso y no tiene memoria mas alla de los ocho pasos de historial textual.
- Entrenado unicamente con demostraciones grabadas; nunca interactuo con un telefono real durante el entrenamiento.
- La mezcla de datos MultiSource rompio el bucle de agente en AndroidWorld (3 de 116 en el modelo LFM3 equivalente), por lo que no se evaluo en ese entorno y su robustez en ejecucion real es dudosa.
- Riesgo de alucinacion en la identificacion de elementos de la pantalla y en la generacion de coordenadas, especialmente en interfaces no vistas durante el entrenamiento.
- Licencia Apache-2.0: permite uso comercial, pero las limitaciones tecnicas y la advertencia del autor desaconsejan su uso en produccion sin validacion adicional.
- Sesgos conocidos: no documentados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/experimentalmachines/Qwen3.5-2B-MobileAgent-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo principal recomendado: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent
- Variante GGUF 4 bits: https://huggingface.co/experimentalmachines/Qwen3.5-2B-MobileAgent-Dev-MultiSource-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/experimentalmachines/MobileAgent-SFT-MultiSource
- Repositorio del proyecto: https://github.com/experimentalmachines/lfm3-mobile-agent
- Guia de nombres: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/naming.md
- Documentacion de modelos: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/models.md
- Resultados del proyecto: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/results.md
- Licencia: https://huggingface.co/experimentalmachines/Qwen3.5-2B-MobileAgent-v2/blob/main/LICENSE
