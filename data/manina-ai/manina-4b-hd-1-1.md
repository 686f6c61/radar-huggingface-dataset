# manina-ai/Manina-4B-HD-1.1

## Resumen
Manina-4B-HD-1.1 es un modelo de vision-lenguaje de 4.659.865.088 parametros desarrollado por manina-ai, especializado en grounding espacial de interfaces graficas (GUI) para agentes moviles. Parte del modelo base Qwen/Qwen3.5-4B y se distribuye con la licencia propia manina-research-1.0. Su proposito es doble: localizar un elemento (icono, boton o texto) en una captura de pantalla y devolver su caja delimitadora y punto de clic en una sola pasada, o bien generar directamente el JSON con coordenadas relativas (`bbox_2d` en rango 0-1000) al estilo de un chat multimodal estandar.

La relevancia del modelo radica en que resuelve un cuello de botella concreto en agentes de computer-use: el coste de inferencia asociado al zoom-in iterativo. Manina-4B-HD-1.1 limita el presupuesto visual a 1.280 tokens (cada token visual fusionado representa 32x32 px) y ofrece dos rutas de inferencia compatibles: un head de lectura espacial externo (`manina_hd.py` + `locator.safetensors`) y la generacion nativa de coordenadas mediante `transformers`, `vLLM`, `llama.cpp`, LM Studio u Ollama usando los GGUF oficiales.

Con 180 descargas y 2 likes en el Hub, su publicacion coincide con el lanzamiento del paper arXiv:2612.00985 y con los resultados reportados en ScreenSpot-v2 (96,41 % en movil y 94,34 % en overall con el head espacial).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (familia Qwen3.5) |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Presupuesto visual | 1.280 tokens visuales (32x32 px por token fusionado) |
| Tipos de cuantizacion | Safetensors en `bfloat16`; GGUF oficial con Q8_0 y Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | manina-research-1.0 (license:other) |
| Formato de pesos | safetensors, GGUF |
| Modelo base | Qwen/Qwen3.5-4B |
| Tamano del repositorio | 9,4 GB |
| Etiquetas de pipeline | image-text-to-text |

## Arquitectura y entrenamiento
Se trata de un finetune de Qwen/Qwen3.5-4B sobre el que se ha construido un modulo de lectura espacial de una sola pasada (`manina_hd.py` con pesos `locator.safetensors`, aproximadamente 139 lineas y sin dependencias personalizadas mas alla de `torch`, `transformers`, `safetensors` y `Pillow`). Este head predice, en un unico forward, la presencia del objetivo, su caja normalizada `[x1, y1, x2, y2]`, el punto de clic `(x, y)` y una confianza calibrada. Adicionalmente el modelo es capaz de emitir directamente, por la ruta de chat multimodal clasica, JSON con `{"bbox_2d": [x1, y1, x2, y2]}` en coordenadas relativas sobre 1000, sin necesidad de recortes zoom-in multi-turno.

No se han publicado en la model card datos sobre la composicion del dataset de entrenamiento, el numero de tokens vistos, ni si se aplico RLHF o DPO. Los datos de ajuste conocidos son metodologicos: presupuesto visual fijo de 1.280 tokens con unico pase, soporte nativo para `convert_hf_to_gguf.py` y una variante de calibracion en la parte de confianza. La version 1.1 corrige expresamente un fallo de la 1.0 en el que la conversion a GGUF producia 0 % de acierto al perder el head espacial externo; ahora los GGUF oficiales generan coordenadas validas dentro de `llama.cpp` estandar.

## Capacidades
- Grounding espacial de elementos GUI a partir de una captura de pantalla y una descripcion textual.
- Salida de cajas delimitadoras normalizadas y puntos de clic con confianza calibrada (ruta de lectura espacial).
- Generacion nativa de JSON `bbox_2d` en coordenadas relativas 0-1000 mediante chat multimodal.
- Uso como agente movil y computer-use: deteccion de iconos, botones, texto y controles de interfaz.
- Soporte de conversacion multimodal image-text (pipeline `image-text-to-text`).
- Compatibilidad con `transformers`, `vLLM`, `llama.cpp`, LM Studio y Ollama a traves de los GGUF oficiales.
- Etiquetas think en la model card: es posible desactivarlas (`--think=false` en Ollama) para reducir latencia.
- Capacidad de grounding mas alla de movil: los resultados de ScreenSpot-v2 Overall incluyen escritorio.

## Casos de uso
- Automatizacion de pruebas E2E en moviles: dado un screenshot de un dispositivo real o emulador y una descripcion ("icono de Ajustes", "boton Compartir en la barra superior"), el modelo devuelve el punto de clic exacto para que un runner lo ejecute; su rendimiento de 96,41 % en ScreenSpot-v2 mobile lo hace viables para suites de regresion.
- Agentes de computer-use sobre escritorio: la ruta nativa `bbox_2d` genera cajas utilizables por frameworks de automatizacion de navegador o de escritorio sin necesidad de head externo.
- Asistencia a usuarios con movilidad reducida: un pipeline local que captura la pantalla, recibe una instruccion hablada y traduce "abre el menu de redes" en un punto de clic ejecutable, con modelos cuantizados en Q4_K_M ejecutandose en un portatil.
- Ejecucion en dispositivo local con privacidad: mediante GGUF Q4_K_M en `llama.cpp` u Ollama no se envian capturas a la nube; util en entornos corporativos con datos sensibles.
- Generacion de etiquetado sintetico para datasets GUI: el modelo actua como anotador de cajas `[x1, y1, x2, y2]` sobre capturas para entrenar o evaluar otros agentes GUI.
- Integracion en apps de automatizacion tipo RPA: llamada a la API `locate` o al modelo local para resolver "haz clic en el boton de guardar" en flujos de facturacion o back-office.
- Chat multimodal con ground espacial general: la ruta Qwen3.5-4B permite ademas usos conversacionales sobre imagenes con la misma ventana visual acotada.

## Benchmarks y rendimiento

| Benchmark | Modo | Resultado |
|---|---|---|
| ScreenSpot-v2 mobile (501) | Lectura espacial de una pasada | 96,41 % (483/501) |
| ScreenSpot-v2 mobile — iconos | Lectura espacial | 92,42 % |
| ScreenSpot-v2 mobile — texto | Lectura espacial | 99,31 % |
| ScreenSpot-v2 mobile (501) | `llama.cpp` GGUF Q8_0 | 94,01 % (471/501) |
| ScreenSpot-v2 mobile (501) | `llama.cpp` GGUF Q4_K_M | 93,81 % |
| ScreenSpot-v2 Overall (1.272) | Lectura espacial (`support_kl`) | 94,34 % (1200/1272) |
| ScreenSpot-v2 Overall (1.272) | Lectura espacial (`support_kl_iou`) | 94,26 % (1199/1272) |
| ScreenSpot-v2 Overall (1.272) | `llama.cpp` GGUF Q8_0 | 91,90 % (1169/1272) |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales de lenguaje: los datos reportados se centran exclusivamente en grounding GUI (ScreenSpot-v2).

## Requisitos de hardware
- VRAM aproximada: en `bfloat16` los 4,66 mil millones de parametros y el repo de 9,4 GB sugieren del orden de 10-12 GB solo para pesos; en GGUF Q8_0 aproximadamente 5,5 GB y en Q4_K_M alrededor de 3-3,5 GB, mas overhead de modulos visuales y tokens de imagen.
- GPU recomendadas: A100 40 GB, H100, L40S o A10G para servicio de alto throughput con `vLLM`; en `bfloat16` cabe en tarjetas de 16 GB como RTX 4080 o RTX 4090 con margen.
- Consumidor: si, la ruta GGUF Q4_K_M y Q8_0 esta pensada para portatiles y desktops con 8-12 GB de VRAM o incluso CPU y memoria unificada.
- Despliegue: `transformers`, `vLLM`, `llama.cpp`, LM Studio, Ollama (`ollama run hf.co/manina-ai/Manina-4B-HD-1.1-GGUF:Q4_K_M --think=false`), API hosted de Manina (endpoint `/v1/locate`).
- Latencia y throughput: no disponible; el coste esta acotado por el presupuesto fijo de 1.280 tokens visuales de la lectura espacial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / presupuesto visual | ScreenSpot-v2 mobile | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Manina-4B-HD-1.1 | 4,66 B | 1.280 tokens visuales (32x32 px/token) | 96,41 % (head) / 94,01 % (GGUF Q8_0) | manina-research-1.0 | Hugging Face + GGUF + API hosted |
| Manina-4B-HD-1.0 | no disponible | no disponible | no disponible | manina-research-1.0 | Hugging Face; con fallo en conversion GGUF |
| Qwen/Qwen3.5-4B (base) | ~4 B | no disponible | no disponible | no disponible | Hugging Face |
| Otros agentes GUI de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han proporcionado resultados de comparativas frente a otros modelos de grounding GUI (por ejemplo de la familia OS-Atlas, UI-TARS o Qwen2.5-VL) en la informacion disponible; la unica comparacion documentada es contra la propia version 1.0 y contra el modelo base.

## Limitaciones y advertencias
- Toda la evaluacion reportada se limita a ScreenSpot-v2 (movil y overall); no hay evidencia publicada sobre tareas de agente multi-paso, formularios complejos, apps con scroll dinamico o dinamismo en pantalla.
- Sesgo de dominio: el modelo esta ajustado para grounding GUI; sus capacidades generales de lenguaje, matematica o codigo fuera de la tarea de grounding no estan cuantificadas.
- El idioma de los prompts y del texto en pantalla en los benchmarks no esta documentado; los idiomas soportados constan como no disponibles.
- Riesgo de alucinacion: aunque el head espacial va acompanado de una confianza calibrada, la ruta de generacion nativa `bbox_2d` puede devolver cajas plausibles para objetivos inexistentes; no hay publicado un umbral operativo recomendado.
- Licencia `manina-research-1.0` (license:other): no es una licencia open source OSI, por lo que su uso comercial debe revisarse contra el texto de `LICENSE` antes de pasar a produccion.
- La model card incluye llamadas a un servicio hosted de pago (API Manina Lite) y a un producto (`manina` CLI) que no forman parte del modelo en si; el uso en produccion debe valorar la dependencia de terceros.
- La ruta GGUF precisa de la variante 1.1 para mantener precision; versiones previas con el head espacial perdido en conversion dieron 0 % de acierto, lo que constituye un riesgo si se reutilizan artefactos antiguos.
- No hay informacion publicada sobre la composicion del dataset de entrenamiento, posibles sesgos demograficos o legales derivados del mismo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/manina-ai/Manina-4B-HD-1.1
- GGUF oficial: https://huggingface.co/manina-ai/Manina-4B-HD-1.1-GGUF
- Version 1.0: https://huggingface.co/manina-ai/Manina-4B-HD-1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper arXiv: https://arxiv.org/abs/2612.00985
- Demo interactiva: https://huggingface.co/spaces/henryht11111/Manina-4B-HD-1.0-Demo
- Repositorio del agente movil (ESP32 / iPhone): https://github.com/onehumanbeing/esp32-iphone-agent
- API hosted de Manina: https://manina.ai/llm
- Licencia: https://huggingface.co/manina-ai/Manina-4B-HD-1.1/blob/main/LICENSE
