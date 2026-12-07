# experimentalmachines/LFM3-VL-2B-MobileAgent-v4.6-E

## Resumen

LFM3-VL-2B-MobileAgent-v4.6-E (renombrado por su autor como LFM3-VL-2B-MobileAgent-Counterfactual) es un ajuste fino de tipo LoRA sobre el modelo base LiquidAI/LFM3-VL-2B, desarrollado por ExperimentalMachines. Se trata de un agente de interfaz grafica para Android que opera exclusivamente a partir de capturas de pantalla: recibe una imagen del estado actual del telefono, el objetivo del usuario y el historial de pasos previos, y devuelve una intencion breve seguida de una accion en formato JSON compacto sobre una rejilla de 0-1000. El modelo resuelve el problema de la automatizacion de tareas moviles mediante agentes visuales que no dependen de APIs internas ni de acceso al arbol de accesibilidad.

Con 1.918.181.888 parametros (aproximadamente 1,9 mil millones) y un repositorio de 4,1 GB en safetensors, este checkpoint pertenece a la ronda 8 del proyecto LFM3 Mobile Agent, denominada "done but not done yet". Su innovacion principal es el entrenamiento con filas contrafactuales donde el historial de texto y la pantalla entran en conflicto, ademas de etiquetas de finalizacion verificadas por jueces de vision. Es relevante ahora porque aborda uno de los fallos mas criticos de los agentes GUI: declarar una tarea como completada cuando la pantalla demuestra lo contrario.

El autor marca explicitamente este modelo como una alternativa evaluada pero no recomendada frente al modelo principal LFM3-VL-2B-MobileAgent, ya que fallo dos de las diez comprobaciones de su puerta de calidad offline preregistrada. Aun asi, la ficha documenta sus caracteristicas tecnicas y su rendimiento medido para investigadores interesados en el estudio de agentes moviles y en la mitigacion de falsos positivos de finalizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LFM3-VL) con torre de vision y modelo de lenguaje; ajuste LoRA fusionado en los pesos |
| Parametros totales | 1.918.181.888 (aproximadamente 1,9 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el historial de entrada se limita a los ultimos 24 pasos) |
| Tipos de cuantizacion | GGUF Q4_K_M disponible (con proyector de vision) en el repositorio Counterfactual-GGUF |
| Idiomas soportados | ingles (en) |
| Licencia | lfm1.0 (other) |
| Formato de pesos | safetensors (transformers), GGUF; adaptador LoRA en lora_adapter/ |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-VL-2B en la revision 23387be, un transformer multimodal con torre de vision que procesa una captura de pantalla por paso, redimensionada a un maximo de 880 x 880 pixeles de area. El ajuste se realizo mediante LoRA SFT con rango 64 y alpha 128 aplicado unicamente al modelo de lenguaje, manteniendo congelada la torre de vision; el adaptador se fusiono posteriormente en los pesos finales, aunque se conserva una copia en lora_adapter/.

El entrenamiento consistio en una pasada unica sobre el dataset MobileAgent-SFT-Counterfactual (185.643 filas) durante 5.802 pasos con 32 filas por paso, tasa de aprendizaje 2e-4 con decaimiento coseno. Se ejecuto en una Colab A100 hasta el paso 3.100 y se reanudo desde un checkpoint del Hub en una H100 en Modal. La innovacion tecnica central es la incorporacion de filas contrafactuales donde el historial de texto y la pantalla discrepan, la eliminacion de etiquetas complete que dos jueces de vision consideran visiblemente no completadas, y el recalculo de las notas de "sin cambio visible" con una regla mas estricta basada en diferencias de mas del 0,02 por ciento de pixeles en capturas en escala de grises de 360 x 800 con barras de estado y navegacion enmascaradas.

## Capacidades

- Generacion de acciones de interfaz grafica en Android a partir de capturas de pantalla, con salida estructurada en JSON compacto sobre rejilla 0-1000.
- Razonamiento de intencion breve mediante etiquetas think antes de cada accion.
- Procesamiento de historial de hasta 24 pasos previos con anotaciones de cambio visible.
- Deteccion de finalizacion de tarea condicionada a la evidencia visual de la pantalla, con mejoras en la reduccion de falsos completados.
- Capacidad multimodal de vision-lenguaje para interpretar elementos de UI, texto en pantalla y estados de aplicaciones.
- Soporte de tool calling: no disponible explicitamente en la informacion proporcionada.
- Soporte de agentes multi-paso: si, disenado como agente de multiples pasos con memoria de historial.
- Capacidades multilingues: limitadas al ingles.
- Capacidad especial: modo de razonamiento con etiquetas think y verificacion de estado done basada en pantalla.

## Casos de uso

- Automatizacion de pruebas de aplicaciones Android: el modelo puede ejecutar flujos de prueba end-to-end sobre emuladores AndroidWorld, interpretando cada pantalla y emitiendo la siguiente accion, lo que permite validar regresiones de UI sin escribir scripts fragiles.
- Investigacion en agentes GUI: sirve como checkpoint de referencia para estudiar el fenomeno de falsos completados, ya que incorpora filas contrafactuales y etiquetas verificadas por jueces de vision.
- Benchmarking de agentes moviles: util para comparar contra modelos como GUI-Owl-1.5-2B o MAI-UI-2B en suites como AndroidWorld, MobileWorld o AndroidControl.
- Deteccion de finalizacion de tareas: el modelo puede emplearse como componente de verificacion que decide si una tarea movil esta realmente completada observando la pantalla, con una tasa de acierto del 78 por ciento en pantallas finalizadas.
- Asistencia a usuarios en dispositivos moviles: integrado en un asistente que traduce objetivos en lenguaje natural a acciones concretas sobre la pantalla, con historial de 24 pasos para mantener coherencia.
- Evaluacion de robustez ante discrepancias historial-pantalla: su entrenamiento contrafactual lo hace adecuado para entornos donde el historial de texto puede estar desactualizado o ser incorrecto.
- Prototipado de agentes de bajo coste: con cuantizacion Q4_K_M puede ejecutarse en hardware de consumo, lo que facilita experimentacion en laboratorios con recursos limitados.

## Benchmarks y rendimiento

Evaluacion offline en Transformers bf16, decodificacion greedy, cada modelo con su propio formato de prompt:

| Metrica | Main | FullMix | Counterfactual | Umbral |
|---|---|---|---|---|
| AndroidControl test, precision de paso high-level | 0,727 | 0,753 | 0,758 | >= 0,707 |
| dev_answer / dev_complete | 0,890 / 0,763 | 0,882 / 0,800 | 0,882 / 0,775 | >= 0,840 / >= 0,713 |
| AndroidLens precision de paso en pasos >= 10 | 0,367 | 0,471 | 0,462 | >= 0,367 |
| AndroidControl: status >= 2 pasos antes del final | 2,74% | 3,64% | 3,55% | <= 3,24% (falla) |
| Pantalla inacabada, historial afirma todos los pasos: dice complete | 40,3% | 53,7% | 20,0% | <= 15% (falla) |
| Pantalla antes del ultimo toque, toque anotado "no change": dice complete | — | 32,0% | 0,3% | <= 10% |
| Pantalla antes del ultimo toque, sin nota: dice complete | 31,3% | 37,0% | 16,7% | <= 20% |
| Pantalla finalizada: dice complete | 73,7% | 84,3% | 78,0% | >= 70% |
| Pantalla finalizada, ultimos 2 pasos cortados del historial: dice complete | 38,7% | 54,3% | 71,0% | >= 60% |
| MemGUI dev precision de paso | 0,421 | 0,697 | 0,676 | — |
| MobileJudgeBench: dice done donde otro agente afirmo done y humanos juzgaron fallo (131 ejecuciones) | 45,0% | 60,3% | 45,0% | — |

Ejecucion exploratoria en AndroidWorld (semilla 30, 116 tareas, GGUF 4-bit en emulador Mac):

| Metrica | Main | FullMix | Counterfactual |
|---|---|---|---|
| Exitos | 18 | 21 | 19 |
| Falsos completados | 25 | 27 | 24 |
| Porcentaje de pasos en espera | 29,1% | 16,9% | 3,5% |

AndroidWorld retenido (semillas 7, 1234, 2026 x 116 tareas, protocolo sellado):

| Metrica | Main | Counterfactual | GUI-Owl-1.5-2B |
|---|---|---|---|
| Exitos / 348 | 54 | 52 | 47 |
| Falsos completados | 71 | 75 | 0 |

MobileWorld (105 tareas, una ejecucion, descriptivo): Counterfactual 5, Main 6, MAI-UI-2B 11, GUI-Owl-1.5-2B 22.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 4 GB solo para pesos, mas overhead de activaciones y proyector de vision; se recomienda al menos 8 GB para comodidad.
- VRAM estimada en cuantizacion GGUF Q4_K_M: aproximadamente 1,5-2 GB para pesos, mas el proyector de vision; cabe en GPUs de consumo con 6-8 GB.
- GPU recomendadas: A100 o H100 para entrenamiento y evaluacion en bf16; RTX 4090, RTX 3090 o RTX 4060 Ti de 16 GB para inferencia comoda en bf16; GPUs integradas o de 8 GB para GGUF Q4_K_M.
- Cabe en GPU de consumo: si, especialmente con cuantizacion Q4_K_M; el autor ejecuto el modelo en un emulador Mac con GGUF 4-bit.
- Opciones de despliegue: transformers (libreria nativa con custom_code), llama.cpp u Ollama mediante GGUF, y potencialmente vLLM o TGI si se adapta el codigo personalizado.
- Latencia y throughput: no disponible de forma cuantificada; el modelo esta pensado para una accion por paso con historial de 24 pasos, lo que condiciona la latencia por decision.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AndroidWorld exitos / 348 | Falsos completados | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LFM3-VL-2B-MobileAgent-v4.6-E (Counterfactual) | 1,9 B | no disponible | 52 | 75 | lfm1.0 | Hugging Face |
| LFM3-VL-2B-MobileAgent (Main) | 1,9 B | no disponible | 54 | 71 | lfm1.0 | Hugging Face |
| GUI-Owl-1.5-2B | no disponible | no disponible | 47 | 0 | no disponible | no disponible |
| MAI-UI-2B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor no recomienda este modelo sobre el modelo principal LFM3-VL-2B-MobileAgent; fallo dos de las diez comprobaciones de la puerta offline (status temprano al 3,55 por ciento frente al umbral del 3,24 por ciento, y falsos completados en pantalla inacabada al 20,0 por ciento frente al umbral del 15 por ciento).
- Tasa elevada de falsos completados: 75 frente a 71 del modelo principal en AndroidWorld retenido, y 24 frente a 25 en la ejecucion exploratoria.
- La mayoria de los falsos completados restantes corresponden a tareas multiparte detenidas tras la primera parte.
- En MobileWorld solo resuelve 5 de 105 tareas, y la mayoria terminan en el limite de 50 pasos.
- Sesgos conocidos: no disponible en la informacion proporcionada; al entrenarse solo en ingles, el rendimiento en otros idiomas no esta caracterizado.
- Riesgo de alucinacion: el modelo puede declarar tareas completadas sin evidencia visual suficiente, aunque la ronda contrafactual reduce este comportamiento en ciertos escenarios.
- Limitaciones de contexto e idioma: historial limitado a 24 pasos y soporte unicamente en ingles.
- Restricciones de licencia: licencia lfm1.0 (other); es necesario revisar el archivo LICENSE del repositorio para confirmar condiciones de uso comercial.
- Requiere replicar exactamente el formato de entrada en tiempo de ejecucion (ventana de 24 pasos, notas de no cambio, regla fina de cambio) para reproducir los resultados reportados.
- La evaluacion se realizo con decodificacion greedy y bf16; desviaciones en cuantizacion o muestreo pueden alterar el rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-v4.6-E
- Modelo principal recomendado: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent
- Modelo FullMix: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-FullMix
- Version GGUF: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Counterfactual-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/experimentalmachines/MobileAgent-SFT-Counterfactual
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Repositorio del proyecto: https://github.com/ExperimentalMachines/lfm3-mobile-agent
- Guia de nomenclatura: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/naming.md
- Preregistro ronda 8: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/preregistrations/round-08-done-from-the-screen.md
- Preregistro ronda 10: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/preregistrations/round-10-multi-part-
