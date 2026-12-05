# experimentalmachines/LFM3-VL-2B-MobileAgent-v4.4-A

## Resumen

LFM3-VL-2B-MobileAgent-v4.4-A (renombrado por su autor como LFM3-VL-2B-MobileAgent-Dev-MemGUI) es un modelo de vision-lenguaje de 1.918 millones de parametros afinado por ExperimentalMachines a partir de LiquidAI/LFM3-VL-2B. Su proposito es actuar como agente de interfaz grafica (GUI agent) sobre Android: recibe una captura de pantalla por paso, el objetivo del usuario y un historial de las ultimas ocho acciones, y emite una unica accion en JSON sobre una rejilla normalizada de 0 a 1000.

Tecnicamente es un ajuste LoRA SFT (rango 64, alpha 128) aplicado solo al modelo de lenguaje, con la torre de vision congelada y el adaptador fusionado en los pesos finales. La receta parte del modelo base, anade el conjunto MobileAgent-SFT mas 8.505 filas de MobileAgent-SFT-MemGUI (trayectorias largas y autocorrectivas), y se entrena durante 1.250 pasos con 32 filas por paso, learning rate 2e-4 con decaimiento coseno, en una sola A100.

Es relevante por dos motivos: primero, porque documenta de forma publica y preregistrada un ciclo de iteracion sobre agentes moviles de 2B parametros, con puertas de evaluacion offline definidas de antemano; segundo, porque el propio autor lo marca como modelo de desarrollo no promocionado, lo que lo convierte en un artefacto de reproducibilidad mas que en un candidato de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (lfm3_vl) basada en LiquidAI/LFM3-VL-2B; ajuste LoRA SFT sobre el modelo de lenguaje, torre de vision congelada |
| Parametros totales | 1.918.181.888 (1,92B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el historial de acciones se limita a los ultimos 8 pasos |
| Tipos de cuantizacion | GGUF Q4_K_M con proyector de vision (publicado en el repo GGUF del autor); bf16 en la evaluacion offline |
| Idiomas soportados | Ingles (objetivos y prompts en ingles) |
| Licencia | LFM Open License v1.0 (heredada de LiquidAI/LFM3-VL-2B) |
| Formato de pesos | Safetensors (transformers, custom_code); adaptador LoRA en `lora_adapter/`; GGUF Q4_K_M en repo aparte |

## Arquitectura y entrenamiento

El modelo parte de LFM3-VL-2B de Liquid AI, un modelo vision-lenguaje que procesa una captura de pantalla por paso, redimensionada a un maximo de 880 x 880 pixeles de area, junto con texto estructurado: el objetivo (`Goal:`), las apps instaladas (`Installed apps:`), los ultimos ocho pasos (`Previous steps:`) y la pregunta `What is the next action?`. La salida sigue el formato de etiquetas think con una intencion corta seguida de una unica accion JSON en una rejilla de coordenadas 0-1000.

El entrenamiento es un LoRA SFT de rango 64 y alpha 128 aplicado exclusivamente al modelo de lenguaje, manteniendo congelada la torre de vision. Se ejecutan 1.250 pasos con 32 filas por paso, learning rate 2e-4 con decaimiento coseno, en una A100. Los datos combinan MobileAgent-SFT con MobileAgent-SFT-MemGUI (filas MemGUI-3K filtradas para excluir apps de AndroidWorld, MobileWorld y AndroidLab), con las filas MemGUI usadas dos veces para reforzar trayectorias largas y autocorrectivas. El adaptador se fusiona en los pesos finales y se conserva una copia en `lora_adapter/`.

## Capacidades

- Generacion de acciones de interfaz grafica sobre Android a partir de capturas de pantalla: click, long press, input de texto, scroll direccional, open_app, navigate_back, navigate_home, keyboard_enter, wait, answer y status.
- Razonamiento de intencion corto mediante etiquetas think antes de emitir cada accion.
- Planificacion multi-paso con historial textual de las ultimas ocho acciones.
- Trayectorias largas y autocorrectivas gracias a las filas MemGUI anadidas en este ajuste.
- Deteccion de finalizacion de tarea mediante las acciones `answer` y `status` (complete o infeasible).
- Comprension de capturas de pantalla de Android con resolucion efectiva de hasta 880 x 880 pixeles de area.
- Operacion en ingles: los objetivos de usuario y el prompt de sistema estan en ingles.
- No soporta tool calling generico, audio ni vision mas alla de capturas de pantalla.

## Casos de uso

- Reproduccion de experimentos de investigacion en agentes GUI moviles: el modelo se publica explicitamente para que los resultados del round 6 de LFM3 Mobile Agent puedan reproducirse con los mismos splits prerenderizados y la misma configuracion de evaluacion (Transformers bf16, greedy).
- Evaluacion comparativa de recetas de datos: sirve como punto de control frente a LFM3-VL-2B-MobileAgent (Main) para medir el efecto de anadir trayectorias largas y autocorrectivas en la precision de pasos tardios.
- Pruebas de deteccion de parada temprana: util para estudiar por que el modelo emite `status` antes del final real de la tarea (8,5% en pasos >= 4 de AndroidControl frente al umbral del 6,0%).
- Desarrollo de pipelines de agentes moviles en laboratorio: integrable en entornos simulados o dispositivos de prueba sin cuentas reales para validar el formato de salida JSON y el bucle de percepcion-accion.
- Generacion de datos sinteticos de interaccion: el modelo puede etiquetar trayectorias de capturas de pantalla en entornos controlados para ampliar conjuntos de entrenamiento propios.
- Despliegue en movil con cuantizacion: la version GGUF Q4_K_M con proyector de vision permite probar el agente en un telefono de gama alta sin infraestructura de servidor.
- Analisis de fallos en tareas largas: con precision de 0,401 en pasos >= 10 de AndroidLens, es util para estudiar donde se degrada el contexto en episodios largos.

## Benchmarks y rendimiento

Evaluacion offline con Transformers en bf16, decodificacion greedy y los mismos splits prerenderizados para todos los candidatos.

| Metrica | MemGUI (este modelo) | Main (LFM3-VL-2B-MobileAgent) | Umbral de la puerta |
|---|---|---|---|
| AndroidControl test, precision de paso high-level | 0,729 | 0,727 | >= 0,707 |
| `dev_answer` / `dev_complete` | 0,890 / 0,700 | 0,890 / 0,763 | >= 0,840 / >= 0,713 |
| AndroidControl pasos >= 4: `status` predicho | 8,5% | 9,0% | <= 6,0% |
| AndroidLens precision de paso en pasos >= 10 | 0,401 | 0,367 | >= 0,347 |
| AndroidLens precision de paso, todos los pasos | 0,448 | 0,414 | — |
| AndroidLens `complete` en el ultimo paso real | 21,5% | 12,2% | — |
| MemGUI dev precision de paso | 0,668 | 0,421 | — |

El modelo mejora la precision en tareas largas y la parada en el final real de las mismas, pero falla la puerta preregistrada de paradas tempranas en pasos tardios de AndroidControl (8,5% frente al maximo del 6,0%), por lo que no fue promocionado ni evaluado online.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 4 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica 6-8 GB en una GPU consumer moderna.
- VRAM estimada en GGUF Q4_K_M: alrededor de 1,2-1,5 GB para pesos, mas el proyector de vision; viable en telefonos de gama alta con 6-8 GB de RAM.
- GPU recomendadas: A100 (usada en el entrenamiento y en la evaluacion offline), H100 para mayor throughput, RTX 4090 o RTX 3090 para inferencia local en bf16.
- Cabe en GPU consumer: si, en RTX 4090, RTX 3090, RTX 4080 y tarjetas con 8 GB o mas en cuantizacion de 4 bits.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (requiere `custom_code`), llama.cpp u Ollama con el GGUF Q4_K_M publicado; vLLM y TGI no estan confirmados para esta arquitectura en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Estado |
|---|---|---|---|---|---|
| LFM3-VL-2B-MobileAgent-v4.4-A (este) | 1,92B | No disponible (historial de 8 pasos) | Agente GUI Android, trayectorias largas | LFM Open License v1.0 | Desarrollo, no promocionado |
| LFM3-VL-2B-MobileAgent (Main) | 1,92B | No disponible (historial de 8 pasos) | Agente GUI Android, receta base | LFM Open License v1.0 | Evaluado y promocionado |
| LiquidAI/LFM3-VL-2B | 1,92B | No disponible | Vision-lenguaje generalista | LFM Open License v1.0 | Base publico |

No se dispone en la informacion proporcionada de comparaciones con otros agentes GUI moviles de tamano similar (por ejemplo, familias basadas en Qwen-VL o InternVL) con metricas equiparables en AndroidControl o AndroidLens.

## Limitaciones y advertencias

- Modelo de investigacion no promocionado: el autor desaconseja su uso y recomienda LFM3-VL-2B-MobileAgent en su lugar.
- No debe operar de forma desatendida en un telefono con cuentas reales, mensajes o pagos.
- Falla la puerta preregistrada de paradas tempranas en pasos tardios de AndroidControl (8,5% frente al 6,0% exigido); aproximadamente la mitad de esas paradas ocurren un paso antes del final, donde las demostraciones humanas anaden un scroll o wait final.
- No fue evaluado en AndroidWorld ni MobileWorld, por lo que su comportamiento en esos entornos es desconocido.
- Solo acepta objetivos en ingles y una captura de pantalla por paso; no mantiene memoria mas alla del historial textual de ocho pasos.
- Riesgo de alucinacion en la identificacion de elementos de la interfaz y en la seleccion de apps instaladas; las coordenadas se limitan a la rejilla 0-1000 y pueden desviarse en pantallas con elementos pequenos.
- Licencia LFM Open License v1.0: revisar las clausulas de uso comercial antes de integrarlo en productos; hereda las restricciones del modelo base de Liquid AI.
- Requiere `trust_remote_code=True` por el uso de `custom_code`, lo que implica ejecutar codigo del autor del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-v4.4-A
- Modelo recomendado (Main): https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent
- Version GGUF Q4_K_M: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-MemGUI-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Dataset MobileAgent-SFT: https://huggingface.co/datasets/experimentalmachines/MobileAgent-SFT
- Dataset MobileAgent-SFT-MemGUI: https://huggingface.co/datasets/experimentalmachines/MobileAgent-SFT-MemGUI
- Repositorio del proyecto: https://github.com/ExperimentalMachines/lfm3-mobile-agent
- Guia de nomenclatura: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/naming.md
- Resultados completos: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/results.md
- Preregistro del round 6: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/preregistrations/round-06-long-trajectories.md
