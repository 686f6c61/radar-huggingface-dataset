# criyus/VeilX-Assistant-9B-v3

## Resumen

VeilX-Assistant-9B-v3 es un ajuste fino (QLoRA) del modelo instruct en turco Kivilcim-Bilge-9B-Instruct-TR, desarrollado por el usuario criyus para alimentar VeilX, una aplicación de barra superior («dynamic island») y dock de widgets para Windows escrita en Rust y Win32 API. El modelo está especializado en convertir instrucciones en lenguaje natural turco en una única línea de JSON determinista con una matriz `actions` de hasta 37 comandos, leyendo en tiempo real el contexto de escritorio marcado como `[Durum: ...]`.

La relevancia de este modelo no reside en su rendimiento generalista, sino en su función como cabecera de intención (*intent parser*) para un asistente de escritorio de código abierto: el autor publica métricas propias de un benchmark OOD de 80 comandos no vistos, con un 98,75 % de validez JSON y un 97,50 % de acierto de acción en la variante v4.1. Está construido sobre la familia Bilge-9B de TÜBİTAK BİLGEM, de arquitectura Qwen3, con contexto operativo recomendado de 4096 tokens y licencia comunitaria `bilge-community-1.0`.

El repositorio distribuye principalmente pesos GGUF cuantizados con `llama-imatrix` y un adaptador PEFT LoRA en safetensors (191 MB), lo que permite desplegarlo en equipos de consumo mediante `llama.cpp` u Ollama con requisitos de VRAM moderados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (modelo base de la familia Bilge-9B de TÜBİTAK BİLGEM) |
| Parámetros totales | 9B (según etiqueta de la familia Bilge-9B; recuento no verificado en la ficha de HF) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (configuración recomendada en los comandos de despliegue del autor) |
| Tipos de cuantización | GGUF Q4_K_M con calibración imatrix turca (4,89 BPW); adaptador LoRA PEFT en safetensors |
| Idiomas soportados | Turco (tr) |
| Licencia | `bilge-community-1.0` (Bilge Community License de TÜBİTAK) |
| Formato de pesos | GGUF (`VeilX-Assistant-9B-v4.1-Q4_K_M.gguf`, 5,15 GiB) y safetensors (adaptador LoRA en `lora-adapter/`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3 del modelo base BILGEM-AI/Bilge-9B-base, que fue entrenado por TÜBİTAK BİLGEM para turco, y pasa por el instruct comunitario merterbak/Kivilcim-Bilge-9B-Instruct-TR (SFT + DPO). Sobre esa cadena, criyus aplicó un ajuste QLoRA con Unsloth, `r=32`, `alpha=64`, `dropout=0`, pérdida solo sobre las respuestas (`train_on_responses_only`, con 1768 tokens enmascarados y 24 supervisados), `batch=2` con acumulación 8 (lote efectivo 16), tasa de aprendizaje 1,5e-4 con decaimiento coseno, 2 épocas (374 pasos, 56,04 min en NVIDIA L4 en bf16), con `train_loss=0.0998` y `best_eval_loss=0.1951` en el checkpoint 374.

El conjunto de datos propio para la variante v4.1 comprende 2978 ejemplos únicos que cubren las 37 acciones, con un 81,4 % en formato compacto y un 18,6 % con prompt de sistema completo, un 61,7 % con contexto vivo `[Durum: ...]`, ruido de STT Whisper, 285 cadenas de acciones múltiples, 250 ejemplos de preguntas sobre `[Durum: ...]`, 150 ejemplos de rechazo a alarmas, acciones no soportadas o campos vacíos y casos de contraste para `weather_get`. Se añadieron 200 ejemplos de validación y 80 comandos OOD no vistos con 0 fugas. La cuantización se realizó con `llama-imatrix` sobre 180 líneas de calibración turca en formato ChatML y `llama-quantize` a Q4_K_M (4,8942 BPW). En la versión v3 documentada en el repositorio se empleó QLoRA `r=16/alpha=32` con 31 acciones.

## Capacidades

- Generación de texto conversacional y de comandos en turco con salida en JSON determinista de una sola línea.
- Soporte de múltiples comandos por turno mediante la matriz `actions` (cadenas de hasta varias acciones encadenadas, 285 ejemplos en entrenamiento).
- Lectura e interpretación del contexto vivo de escritorio `[Durum: ...]` para condicionar la respuesta (estado de volumen, notificaciones, ventana activa, etc.).
- Function calling restringido al catálogo de 37 acciones de VeilX (`chat`, `volume_set`, `volume_adjust`, `media_control`, `timer_start`, `capture`, `launcher_open`, `todo_add`, `widget_set`, `wifi_set`, `bluetooth_set`, `brightness_set`, `power_mode_set`, `open_quick_link`, `push_notification`, `weather_get`, entre otras).
- Rechazo controlado de acciones no soportadas, alarmas y campos vacíos (150 ejemplos de entrenamiento específicos).
- Tolerancia a ruido de entrada procedente de transcripción STT (Whisper).
- Modo de respuesta configurable: formato compacto o prompt de sistema completo.
- No dispone de visión, audio ni modo de razonamiento extendido documentados.

## Casos de uso

- Control por voz de un escritorio Linux o Windows: el modelo traduce transcripciones de Whisper a JSON de acciones, de modo que el cliente Rust/Win32 ejecuta sobre volumen, brillo, Wi-Fi, Bluetooth, modo noche y modo enfoque sin lógica de intents en código nativo.
- Barra superior o widget dock («dynamic island») en macOS, Windows o Linux: el modelo genera la acción correspondiente al clic o a la orden hablada y el cliente renderiza la respuesta en la notificación o widget apuntado.
- Automatización de escritorio con cadenas de acciones: gracias al entrenamiento en 285 cadenas, una orden como «mutea el micro, pon un temporizador de diez minutos y abre la pestaña de documentación» se convierte en una matriz `actions` ejecutable secuencialmente.
- Asistentes locales sin conexión: con un GGUF Q4_K_M de 5,15 GiB y 4096 tokens de contexto, cabe en un portátil con GPU de 8 GB o incluso en CPU con llama.cpp, lo que permite un asistente que no envía datos de escritorio a la nube.
- Previo a la ejecución: validación de JSON y gramática GBNF. El autor recomienda emplear `response_format: {"type": "json_object"}` o una restricción GBNF para garantizar el 100 % de validez de JSON, y con ello la robustez de la cadena de acciones.
- Análisis de estado de escritorio a partir de `[Durum: ...]`: el modelo puede responder preguntas del tipo «¿qué tengo pendiente en la lista de tareas?» o «¿qué notificaciones hay?», usando el contexto vivo como fuente.
- Filtrado de falsos positivos: el entrenamiento con ejemplos de rechazo permite descartar alarmas, acciones fuera de catálogo o campos vacíos antes de que el cliente intente ejecutar nada.
- Base para extensiones de la comunidad: la arquitectura LoRA y la licencia comunitaria permiten añadir nuevas acciones con datasets pequeños sin reentrenar desde cero.

## Benchmarks y rendimiento

El autor publica resultados autoinformados de un benchmark OOD de 80 comandos no vistos, ejecutados con `temperature=0,0` en `llama-server -c 4096 -np 1 -fa on` sobre NVIDIA L4, comparando la variante v4 (2478 ejemplos) con la v4.1 (2978 ejemplos):

| Métrica | v4 Q4_K_M | v4.1 Q4_K_M | Variación |
|---|---:|---:|---:|
| Validez JSON | 98,75 % (79/80) | 98,75 % (79/80) | 0,00 |
| Acierto de acción | 85,00 % (68/80) | 97,50 % (78/80) | +12,50 puntos |
| Coincidencia exacta de parámetros | 77,50 % (62/80) | 93,75 % (75/80) | +16,25 puntos |
| Latencia media (L4) | 0,761 s | 0,774 s | +0,013 s |
| Tamaño del archivo | 5 531 046 688 B | 5 531 046 688 B | Igual |

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la información disponible. Los pesos de la variante v3 reseñada en esta ficha no tienen métricas propias publicadas; las cifras anteriores corresponden a la rama v4.1.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q4_K_M de 5,15 GiB requiere alrededor de 6-8 GB de VRAM para contexto de 4096 tokens con `-fa on`, y aproximadamente 6,5 GB de RAM si se ejecuta en CPU.
- GPU de datacenter: NVIDIA L4 es la plataforma donde el autor midió latencias (0,774 s de media por comando con 80 comandos en bucle); también es ejecutable en A10, A100 o H100 con margen amplio.
- GPU de consumo: puede ejecutarse en GPU con 8 GB o más, como RTX 3060 Ti, 3070, 4060 Ti 16 GB, 4070 o 4090; el tamaño encaja en tarjetas de 8 GB con margen limitado.
- Modo CPU: viable con llama.cpp en procesadores moderados, con la latencia mayor, dado que la carga es de un único token de salida corta seguida de ejecución JSON.
- Opciones de despliegue: `llama-server` (el autor proporciona el comando exacto con `-ngl 99 -c 4096 -np 1 -fa on --host 127.0.0.1 --port 8080`), Ollama, llama.cpp CLI, y vLLM o TGI solo si se convierte a safetensors con el adaptador LoRA correspondiente (no documentado por el autor).
- Rendimiento medido: 0,774 s medios de latencia por comando en L4 con `temperature=0,0` y un único slot (`-np 1`). No se han publicado medidas de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VeilX-Assistant-9B-v3 / v4.1 | 9B | 4096 tokens (recomendado) | 37 acciones VeilX en turco, salida JSON | bilge-community-1.0 | GGUF Q4_K_M (5,15 GiB) + LoRA safetensors |
| merterbak/Kivilcim-Bilge-9B-Instruct-TR | 9B | No disponible | Instruct general en turco (SFT + DPO) | Bilge Community License | safetensors |
| BILGEM-AI/Bilge-9B-base | 9B | No disponible | Modelo base en turco | Bilge Community License | safetensors |
| Qwen3-8B Instruct | 8B | 32 768 tokens | Instruct generalista multilingüe | Apache 2.0 (según familia Qwen3) | safetensors, GGUF |

La comparación se basa únicamente en las fichas y enlaces proporcionados; no se han publicado métricas cruzadas con Qwen3-8B ni con el modelo base en la información disponible.

## Limitaciones y advertencias

- Restricción de licencia: `bilge-community-1.0` no es una licencia permisiva; conviene revisar el texto completo (`LICENSE`, `NOTICE`, `TRADEMARK.md`) antes de cualquier uso comercial o de redistribución, especialmente por la cláusula de marca y por el requisito de mantener el aviso de Bilge.
- Uso especializado: el modelo está ajustado para emitir JSON de acciones VeilX; fuera del dominio (conversación general, código o matemáticas) la calidad y el formato pueden degradarse.
- Riesgo de alucinación del propio modelo en tareas generales: no se han publicado benchmarks que permitan cuantificar el riesgo fuera del catálogo de acciones.
- Contexto acotado: el modelo se probó a 4096 tokens; no se recomienda superar ese límite sin revalidación, aunque la arquitectura base admite ventanas mayores.
- JSON no garantizado al 100 % sin restricciones: la validez se mide en 98,75 % (79/80) en OOD; el autor recomienda `response_format: json_object` o GBNF para blindarla.
- Un único idioma documentado: turco. No hay evaluación de rendimiento en castellano u otras lenguas.
- Sin resultados de benchmarks generalistas publicados: no se puede comparar de forma objetiva con modelos instruct de talla similar en MMLU, HumanEval o GSM8K.
- Sesgos heredados del modelo base Bilge-9B y de su cadena de SFT + DPO, no evaluados en la información disponible.
- Caveat de producción: la variante v3 usa 31 acciones, la v4.1 usa 37; mezclar cliente y modelo puede provocar comandos no reconocidos.
- Aviso legal del autor: proyecto independiente, no afiliado ni respaldado por TÜBİTAK ni por TÜBİTAK BİLGEM.

## Enlaces

- Hugging Face: https://huggingface.co/criyus/VeilX-Assistant-9B-v3
- Modelo base: https://huggingface.co/merterbak/Kivilcim-Bilge-9B-Instruct-TR
- Repositorio GitHub del proyecto: https://github.com/criyus/veilx-assistant-9b
- Licencia Bilge: https://bilge.gov.tr/license
- Ficha de la familia Bilge-9B (referencia): BILGEM-AI/Bilge-9B-base (citado en el linaje del modelo; sin URL explícita en la model card)
