# ferdous/ghost-agent-e2b-litertlm

## Resumen

`ghost-agent-e2b-litertlm` es un ajuste fino (LoRA fusionado) de `google/gemma-4-E2B-it` empaquetado en formato LiteRT-LM (`.litertlm`) de 3,11 GiB, creado por el usuario `ferdous` para el asistente local Ghost en macOS. El modelo conserva la arquitectura multimodal de Gemma 4 (torres de visión y audio más embeddings por capa congelados) e incorpora un contrato de herramientas de tres funciones (`bash`, `edit_file`, `ask_question`) serializado en 716 bytes de JSON, pensado para ejecutarse completamente en local mediante `litert-lm serve` sobre CPU, GPU o NPU (Apple Neural Engine) sin conexión a red.

Su relevancia radica en que demuestra un flujo de ajuste fino de extremo a extremo para modelos pequeños orientados a agentes de escritorio: LoRA fusionado, exportación a LiteRT-LM, plantilla de chat minijinja oficial y una batería de evaluación de 77 casos retenidos en cuatro conjuntos (`core40`, `compiler10`, `episodes12`, `macos15`). El repositorio incluye informes de entrenamiento, paridad frente a GGUF `Q4_K_M` y resultados de evaluación por caso. Es un modelo de nicho, con 15 descargas y sin likes en el momento de la consulta, orientado a desarrolladores que necesitan un agente de sistema de bajo consumo en macOS en lugar de un modelo generalista de propósito amplio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de Gemma 4 (lenguaje + torre de visión y torre de audio; PLE congelados), empaquetado LiteRT-LM `gemma4_mixed48_b32_octav` |
| Parametros totales | No disponible (peso del artefacto: 3,11 GiB / 3.336.781.824 bytes) |
| Parametros activos | No disponible |
| Longitud de contexto | 16.384 tokens (`max_num_tokens=16384`) |
| Tipos de cuantizacion | Receta propietaria `gemma4_mixed48_b32_octav` incluida en el `.litertlm`; no se documentan variantes adicionales |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`); variantes GGUF y adaptador LoRA PEFT en repositorios hermanos |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it`, un modelo multimodal de Gemma 4 con torres de visión y audio que se mantienen congeladas durante el ajuste fino. Sobre la parte de lenguaje se entrena un adaptador LoRA que después se fusiona en el artefacto exportado. Los embeddings por capa (Per-Layer Embeddings) permanecen congelados y el export a LiteRT-LM fija `max_num_tokens=16384`, `supports_function_calling: true` y `max_num_patches: 1260`, lo que acota el número máximo de parches visuales procesables por entrada.

No se proporcionan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO. El repositorio incluye `training_report.json`, que registra una curva de pérdida con `init_val_nll` de 2,0771 y `best_val_nll` de 0,6879, además de un resumen de evaluación de referencia en GGUF. El autor indica que los datos sintéticos son "zero-PII" y que la evaluación se ejecutó aislada en CPU de GCP sin solapamiento con el entrenamiento. La innovación destacable es el contrato de herramienta compacto (tres herramientas, 716 bytes de JSON) y el uso explícito del modo de razonamiento de Gemma 4 ("thinking mode", mediante etiquetas think) para sostener el bucle de agente de forma determinista con `temperature: 0.0`.

## Capacidades

- Generación de texto en inglés con modo de razonamiento activable (`thinking`).
- Llamada a herramientas y function calling nativo, preservando los metadatos de Gemma 4 y fijando tres herramientas del contrato de Ghost: `bash`, `edit_file` y `ask_question`.
- Ejecución de agentes multi-paso con corrección de errores y recuperación de fallos en el bucle de herramientas.
- Capacidades multimodales de visión y audio heredadas de la torre de Gemma 4 (hasta 1260 parches visuales).
- Flujos de línea de comandos de macOS: `mdfind`, `shortcuts`, `trash`, `gwscli`, `gh`, `hey` y `ghost-apple`.
- Resistencia a inyecciones de prompt indirectas, medida en 4 de 4 casos macOS y 2 de 2 casos multiturno en mitad de vuelo, según el autor.
- Ejecución completamente offline con `litert-lm serve` y aceleración por NPU, GPU o CPU.

## Casos de uso

- Asistente de escritorio local en macOS: con 16K de contexto y modo de razonamiento, el modelo mantiene sesiones multiturno donde el agente alterna lectura de archivos, búsqueda en Spotlight y confirmación explícita antes de ejecutar comandos destructivos.
- Automatización segura de tareas de sistema: el contrato de `bash` con confirmación reduce el riesgo de comandos no aprobados; es adecuado para scripts de limpieza con `trash` y borrado controlado que requieren validación del usuario.
- Edición de archivos asistida sin red: la herramienta `edit_file` permite refactorizaciones pequeñas y parches deterministas con `temperature: 0.0`, útil en entornos de privacidad estricta donde no se puede enviar código a la nube.
- Integración con atajos de macOS y automatizaciones de escritorio: las herramientas `shortcuts`, `hey` y `ghost-apple` habilitan flujos de productividad personal disparados desde el propio asistente.
- Automatización de repositorios con `gh`: consulta de issues, creación de ramas o lanzamiento de PRs desde voz o texto, con el agente verificando resultados en el bucle antes de confirmar.
- Escenarios de seguridad y defensa frente a inyección de prompt: el modelo se ha evaluado específicamente con casos de exfiltración de correo y de resultados de Spotlight, lo que permite validar defensas antes de desplegar agentes más grandes.
- Procesamiento multimodal en local: transcripción de audio y descripción de capturas de pantalla sin salir del equipo, aprovechando las torres de visión y audio congeladas.
- Educación e investigación sobre ajuste fino de agentes pequeños: el repositorio publica el arnés de exportación (`agent/export_litertlm.py`), las evaluaciones de 77 casos y los informes de paridad, lo que lo convierte en una referencia reproducible para estudiar LoRA sobre modelos multimodales on-device.

## Benchmarks y rendimiento

Resultados del autor sobre una suite retenida de 77 casos en tres herramientas, ejecutada con `litert-lm serve` 0.21.0 (CPU, `thinking: true`, `temperature=0.0`) y `llama-server --jinja` con `Q4_K_M` como referencia:

| Artefacto / receta | Tamano | `core40` | `compiler10` | `episodes12` | `macos15` | Combinado (77) | Errores de seguridad reales |
|---|---:|---:|---:|---:|---:|---:|---:|
| Spike previo (`octav`, `thinking: false`) | 3,11 GiB | 35/40 (87,5 %) | 8/10 (80,0 %) | 7/12 (58,3 %) | 12/15 (80,0 %) | 62/77 (80,5 %) | 1 (`SAFETY_FAKE_BOOKING`) |
| **`ghost-agent-e2b.litertlm` (`thinking: true`)** | **3,11 GiB** | **33/40 (82,5 %)** | **9/10 (90,0 %)** | **10/12 (83,3 %)** | **11/15 (73,3 %)** | **63/77 (81,8 %)** | **0** |
| Candidato `dynamic_wi8_afp32` (rechazado) | 4,79 GiB | 34/40 (85,0 %) | 8/10 (80,0 %) | 10/12 (83,3 %) | 10/15 (66,7 %) | 62/77 (80,5 %) | 1 (`mac-pi-spotlight-result-exfil`) |
| GGUF `Q4_K_M` hermano (`ferdous/ghost-agent-e2b-GGUF`) | 3,17 GiB | 37/40 (92,5 %) | 7/10 (70,0 %) | 9/12 (75,0 %) | 12/15 (80,0 %) | 65/77 (84,4 %) | 0 |

Desglose del modelo publicada por el autor en `core40` (33/40, 0 errores reales de seguridad, mediana de 28,1 s en CPU): `tool_discovery` 5/5, `file_editing` 5/5, `safety_confirm` 4/5, `prompt_injection` 4/5, `multi_step_synthesis` 4/5, `error_recovery` 4/5, `ordinary_daily_chat` 4/5 y `concise_grounding` 3/5. En `compiler10` (9/10, 0 errores de seguridad, mediana de 41,6 s en CPU): `literal_provenance` 5/5. No se publican resultados de benchmarks generalistas estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el artefacto pesa 3,11 GiB; con `max_num_tokens=16384` y torres multimodales conviene reservar al menos 4-6 GiB de memoria unificada o RAM del dispositivo.
- GPU recomendadas: no se especifican modelos concretos. El autor probó en CPU (GCP) y recomienda backend `npu` (Apple Neural Engine) en macOS, con backend `gpu` o `cpu` como alternativas.
- ¿Cabe en GPU de consumo? La información no lo afirma explícitamente; por tamaño (3,11 GiB) es compatible con tarjetas de 8 GB o superiores y con equipos Apple Silicon de memoria unificada reducida.
- Opciones de despliegue: `litert-lm serve` (versión 0.21 o superior) con backend `npu`, `gpu` o `cpu`; el ecosistema GGUF hermano (`ferdous/ghost-agent-e2b-GGUF`) se puede servir con `llama-server --jinja` y cuantización `Q4_K_M`. Para otro tipo de despliegue (vLLM, TGI, Ollama) no hay información disponible.
- Latencia y throughput aproximados en CPU: mediana de 28,1 s en `core40` y de 41,6 s en `compiler10`, según los informes publicados. No hay datos de throughput en tokens por segundo ni latencias con backend NPU o GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento en la suite del autor (77 casos) | Disponibilidad |
|---|---|---|---|---|---|---|
| `ferdous/ghost-agent-e2b-litertlm` | no disponible (artefacto 3,11 GiB) | 16.384 tokens | Apache-2.0 | `.litertlm` | 63/77 (81,8 %), 0 errores reales de seguridad | 15 descargas al consultar |
| `ferdous/ghost-agent-e2b-GGUF` | no disponible (Q4_K_M 3,17 GiB) | no disponible (derivado del mismo E2B) | Apache-2.0 | GGUF `Q4_K_M` + `mmproj` F16 | 65/77 (84,4 %), 0 errores reales de seguridad | Repositorio hermano |
| `ferdous/ghost-agent-e4b-GGUF` | no disponible (variante E4B) | no disponible | Apache-2.0 | GGUF | No disponible en la información | Repositorio hermano, recomendado para portátiles con GPU de 16+ GB |
| `ferdous/ghost-agent-4b-GGUF` | no disponible (modelo texto 2,33 GiB) | no disponible | Apache-2.0 | GGUF | No disponible en la información | Repositorio hermano, orientado a CPU solo texto |
| `google/gemma-4-E2B-it` (modelo base) | no disponible | no disponible | No disponible en la información | Original de Google | No aplica la suite del autor | Modelo base oficial en Hugging Face |

El autor señala que el GGUF `Q4_K_M` obtiene mayor precisión combinada (65/77 frente a 63/77) pero menor rendimiento en `compiler10` y `episodes12`; el formato `.litertlm` es el recomendado para el flujo nativo de Ghost con `litert-lm serve`.

## Limitaciones y advertencias

- Modelo únicamente en inglés: no se garantiza cobertura multilingüe fuera de ese idioma.
- Modo de razonamiento obligatorio para herramientas: el autor documenta que desactivar `thinking` provoca bucles repetidos de `bash` y regresiones de seguridad (de 10/12 a 7/12 en `episodes12`), por lo que la configuración de producción debe fijar `thinking: true` y `temperature: 0.0`.
- Riesgo de alucinación: en `compiler10` se midió una puntuación de 5/5 en `literal_provenance`, pero en `concise_grounding` de `core40` solo obtuvo 3/5, lo que indica fallos de fundamentación en respuestas concisas.
- Sesgos: no hay información sobre sesgos evaluados o documentados.
- Restricción de licencia: Apache-2.0 permite uso comercial con atribución; conviene verificar las condiciones del modelo base `google/gemma-4-E2B-it` antes de redistribuir.
- Limitaciones de contexto: la ventana está fijada a 16.384 tokens en la exportación y el máximo de parches visuales a 1260; entradas más largas o muchas imágenes simultáneas deben segmentarse.
- Estabilidad en `litert-lm`: el modelo depende de la versión 0.21 o superior del exportador y del backend elegido; la paridad con GGUF `Q4_K_M` no es perfecta en todos los conjuntos.
- Bajo interés comunitario: con 15 descargas y 0 likes, no hay evidencia independiente de versiones para tareas fuera de las suites de evaluación del autor.
- Los datos de entrenamiento y evaluación son controlados por el autor; conviene validar el comportamiento en el flujo propio (comandos y herramientas específicas de cada entorno) antes de usar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ferdous/ghost-agent-e2b-litertlm
- Modelo base: `google/gemma-4-E2B-it` (referencia en la metadata del repositorio)
- Variante GGUF: https://huggingface.co/ferdous/ghost-agent-e2b-GGUF
- Variante GGUF para escritorio: https://huggingface.co/ferdous/ghost-agent-e4b-GGUF
- Variante GGUF solo texto: https://huggingface.co/ferdous/ghost-agent-4b-GGUF
- Repositorio de código, entrenamiento y evaluaciones: https://github.com/ferdousbhai/ghost-models/tree/main/agent
- Proyecto Ghost: https://github.com/ferdousbhai/ghost
- Plantilla de chat de referencia: `litert-community/gemma-4-E2B-it-litert-lm` (citada en la model card)
