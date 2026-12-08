# Coldstack/ui-editorial-v2-9b

## Resumen

`ui-editorial-v2-9b` es un adaptador LoRA en formato GGUF desarrollado por Coldstack que se aplica sobre el modelo base `Qwen/Qwen3.5-9B`. No es un modelo completo, sino un "cartucho" (ColdCartridge) de 64,5 MB que modifica el comportamiento del modelo base para generar interfaces HTML/CSS de una sola página, limpias y sin los vicios estilísticos típicos de los LLM. El adaptador tiene rango 16 y 304 tensores, y se distribuye bajo licencia Apache-2.0.

El problema que resuelve es muy concreto: los modelos generativos de código tienden a producir interfaces con una estética reconocible y repetitiva (lo que el autor denomina "LLM UI Smells"): degradados púrpura genéricos, badges de telemetría falsos, emojis decorativos, tarjetas anidadas, guiones largos, jerga de marketing y la monocultura "warm-oatmeal + terracotta" de la supuesta IA con buen gusto. El adaptador entrena al modelo base para eliminar ocho de estos patrones y adaptar el resultado a ocho dominios verticales distintos.

La relevancia actual radica en su enfoque de evaluación: el autor publica métricas deterministas sobre 40 prompts no vistos y 10 páginas fuera de distribución, comparando contra modelos frontera como `claude-sonnet-5-5` y `gpt-6-luna`, con recibos de evaluación firmados. El adaptador pesa 64,5 MB y funciona en cualquier entorno donde corra el modelo base, lo que lo hace muy ligero de distribuir.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16, 304 tensores) sobre transformer denso `Qwen/Qwen3.5-9B` |
| Parámetros totales | 32.243.712 (adaptador); el modelo base es de 9B |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 6144 tokens (configuración de ejemplo en `llama-server -c 6144`) |
| Tipos de cuantización | GGUF (adaptador en formato GGUF; cuantización del base a elección del usuario, p. ej. Q4_K_M) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 (`LICENSE` + `NOTICE`, `commercial_safe: true`) |
| Formato de pesos | GGUF (`ui-editorial-v2-9b.adapter.gguf`, 64.508.320 bytes) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con 304 tensores que se inyecta sobre el modelo denso `Qwen/Qwen3.5-9B` (base fijado con `base_sha256` `03b74727a860a56338e042c4420bb3f04b2fec5734175f4cb9fa853daf52b7e8`). Se distribuye como archivo GGUF independiente y se carga mediante `llama-server --lora` o la herramienta `cold-cartridge`, sin necesidad de fusionar pesos. El bundle firmado (`ui-editorial-v2-9b.cold.tar.gz`, 58.987.318 bytes) incluye verificación SHA-256 y un escaneo de seguridad estático (`cold-cartridge scan`) con resultado `CLEAN` y 0 hallazgos.

No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. El autor sí documenta el objetivo de entrenamiento: eliminar ocho "smells" de UI (monospace táctico en eyebrows, fuga de contexto de implementación, badges de telemetría pulsantes falsos, degradados púrpura/aurora genéricos, anidamiento de tarjetas, emojis decorativos, hype de marketing y guiones largos, y la monocultura "warm-oatmeal + terracotta") y adaptar la salida a ocho dominios: `enterprise_ops`, `healthcare`, `developer_tool`, `finance`, `civic_form`, `hardware_ops`, `editorial_magazine` y `consumer_utility`. La evaluación se realiza de forma determinista con `temp=0.0`, `seed=20261207` y `max_tokens=3072`.

## Capacidades

- Generación de HTML/CSS de una sola página, en crudo y sin fences de Markdown (40/40 en la evaluación primaria).
- Diseño adaptado a ocho dominios verticales distintos (operaciones empresariales, sanidad, herramientas para desarrolladores, finanzas, formularios cívicos, operaciones de hardware, revista editorial y utilidad de consumo).
- Eliminación de ocho patrones estilísticos indeseados ("anti-slop"): 39/40 prompts con los ocho smells limpios.
- Cumplimiento estático de contraste WCAG y `:focus-visible` en el 87,5% de los prompts evaluados (35/40).
- Salidas más concisas: 1.264,6 tokens de media frente a 2.635,9 del modelo base (2,1 veces más eficiente).
- Capacidad de refactorización de diseños con "slop" preexistente (16 de los 40 prompts de evaluación son de este tipo).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.
- Capacidad multilingüe limitada al inglés (`language: en`).

## Casos de uso

- Generación de prototipos de interfaz por dominio: el adaptador produce HTML/CSS de una sola página adaptado al vertical solicitado (por ejemplo, `healthcare` o `finance`), lo que permite generar maquetas coherentes con el sector sin post-procesado manual.
- Refactorización de UI generada por otros modelos: dado un HTML con "slop" (degradados púrpura, emojis, tarjetas anidadas), el adaptador lo reescribe eliminando los ocho patrones, como demuestran los 16 prompts de refactorización de la evaluación.
- Integración en pipelines de generación de componentes: al ser un LoRA de 64,5 MB, se puede cargar junto al base en `llama-server` y servir por HTTP en un puerto local, encajando en flujos de CI/CD que validen el HTML resultante con el linter `lint_ui_smells.py`.
- Generación de formularios cívicos y de operaciones: el dominio `civic_form` y `enterprise_ops` cubren interfaces funcionales con cabeceras compactas de 22 px, adecuadas para aplicaciones operativas más que para landing pages de marketing.
- Diseño editorial y de revista: el dominio `editorial_magazine` es el único donde la estética "warm-oatmeal + terracotta" está permitida, lo que permite generar maquetas editoriales con esa paleta de forma controlada.
- Despliegue en hardware de consumo: con 40,74 tok/s en una RTX 2070 Super de 8 GB, es viable generar páginas completas en local para herramientas internas de diseño o pruebas automatizadas.
- Evaluación comparativa de calidad de UI: el linter y los recibos firmados permiten usar el adaptador como referencia ("gold") en sistemas de evaluación automática de interfaces generadas.

## Benchmarks y rendimiento

Evaluación primaria sobre 40 prompts no vistos en 8 dominios (`ui-editorial-v2-8domain-40`), determinista con `temp=0.0`, `seed=20261207`, `max_tokens=3072`:

| Métrica (40 prompts, 8 dominios) | Qwen3.5-9B base | ui-editorial-v2-9b | Delta |
|---|---:|---:|---:|
| All-Pass (HTML/CSS válido + 8 smells) | 15/40 (37,5%) | 38/40 (95,0%) | +57,5 pts |
| 8 smells limpios | 30/40 (75,0%) | 39/40 (97,5%) | +22,5 pts |
| Total de smell hits (de 320 comprobaciones) | 13 (0,33/pág.) | 1 (0,03/pág.) | -92,3% |
| Gate estático WCAG + `:focus-visible` | 1/40 (2,5%) | 35/40 (87,5%) | +85,0 pts |
| Contraste WCAG estático | 40/40 (100%) | 40/40 (100%) | 0,0 pts |
| HTML limpio sin fences Markdown | 40/40 (100%) | 40/40 (100%) | 0,0 pts |
| Salidas truncadas (límite 3072 tok) | 12/40 | 0/40 | -12 |
| Tokens de finalización medios | 2.635,9 | 1.264,6 (2,1x más eficiente) | -52,0% |
| Throughput (RTX 2070 Super 8 GB) | 56,50 tok/s | 40,74 tok/s | — |

Evaluación fuera de distribución sobre 10 páginas no vistas (`ui-editorial-v2-ood-pages-10`), con Playwright Chromium en 1440x900 y 390x844:

| Modelo (10 páginas OOD) | HTML limpio | 8-smell pass (raw) | 8-smell pass (extraído) | Total smells (de 80) | WCAG Chromium en vivo | Overflow 0px | Gate hero v1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| ui-editorial-v2-9b | 10/10 | 8/10 (80%) | 8/10 (80%) | 1/80 (0,10/pág.) | 10/10 | 10/10 | 5/10 |
| claude-sonnet-5-5 | 1/10 | 0/10 (0%) | 3/10 (30%) | 9/80 (0,90/pág.) | 9/10 | 9/10 | 8/10 |
| gpt-6-luna | 7/10 | 0/10 (0%) | 0/10 (0%) | 32/80 (3,20/pág.) | 2/10 | 9/10 | 0/10 |
| stock_27b (Qwen3.8-27B base) | 0/10 | 0/10 (0%) | 0/10 (0%) | 19/80 (1,90/pág.) | 10/10 | 10/10 | 0/10 |

El autor señala que los 5 fallos en el gate hero v1 se deben a que el adaptador elige cabeceras operativas compactas de 22 px en lugar del ratio de hero de marketing ≥1,75x que exige ese gate heredado.

## Requisitos de hardware

- VRAM estimada: el adaptador añade 64,5 MB sobre el modelo base de 9B. Con cuantización Q4_K_M el conjunto cabe en torno a 6-7 GB de VRAM; con Q8 o FP16 requiere bastante más y no se especifica en la información disponible.
- GPU recomendadas: cualquier GPU donde corra `Qwen3.5-9B`; el autor cita una RTX 2070 Super de 8 GB como referencia de despliegue local.
- Cabe en GPU de consumo: sí, con cuantización Q4_K_M en GPUs de 8 GB o superiores (RTX 2070 Super, RTX 3060 Ti, RTX 4060, etc.).
- Opciones de despliegue: `llama.cpp` (`llama-server --lora`), la herramienta `cold-cartridge pull`, `cold-serve` y cualquier inferencia GPU alojada que soporte el modelo base.
- Latencia y throughput: 40,74 tok/s en RTX 2070 Super (8 GB) para el adaptador, frente a 56,50 tok/s del base; 47,84 tok/s en la evaluación OOD. Salidas más cortas (1.264,6 tokens de media frente a 2.635,9) compensan parcialmente la menor velocidad por token.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Enfoque | Licencia | Resultado OOD (8-smell raw) |
|---|---|---|---:|---|---|---:|
| ui-editorial-v2-9b | LoRA GGUF sobre Qwen3.5-9B | 9B (base) + 32,2M adaptador | 6144 | Anti-slop, 8 dominios de UI | Apache-2.0 | 8/10 (80%) |
| claude-sonnet-5-5 | Modelo frontera propietario | no disponible | no disponible | Propósito general | Propietaria | 0/10 (0%) |
| gpt-6-luna | Modelo frontera propietario | no disponible | no disponible | Propósito general | Propietaria | 0/10 (0%) |
| stock_27b (Qwen3.8-27B base) | Modelo denso | 27B | no disponible | Propósito general | no disponible | 0/10 (0%) |

La comparativa se limita a los modelos que el autor incluye en su evaluación OOD; no se dispone de datos de otros adaptadores LoRA de UI comparables en la información proporcionada.

## Limitaciones y advertencias

- El adaptador solo cubre el idioma inglés (`language: en`); no se documenta soporte para castellano ni otros idiomas.
- El contexto de ejemplo es de 6144 tokens; prompts que generen páginas muy extensas pueden exceder ese límite y requerir ajuste.
- El adaptador está especializado exclusivamente en HTML/CSS de UI; no se documentan capacidades de razonamiento general, matemáticas, tool calling ni agentes, y su uso fuera de ese dominio no está evaluado.
- El gate hero v1 heredado solo pasa 5/10 porque el adaptador prioriza cabeceras operativas compactas sobre heroes de marketing; si el caso de uso exige landing pages de marketing con hero grande, el resultado puede no encajar.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un adaptador sobre un modelo de 9B, persiste el riesgo inherente del base en contenido factual dentro del HTML generado.
- Sesgos conocidos: no documentados en la información disponible.
- La licencia Apache-2.0 permite uso comercial (`commercial_safe: true`), pero el adaptador depende del modelo base `Qwen/Qwen3.5-9B`, cuyas condiciones de licencia deben verificarse por separado.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la ficha, y fue creado el 2026-12-08; se trata de un artefacto muy reciente y poco validado por la comunidad.
- Las métricas de evaluación proceden del propio autor (recibos firmados con `coldstack-certified`); no hay validación independiente disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Coldstack/ui-editorial-v2-9b
- Homepage: https://coldstack.dev
- Release v1.3.4: https://github.com/coldstack-dev/cold-cartridges/releases/tag/v1.3.4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
