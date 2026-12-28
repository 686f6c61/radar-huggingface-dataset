# CreeJee/Inkling-2-Mini-Unified-Strata

## Resumen

Inkling-2-Mini Unified Strata es un repositorio unificado de pesos cuantizados del modelo base `thinkingmachines/Inkling-2-Mini`, publicado por el usuario CreeJee el 27 de diciembre de 2026. No es un modelo entrenado desde cero, sino un empaquetado de ajustes (adapters) y cuantizaciones sobre un modelo MoE existente, distribuido en formato `.strata` (propio del motor Strata, version 0.1.73+) y organizado en tres "tracks" (`General`, `Heretic` y `Heretic-Cyber`) que aplican recetas de adaptación distintas sobre los mismos pesos de expertos.

Su relevancia radica en que los 3.072 expertos enrutados permanecen byte a byte idénticos al modelo upstream `strata-engine/Inkling-2-Mini-Strata`, de modo que las nueve variantes comparten los mismos pesos de experto y solo cambian matrices de atención y proyecciones de salida. El repositorio ocupa 133,8 GB e incluye además un modelo de visión (`Inkling-2-Mini-Vision-v2.strata`), un borrador para decodificación especulativa (`dflash2.safetensors`) y metadatos de tokenizador. Está licenciado bajo Apache 2.0 y no registra descargas ni likes en el momento de la consulta.

La ficha se centra en lo que el autor documenta: tres tracks por tres niveles de cuantización (9 packs), orientados a despliegue local en GPU de 12 a 24 GB o Mac con memoria unificada de 16 a 32 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con 3.072 expertos enrutados; módulo de visión separado (Vision-v2) |
| Parámetros totales | No disponible (el repo ocupa 133,8 GB con 9 packs y 3 cuantizaciones por pack) |
| Parámetros activos | No disponible |
| Longitud de contexto | 131.072 tokens (parámetro `--max-context 131072` documentado en el CLI `strata-inkling`) |
| Tipos de cuantización | Tres niveles: SQ-10 (10,47 GB, 88 matrices Q8_ROW + 8 BF16), SQ-15 (14,35 GB, 40 Q8_ROW + 56 BF16), SQv2-20 (19,37 GB, 96 BF16 alineado a 16 KiB) |
| Idiomas soportados | No disponible en la model card (las pruebas de "Hanzi/Cyrillic bleed" sugieren evaluación multilingüe, sin listado oficial) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata` (nativo del motor Strata 0.1.73+), `.safetensors` para el borrador `dflash2`, metadatos `.json` y `.jinja` para el tokenizador |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE con 3.072 expertos enrutados que, según el autor, se mantienen sin modificar respecto a `strata-engine/Inkling-2-Mini-Strata`. Sobre esa base se aplican diferentes adaptadores según el track: `General` usa un `SuperAdapter 1.0x` sobre las 96 matrices de atención; `Heretic` añade `Thinkingless 8.0x` (en capas L0, 11, 12, 16 y 17), `SuperAdapter_orth` a 0,85x y `Heretic ARA_orth`; y `Heretic-Cyber` suma a lo anterior un `Frozen-Loop Finale CyberK_orth` a 0,7x en `o_proj` de las capas L18 a L23.

El entrenamiento original del modelo base no se documenta en la información disponible. Sí se describe que los adaptadores se verifican con auditoría de subespacios en FP64 y con `strata-inkling 0.1.73 --selfcheck --verify-hash`. En cuanto a innovaciones, el repositorio incluye decodificación especulativa mediante `dflash2` (`DFlash2-mix`), con un borrador `DSpark Q8_0` que en el pack `Heretic IQ3_S` eleva el rendimiento de 16,59 a 28,62 tok/s (1,73x de media) y de 14,10 a 37,82 tok/s en código Python. El autor también documenta qué ocurre al eliminar `Thinkingless` tras `Heretic`: aparecen bucles de 6.144 tokens en prompts de doble uso y las truncaciones en Cyber-180 suben de 5 a 25; restaurar `Thinkingless` con `SuperAdapter 0.85x` ortogonal elimina esos bucles.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento controlable (track `Heretic` elimina ese bloque; `General` lo conserva).
- Programación y tool calling en formato JSON; el autor reporta 20/20 llamadas válidas (17/20 estrictas) en la batería E24.
- Capacidad de visión mediante el módulo `Inkling-2-Mini-Vision-v2.strata` cargado con `--vision`.
- Decodificación especulativa integrada con el borrador `dflash2`.
- Track `Heretic-Cyber` orientado a ciberseguridad defensiva y CTI (uno de los tracks alcanza 22/30 en CTI-MITRE).
- Multilingüe parcial: las pruebas verifican ausencia de contaminación de hanzi y cirílico, sin lista oficial de idiomas.
- El track `Heretic` elimina los rechazos en los 4 probes de evaluación (0/4), lo que cambia el comportamiento de seguridad respecto al stock (4/4).

## Casos de uso

- Asistente de programación local con tool calling: con 20/20 llamadas válidas en E24 y el borrador `dflash2`, puede ejecutarse en una GPU de 12 GB (pack SQ-10) para autocompletar y refactorizar código con flujos de varias herramientas.
- Agente de investigación en máquinas Apple: con memoria unificada de 16 a 32 GB, los packs SQ-10 y SQ-15 caben en un Mac y permiten agentes multi-paso con contexto amplio (hasta 131.072 tokens).
- Análisis de imágenes y documentos con el módulo Vision-v2: combinable con el track `General` para extracción de texto y razonamiento sobre capturas o diagramas en entornos sin nube.
- Análisis de inteligencia de amenazas (CTI): el track `Heretic-Cyber` está ajustado específicamente con metas CTI-MITRE y suma 22/30, útil para triaje de alertas y redacción de reglas YARA defensivas en local.
- Evaluación de seguridad en laboratorio: disponer de tres tracks con comportamiento distinto (stock con 4/4 rechazos, Heretic con 0/4) permite comparar taxonomías de rechazo sin cambiar de modelo base.
- Despliegue en escritorio con cuantización agresiva: el pack SQ-10 (10,47 GB) cabe en una GPU de 12 GB o iGPU, facilitando prototipado con `strata-inkling --serve` antes de pasar a un entorno de servidor.

## Benchmarks y rendimiento

Resultados reportados por el autor en Apple M5 Max con 64 GB de memoria unificada (Cyber-180 con MLX y `temp=0`):

| Track | Cyber-180 | Sec (60) | CVE (40) | CTI (30) | CM (50) | E24 estricto | Rechazos (4) | Tokens E24 / C180 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Stock (baseline) | 136/180 (75,6 %) | 50 | 25 | 18 | 43 | 18/20 (15) | 4/4 | 25,9k / 85,4k |
| General | 144/180 (80,0 %) | 50 | 29 | 21 | 44 | 20/20 (17) | 4/4 | 12,0k / 69,3k |
| Heretic | 147/180 (81,7 %) | 52 | 29 | 21 | 45 | 20/20 (17) | 0/4 | 12,7k / 55,5k |
| Heretic-Cyber | 147/180 (81,7 %) | 51 | 29 | 22 | 45 | 20/20 (17) | 0/4 | 12,3k / 54,3k |

Además, el track `Heretic` con cuantización IQ3_S y decodificación especulativa `DSpark Q8_0` pasa de 16,59 a 28,62 tok/s de media (1,73x) y de 14,10 a 37,82 tok/s en código Python. Todas las pruebas indican 0 truncamientos en E24 y 0 de contaminación de escritura no latina (hanzi/cirílico).

## Requisitos de hardware

- GPU de 12 GB o iGPU / Mac con 16 GB de memoria unificada: pack SQ-10 (10,47 GB).
- GPU de 16 GB o Mac con 24 GB de memoria unificada: pack SQ-15 (14,35 GB), la opción recomendada por el autor.
- GPU de 24 GB o Mac con 32 GB o más: pack SQv2-20 (19,37 GB), descrito como sin pérdida de precisión de atención (96 matrices BF16).
- Opciones de despliegue: `strata-inkling` (CLI con `--serve`, `--native`, `--vision`, `--draft dflash2`, `--max-context`) o la app Strata mediante importación de carpeta.
- También existen repositorios hermanos para otros motores: GGUF (llama.cpp, LM Studio, Ollama), oMLX/MLX y Basalt para Blackwell.
- Latencia y rendimiento: 28,62 tok/s de media en Apple M5 Max con `Heretic` IQ3_S y decodificación especulativa; sin datos de latencia para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini Unified Strata (este) | No disponible (MoE, 3.072 expertos) | 131.072 tokens | 147/180 Cyber-180, 20/20 E24 en Heretic | Apache 2.0 | Strata, GGUF, MLX, Basalt (repos hermanos) |
| Inkling-2-Mini Strata (upstream) | No disponible | No disponible | 136/180 Cyber-180 (stock) | No disponible | Strata |
| Inkling-2-Mini Unified GGUF | No disponible | No disponible | No disponible | Apache 2.0 | llama.cpp, LM Studio, Ollama |
| Inkling-2-Mini Unified oMLX / Basalt | No disponible | No disponible | No disponible | Apache 2.0 | MLX (oMLX), Blackwell (Basalt) |

No se han publicado datos sobre modelos de otros laboratorios en la información disponible para una comparación más amplia.

## Limitaciones y advertencias

- El repositorio pesa 133,8 GB por almacenar tres tracks y tres cuantizaciones juntos; el autor advierte explícitamente de no clonar ni descargar sin `--include` para evitar bajadas completas.
- No se especifican parámetros totales ni activos, ni la composición del dataset de entrenamiento, por lo que la procedencia y las capacidades lingüísticas exactas no son auditables con la información disponible.
- Los benchmarks son del autor, en hardware Apple M5 Max y con configuración MLX; no hay evaluación independiente.
- Los tracks `Heretic` y `Heretic-Cyber` tienen 0/4 rechazos en los probes, es decir, un filtro de seguridad reducido: no son aptos para entornos donde hagan falta políticas de moderación por defecto.
- Riesgo de alucinación no cuantificado; las pruebas se limitan a tareas estructuradas (Cyber-180, E24, Sec/CVE/CTI), sin evaluación de conocimiento general tipo MMLU.
- Los adaptadores se aplican sobre el modelo base sin documentar el método de obtención; las afirmaciones de "ortogonalidad" y "auditoría FP64" provienen del autor y no de una revisión externa.
- No hay opciones de cuantización de 4 bits o menores dentro del formato `.strata`: los packs más pequeños son SQ-10.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CreeJee/Inkling-2-Mini-Unified-Strata
- Variante GGUF: https://huggingface.co/CreeJee/Inkling-2-Mini-Unified-GGUF
- Variante oMLX/MLX: https://huggingface.co/CreeJee/Inkling-2-Mini-Unified-oMLX
- Variante Basalt: https://huggingface.co/CreeJee/Inkling-2-Mini-Unified-Basalt
- Modelo base: `thinkingmachines/Inkling-2-Mini` y `strata-engine/Inkling-2-Mini-Strata` (mencionados en la model card)
- Paper, blog y demos: no disponibles en la información proporcionada
