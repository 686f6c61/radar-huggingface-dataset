# experimentalmachines/LFM3-VL-2B-MobileAgent-v4.3-dpo2

## Resumen

LFM3-VL-2B-MobileAgent-v4.3-dpo2 (renombrado por su autor como LFM3-VL-2B-MobileAgent-Dev-DPOStopMistakes) es un modelo vision-lenguaje de 1.918 millones de parámetros desarrollado por ExperimentalMachines, un proyecto independiente centrado en agentes de interfaz gráfica para Android. Se trata de un ajuste fino del modelo base LFM3-VL-2B-MobileAgent-Dev-OwnHistory, que a su vez deriva de la familia LFM3 de Liquid AI. El modelo resuelve el problema de la automatización de tareas en teléfonos Android a partir de capturas de pantalla, emitiendo una única acción JSON por paso.

La relevancia de esta ficha es doble. Por un lado, documenta una técnica concreta de alineación (DPO a nivel de paso sobre errores propios del modelo) aplicada a un agente GUI pequeño. Por otro, y de forma más importante, es un resultado negativo documentado públicamente: el modelo superó la puerta de evaluación offline pero falló la puerta online en AndroidWorld, con una ganancia de +3 tareas sobre 116 que queda dentro del ruido entre ejecuciones. El autor lo mantiene público para permitir la reproducción de resultados y recomienda explícitamente no usarlo en producción.

Arquitectónicamente es un transformer multimodal con torre de visión y proyector congelados durante el ajuste, entrenado con LoRA de rango 64 fusionado en los pesos. El contexto efectivo para el agente está limitado a la captura actual más un historial textual de 8 pasos. El modelo solo soporta inglés y se distribuye bajo la licencia LFM Open License v1.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia LFM3), torre de visión + proyector + LLM; ajuste mediante LoRA fusionado |
| Parámetros totales | 1.918.181.888 (1,92 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible explícitamente; historial de 8 pasos más una captura de hasta 880 × 880 px (unos 720 tokens de imagen) |
| Tipos de cuantización | 4-bit GGUF disponible en repo separado (LFM3-VL-2B-MobileAgent-Dev-DPOStopMistakes-GGUF) |
| Idiomas soportados | inglés |
| Licencia | LFM Open License v1.0 (heredada de Liquid AI; etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (transformers), GGUF 4-bit en repo aparte; incluye adaptador LoRA en `lora_adapter/` |
| Pipeline | image-text-to-text |
| Tamaño del repositorio | 4,1 GB |
| Entrada | Una captura de pantalla por paso + texto de usuario (objetivo, apps instaladas, últimos 8 pasos) |
| Salida | Etiquetas think con intención corta + un único JSON de acción compacto; coordenadas enteras en rejilla 0-1000 |
| Decodificación recomendada | Thinking activado, temperatura 0 |

## Arquitectura y entrenamiento

El modelo parte de LFM3-VL-2B-MobileAgent-Dev-OwnHistory, un agente multimodal que recibe una captura de pantalla y un historial textual de los últimos 8 pasos y emite una acción JSON entre un conjunto cerrado (click, long_press, input_text, scroll, open_app, navigate_back, navigate_home, keyboard_enter, wait, answer, status). La torre de visión y el proyector permanecen congelados durante todo el ajuste; solo se entrena el componente de lenguaje.

El entrenamiento de esta versión consiste en DPO a nivel de paso (beta 0,1, learning rate 1e-5) combinado con un 1,0 × SFT sobre el paso preferido, usando un LoRA de rango 64 y alpha 128 posteriormente fusionado en los pesos. Los pares de preferencia se construyeron a partir de las propias salidas del modelo OwnHistory decodificadas de forma greedy sobre sus filas de entrenamiento: donde el modelo paró demasiado pronto, omitió una parada o copió su intención anterior, se forma un par con el paso humano (preferido) frente al paso propio (rechazado). El conjunto final son 851 pares equilibrados, una reducción deliberada frente a los 4.163 errores del modelo DPOAllMistakes previo, que colapsaba tipos de acción completos. No se usaron datos de entorno, modelos profesor ni benchmarks.

La innovación técnica destacable es el uso del propio modelo como generador de errores para construir preferencias (auto-contraste sobre el mismo estado de pantalla), una variante de DPO que evita depender de un profesor externo. El resultado, sin embargo, no se tradujo en mejora online.

## Capacidades

- Generación de acciones de agente GUI sobre Android: emite un JSON compacto por paso con coordenadas normalizadas en una rejilla 0-1000.
- Comprensión de capturas de pantalla: una imagen por paso, redimensionada a un máximo de 880 × 880 px de área (unos 720 tokens de imagen).
- Razonamiento de intención breve mediante etiquetas think antes de la acción.
- Seguimiento de historial: mantiene los últimos 8 pasos en formato `n. <intención> -> <JSON de acción>`.
- Conjunto cerrado de 11 tipos de acción, incluida la respuesta a preguntas del usuario (acción `answer`) y la finalización de tareas (acción `status` con `goal_status` complete o infeasible).
- Selección de aplicaciones entre las instaladas, declaradas en el prompt.
- No soporta tool calling genérico, ni function calling fuera del esquema de acciones, ni agentes multi-paso más allá del bucle de 8 pasos.
- No soporta visión más allá de una captura por paso, ni audio, ni otros idiomas distintos del inglés.

## Casos de uso

- Investigación en alineación de agentes GUI: sirve como caso documentado de DPO a nivel de paso con pares generados por el propio modelo, útil para estudiar por qué una mejora offline no se traslada al entorno online.
- Reproducción de resultados: el modelo se mantiene público precisamente para replicar las cifras de AndroidWorld seed 30 y AndroidControl reportadas por el autor.
- Automatización de pruebas de interfaz en emulador Android: con temperatura 0 y el prompt de sistema del autor, puede generar secuencias de acciones deterministas sobre apps de prueba sin cuentas reales.
- Generación de datos sintéticos de trayectorias: sus salidas pueden usarse como ejemplos negativos o como base para construir pares de preferencia en proyectos propios de agentes móviles.
- Evaluación comparativa de agentes pequeños: con 1,92 B de parámetros y un GGUF 4-bit, es un baseline ligero para medir la brecha entre modelos de 2 B y modelos mayores en tareas de control de interfaz.
- Docencia y demostraciones: su tamaño reducido y su formato de salida estructurado lo hacen adecuado para explicar pipelines de agente visión-lenguaje en entornos controlados.
- No se recomienda para atención al cliente, automatización de producción ni ninguna tarea sobre teléfonos con cuentas, mensajes o pagos reales.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. La puerta offline se fijó el 2026-11-22 antes del entrenamiento.

| Offline (puerta) | OwnHistory | DPOStopMistakes | Umbral |
|---|---|---|---|
| Tasa de parseo | 1,000 | 1,000 | ≥ 0,99 |
| AndroidControl test, precisión de paso de alto nivel | 0,732 | 0,728 | ≥ 0,712 |
| AndroidControl, precisión terminal `complete` | 0,738 | 0,785 | ≥ 0,70 |
| Dev `answer` / dev `complete` | 0,868 / 0,812 | 0,875 / 0,838 | ≥ 0,848 / — |

| AndroidWorld seed 30 (116 tareas, desarrollo) | OwnHistory | DPOStopMistakes | Umbral |
|---|---|---|---|
| Éxitos | 18 (réplica: 19) | 21 | ganancia neta ≥ 9 sobre OwnHistory → +3, fallo |
| Falsos `complete` (terminó "hecho", el checker dice no) | 25 (réplica: 22) | 28 | ≤ 15 con ≥ 16 éxitos → fallo |

El autor señala que la ganancia de +3 está dentro del ruido: McNemar pareado p = 0,55, y frente a la réplica idéntica de OwnHistory es +2 (p = 0,69). En las tareas en las que ninguna ejecución falló, la parada del modelo es indistinguible de la de OwnHistory (falsos `complete` 26 frente a 25, p = 1,0). No se evaluó en MobileWorld ni en semillas selladas.

## Requisitos de hardware

- VRAM estimada: en fp16, unos 4 GB solo para pesos, más overhead de activaciones y de la torre de visión; en GGUF 4-bit, aproximadamente 1,2-1,5 GB de pesos.
- GPU recomendadas: cualquier GPU con 8 GB o más para fp16 (RTX 3060 12 GB, RTX 4070, RTX 4090, A10, L4); para 4-bit basta con 4-6 GB.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060 Ti, RTX 4070 y superiores; también en portátiles con 6-8 GB de VRAM usando la cuantización 4-bit.
- Opciones de despliegue: transformers (librería declarada, requiere `trust_remote_code` por el código personalizado), llama.cpp u Ollama con el GGUF 4-bit del repo separado; vLLM y TGI no están confirmados para esta arquitectura.
- Latencia y throughput: no disponibles en la información proporcionada; el modelo se usa con decodificación greedy (temperatura 0) y una sola captura por paso, lo que limita la longitud de salida a un JSON corto más una intención breve.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B-MobileAgent-v4.3-dpo2 (este) | 1,92 B | 8 pasos de historial + 1 captura | AndroidWorld seed 30: 21/116; AndroidControl paso 0,728 | LFM Open License v1.0 | Hugging Face, GGUF 4-bit |
| LFM3-VL-2B-MobileAgent-Dev-OwnHistory (base) | 1,92 B | 8 pasos de historial + 1 captura | AndroidWorld seed 30: 18-19/116; AndroidControl paso 0,732 | LFM Open License v1.0 | Hugging Face |
| LFM3-VL-2B-MobileAgent (modelo principal recomendado) | no disponible en la información | no disponible | no disponible en la información | LFM Open License v1.0 | Hugging Face |

El autor recomienda usar el modelo principal o OwnHistory en lugar de esta versión. No se dispone de datos de otros agentes GUI comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: el autor prohíbe explícitamente dejarlo actuar sin supervisión en un teléfono con cuentas, mensajes o pagos reales.
- Falló su puerta de evaluación online: la mejora offline en el último paso no se trasladó a AndroidWorld, y los falsos `complete` no se redujeron (28 frente a 22-25 de OwnHistory).
- Solo acepta objetivos en inglés; no hay soporte multilingüe.
- Una única captura por paso y sin memoria más allá de los 8 pasos de historial textual.
- No evaluado en MobileWorld ni en semillas selladas, por lo que su generalización fuera de AndroidWorld seed 30 es desconocida.
- Riesgo de alucinación relevante en el campo `app_name` de `open_app` (debe coincidir con una app instalada) y en las coordenadas, que pueden apuntar a elementos incorrectos de la pantalla.
- Sesgos: no documentados por el autor; al entrenarse solo con datos derivados de sus propias salidas y de pasos humanos, puede heredar los sesgos de distribución de esas trayectorias.
- Licencia LFM Open License v1.0: es necesario revisar sus términos antes de cualquier uso comercial; se hereda del modelo base de Liquid AI y no es una licencia OSI estándar.
- Requiere `trust_remote_code` en transformers por el código personalizado de la arquitectura `lfm3_vl`.
- El repositorio incluye un adaptador LoRA en `lora_adapter/`, pero los pesos principales ya lo tienen fusionado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-v4.3-dpo2
- Modelo base (OwnHistory): https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-OwnHistory
- Modelo principal recomendado: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent
- Versión GGUF 4-bit: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-DPOStopMistakes-GGUF
- Repositorio del proyecto: https://github.com/experimentalmachines/lfm3-mobile-agent
- Documentación de modelos: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/models.md
- Resultados: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/results.md
- Guía de nombres: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/naming.md
