# experimentalmachines/LFM3-VL-2B-MobileAgent-v4.3-sft

## Resumen

LFM3-VL-2B-MobileAgent-v4.3-sft (rebautizado por su autor como LFM3-VL-2B-MobileAgent-Dev-ContinuedSFT) es un modelo de tipo image-text-to-text de 1.918 millones de parametros, desarrollado por experimentalmachines, que actua como agente de uso de telefono Android. Recibe una captura de pantalla y un objetivo en lenguaje natural y emite una unica accion JSON (click, scroll, input_text, open_app, etc.) con coordenadas normalizadas en una rejilla de 0 a 1000. Se construye sobre el modelo base experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-OwnHistory, que a su vez deriva del modelo multimodal LiquidAI/LFM3-VL-2B.

El modelo es un ajuste fino supervisado (SFT) de 500 pasos adicionales sobre la misma mezcla de datos de OwnHistory, con un adaptador LoRA de rango 64 y alpha 128 fusionado en los pesos, y con la torre de vision y el proyector congelados. La arquitectura subyacente es un transformer multimodal con vision tower, aunque la model card no detalla la configuracion interna. El contexto se limita a una captura por paso y un historial de texto de los ultimos 8 pasos.

Es relevante ahora porque forma parte de una linea de investigacion reproducible sobre agentes GUI moviles, con gates pre-registrados y resultados publicos. El propio autor lo marca como modelo de desarrollo no recomendado: fallo su gate online (AndroidWorld seed 30: 24/116 exitos, +6 sobre OwnHistory, por debajo del umbral de +9) y termina tareas declarandolas completas con demasiada frecuencia (37 falsos complete frente a 22-25). Se mantiene solo para reproducir resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con vision tower y proyector; detalles internos no disponibles |
| Parametros totales | 1.918.181.888 (1,92 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en tokens; historial de texto limitado a los ultimos 8 pasos y una captura por paso |
| Tipos de cuantizacion | GGUF 4-bit (version publicada aparte); otras no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | LFM Open License v1.0 (lfm1.0), heredada de LiquidAI/LFM3-VL-2B |
| Formato de pesos | safetensors; GGUF 4-bit en repo separado; adaptador LoRA en lora_adapter/ |

## Arquitectura y entrenamiento

El modelo parte de OwnHistory (pesos fusionados) y aplica 500 pasos adicionales de SFT con 32 filas por paso (16.000 filas, aproximadamente 0,17 epocas; recortado desde 800 pasos por limites de credito antes de obtener resultados). Los datos se muestrean de la propia mezcla de entrenamiento de OwnHistory, con cerca del 43% ya visto. El schedule es warm-up, constante y decaimiento lineal en el ultimo 15%, con learning rate 1e-4. Se entrena un LoRA nuevo solo de lenguaje (r64/alpha128) que se fusiona en los pesos; la torre de vision y el proyector permanecen congelados.

La mezcla de datos es la de OwnHistory sin cambios: AndroidControl, GUI-Odyssey, AMEX y ScreenQA con las ediciones WaitRelabel y OwnHistory. La entrada es una captura redimensionada a un maximo de 880x880 px de area (unos 720 tokens de imagen), mas texto con Goal, Installed apps, Previous steps (ultimos 8 pasos como `n. <intent> -> <action JSON>`) y la pregunta "What is the next action?". La salida es una intencion corta entre etiquetas think seguida de una accion JSON compacta con coordenadas enteras en rejilla 0-1000. La decodificacion usa thinking activado y temperatura 0.

## Capacidades

- Generacion de acciones GUI sobre Android: click, long_press, input_text, scroll, open_app, navigate_back, navigate_home, keyboard_enter, wait, answer y status.
- Razonamiento de intencion corto en modo thinking (etiquetas think) antes de emitir la accion.
- Comprension de capturas de pantalla con resolucion efectiva de hasta 880x880 px.
- Seguimiento de objetivos en lenguaje natural con historial de los ultimos 8 pasos.
- Respuesta a preguntas del usuario mediante la accion answer, con formato corto.
- Declaracion de estado de tarea (complete/infeasible) mediante la accion status.
- Seleccion de aplicaciones instaladas mediante open_app, restringida a la lista proporcionada.
- Capacidades multilingues: solo ingles.
- No dispone de tool calling generico ni de razonamiento multi-paso mas alla del historial de 8 pasos.

## Casos de uso

- Investigacion en agentes GUI moviles: sirve como punto de comparacion reproducible en la linea OwnHistory/ContinuedSFT para estudiar el efecto de entrenar mas epocas sobre la misma mezcla de datos.
- Evaluacion de politicas de parada: util para analizar el exceso de declaraciones complete (37 falsos complete) y disenar mejores criterios de terminacion.
- Automatizacion de pruebas de interfaz en Android: el modelo puede emitir secuencias de acciones sobre apps de prueba para generar trayectorias sinteticas, siempre en entornos controlados.
- Generacion de datos de entrenamiento: sus trayectorias y acciones JSON pueden servir para aumentar datasets de agentes moviles, con filtrado posterior por calidad.
- Analisis de robustez ante cambios de UI: al operar solo con capturas y coordenadas normalizadas, permite estudiar como degrada ante variaciones de layout.
- Reproduccion de resultados academicos: al estar publicado con gates pre-registrados y logs de entrenamiento, permite replicar las cifras offline (AndroidControl) y online (AndroidWorld).
- Prototipado de asistentes de accesibilidad en movil: con supervision humana, podria explorarse la ejecucion de tareas simples por voz o texto, aunque el autor desaconseja uso autonomo.

## Benchmarks y rendimiento

| Evaluacion | OwnHistory | ContinuedSFT | Umbral |
|---|---|---|---|
| Parse rate (offline) | 1,000 | 1,000 | >= 0,99 |
| AndroidControl test, step accuracy high-level | 0,732 | 0,736 | >= 0,712 |
| AndroidControl terminal complete accuracy | 0,738 | 0,757 | >= 0,70 |
| Dev answer / dev complete | 0,868 / 0,812 | 0,860 / 0,875 | >= 0,848 / — |
| Validation loss (AndroidControl val) | 0,340 | 0,334 | — |
| AndroidWorld seed 30, exitos (116 tareas) | 18 (replica 19) | 24 | ganancia neta >= 9 → +6, falla |
| AndroidWorld seed 30, falsos complete | 25 (replica 22) | 37 | <= 15 con >= 16 exitos → falla |

La ganancia de +6 no es estadisticamente significativa (p = 0,15 frente a Main; p = 0,23 frente a la replica de OwnHistory). El modelo termina mas tareas declarandolas completas (56 frente a 37-38; p = 0,03 pareado frente a OwnHistory), con una proporcion de acierto sin cambios (0,34).

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 4 GB solo para pesos, mas overhead de activaciones y vision tower; se recomienda al menos 8-10 GB para comodidad.
- VRAM estimada en GGUF 4-bit: aproximadamente 1,2-1,5 GB para pesos, con overhead adicional; cabe en GPUs consumer de 4-6 GB.
- GPU recomendadas: RTX 4090, RTX 3090, A100 o H100 para fp16; RTX 3060/4060 o superiores para la version 4-bit.
- Cabe en GPU consumer: si, especialmente en cuantizacion 4-bit.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp/Ollama para el GGUF, y servidores compatibles con endpoints (tag endpoints_compatible). vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B-MobileAgent-v4.3-sft (este) | 1,92 B | 8 pasos de historial | AndroidWorld 24/116; AndroidControl step 0,736 | LFM Open License v1.0 | Hugging Face, GGUF 4-bit |
| LFM3-VL-2B-MobileAgent-Dev-OwnHistory | 1,92 B (estimado) | 8 pasos de historial | AndroidWorld 18/116; AndroidControl step 0,732 | LFM Open License v1.0 | Hugging Face |
| LFM3-VL-2B-MobileAgent (Main) | no disponible | no disponible | Referencia de la linea; +6 frente a este modelo | LFM Open License v1.0 | Hugging Face |
| LiquidAI/LFM3-VL-2B (base) | 2 B (aproximado) | no disponible | No evaluado como agente movil en esta ficha | LFM Open License v1.0 | Hugging Face |

## Limitaciones y advertencias

- Modelo de investigacion: el autor desaconseja explicitamente dejarlo actuar sin supervision en un telefono con cuentas reales, mensajes o pagos.
- Solo acepta objetivos en ingles y una captura por paso; no tiene memoria mas alla del historial de texto de 8 pasos.
- Declara tareas completadas demasiado pronto con mas frecuencia que OwnHistory (37 falsos complete frente a 22-25), lo que puede provocar terminaciones erroneas.
- No evaluado en MobileWorld ni en semillas selladas; los resultados se limitan a AndroidWorld seed 30 y AndroidControl.
- Riesgo de alucinacion en la intencion y en la seleccion de coordenadas, especialmente ante interfaces no vistas en entrenamiento.
- Licencia LFM Open License v1.0: revisar condiciones para uso comercial antes de desplegar.
- El autor lo marca como no recomendado; su uso previsto es la reproduccion de resultados.
- Sesgos conocidos: no documentados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-v4.3-sft
- Modelo base (OwnHistory): https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-OwnHistory
- Modelo recomendado (Main): https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent
- Version GGUF 4-bit: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-ContinuedSFT-GGUF
- Modelo original de LiquidAI: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Repositorio del proyecto: https://github.com/experimentalmachines/lfm3-mobile-agent
- Guia de nombres: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/naming.md
- Documentacion de modelos: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/models.md
- Resultados: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/results.md
