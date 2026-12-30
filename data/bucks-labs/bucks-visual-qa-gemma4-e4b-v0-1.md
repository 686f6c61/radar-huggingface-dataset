# bucks-labs/bucks-visual-qa-gemma4-e4b-v0.1

## Resumen
Bucks-VisualQA-Gemma4-E4B-v0.1 es un modelo de vision-lenguaje (image-text-to-text) especializado en control de calidad visual de interfaces y de la sensacion de juego ("game-feel QA"), desarrollado por Bucks Labs LLC y publicado bajo licencia Apache 2.0. Se obtiene mediante un ajuste fino LoRA en precisión bf16 sobre el modelo base `unsloth/gemma-4-E4B-it`, entrenado en NVIDIA DGX Spark (GB10) y orientado a un modo determinista de salida JSON sin razonamiento explícito.

El modelo resuelve un problema muy concreto: auditar capturas de pantalla de interfaces web y HUD de videojuegos y emitir un informe JSON estricto, validable contra un esquema, que detecta defectos como solapamiento de layout, recorte de texto, compositor en blanco, colisiones de z-index, recursos ausentes, estados de carga bloqueados o tirones de frame pacing. Además genera cajas delimitadoras normalizadas en el rango 0-1000 y un `coder_handoff_prompt` listo para pasar a un agente de programación.

Su relevancia actual radica en que combina un tamaño contenido (etiqueta E4B del modelo base, sin datos verificados de parámetros) con artefactos listos para ejecución local y air-gapped: SafeTensors en 16 bits, adaptadores LoRA, esquema JSON y GGUF cuantizado Q4_K_M. El repositorio ocupa 22,5 GB y acumula 383 descargas desde su creación el 17 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo base Gemma 4 E4B-it; no se detalla la arquitectura interna) |
| Parametros totales | No disponible (el autor indica etiqueta E4B sin recuento verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la model card; el ejemplo de `llama-server` usa `-c 8192` |
| Tipos de cuantizacion | GGUF Q4_K_M (5,33 GB) y mmproj BF16 (0,99 GB); SafeTensors en bf16 (merged_16bit) y adaptador LoRA bf16 |
| Idiomas soportados | Ingles (unico idioma probado y declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (`merged_16bit/`), LoRA (`lora/`), GGUF (`gguf/`) |

## Arquitectura y entrenamiento
El modelo parte de `unsloth/gemma-4-E4B-it` y se ajusta mediante LoRA de rango 16 y alpha 32 en precisión bf16 sobre una NVIDIA DGX Spark con GPU GB10. El entrenamiento usa `max_soft_tokens=560` y `resize="max"` para el codificador de imagen, y trabaja en modo determinista sin razonamiento (etiquetas think desactivadas mediante `enable_thinking: false`).

Los datos de entrenamiento consisten en 500 capturas internas y sintéticas de interfaces, HUD de videojuegos y páginas web, con anotaciones de defectos generadas programáticamente y curadas manualmente; se reservan 60 frames disjuntos como conjunto de holdout. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO más allá del ajuste LoRA. La innovación principal es la salida restringida a un esquema JSON (Draft 2020-12) con categorías cerradas de defectos y bounding boxes normalizadas.

## Capacidades
- Generación de informes JSON estrictos validables contra `visual_qa_report.schema.json`, con detección de siete categorías de defectos: `layout_overlap`, `text_clipping`, `blank_compositor`, `z_index_collision`, `missing_asset`, `stuck_loading_state` y `frame_pacing_hitch`.
- Localización de defectos mediante cajas delimitadoras normalizadas en `[y1, x1, y2, x2]` sobre escala 0-1000.
- Generación de un `coder_handoff_prompt` conciso para traspasar el hallazgo a un agente de programación.
- Integración de telemetría de ejecución opcional (fps, p99_frame_time_ms, dropped_frames, mount_elapsed_ms) en el prompt para evaluar el frame pacing.
- Modo conversacional image-text-to-text con entrada de imagen RGB (PNG/JPEG) y texto.
- Capacidad de ejecución local y air-gapped con pesos GGUF y SafeTensors.
- No se documentan capacidades de tool calling, agentes multi-paso, audio ni vídeo.

## Casos de uso
- Auditoría automática de interfaces en CI/CD: enviar capturas generadas por pruebas end-to-end al servidor `llama-server` compatible con OpenAI y validar la salida JSON contra el esquema para bloquear despliegues con defectos de layout o texto recortado.
- Monitorización continua de producción: capturar periódicamente páginas o paneles y comparar los informes JSON para detectar colisiones de z-index o compositores en blanco tras cada despliegue.
- QA de HUD de videojuegos: procesar frames de partida junto con telemetría de fps y tiempos de frame para clasificar incidencias de frame pacing con la política de severidad determinista.
- Verificación en entornos aislados o air-gapped: desplegar los GGUF Q4_K_M con `llama.cpp` o LM Studio en portátiles o Apple Silicon sin salida a red, cumpliendo requisitos de confidencialidad.
- Generación de tickets accionables para agentes de código: usar el `coder_handoff_prompt` y las bounding boxes para que un agente de programación localice y corrija el componente afectado.
- Detección de recursos ausentes y estados de carga bloqueados: revisar capturas de pantallas de carga o componentes dinámicos para identificar imágenes no cargadas o spinners atascados.
- Revisión previa al lanzamiento de flujos de interfaz: auditar series de pantallas de un flujo de usuario y consolidar los defectos en un informe estructurado para equipos de diseño y desarrollo.

## Benchmarks y rendimiento

| Evaluación | Resultado v0.1 | Notas |
|---|---|---|
| Validez estricta de esquema (holdout bf16, 60 frames) | 100,0 % | Frente a 0,0 % del modelo base sin guía |
| F1 Pass/Fail (holdout bf16, 60 frames) | 98,7 % | — |
| JSON válido y esquema estricto (Q4_K_M en vivo, 15 frames, 27-12-2026) | 14/15 (93,3 %) | Con correcciones de pipeline activadas |
| Pases completos (Q4_K_M en vivo, 15 frames) | 9/15 (60,0 %) | Mejora desde 7/15 antes del endurecimiento del pipeline |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM/RSS estimada: aproximadamente 6,5 GiB de RSS pico en Apple Silicon con Metal usando Q4_K_M más BF16-mmproj; se recomiendan 16 GB de RAM para multitarea cómoda.
- GPU recomendadas: no se especifican modelos concretos; el entrenamiento se realizó en NVIDIA DGX Spark (GB10). Para inferencia se documenta Apple Silicon y portátiles de consumo.
- Cabe en GPU de consumo: sí, con la cuantización Q4_K_M y el mmproj BF16; el ejemplo usa `-ngl 99`.
- Opciones de despliegue: `llama.cpp` (`llama-server` compatible con OpenAI), LM Studio, Ollama (incluye `Modelfile`), y `transformers` con `subfolder="merged_16bit"`; el adaptador LoRA se usa con Unsloth o PEFT.
- Latencia y throughput: no disponibles. Se recomienda `temperature: 0.0`, `enable_thinking: false`, `max_tokens >= 1600` y `--image-max-tokens 560`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bucks-labs/bucks-visual-qa-gemma4-e4b-v0.1 | No disponible (etiqueta E4B) | No disponible (ejemplo con 8192) | QA visual de UI y juegos con JSON estricto | Apache 2.0 | Hugging Face, GGUF y SafeTensors |
| bucks-labs/bucks-visual-qa-gemma4-e4b-v0.2 | No disponible | No disponible | Añade grounding de objetivos GUI y parseo de elementos interactivos | No disponible en la información | Hugging Face |
| unsloth/gemma-4-E4B-it (modelo base) | No disponible | No disponible | Vision-lenguaje generalista | No disponible en la información | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría.

## Limitaciones y advertencias
- Versión beta temprana: en pruebas en vivo con Q4_K_M solo el 60 % de los frames superaron el pase completo, pese al 93,3 % de validez de esquema.
- El frame pacing no se puede establecer de forma fiable con una sola captura estática; es obligatorio pasar telemetría JSON en el prompt y aplicar la política de severidad en el llamador.
- Falsos positivos ocasionales en pantallas limpias, deriva de IoU en widgets pequeños solapados y confusión entre z-index y recorte de texto.
- El enum de siete categorías no cubre errores de pose 3D de personajes.
- Solo probado en inglés; entradas limitadas a capturas RGB (PNG/JPEG).
- Nunca interpretar salida vacía, truncada (`finish_reason="length"`), con caracteres de control o JSON inválido como "pass"; rechazar, reintentar con el error de validación o enviar a revisión humana.
- Licencia Apache 2.0 permite uso comercial, pero la model card no detalla restricciones adicionales ni términos del modelo base.
- Los archivos GGUF conservan el nombre del modelo base (`gemma-4-E4B-it.*`), por lo que conviene descargarlos en una carpeta dedicada para evitar sobrescrituras.
- Sesgos conocidos: no disponibles.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/bucks-labs/bucks-visual-qa-gemma4-e4b-v0.1
- Organización Bucks Labs: https://huggingface.co/bucks-labs
- Versión v0.2: https://huggingface.co/bucks-labs/bucks-visual-qa-gemma4-e4b-v0.2
- Modelo base: https://huggingface.co/unsloth/gemma-4-E4B-it
- Contacto: support@buckslabs.com
- Producto asociado (anunciado): Nexus Sentinel / Ship Shield (sin URL todavía)
- Resultados de la búsqueda web: solo enlaces a Milwaukee Bucks (NBA.com, Wikipedia), no relacionados con el modelo.
