# experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-MemGUI

## Resumen

LFM3-VL-2B-MobileAgent-Dev-MemGUI es un modelo de visión-lenguaje de 1.918 millones de parámetros (aproximadamente 2B) especializado en actuar como agente que opera un teléfono Android a partir de capturas de pantalla. Lo desarrolla ExperimentalMachines como derivado del modelo base LiquidAI/LFM3-VL-2B, mediante un ajuste fino supervisado con LoRA sobre el modelo de lenguaje (torre de visión congelada) y posterior fusión de los pesos. Se trata de un modelo de desarrollo, no promocionado, que se conserva únicamente para reproducir resultados.

El modelo recibe una captura de pantalla por paso, junto con el objetivo del usuario, la lista de aplicaciones instaladas y el historial de los últimos 8 pasos, y emite una única acción en formato JSON sobre una rejilla normalizada de 0 a 1000. La receta parte del modelo principal (LFM3-VL-2B-MobileAgent) y añade 8.505 filas del conjunto MemGUI, con trayectorias largas y autocorrectivas, para mejorar el comportamiento en tareas de muchos pasos.

Su relevancia es acotada: es un artefacto de investigación que documenta un experimento de entrenamiento concreto. No superó la puerta de evaluación preregistrada de su ronda (falló en un criterio sobre paradas prematuras en pasos tardíos de AndroidControl), por lo que no se recomienda su uso en producción ni como sustituto del modelo principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (LFM3-VL), ajuste LoRA sobre el modelo de lenguaje, torre de visión congelada y fusionada en los pesos |
| Parametros totales | 1.918.181.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; el historial textual se limita a los últimos 8 pasos |
| Tipos de cuantizacion | 4-bit GGUF Q4_K_M (con proyector de visión) publicado como repo aparte; entrenamiento en bf16 |
| Idiomas soportados | en (inglés) |
| Licencia | lfm1.0 (LFM Open License v1.0, heredada del modelo base) |
| Formato de pesos | safetensors (transformers, custom_code); GGUF en el repo -GGUF; adaptador LoRA en `lora_adapter/` |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-VL-2B (commit `23387be`) y aplica un ajuste fino supervisado con LoRA de rango 64 y alpha 128 exclusivamente sobre el modelo de lenguaje, manteniendo congelada la torre de visión; el adaptador se fusiona después en los pesos finales (aunque se conserva una copia en `lora_adapter/`). El entrenamiento consistió en 1.250 pasos con 32 filas por paso, tasa de aprendizaje 2e-4 con decaimiento coseno, ejecutado en una única GPU A100.

Los datos combinan el conjunto MobileAgent-SFT (commit `3375539`) con MobileAgent-SFT-MemGUI (commit `2b481ae3`), del que se usaron 8.505 filas MemGUI aplicadas dos veces. Estas filas contienen trayectorias largas y autocorrectivas, filtradas para excluir aplicaciones de AndroidWorld, MobileWorld y AndroidLab. El objetivo declarado era mejorar la precisión en tareas largas y el momento de finalización en tareas de muchos pasos.

## Capacidades

- Generación de acciones de interfaz de usuario sobre Android a partir de capturas de pantalla, en formato JSON compacto sobre rejilla 0-1000.
- Modo de razonamiento breve: emite un bloque con etiquetas think que contiene la intención del paso antes de la acción.
- Tipos de acción soportados: click, long_press, input_text, scroll (en cuatro direcciones), open_app, navigate_back, navigate_home, keyboard_enter, wait, answer y status (complete/infeasible).
- Comprensión de texto en pantalla y de la disposición visual de la interfaz a partir de una única captura por paso.
- Seguimiento de historial textual de los últimos 8 pasos para tareas de varios turnos.
- Capacidad de autocorrección en trayectorias largas, reforzada por los datos MemGUI.
- Soporte de tool calling / function calling: no disponible como tal; la salida es una acción estructurada, no llamadas a funciones arbitrarias.
- Capacidades multilingües: limitadas al inglés.
- Capacidades de audio o vídeo: no disponibles.

## Casos de uso

- Automatización de pruebas de interfaz en Android: el modelo puede generar secuencias de acciones sobre una app para recorrer flujos de usuario y detectar fallos de navegación, aprovechando su salida JSON estructurada.
- Investigación en agentes GUI: sirve como punto de comparación reproducible frente al modelo principal para estudiar el efecto de trayectorias largas y autocorrectivas en el rendimiento.
- Reproducción de experimentos: al conservarse los pesos y el adaptador LoRA, permite replicar exactamente la evaluación offline documentada en la model card.
- Prototipado de asistentes de accesibilidad: puede traducir un objetivo en lenguaje natural a acciones concretas sobre la pantalla, útil para explorar interfaces controladas por voz o texto.
- Análisis de paradas prematuras: su comportamiento documentado en pasos tardíos lo hace útil para estudiar cuándo un agente decide finalizar una tarea antes de tiempo.
- Extracción de información de pantallas: mediante la acción `answer`, puede responder preguntas cuyo dato está visible en la captura, en un formato breve y controlado.
- Evaluación comparativa de recetas de ajuste: permite medir el impacto de añadir datos MemGUI frente a la receta principal en conjuntos como AndroidLens o AndroidControl.

## Benchmarks y rendimiento

Los resultados proceden de la evaluación offline del autor: Transformers en bf16, decodificación greedy y los mismos splits pre-renderizados para el modelo principal y los candidatos.

| Métrica | MemGUI | Main | Umbral de la puerta |
|---|---|---|---|
| AndroidControl test, precisión de paso de alto nivel | 0,729 | 0,727 | ≥ 0,707 |
| `dev_answer` / `dev_complete` | 0,890 / 0,700 | 0,890 / 0,763 | ≥ 0,840 / ≥ 0,713 |
| AndroidControl pasos ≥ 4: `status` predicho | 8,5% | 9,0% | ≤ 6,0% |
| AndroidLens precisión de paso en pasos ≥ 10 | 0,401 | 0,367 | ≥ 0,347 |
| AndroidLens precisión de paso, todos los pasos | 0,448 | 0,414 | — |
| AndroidLens `complete` en el último paso real | 21,5% | 12,2% | — |
| MemGUI dev precisión de paso | 0,668 | 0,421 | — |

El modelo mejoró en precisión de tareas largas y en la finalización en el último paso real, pero no superó el criterio sobre paradas prematuras en pasos tardíos de AndroidControl, lo que motivó que no se promocionara.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 GB en bf16 para los pesos (1.918 millones de parámetros), más el coste de activaciones y del proyector de visión; el repo ocupa 4,1 GB.
- En cuantización 4-bit GGUF Q4_K_M cabe holgadamente en GPUs de consumo con 6-8 GB de VRAM.
- GPU recomendadas: A100 (usada en el entrenamiento), H100 para mayor throughput; RTX 4090, RTX 3090 o RTX 4060 Ti de 16 GB para inferencia local en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8 GB en bf16 y desde 6 GB en 4-bit.
- Opciones de despliegue: transformers (librería declarada, con `custom_code`), llama.cpp u Ollama mediante el GGUF publicado, y servidores compatibles con endpoints según la etiqueta `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B-MobileAgent-Dev-MemGUI | 1,918 B | no disponible (historial de 8 pasos) | Agente Android con capturas | lfm1.0 | Hugging Face (repo de desarrollo) |
| LFM3-VL-2B-MobileAgent (Main) | ~2 B | no disponible (historial de 8 pasos) | Agente Android con capturas | lfm1.0 | Hugging Face (modelo evaluado y recomendado) |
| LiquidAI/LFM3-VL-2B | ~2 B | no disponible | Modelo base visión-lenguaje | lfm1.0 | Hugging Face |

El modelo principal es la alternativa directa: obtiene mejor `dev_complete` (0,763 frente a 0,700) y mejor control de paradas prematuras, aunque peor precisión en tareas largas de AndroidLens. El modelo base carece de la especialización en acciones de interfaz.

## Limitaciones y advertencias

- Modelo de investigación no promocionado: no debe emplearse de forma desatendida en un teléfono con cuentas reales, mensajes o pagos.
- No se evaluó en AndroidWorld ni en MobileWorld.
- Solo admite objetivos en inglés y una captura por paso.
- Sin memoria más allá del historial textual de 8 pasos; no mantiene estado visual de pasos anteriores.
- Riesgo de paradas prematuras: el 8,5% de los pasos ≥ 4 en AndroidControl predicen `status`, por encima del umbral del 6,0%; cerca de la mitad ocurren un paso antes del final.
- Riesgo de alucinación en la identificación de elementos de la interfaz y en la selección de aplicaciones instaladas.
- Licencia LFM Open License v1.0: conviene revisar las condiciones de uso comercial heredadas del modelo base antes de cualquier despliegue productivo.
- Sesgos: no documentados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-MemGUI
- Modelo principal recomendado: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Versión GGUF 4-bit: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-MemGUI-GGUF
- Dataset MobileAgent-SFT: https://huggingface.co/datasets/experimentalmachines/MobileAgent-SFT
- Dataset MobileAgent-SFT-MemGUI: https://huggingface.co/datasets/experimentalmachines/MobileAgent-SFT-MemGUI
- Repositorio del proyecto: https://github.com/ExperimentalMachines/lfm3-mobile-agent
- Guía de nomenclatura: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/naming.md
- Resultados completos: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/results.md
- Preregistro de la ronda 6: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/preregistrations/round-06-long-trajectories.md
