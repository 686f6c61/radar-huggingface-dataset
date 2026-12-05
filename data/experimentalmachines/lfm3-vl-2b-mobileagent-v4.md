# experimentalmachines/LFM3-VL-2B-MobileAgent-v4

## Resumen

LFM3-VL-2B-MobileAgent es un modelo vision-lenguaje de 1.918 millones de parámetros (aproximadamente 2B) desarrollado por experimentalmachines, obtenido mediante un ajuste fino con LoRA del modelo base LiquidAI/LFM3-VL-2B. Su propósito es actuar como agente autónomo que opera un teléfono Android a partir de una única captura de pantalla por paso, generando acciones estructuradas en JSON (toques, desplazamientos, entrada de texto, apertura de apps, etc.).

El modelo resuelve el problema de la automatización de tareas en interfaces móviles mediante razonamiento visual y planificación multi-paso. Se inicializa desde el modelo base y se entrena sobre el dataset MobileAgent-SFT, que incluye episodios de navegación y respuesta, reglas de decisión entre responder y completar, y una lista de aplicaciones instaladas en el prompt. La versión v4 es la recomendada por el autor y la evaluada sobre las semillas reservadas de AndroidWorld.

La relevancia actual radica en su eficiencia: con solo 2B parámetros y cuantización de 4 bits (GGUF de 1,30 GB con proyector visual), logra ejecutarse en hardware móvil y de consumo, con latencias de aproximadamente 39 segundos por paso en CPU de teléfono de gama alta y 2,96 segundos por paso en GPU Apple M5. Compite con modelos más grandes como GUI-Owl-1.5-2B y MAI-UI-2B en tareas de agente GUI.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (lfm3_vl), transformer con torre visual congelada y modelo de lenguaje ajustado con LoRA |
| Parámetros totales | 1.918.181.888 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit GGUF (1,30 GB con proyector visual); safetensors en precisión completa |
| Idiomas soportados | en (inglés) |
| Licencia | lfm1.0 (other) |
| Formato de pesos | safetensors, GGUF, adaptador LoRA en `lora_adapter/` |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-VL-2B (commit `23387be`) y aplica un ajuste supervisado con LoRA de rango 64 y alpha 128 únicamente sobre el modelo de lenguaje, manteniendo congelada la torre visual. El adaptador se fusiona en los pesos finales y también se distribuye por separado en `lora_adapter/`. El entrenamiento consistió en 1.250 pasos con 32 filas por paso, tasa de aprendizaje 2e-4, lo que equivale a 0,43 épocas sobre 92.229 filas, ejecutado en una única GPU A100.

Los datos provienen del dataset MobileAgent-SFT (commit `3375539`), que incorpora filas de FilledIntents en el prompt v4, 2.386 episodios de navegar-y-responder (preguntas y respuestas generadas por Qwen3-VL-8B-Instruct, confirmadas con una segunda llamada y una verificación estricta de tipos) y respuestas ScreenQA más cortas. El prompt de sistema define reglas explícitas para decidir entre `answer` y `status`, lista las aplicaciones instaladas y limita el historial a los últimos 8 pasos. No se utilizaron tareas, variantes, trayectorias ni verificadores de AndroidWorld durante el entrenamiento.

La innovación principal es el formato de salida compacto: una etiqueta think con la intención seguida de una única acción JSON con coordenadas normalizadas en una rejilla de 0 a 1000. La imagen se redimensiona a un máximo de 880 × 880 píxeles de área (aproximadamente 720 tokens de imagen). La decodificación se realiza con thinking activado y temperatura 0.

## Capacidades

- Generación de acciones de agente GUI en formato JSON compacto: click, long_press, input_text, scroll, open_app, navigate_back, navigate_home, keyboard_enter, wait, answer y status.
- Razonamiento visual a partir de una captura de pantalla por paso, con coordenadas normalizadas sobre una rejilla de 0 a 1000.
- Planificación multi-paso con historial de los últimos 8 pasos en formato `n. <intent> -> <action JSON>`.
- Decisión entre responder una pregunta (`answer`) o finalizar una tarea (`status` con `complete` o `infeasible`), con reglas explícitas en el prompt.
- Reconocimiento y uso de la lista de aplicaciones instaladas para evitar inventar nombres de apps.
- Respuesta a preguntas de ScreenQA con formato corto y coincidencia estricta.
- Capacidades multilingües limitadas al inglés.
- Modo thinking activado mediante etiquetas think en la salida.
- Soporte de tool calling implícito a través del esquema de acciones JSON predefinido.
- Capacidad de respuesta a preguntas dentro de la interfaz (6 de 25 tareas de pregunta en la semilla 30).

## Casos de uso

- Automatización de pruebas de aplicaciones Android: el modelo puede ejecutar secuencias de acciones sobre una app real para validar flujos de usuario, gracias a su formato de salida JSON estructurado y su capacidad de razonamiento visual paso a paso.
- Agente de accesibilidad para usuarios con movilidad reducida: interpreta la pantalla y ejecuta acciones por voz o texto, con latencias de aproximadamente 39 segundos por paso en CPU móvil y 2,96 segundos en GPU Apple M5.
- Asistente de atención al cliente en apps móviles: gestiona conversaciones multi-turno y puede navegar por la interfaz para responder preguntas, usando la acción `answer` con formato corto y la lista de apps instaladas para evitar alucinaciones de nombres.
- Automatización de tareas repetitivas en el teléfono: el modelo puede abrir apps, introducir texto, desplazarse y completar formularios siguiendo un objetivo en lenguaje natural, con historial de 8 pasos para mantener coherencia.
- Evaluación de agentes GUI en investigación: sirve como referencia ligera (2B) para comparar con modelos mayores en benchmarks como AndroidWorld y MobileWorld, con resultados reproducibles en semillas reservadas.
- Despliegue en dispositivos de borde: su cuantización 4-bit GGUF de 1,30 GB permite ejecución en teléfonos de gama alta y GPUs de consumo, adecuado para prototipos de agentes móviles sin infraestructura en la nube.
- Generación de datos sintéticos de trayectorias: el modelo puede producir episodios de navegación y respuesta que sirvan para entrenar o evaluar otros agentes, dado su formato de salida tipado y verificable.

## Benchmarks y rendimiento

| Benchmark | Main | GUI-Owl-1.5-2B | MAI-UI-2B |
|---|---|---|---|
| AndroidWorld semillas reservadas 7 / 1234 / 2026 (348 tareas) | 54 (18 / 17 / 19) | 47 | no ejecutado |
| AndroidWorld semilla 30 (116 tareas, desarrollo) | 18 | 23 | 32 |
| MobileWorld (105 tareas GUI en inglés) | 6 | 22 | 11 |
| CPU de teléfono (Snapdragon 8 Elite Extreme Gen 6), segundos por paso | ~39 | ~1.100 | ~1.063 |
| GPU Apple M5, mediana de segundos por paso del modelo | 2,96 | 7,00 | 9,35 |

- Main vs GUI-Owl en semillas reservadas: +2,0 puntos, IC 95% [−4,5; +8,6], p = 0,60. No inferior en el margen preregistrado de −6,9 puntos; superioridad no demostrada.
- La ventaja proviene de plantillas cuyo texto de objetivo no cambia con la semilla. En las 78 plantillas cuyo texto sí cambia, Main y GUI-Owl están igualados (32 vs 33).
- MobileWorld: GUI-Owl es claramente mejor (p = 3 × 10⁻⁵).
- Offline: precisión de paso alto/bajo nivel en AndroidControl test de 0,728 / 0,908; coincidencia estricta de respuesta en 136 preguntas reservadas de 0,868, con 0 respuestas falsas en 80 controles de objetivo de acción; MMStar / MMLU 52,9% / 50,4% (sin cambio significativo respecto al modelo base).
- Responde 6 de las 25 tareas de pregunta en la semilla 30 (los modelos Dev anteriores: 0).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,30 GB en cuantización 4-bit GGUF con proyector visual; en safetensors de precisión completa, alrededor de 4 GB (tamaño del repo 4,1 GB).
- GPU recomendadas: A100 para entrenamiento (una unidad utilizada); para inferencia, GPU Apple M5 (2,96 s/paso), GPUs de consumo con al menos 4-6 GB de VRAM.
- Cabe en GPU de consumo: sí, en cuantización 4-bit GGUF; también en CPU de teléfono de gama alta (Snapdragon 8 Elite Extreme Gen 6, ~39 s/paso).
- Opciones de despliegue: llama.cpp (usado en la evaluación con GGUF 4-bit), transformers, vLLM y TGI no confirmados en la información disponible.
- Latencia y throughput: ~39 s/paso en CPU móvil, 2,96 s/paso en GPU Apple M5; GUI-Owl tarda ~198 s y MAI-UI ~183 s en el mismo límite de 1.024 tokens en CPU móvil.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | AndroidWorld (semillas reservadas) | MobileWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LFM3-VL-2B-MobileAgent (Main) | 1,918B | no disponible | 54 | 6 | lfm1.0 | Hugging Face |
| GUI-Owl-1.5-2B | ~2B | no disponible | 47 | 22 | no disponible | no disponible |
| MAI-UI-2B | ~2B | no disponible | no ejecutado | 11 | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de investigación: la model card indica explícitamente que es un modelo research; no se garantiza su robustez en producción.
- Superioridad no demostrada frente a GUI-Owl en semillas reservadas (p = 0,60); la ventaja se concentra en plantillas con texto de objetivo fijo.
- Rendimiento claramente inferior a GUI-Owl en MobileWorld (6 vs 22, p = 3 × 10⁻⁵).
- Solo soporta inglés; no hay capacidades multilingües.
- Riesgo de alucinación en nombres de aplicaciones mitigado parcialmente por la lista de apps instaladas en el prompt, pero no eliminado.
- Respuesta a preguntas limitada: 6 de 25 tareas de pregunta en la semilla 30.
- Licencia lfm1.0 con restricciones para uso comercial; es necesario revisar el archivo LICENSE antes de desplegar en producción.
- Contexto limitado a los últimos 8 pasos del historial, lo que puede afectar tareas de horizonte largo.
- Formato de salida rígido: requiere respetar el esquema JSON y las coordenadas normalizadas 0-1000; desviaciones pueden romper la integración.
- Evaluación realizada con una captura por paso y temperatura 0; el comportamiento puede variar con otras configuraciones de decodificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-v4
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/experimentalmachines/MobileAgent-SFT
- Versión GGUF para teléfono: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-GGUF
- Modelo previo (Dev-FilledIntents): https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-FilledIntents
- Guía de nombres: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/naming.md
- Repositorio del proyecto: https://github.com/ExperimentalMachines/lfm3-mobile-agent
- Licencia: LICENSE (incluido en el repositorio del modelo)
