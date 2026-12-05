# experimentalmachines/Qwen3.5-2B-MobileAgent-v1

## Resumen

Qwen3.5-2B-MobileAgent-v1 es un ajuste fino del modelo base Qwen/Qwen3.5-2B desarrollado por experimentalmachines para actuar como agente de interfaz grafica en telefonos Android. El modelo recibe una captura de pantalla y un objetivo en lenguaje natural, y emite una unica accion siguiente en formato JSON compacto (clic, desplazamiento, entrada de texto, navegacion, etc.), con coordenadas normalizadas en una rejilla de 0 a 1000. Se trata de un modelo de tipo image-text-to-text de 2.213.241.664 parametros, entrenado mediante LoRA SFT sobre el conjunto AndroidControl.

El modelo es un modelo de desarrollo, conservado unicamente para reproducir resultados, y el propio autor recomienda no usarlo en produccion, sino emplear LFM3-VL-2B-MobileAgent como modelo principal del proyecto. Su interes tecnico radica en que sirve como comparacion controlada de modelos base: se entreno con exactamente la misma receta y los mismos datos que la variante basada en LFM3, lo que permite aislar el efecto del modelo de partida.

La relevancia actual es doble: por un lado, demuestra que un modelo de 2B de parametros puede abordar tareas de control de interfaz movil con precision de paso alta (0,734 en nivel alto y 0,949 en nivel bajo sobre AndroidControl test); por otro, documenta de forma transparente el coste computacional en hardware de consumo, con 4,20 segundos por paso en una GPU Apple M5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Qwen3.5-2B, con torre de vision congelada |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (historico de texto limitado a los ultimos 8 pasos) |
| Tipos de cuantizacion | 4-bit GGUF (version publicada aparte); pesos originales en safetensors |
| Idiomas soportados | ingles |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3.5-2B) |
| Formato de pesos | safetensors (transformers); GGUF 4-bit en repo separado; adaptador LoRA en `lora_adapter/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer multimodal con torre de vision que procesa una captura de pantalla por paso, redimensionada a un maximo de 880 x 880 pixeles de area (aproximadamente 720 tokens de imagen). El ajuste se realizo mediante LoRA SFT de rango 64 y alpha 128 aplicado unicamente al modelo de lenguaje, manteniendo la torre de vision congelada; posteriormente el adaptador se fusiono en los pesos finales y se conservo una copia en `lora_adapter/`.

El entrenamiento consistio en 1.250 pasos con batches de 32 filas y una tasa de aprendizaje de 2e-4, sobre el dataset MobileAgent-SFT-AndroidControl (99.216 filas derivadas de AndroidControl). La receta y los datos son identicos a los de la variante LFM3-VL-2B-AndroidControlOnly, de modo que el experimento aisla el efecto del modelo base. La decodificacion recomendada es con modo de razonamiento activado y temperatura 0, generando primero una intencion breve entre etiquetas think y despues una unica accion JSON.

## Capacidades

- Generacion de acciones de interfaz movil en formato JSON compacto: click, long_press, input_text, scroll, open_app, navigate_back, navigate_home, keyboard_enter, wait, answer y status (complete o infeasible).
- Localizacion visual de elementos: emite coordenadas enteras normalizadas en una rejilla de 0 a 1000 sobre la captura de pantalla.
- Razonamiento breve previo a la accion: produce una intencion corta entre etiquetas think antes de la accion.
- Comprension de objetivos en lenguaje natural y de un historico de los ultimos 8 pasos en formato `n. <intent> -> <action JSON>`.
- Respuesta a preguntas sobre el contenido de la pantalla mediante la accion `answer`.
- Deteccion de finalizacion o inviabilidad de la tarea mediante la accion `status`.
- Capacidades multimodales de vision y texto heredadas del modelo base (MMLU 53,7% y MMStar 57,3% en la evaluacion del autor).
- No dispone de tool calling generico ni de soporte de agentes multi-paso fuera del bucle de control de pantalla descrito.

## Casos de uso

- Evaluacion comparativa de modelos base para agentes GUI: el modelo permite reproducir el mismo entrenamiento sobre Qwen3.5-2B y contrastarlo con LFM3-VL-2B, aislando el efecto del modelo de partida en tareas AndroidControl.
- Investigacion en control de interfaz movil: sirve como linea base reproducible para estudiar tecnicas de SFT con LoRA sobre datos de demostraciones grabadas.
- Automatizacion de pruebas de aplicaciones Android: en entornos de laboratorio y con dispositivos emulados, puede generar secuencias de acciones para recorrer flujos de la interfaz y detectar regresiones.
- Prototipado de asistentes de accesibilidad: el modelo puede interpretar la pantalla y proponer la siguiente accion para usuarios con dificultades de interaccion, siempre con supervision humana.
- Generacion de datos sinteticos de interaccion: las acciones y las intenciones producidas pueden emplearse para ampliar conjuntos de entrenamiento de agentes moviles.
- Despliegue en hardware de consumo para experimentacion: con la version GGUF de 4 bits y 4,20 segundos por paso en una GPU Apple M5, es viable iterar en local sin infraestructura dedicada.
- Analisis de robustez de agentes GUI: al ser un modelo de 2B con precision de paso alta, permite medir el impacto del tamano del modelo en tareas de localizacion y planificacion de acciones.

## Benchmarks y rendimiento

| Benchmark | Qwen3.5-2B AndroidControlOnly | LFM3-VL-2B AndroidControlOnly |
|---|---|---|
| AndroidWorld seed 30 (116 tareas, desarrollo) | 16 | 15 |
| AndroidControl test, precision de paso alto / bajo | 0,734 / 0,949 | 0,715 / 0,948 |
| Precision terminal `complete` | 0,784 | 0,792 |
| MMStar / MMLU | 57,3% / 53,7% | 57,1% / 49,5% |
| Apple M5 GPU, mediana de segundos por paso | 4,20 | 2,66 |

Los dos modelos base, entrenados con los mismos datos y la misma receta, obtienen resultados muy cercanos; la diferencia principal es de velocidad, con LFM3 aproximadamente 1,6 veces mas rapido por paso en el Mac.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2,21B parametros, los pesos en safetensors ocupan aproximadamente 4,4 GB en bf16 y alrededor de 1,2-1,5 GB en cuantizacion GGUF de 4 bits.
- GPU recomendadas: no disponible; el autor solo reporta mediciones en una GPU Apple M5 (mediana de 4,20 segundos por paso).
- Cabe en GPU de consumo: si, por tamano, aunque el dato no se confirma en la informacion disponible.
- Opciones de despliegue: transformers (libreria declarada), GGUF de 4 bits para llama.cpp u Ollama, y endpoints compatibles segun los tags del repositorio.
- Latencia y throughput: 4,20 segundos por paso (mediana) en Apple M5 GPU; no se publican mas cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AndroidControl (alto / bajo) | MMStar / MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-2B-MobileAgent-v1 | 2,21B | no disponible | 0,734 / 0,949 | 57,3% / 53,7% | Apache-2.0 | Hugging Face |
| LFM3-VL-2B-MobileAgent-Dev-AndroidControlOnly | no disponible | no disponible | 0,715 / 0,948 | 57,1% / 49,5% | no disponible | Hugging Face |
| Qwen/Qwen3.5-2B (base) | no disponible | no disponible | no aplica (sin ajuste) | no disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Modelo de desarrollo: el autor lo mantiene solo para reproducir resultados y recomienda no usarlo; el modelo principal del proyecto es LFM3-VL-2B-MobileAgent.
- No debe operar de forma desatendida en telefonos con cuentas reales, mensajes o pagos.
- Solo acepta objetivos en ingles.
- Procesa una unica captura de pantalla por paso y no tiene memoria mas alla del historico de texto de los ultimos 8 pasos.
- Entrenado exclusivamente con demostraciones grabadas; nunca ha interactuado con un telefono real durante el entrenamiento, lo que puede provocar un comportamiento fuera de distribucion en entornos dinamicos.
- Riesgo de alucinacion en la localizacion de elementos y en la interpretacion de pantallas no vistas durante el entrenamiento.
- Licencia Apache-2.0 heredada del modelo base, que permite uso comercial, pero el estado de desarrollo desaconseja su empleo en produccion.
- No se documentan sesgos especificos ni resultados de seguridad en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/experimentalmachines/Qwen3.5-2B-MobileAgent-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Version GGUF 4-bit: https://huggingface.co/experimentalmachines/Qwen3.5-2B-MobileAgent-Dev-AndroidControlOnly-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/experimentalmachines/MobileAgent-SFT-AndroidControl
- Modelo principal recomendado: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent
- Repositorio del proyecto: https://github.com/experimentalmachines/lfm3-mobile-agent
- Guia de nombres: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/naming.md
- Documentacion de modelos: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/models.md
- Resultados: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/results.md
