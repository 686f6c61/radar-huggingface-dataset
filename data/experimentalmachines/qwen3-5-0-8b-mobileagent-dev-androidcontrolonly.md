# experimentalmachines/Qwen3.5-0.8B-MobileAgent-Dev-AndroidControlOnly

## Resumen

Qwen3.5-0.8B-MobileAgent-Dev-AndroidControlOnly es un modelo de lenguaje y vision (image-text-to-text) de 853 millones de parametros, desarrollado por experimentalmachines como fine-tuning del modelo base Qwen/Qwen3.5-0.8B. Su proposito es actuar como agente de control de interfaces Android: recibe una captura de pantalla, el objetivo del usuario y un historial de los ultimos pasos, y emite una unica accion siguiente en formato JSON (click, scroll, input_text, etc.). Resuelve el problema de automatizar la navegacion de aplicaciones moviles mediante instrucciones en lenguaje natural, una tarea conocida como GUI agent o mobile agent.

El modelo se entrena mediante LoRA SFT (rank 16, alpha 32) sobre el dataset AndroidControl, con 48.000 filas de demostraciones y 12.000 filas de replay general de imagen-texto para preservar conocimiento general. El adaptador se fusiona en los pesos finales y se publica tambien en formato GGUF de 4 bits para despliegue en telefono.

Se trata de un modelo de desarrollo, conservado por el autor unicamente para reproducir resultados y explicitamente no recomendado para uso real; el proyecto principal del autor es LFM3-VL-2B-MobileAgent. Es relevante como referencia tecnica de como un modelo sub-1B puede abordar control de GUI con contexto multimodal y salida estructurada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.5-0.8B; fine-tuning LoRA fusionado |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (historial limitado a 8 pasos de texto; una captura por paso, ~720 tokens de imagen) |
| Tipos de cuantizacion | 4-bit GGUF (version publicada aparte); pesos originales en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3.5-0.8B) |
| Formato de pesos | safetensors (principal), GGUF de 4 bits (repo separado), adaptador LoRA en `lora_adapter/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, un transformer multimodal con codificador de vision para entrada image-text-to-text. Sobre esa base se aplica un SFT con LoRA de rango 16 y alpha 32, tasa de aprendizaje 1e-4 y una sola epoca: 1.875 pasos con lotes de 32 filas, sobre 48.000 filas de AndroidControl mas 12.000 filas de replay general de imagen-texto. El adaptador resultante se fusiona en los pesos del modelo base.

La entrada se compone de una captura de pantalla redimensionada a un maximo de 880 x 880 pixeles de area (aproximadamente 720 tokens de imagen), un texto de usuario con el formato `Goal: ...`, `Previous steps:` (los ultimos 8 pasos como `n. <intent> -> <action JSON>` o `None`) y la pregunta `What is the next action?`. La salida es una etiqueta think con una intencion breve seguida de una unica accion JSON con coordenadas enteras en una rejilla 0-1000. La decodificacion recomendada es con thinking activado y temperatura 0. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de acciones de control de interfaz Android en formato JSON estructurado a partir de una captura de pantalla.
- Tipos de accion soportados: click, long_press, input_text, scroll (en cuatro direcciones), open_app, navigate_back, navigate_home, keyboard_enter, wait, answer (respuesta a preguntas sobre la pantalla) y status (complete/infeasible).
- Razonamiento breve previo a la accion mediante etiquetas think (intencion corta).
- Comprension de imagen (screenshot) combinada con texto (objetivo e historial).
- Memoria de corto plazo basada en los ultimos 8 pasos textuales.
- Respuesta a preguntas sobre el contenido de la pantalla mediante la accion `answer`.
- Deteccion de tareas completadas o infeasibles mediante la accion `status`.
- Capacidades multilingues: limitadas al ingles.
- Tool calling / function calling generico: no disponible; la salida es un esquema JSON propio de acciones de GUI.
- Capacidades de agente multi-paso: si, mediante el historial de 8 pasos, aunque sin memoria a mas largo plazo.

## Casos de uso

- Automatizacion de pruebas de UI en Android: el modelo puede generar secuencias de acciones a partir de capturas para validar flujos de aplicaciones en pipelines de QA, con la ventaja de que su tamano sub-1B permite ejecutarlo en el propio dispositivo o en un runner modesto.
- Reproduccion de resultados de investigacion: al ser un modelo de desarrollo conservado por el autor, sirve para replicar los experimentos del proyecto lfm3-mobile-agent y comparar recetas de fine-tuning sobre distintas bases.
- Generacion de datos sinteticos de trayectorias: las acciones JSON producidas pueden usarse como demos etiquetadas para entrenar modelos mayores de control de GUI.
- Asistencia a usuarios con movilidad reducida: como prototipo de agente que traduce un objetivo en lenguaje natural a pasos concretos sobre la pantalla, siempre bajo supervision.
- Evaluacion comparativa de bases multimodales: permite medir como rinde una base de 0.8B frente a alternativas de 2B en tareas AndroidControl con la misma receta.
- Investigacion en agentes GUI: estudio de la calidad de las etiquetas think y de la precision de coordenadas en rejilla 0-1000 con modelos pequenos.
- Despliegue en telefono con GGUF 4-bit: el autor publica una version cuantizada pensada para inferencia local en dispositivo, util para experimentar con latencia y consumo.

## Benchmarks y rendimiento

| Benchmark | Qwen3.5-0.8B AndroidControlOnly |
|---|---|
| AndroidWorld seed 30 (116 tareas, desarrollo) | 12 |
| AndroidControl test, precision de paso high-level / low-level | 0.694 / 0.942 |
| Precision terminal `complete` | 0.745 |
| MMStar / MMLU | 48,9 % / 45,2 % |
| Apple M5 GPU, mediana de segundos por paso | 2,00 |

## Requisitos de hardware

- VRAM estimada: el modelo tiene 853 M de parametros; en fp16 requiere aproximadamente 1,7 GB de pesos, y en 4-bit GGUF alrededor de 0,5-0,6 GB, mas el coste del codificador de vision y del contexto.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor reporta inferencia en GPU integrada de Apple M5 con 2,00 s de mediana por paso.
- Cabe en GPU consumer: si, en tarjetas con 4 GB o mas de VRAM (RTX 3050, RTX 4060, etc.) e incluso en hardware movil con la version GGUF 4-bit.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp/Ollama mediante el GGUF de 4 bits, y endpoints compatibles segun los tags del repo.
- Latencia y throughput: 2,00 s por paso en Apple M5 GPU (mediana reportada por el autor); no se publican cifras de throughput en otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento AndroidControl | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-MobileAgent-Dev-AndroidControlOnly | 853 M | no disponible (historial 8 pasos) | 0.694 / 0.942 (high/low), complete 0.745 | Apache-2.0 | Hugging Face |
| LFM3-VL-2B-MobileAgent (mismo autor, modelo principal) | no disponible (2B aprox. por nombre) | no disponible | no disponible en la informacion | no disponible | Hugging Face |
| Qwen/Qwen3.5-0.8B (base sin fine-tuning) | 853 M | no disponible | no disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Modelo de desarrollo: el propio autor lo marca como no recomendado y dirige a LFM3-VL-2B-MobileAgent como alternativa principal.
- Riesgo de seguridad: no debe operar de forma desatendida en un telefono con cuentas reales, mensajes o pagos.
- Solo objetivos en ingles; no soporta otros idiomas.
- Una unica captura por paso y memoria limitada a los ultimos 8 pasos textuales; sin estado a mas largo plazo.
- Entrenado exclusivamente con demostraciones grabadas; nunca interactuo con un telefono real durante el entrenamiento, lo que puede provocar fallos ante estados de pantalla no vistos.
- Riesgo de alucinacion en la intencion think y en las coordenadas generadas; la rejilla 0-1000 puede introducir errores de localizacion en pantallas de alta densidad.
- Rendimiento limitado en conocimiento general: MMStar 48,9 % y MMLU 45,2 %, muy por debajo de modelos mayores.
- Licencia Apache-2.0 permite uso comercial, pero las advertencias del autor sobre uso desatendido deben respetarse en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/experimentalmachines/Qwen3.5-0.8B-MobileAgent-Dev-AndroidControlOnly
- Version GGUF 4-bit: https://huggingface.co/experimentalmachines/Qwen3.5-0.8B-MobileAgent-Dev-AndroidControlOnly-GGUF
- Modelo principal del proyecto: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent
- Dataset de entrenamiento: https://huggingface.co/datasets/experimentalmachines/MobileAgent-SFT-AndroidControl
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio del proyecto: https://github.com/experimentalmachines/lfm3-mobile-agent
- Guia de nombres: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/naming.md
- Documentacion de modelos: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/models.md
- Resultados: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/results.md
