# experimentalmachines/LFM3-VL-2B-MobileAgent-v4.4-C

## Resumen

LFM3-VL-2B-MobileAgent-v4.4-C (nombre actual: LFM3-VL-2B-MobileAgent-Dev-MemGUIContinuedSFT) es un modelo de visión-lenguaje de 1.918 millones de parámetros desarrollado por experimentalmachines como agente de uso de telefonía Android basado exclusivamente en capturas de pantalla. Se trata de un ajuste fino mediante LoRA SFT sobre el modelo base LFM3-VL-2B-MobileAgent, que a su vez deriva del LFM3-VL-2B de LiquidAI. El modelo recibe una captura de pantalla y un objetivo en lenguaje natural, y emite una única acción JSON compacta sobre una rejilla normalizada de 0 a 1000.

La relevancia de esta versión concreta es limitada: el propio autor la marca explícitamente como modelo de desarrollo, conservado únicamente para reproducibilidad y no recomendado para uso general. La receta añade 500 pasos de entrenamiento sobre una mezcla al 50% de filas MemGUI y 50% de filas del modelo principal, con el objetivo de mejorar el comportamiento en tareas largas y la detención en el momento correcto. Sin embargo, falló una de las comprobaciones del gate offline pre-registrado de la ronda (paradas prematuras en pasos tardíos de AndroidControl) y no se llegó a evaluar online.

El modelo es relevante como artefacto de investigación en el ámbito de los agentes GUI móviles: documenta con rigor científico qué mejoró (precisión en tareas largas y detección del final real) y qué no (paradas prematuras), con resultados medidos frente al modelo principal. Para producción, el autor remite al modelo base LFM3-VL-2B-MobileAgent.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (familia LFM3-VL), con torre de visión congelada durante el ajuste |
| Parámetros totales | 1.918.181.888 (≈1,92 B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (historial de texto limitado a los últimos 8 pasos) |
| Tipos de cuantización | GGUF Q4_K_M (con proyector de visión) disponible en repo separado; bf16 para evaluación |
| Idiomas soportados | Inglés (en) |
| Licencia | LFM Open License v1.0 (license_name: lfm1.0) |
| Formato de pesos | safetensors (transformers), GGUF; adaptador LoRA incluido en `lora_adapter/` |

## Arquitectura y entrenamiento

El modelo es un transformer visión-lenguaje de la familia LFM3-VL, inicializado desde LFM3-VL-2B-MobileAgent (que a su vez parte de LiquidAI/LFM3-VL-2B). La entrada visual es una única captura de pantalla por paso, redimensionada a un máximo de 880 × 880 píxeles de área. La entrada textual combina el objetivo (`Goal: …`), las aplicaciones instaladas (`Installed apps: …`), los últimos 8 pasos (`Previous steps:`) y la pregunta `What is the next action?`. La salida es un bloque con etiquetas think que contiene una intención breve seguida de una única acción JSON en una rejilla de 0 a 1000.

El entrenamiento consistió en un ajuste LoRA SFT de rango 64 y alpha 128 aplicado sobre los pesos fusionados del modelo principal, con la torre de visión congelada. Se ejecutaron 500 pasos con 32 filas por paso, tasa de aprendizaje 1e-4 con calentamiento, fase estable y decaimiento corto, en una única GPU A100. Los datos provienen de MobileAgent-SFT (commit 3375539) y MobileAgent-SFT-MemGUI (commit 2b481ae3, filas MemGUI-3K filtradas para excluir aplicaciones de AndroidWorld, MobileWorld y AndroidLab). El adaptador resultante se fusionó en los pesos finales y también se conserva por separado.

## Capacidades

- Generación de acciones de agente GUI sobre Android a partir de una captura de pantalla y un objetivo en lenguaje natural.
- Producción de acciones estructuradas JSON: click, long_press, input_text, scroll, open_app, navigate_back, navigate_home, keyboard_enter, wait, answer y status.
- Razonamiento breve previo a la acción mediante etiquetas think (intención corta antes del JSON).
- Detección de finalización de tarea mediante `status: complete|infeasible` y respuesta a preguntas mediante `answer`.
- Manejo de coordenadas normalizadas en rejilla 0–1000, independiente de la resolución de la captura.
- Seguimiento de contexto de hasta 8 pasos previos en texto (sin memoria visual más allá de la captura actual).
- Capacidad multilingüe: únicamente inglés.
- No soporta tool calling genérico ni function calling fuera del esquema de acciones predefinido.
- Sin capacidades de audio ni de vídeo.

## Casos de uso

- Investigación en agentes GUI móviles: sirve como punto de comparación reproducible frente al modelo principal LFM3-VL-2B-MobileAgent en experimentos de tareas largas, gracias a que sus resultados offline están documentados y su receta es pública.
- Automatización de pruebas de interfaz en Android: el modelo puede generar secuencias de acciones (click, scroll, input_text) sobre capturas para pilotar pruebas end-to-end en emuladores, siempre bajo supervisión.
- Evaluación de técnicas de continuación de SFT: al ser un artefacto de desarrollo con gate pre-registrado, es útil para estudiar el efecto de 500 pasos adicionales sobre una mezcla MemGUI/Main en el comportamiento de parada.
- Extracción de intenciones de usuario en pantalla: el bloque think permite depurar por qué el modelo elige una acción concreta, útil en análisis de fallos de agentes.
- Prototipado de asistentes de accesibilidad: con supervisión humana, puede sugerir la siguiente acción en una app Android a partir de una captura, aunque su licencia y estado de desarrollo limitan el uso real.
- Estudio de detección de fin de tarea: los datos de `complete` al último paso real (47,7% frente a 12,2% del principal) lo hacen útil para investigar cuándo un agente debe detenerse en trayectorias largas.

## Benchmarks y rendimiento

Evaluación offline con Transformers en bf16, decodificación greedy y los mismos splits pre-renderizados para el modelo principal y los candidatos.

| Métrica | MemGUIContinuedSFT | Main | Umbral del gate |
|---|---|---|---|
| AndroidControl test, precisión de paso de alto nivel | 0,724 | 0,727 | ≥ 0,707 |
| `dev_answer` / `dev_complete` | 0,875 / 0,788 | 0,890 / 0,763 | ≥ 0,840 / ≥ 0,713 |
| AndroidControl pasos ≥ 4: `status` predicho | 9,8% | 9,0% | ≤ 6,0% |
| AndroidLens precisión de paso en pasos ≥ 10 | 0,413 | 0,367 | ≥ 0,347 |
| AndroidLens precisión de paso, todos los pasos | 0,444 | 0,414 | — |
| AndroidLens `complete` en el último paso real | 47,7% | 12,2% | — |
| MemGUI dev precisión de paso | 0,698 | 0,421 | — |

El modelo mejoró en precisión de tareas largas y en la detección del final real, pero incumplió el umbral de paradas prematuras en pasos tardíos de AndroidControl (9,8% frente al máximo del 6,0%), lo que motivó su no promoción. No se ejecutó evaluación online ni sobre AndroidWorld o MobileWorld.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 4 GB para pesos (1,92 B parámetros) más overhead de activaciones y proyector de visión; en la práctica, 6–8 GB en una GPU consumer reciente.
- VRAM estimada en GGUF Q4_K_M: alrededor de 1,5–2 GB para pesos, más el proyector de visión; cabe en GPUs de 4 GB o incluso en CPU con llama.cpp.
- GPU recomendadas: A100 (usada en el entrenamiento), H100, RTX 4090, RTX 3090, RTX 4080; también válidas RTX 3060 12 GB o superiores para bf16.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 8 GB o más en bf16, y con 4 GB en cuantización Q4_K_M.
- Opciones de despliegue: transformers (librería declarada, requiere `trust_remote_code` por el tag `custom_code`), llama.cpp u Ollama con el GGUF Q4_K_M publicado, y potencialmente vLLM si se valida el soporte de la arquitectura lfm3_vl.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado | Notas |
|---|---|---|---|---|---|
| LFM3-VL-2B-MobileAgent-v4.4-C (este) | 1,92 B | No disponible (historial 8 pasos) | LFM Open License v1.0 | Desarrollo, no promovido | Falló el gate de paradas prematuras |
| LFM3-VL-2B-MobileAgent (Main) | 1,92 B | No disponible (historial 8 pasos) | LFM Open License v1.0 | Evaluado y recomendado | Mejor `dev_answer`/`dev_complete`; peor en tareas largas |
| LiquidAI/LFM3-VL-2B | 2 B (aprox.) | No disponible | LFM Open License v1.0 | Modelo base generalista | Sin ajuste específico para agentes Android |

No se dispone de datos comparativos con otros agentes GUI móviles de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación no promovido: el autor desaconseja su uso y remite a LFM3-VL-2B-MobileAgent para producción.
- No debe dejarse actuar sin supervisión en un teléfono con cuentas reales, mensajes o pagos.
- No evaluado en AndroidWorld ni MobileWorld; solo en AndroidControl, AndroidLens y MemGUI.
- Paradas prematuras en pasos tardíos de AndroidControl (9,8% frente al máximo del 6,0%), aproximadamente la mitad de ellas un paso antes del final real.
- Idiomas: solo inglés, tanto en objetivos como en aplicaciones.
- Memoria limitada: una captura por paso y únicamente 8 pasos de historial textual; sin memoria visual más allá de la captura actual.
- Riesgo de alucinación en la selección de aplicaciones o coordenadas, especialmente en pantallas no vistas durante el entrenamiento.
- Licencia LFM Open License v1.0: revisar condiciones para uso comercial antes de desplegar.
- Requiere `trust_remote_code` por el código personalizado de la arquitectura lfm3_vl.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-v4.4-C
- Modelo base (recomendado): https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent
- GGUF Q4_K_M: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-MemGUIContinuedSFT-GGUF
- Modelo original de LiquidAI: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Repositorio del proyecto: https://github.com/experimentalmachines/lfm3-mobile-agent
- Guía de nombres: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/naming.md
- Resultados completos: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/results.md
- Pre-registro de la ronda 6: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/preregistrations/round-06-long-trajectories.md
- Dataset MobileAgent-SFT: https://huggingface.co/datasets/experimentalmachines/MobileAgent-SFT
- Dataset MobileAgent-SFT-MemGUI: https://huggingface.co/datasets/experimentalmachines/MobileAgent-SFT-MemGUI
