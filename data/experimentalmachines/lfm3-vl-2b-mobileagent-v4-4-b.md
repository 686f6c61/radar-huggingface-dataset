# experimentalmachines/LFM3-VL-2B-MobileAgent-v4.4-B

## Resumen

LFM3-VL-2B-MobileAgent-v4.4-B (nombre interno actual: LFM3-VL-2B-MobileAgent-Dev-MemGUIChangeNotes) es un ajuste fino de tipo LoRA SFT sobre el modelo vision-lenguaje LiquidAI/LFM3-VL-2B, desarrollado por el colectivo ExperimentalMachines. Su proposito es actuar como agente de uso de telefono Android: recibe una captura de pantalla, el objetivo del usuario, la lista de aplicaciones instaladas y los ultimos ocho pasos ejecutados, y devuelve una unica accion en formato JSON sobre una rejilla normalizada de 0 a 1000. El modelo resuelve el problema de la automatizacion de interfaces moviles mediante un unico modelo pequeno que combina percepcion visual y decision secuencial.

El modelo pertenece a la ronda 6 del proyecto LFM3 Mobile Agent y se construye sobre la receta de MemGUI, anadiendo notas de "[no visible change]" en los pasos del historial cuyo siguiente screenshot no cambia. Con 1.918.181.888 parametros totales (aproximadamente 1,9 mil millones), se posiciona en la gama de modelos compactos desplegables en hardware modesto. La ventana de contexto no esta especificada en la informacion disponible, aunque el prompt del sistema limita el historial a los ultimos 8 pasos.

Es relevante ahora porque demuestra que un modelo de menos de 2B parametros puede alcanzar precisiones de paso del 72,8% en AndroidControl y del 44,1% en AndroidLens, compitiendo con enfoques mucho mas grandes en la tarea de agentes GUI moviles. No obstante, el autor lo marca explicitamente como modelo de desarrollo no promocionado: fallo una de las puertas de evaluacion pre-registradas (paradas tempranas en pasos tardios de AndroidControl) y no se ejecuto en linea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (lfm3_vl), vision tower congelado, LM ajustado con LoRA |
| Parametros totales | 1.918.181.888 (~1,9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (historial limitado a 8 pasos en el prompt) |
| Tipos de cuantizacion | 4-bit GGUF Q4_K_M (con vision projector); bf16 en Transformers |
| Idiomas soportados | Ingles (en) |
| Licencia | LFM Open License v1.0 (heredada de LiquidAI/LFM3-VL-2B) |
| Formato de pesos | safetensors (Transformers), GGUF (Q4_K_M) |
| Modelo base | LiquidAI/LFM3-VL-2B @ 23387be |
| Metodo de ajuste | LoRA SFT, rank 64, alpha 128, vision tower congelado, fusionado en pesos (adapter en lora_adapter/) |
| Entrenamiento | 1.250 pasos x 32 filas, lr 2e-4 coseno, una A100 |
| Datos | MobileAgent-SFT @ 3375539 + MobileAgent-SFT-MemGUI @ 2b481ae3 (MemGUI-3K, filtrado sin apps de AndroidWorld, MobileWorld ni AndroidLab) |
| Entrada de imagen | Un screenshot por paso, redimensionado a maximo 880 x 880 px de area |
| Salida | Etiquetas think con intencion corta + un JSON de accion compacto en rejilla 0-1000 |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-VL-2B, un transformer vision-lenguaje que procesa una imagen (captura de pantalla) junto con texto y genera respuestas multimodales. Sobre esta base se aplico un ajuste fino supervisado (SFT) con LoRA de rango 64 y alpha 128 unicamente sobre el modelo de lenguaje, manteniendo congelado el vision tower. El adaptador resultante se fusiono en los pesos finales, aunque se conserva una copia en lora_adapter/. El entrenamiento consistio en 1.250 pasos con lotes de 32 filas, tasa de aprendizaje 2e-4 con decaimiento coseno, ejecutado en una sola GPU A100.

Los datos de entrenamiento combinan el dataset MobileAgent-SFT con MobileAgent-SFT-MemGUI (MemGUI-3K), filtrado para excluir aplicaciones de AndroidWorld, MobileWorld y AndroidLab y evitar contaminacion con benchmarks. La innovacion principal de esta variante es la anotacion de "[no visible change]" en los pasos del historial cuyo siguiente screenshot no cambia, replicando la regla en tiempo de ejecucion del agente AndroidWorld del proyecto. El prompt del sistema define un conjunto cerrado de acciones (click, long_press, input_text, scroll, open_app, navigate_back, navigate_home, keyboard_enter, wait, answer, status) con coordenadas enteras normalizadas.

## Capacidades

- Percepcion visual de capturas de pantalla de Android y razonamiento sobre elementos de interfaz.
- Generacion de acciones estructuradas en JSON sobre rejilla normalizada 0-1000 (puntos, direcciones de scroll, texto de entrada).
- Razonamiento multi-paso con historial de los ultimos 8 pasos (sin memoria mas alla de ese historial textual).
- Etiquetas think para una intencion corta antes de cada accion.
- Deteccion de fin de tarea mediante acciones answer (respuesta a preguntas) y status (complete/infeasible).
- Apertura de aplicaciones por nombre a partir de la lista de apps instaladas.
- Capacidad de anotar pasos sin cambio visible ("[no visible change]") para estabilizar trayectorias largas.
- Soporte de tool calling / function calling: no disponible como API generica; la salida es un JSON de accion con esquema fijo.
- Multilingue: solo ingles.

## Casos de uso

- Automatizacion de pruebas de interfaz Android: el modelo puede generar secuencias de acciones sobre capturas para validar flujos de UI en pipelines de QA, gracias a su salida JSON determinista y su rejilla normalizada independiente de la resolucion.
- Agente de accesibilidad para usuarios con movilidad reducida: traducir un objetivo en lenguaje natural ("abre la app de ajustes y activa el modo oscuro") en acciones concretas sobre la pantalla, con la limitacion de ser solo investigacion y no uso desatendido.
- Investigacion en agentes GUI: servir como baseline reproducible de 2B parametros para comparar recetas de datos (MemGUI, notas de cambio) en entornos academicos, dado que el autor publica resultados y pre-registro.
- Prototipado de asistentes moviles en ingles: construir demos de automatizacion de tareas cotidianas (buscar en una app, rellenar formularios) en entornos controlados sin cuentas reales.
- Evaluacion offline de trayectorias largas: usar el modelo para estudiar el fenomeno de paradas tempranas y la deteccion del final real de tareas, con metricas como AndroidLens complete al ultimo paso (29,1%).
- Generacion sintetica de datos de interaccion: emplear las acciones predichas para aumentar datasets de entrenamiento de agentes moviles, filtrando por precision de paso.
- Despliegue en dispositivo de gama baja mediante GGUF Q4_K_M: ejecutar el agente en moviles o portatiles modestos gracias a su tamano de 1,9B y su cuantizacion 4-bit.

## Benchmarks y rendimiento

Evaluacion offline en Transformers bf16, decodificacion greedy, mismos splits pre-renderizados para el modelo principal y los candidatos.

| Metrica | MemGUIChangeNotes | Main | Umbral |
|---|---|---|---|
| AndroidControl test, precision de paso alto nivel | 0,728 | 0,727 | >= 0,707 |
| dev_answer / dev_complete | 0,890 / 0,713 | 0,890 / 0,763 | >= 0,840 / >= 0,713 |
| AndroidControl pasos >= 4: status predicho | 8,75% | 9,0% | <= 6,0% |
| AndroidLens precision de paso en pasos >= 10 | 0,402 | 0,367 | >= 0,347 |
| AndroidLens precision de paso, todos los pasos | 0,441 | 0,414 | — |
| AndroidLens complete en el ultimo paso real | 29,1% | 12,2% | — |
| MemGUI dev precision de paso | 0,654 | 0,421 | — |

El modelo mejora la precision en tareas largas y la parada en el final real de tareas largas, pero no corrige las paradas tempranas en pasos tardios de AndroidControl (8,75% frente al umbral del 6,0%), lo que provoco que no se promocionara.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 4 GB para pesos (1,9B x 2 bytes) mas overhead de activaciones y vision tower; se recomienda 8-12 GB.
- VRAM estimada en GGUF Q4_K_M: aproximadamente 1,2-1,5 GB de pesos mas vision projector; cabe en GPUs de 4-6 GB.
- GPUs recomendadas: A100 (usada en entrenamiento), H100, RTX 4090, RTX 3090, RTX 3060 12 GB.
- Cabe en GPU de consumo: si, en RTX 3060/4060 y superiores con cuantizacion 4-bit; en bf16 requiere al menos 8 GB.
- Opciones de despliegue: Transformers (referencia), llama.cpp / Ollama mediante el GGUF publicado, vLLM (sujeto a soporte de lfm3_vl), TGI (no confirmado).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B-MobileAgent-v4.4-B | ~1,9B | no disponible (historial 8 pasos) | Agente GUI Android, screenshot-only | LFM Open License v1.0 | Hugging Face (modelo de desarrollo) |
| LFM3-VL-2B-MobileAgent (Main) | ~1,9B | no disponible | Agente GUI Android, receta base | LFM Open License v1.0 | Hugging Face (modelo evaluado) |
| LiquidAI/LFM3-VL-2B | ~1,9B | no disponible | Vision-lenguaje general | LFM Open License v1.0 | Hugging Face |

No se dispone de datos comparativos de benchmarks frente a otros agentes GUI moviles en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion no promocionado: no debe operar de forma desatendida en un telefono con cuentas reales, mensajes o pagos.
- Fallo la puerta pre-registrada de paradas tempranas en pasos tardios de AndroidControl (8,75% frente al maximo del 6,0%).
- No se ejecuto en AndroidWorld ni MobileWorld, por lo que no hay resultados en linea.
- Solo objetivos en ingles; no soporta otros idiomas.
- Una sola captura por paso y sin memoria mas alla del historial textual de 8 pasos.
- Riesgo de alucinacion en la identificacion de elementos de interfaz y en la seleccion de coordenadas.
- Sesgos no documentados en la informacion disponible.
- Licencia LFM Open License v1.0: revisar las condiciones de uso comercial heredadas de LiquidAI antes de cualquier despliegue productivo.
- La salida JSON debe validarse en produccion; no hay garantia de esquema estricto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-v4.4-B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Modelo recomendado (Main): https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent
- Version GGUF: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-MemGUIChangeNotes-GGUF
- Dataset MobileAgent-SFT: https://huggingface.co/datasets/experimentalmachines/MobileAgent-SFT
- Dataset MobileAgent-SFT-MemGUI: https://huggingface.co/datasets/experimentalmachines/MobileAgent-SFT-MemGUI
- Repositorio del proyecto: https://github.com/ExperimentalMachines/lfm3-mobile-agent
- Guia de nombres: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/naming.md
- Resultados: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/results.md
- Pre-registro ronda 6: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/preregistrations/round-06-long-trajectories.md
- Licencia: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-v4.4-B/blob/main/LICENSE
