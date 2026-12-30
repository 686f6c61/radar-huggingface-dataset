# bucks-labs/bucks-recomp-analyst-gemma4-e4b-v0.1

## Resumen

Bucks-Recomp-Analyst-Gemma4-E4B-v0.1 es un ajuste fino (fine-tune) de texto especializado en el análisis de mecánicas de jugabilidad mediante ingeniería inversa limpia ("clean-room"). Lo desarrolla Bucks Labs LLC a partir del modelo base `unsloth/gemma-4-E4B-it`, y está orientado a extraer especificaciones matemáticas de mecánicas de videojuegos a partir de resúmenes de binarios autorizados o de benchmarks sintéticos en C++17 para PowerPC.

El modelo resuelve un problema muy concreto: clasificar y normalizar mecánicas de juego (balística deportiva, parkour, combate cuerpo a cuerpo, vehículos arcade y cámaras de acción) y emitir especificaciones JSON estrictas conformes al esquema Draft 2020-12 `mechanic_spec.schema.json`, incluyendo envolventes de temporización para el AnimationTree de Godot 4.8. Se distribuye bajo licencia Apache-2.0, en pesos safetensors (16 bits y adaptador LoRA bf16) y en GGUF cuantizado Q4_K_M sin proyector de visión.

Su relevancia actual radica en que es un ejemplo temprano de modelo pequeño especializado con contrato de salida estructurado y evaluación honesta de sus límites en producción: el autor documenta la brecha entre los resultados en bf16 (100 % de validez estricta en su conjunto de prueba sintético) y los obtenidos en Q4_K_M con llama.cpp en Apple Silicon (2-3 de 9 casos completos), así como la obligación de filtrar la salida en el lado del llamador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Gemma 4 (familia E4B), ajuste fino con LoRA; modalidad solo texto tras eliminar el proyector de visión |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; no debe inferirse del tamaño de los pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); bf16 (adaptador LoRA y pesos merged_16bit) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (merged_16bit), adaptador LoRA bf16, GGUF (Q4_K_M, 5,33 GB) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/gemma-4-E4B-it`, un modelo de la familia Gemma 4 con variante E4B, y se ajusta mediante un adaptador LoRA con rango `r=16` y `alpha=32` en precisión bf16. La model card no detalla el número de capas, dimensión oculta ni mecanismo de atención del modelo base. El ajuste se realizó sobre 100 benchmarks sintéticos de C++17 para PowerPC de código abierto, es decir, datos completamente sintéticos y no extraídos de binarios propietarios.

La innovación principal no es arquitectónica sino de contrato de salida: el modelo se entrena para producir exclusivamente JSON válido conforme a `mechanic_spec.schema.json` (Draft 2020-12), clasificando cinco arquetipos de mecánica (`ballistic_sport`, `parkour_traversal`, `freeflow_melee_rhythm`, `arcade_vehicle_board`, `action_camera_meter`), separando subpasos físicos de alta frecuencia (120 Hz) de relojes de lógica de juego (30/60 Hz), normalizando constantes imperiales `ft/s^2` a métricas (`* 0.3048`) y distinguiendo cuentas atrás por ticks de bucles (`-= 1.0f`) de decaimientos por segundo. Para Godot 4.8 extrae `startup_frames`, `active_frames`, `recovery_frames`, `early_cancel_start_frame`, `blend_crossfade_ms`, `hitstop_freeze_ms` y `root_motion_peak_mps`. No se menciona en la información disponible el uso de RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de texto en inglés con salida estructurada en JSON estricto (esquema Draft 2020-12).
- Clasificación de mecánicas de juego en 5 arquetipos entrenados.
- Desambiguación y normalización de constantes físicas (imperial a métrico, subpasos de física frente a relojes de animación).
- Extracción de envolventes de temporización de animación para Godot 4.8 AnimationTree.
- Análisis de resúmenes de pseudo-C de Ghidra y de referencias cruzadas de flotantes IEEE-754 en `.rdata`/`.rodata` (siempre sobre software autorizado).
- Capacidad de "clean-room": el autor reporta 0 fugas de identificadores o direcciones en 100 binarios sintéticos de holdout, aunque exige filtrado determinista en el lado del llamador.
- Modalidad solo texto: el proyector de visión (`mmproj`) se eliminó en la exportación GGUF, ahorrando unos 945 MiB de RAM.
- Soporte de tool calling, agentes, razonamiento multi-paso, matemáticas avanzadas o multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Auditoría de mecánicas de videojuegos propios: a partir de un resumen de funciones candidatas de Ghidra y tablas de referencias cruzadas de flotantes, el modelo emite una especificación JSON que un equipo puede validar contra `mechanic_spec.schema.json` para documentar reglas como la gravedad o la restitución de rebote.
- Migración de proyectos a Godot 4: uso de las envolventes de temporización extraídas (`startup_frames`, `active_frames`, `recovery_frames`, `blend_crossfade_ms`) para configurar AnimationTree en Godot 4.8 de forma reproducible.
- Análisis de mecánicas de parkour o combate rítmico en proyectos propios: el modelo separa subpasos físicos a 120 Hz de la lógica de juego a 30/60 Hz, lo que ayuda a diagnosticar discrepancias de temporización en motores propios.
- Normalización de constantes heredadas: conversión de valores en `ft/s^2` a `m/s^2` documentada en el esquema, útil para portar código de motores antiguos a sistemas métricos.
- Evaluación comparativa de mecánicas entre versiones de un juego propio: al procesar resúmenes de dos versiones, se obtienen especificaciones JSON comparables que permiten detectar cambios de balance entre builds.
- Generación de conjuntos de datos sintéticos de mecánicas para entrenar o validar otros modelos: el contrato de esquema fijo facilita generar anotaciones estructuradas coherentes.
- Validación en pipelines de CI: el JSON resultante puede validarse con un validador Draft 2020-12 y, si falla, activar reintentos con decodificación restringida por gramática, a sabiendas de que el autor advierte que las gramáticas pueden alterar valores numéricos.

## Benchmarks y rendimiento

| Evaluacion | bf16 (100 binarios sinteticos) | Q4_K_M llama.cpp, Apple Silicon, 9 casos |
|---|---|---|
| Validez de JSON | No disponible como porcentaje aislado | 7/9 (baseline 27 dic, `max_tokens=1600`); 7/9 (29 dic, `max_tokens=3072`); 8/9 (29 dic con reparaciones de comas/claves) |
| Esquema estricto | 100,0 % | 4/9; 4/9; 3/9 |
| Casos completos | No disponible | 2/9; 3/9; 2/9 (con 1 truncamiento en el último) |
| Decodificacion restringida (fallback) | No disponible | 9/9 JSON, 9/9 esquema estricto, 2/9 completos |
| Precisión de `bounce_restitution` | 68,0 % | Deriva observada: 0,20 frente a 0,25 |
| Fugas de identificadores/direcciones | 0 en 100 binarios sintéticos | Filtrado obligatorio en el llamador |

Nota del autor: el modelo base sin guía obtuvo 0,0 % de esquema estricto en el mismo holdout, frente al 100,0 % del fine-tune en bf16. No hay datos publicados de MMLU, HumanEval, GSM8K ni comparativas estándar.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el tamaño del repo (26,8 GB) incluye todas las variantes. El GGUF Q4_K_M pesa 5,33 GB y la variante `merged_16bit` unos 16,0 GB según la model card.
- GPU recomendadas: no especificadas por el autor; el autor prueba en Apple Silicon con llama.cpp, lo que sugiere despliegue en equipos locales sin GPU dedicada de centro de datos.
- En GPU de consumo: el Q4_K_M de 5,33 GB cabe previsiblemente en tarjetas con 8 GB o más de VRAM; la variante 16 bits requiere al menos 16 GB, pero el autor no publica cifras verificadas.
- Opciones de despliegue: `llama.cpp`, LM Studio, Ollama para el GGUF; `transformers` con `subfolder="merged_16bit"`; Unsloth/PEFT con `subfolder="lora"`.
- Latencia y throughput: no disponibles.
- Ahorro de memoria: al eliminar el proyector de visión se liberan unos 945 MiB de RAM frente a la variante con multimodalidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bucks-labs/bucks-recomp-analyst-gemma4-e4b-v0.1 | No disponible (base Gemma 4 E4B) | No disponible | Analisis de mecanicas de juego con JSON estricto | Apache-2.0 | Hugging Face, GGUF y safetensors |
| unsloth/gemma-4-E4B-it | No disponible | No disponible | Modelo base instruct generalista | La del modelo base (no detallada) | Hugging Face |
| Alternativas generalista del mismo tamano | No disponible | No disponible | Generacion de texto comun | Variable | No disponible |

La informacion disponible no identifica otros modelos especializados en analisis de mecanicas de juego ni publica comparativas de rendimiento con alternativas; no se pueden aportar cifras adicionales.

## Limitaciones y advertencias

- Fase beta temprana y nicho de investigacion: el autor documenta una brecha notable entre bf16 (100 % de esquema estricto) y Q4_K_M (~3/9-4/9 de esquema estricto y 2-3/9 de casos completos en su suite de 9 casos).
- La decodificacion restringida por gramática JSON eleva la validez al 100 %, pero puede alterar los valores numericos (se observo que se omitia la conversion `ft/s^2` -> `m/s^2` en dos casos); el autor recomienda no usarla por defecto.
- Precisión de `bounce_restitution` limitada al 68,0 % incluso en bf16; deriva observada de 0,20 frente a 0,25 en Q4.
- Cobertura restringida: los generos fuera de los 5 arquetipos entrenados estan fuera de distribucion.
- Filtrado obligatorio en el lado del llamador: aplicar regex deterministas antes y despues del parseo JSON para bloquear `FUN_`, `DAT_`, `param_`, `undefined`, mnemonicos de ensamblador PowerPC y direcciones de memoria (`0x1000...`, `0x8200...`).
- Restricciones de uso: el modelo debe emplearse solo sobre software propio o sobre el que se tenga autorizacion explicita; no se deben distribuir binarios propietarios, codigo decompilado, cadenas ni activos. La salida debe ser siempre una especificacion matematica conforme al esquema.
- Idioma: solo ingles; la model card no declara idiomas adicionales.
- Riesgo de alucinacion: el propio esquema de salida puede ser generado con claves erroneas o valores plausibles; la validacion estricta y los reintentos controlados son imprescindibles.
- No hay `config.json` en la raiz del repositorio: es necesario seleccionar el subdirectorio adecuado (`gguf/`, `merged_16bit/`, `lora/`, `schemas/`).
- El archivo GGUF usa el nombre base `gemma-4-E4B-it.Q4_K_M.gguf`, por lo que debe descargarse en una carpeta dedicada para no sobrescribir otras variantes (por ejemplo, `visual-qa` o `clause-auditor`).
- La ficha no incluye resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni datos verificados de contexto, parametros o latencia.
- Los resultados de la busqueda web encontrados corresponden a los Milwaukee Bucks de la NBA y no guardan relacion con este modelo; se descartan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bucks-labs/bucks-recomp-analyst-gemma4-e4b-v0.1
- Organizacion Bucks Labs en Hugging Face: https://huggingface.co/bucks-labs
- Modelo base: https://huggingface.co/unsloth/gemma-4-E4B-it
- Sitio web de Bucks Labs: `buckslabs.com` (indicado como "coming soon" en la model card)
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
