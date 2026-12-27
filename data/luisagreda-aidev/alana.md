# luisagreda-aidev/alana

## Resumen

ALANA (v0.1 a v1.0) es una arquitectura cognitiva "weightless" (sin pesos neuronales entrenados por descenso de gradiente) escrita en Rust y compilada a WebAssembly, desarrollada por Luis Eduardo Agreda Gonzalez (investigador independiente, Caracas, Venezuela). Ejecuta modelado lingüístico, razonamiento sobre estado del mundo mutable, síntesis de microprogramas y verificación anti-alucinación con 0 operaciones en coma flotante (0 FLOPs) y complejidad O(1) por turno. No es un transformer: se basa en circuitos discretos, hashing perfecto mínimo (MPH), leave-one-block-out y un planificador enciclopédico sobre shards de documentos.

El repositorio distribuye un modelo de lenguaje byte-level congelado en español (`alana_es_demo.alana`, 38,02 MB), un binario WASM de 242,3 KB, un shard enciclopédico en español (`kb.alana11`, 1,24 MB, 212 documentos) y 93 teoremas Lean 4.36.0 autocontenidos. Su relevancia actual reside en la propuesta de un paradigma alternativo a los LLM para tareas acotadas: latencia sub-milisegundo, huella de RAM mínima y garantías formales de no fabricación.

La versión "Path B" (v1.0) es un sistema híbrido que orquesta ALANA con Qwen2.5-0.5B como verificador, reduciendo el contexto necesario en un factor de 482,5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Circuitos discretos sin pesos (0 FLOPs), byte-level, con hashing perfecto mínimo, leave-one-block-out y shards enciclopédicos; hibridada con verificador neuronal en Path B |
| Parametros totales | No aplica (modelo sin pesos; el paquete principal ocupa 38,02 MB y el binario 242,3 KB) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (complejidad O(1) por turno, pero no se declara ventana de contexto) |
| Tipos de cuantizacion | No aplica (aritmética entera; sin cuantización) |
| Idiomas soportados | es, en, de, ru, ja |
| Licencia | MIT |
| Formato de pesos | Paquete propio `.alana` (38,02 MB), shard `kb.alana11` (1,24 MB) y binario WASM (`wasm32-unknown-unknown`) |

## Arquitectura y entrenamiento

ALANA no se entrena mediante gradientes. Construye circuitos lingüísticos y de razonamiento a partir de bloques discretos que se evalúan mediante hashing perfecto mínimo y mecanismos de leave-one-block-out (LOBO), con una fase de generación en enteros puros (muestreo ancestral entero) sin operaciones en coma flotante. El componente v0.4 es un clasificador "glass-box" y la v0.11 incorpora un planificador enciclopédico con `MAX_POSTINGS=64` y carga en frío declarada de 9,8 ms sobre 1,84 MB de RAM. La v1.0, denominada Hybrid Cognitive OS, usa ALANA como órgano de síntesis y estado del mundo y delega la verificación en Qwen2.5-0.5B, lo que, según el autor, reduce el contexto en 482,5× y aumenta la velocidad en 59,7×.

La verificación está avalada por 93 teoremas autocontenidos en Lean 4.36.0 (sin Mathlib ni `sorryAx`) y 10 manifiestos de bloqueo SHA-256 (139/139 archivos, 0 deriva). El autor afirma que los controles negativos fueron rechazados 30/30. Esta garantía formal cubre las propiedades probadas de los circuitos (por ejemplo, el copy-gate), pero no equivale a validación externa del sistema completo.

## Capacidades

- Generación de texto byte-level en español (modelo congelado 0.6.1) y evaluación BPB en vivo.
- Clasificación glass-box (ALANA 0.4) y re-evaluación de OOV con "epistemic frame gate".
- Razonamiento mutable sobre estado del mundo ("world-state synthesis") y simulación 2-pasos tipo What-If / contra-factual.
- Síntesis autónoma de microprogramas: hasta 6 micro-ops, con descubrimiento de verbos (34/34) y etiquetas de operación ocultas.
- Planificación enciclopédica en español sobre shards (212 documentos reales de Wikipedia/guías) con respuestas y abstención ante preguntas trampa.
- Mitigación de alucinación: 0/1.200 fabricaciones declaradas en modo 0-turn y 57/398 corrupciones neuronales detectadas sin fugas en el verificador.
- Tool calling / function calling: no disponible.
- Capacidades agentes: parcialmente (micro-op synthesis y simulación 2-pasos), no agente general.
- Multilingüe: etiquetado en es, en, de, ru, ja; los artefactos reales (modelo, shard) son en español.
- Modo thinking, visión, audio: no disponibles.

## Casos de uso

- Responder preguntas frecuentes de un dominio cerrado en producción: cargar `kb.alana11` (1,24 MB) y el modelo congelado para responder con abstención controlada cuando la pregunta cae fuera del shard, sin invocar un LLM y con latencia en milisegundos.
- Anti-alucinación en asistentes de atención al cliente: usar el "epistemic frame gate" como capa previa que devuelve preguntas aclaratorias (7/1.200 en los datos del autor) en lugar de inventar respuestas fuera de dominio.
- Verificación de salidas de un LLM pequeño (Qwen2.5-0.5B) en pipelines de generación: el verificador ALANA detectó 57/398 corrupciones neuronales sin fugas y redujo el contexto en 482,5×.
- Demos y aplicaciones cliente en navegador: distribuir `alana06.wasm` (242,3 KB) como componente WASM sin dependencias para evaluación BPB o muestreo ancestral enteramente en el navegador.
- Análisis de estado del mundo en escenarios hipotéticos ("What-If"): usar la simulación de 2 pasos para comparar los efectos de acciones alternativas sobre un estado mutable (200/200 en el benchmark del autor).
- Compresión y despliegue en entornos embebidos: los shards MPH-4B+IG ocuparon 14,28 MB para español (5,83×) y ~19 MB de RAM caliente con |ΔBPB| = 0, adecuados para dispositivos sin GPU.
- Investigación en verificación formal aplicada a sistemas de IA: usar los 93 teoremas Lean 4 como esqueleto para demostrar propiedades (copy-gate, control negativo) sobre circuitos discretos.

## Benchmarks y rendimiento

Resultados reportados por el autor en un solo portátil con CPU y sin GPU:

| Benchmark / capacidad | ALANA | Control | Margen |
|---|---|---|---|
| LM cross-script y 100 MB (v0.6.1, 0 FLOPs) | 1,5563 BPB en text8 100M · 1,1583 BPB en Python stdlib | KN-6 (8/8) y PAQ online `f64` (7/8, p=1,000) | Transición LOBO −1,63 BPB a B=2 |
| Compresión entera pura (v0.9b, MPH-4B+IG) | 14,28 MB español (5,83×) · 146,63 MB text8 (5,82×) | SubwordGPT 4,39M (16,8 MiB) | 4,56 B/entrada, 100% ocupación |
| OOV Epistemic Frame Gate (v0.9a) | 598/600 (99,67%) Test-600 · 200/200 (100%) OOV Stress | 0/1.200 (0,00%) alucinaciones en modo 0-turn | 7 preguntas aclaratorias / 1.200 historias |
| 6-Micro-Op Synthesis y simulación 2 pasos (v0.10) | 356/400 (89,0% FreeText, 100% Oracle) · 200/200 (100%) What-If | ALANA 0.8 con ops fijas (30,0%, +59,0 pp, p=1,000) | 34/34 verbos descubiertos |
| Planificador enciclopédico Path A (v0.11) | 60/60 explicaciones (0,46 ms) · 29/30 (96,7%) abstención en trampas | Qwen2.5-0.5B fabricó 80% trampas (6.796 ms) | 173.372× más rápido, 0 fabricaciones |
| Hybrid Cognitive OS Path B (v1.0, ALANA + Qwen) | 48/48 Astra-48 · 114/120 (95,0%) Test-120 · 38/40 (95,0%) 0.10 | Qwen2.5-0.5B solo: 52,1% / 29,2% / 22,5% y 0/30 `<NONE>` | 482,5× compresión, 59,7× más rápido |

Los resultados comparan contra KN-6, PAQ online y Qwen2.5-0.5B; no hay evaluaciones estándar (MMLU, HumanEval, GSM8K) reportadas en la información disponible.

## Requisitos de hardware

- VRAM: 0 GB (modelo sin pesos; el paquete principal son 38,02 MB en disco).
- RAM: ~19 MB de estado caliente para el shard MPH-4B+IG y 1,84 MB declarados para `kb.alana11`.
- GPU recomendadas: ninguna; los experimentos del autor se ejecutaron en un portátil con CPU.
- Cabe en cualquier GPU de consumo y en CPU sin GPU dedicada (incluso en navegador vía WASM).
- Opciones de despliegue: binario WASM (`wasm32-unknown-unknown`), Rust nativo; no hay integración con vLLM, llama.cpp, Ollama ni TGI (no aplica).
- Latencia: 0,46 ms por respuesta en Path A y 9,8 ms de carga en frío del shard (según el autor); 172.372× más rápido que Qwen2.5-0.5B en el benchmark de planificación enciclopédica.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ALANA (este) | Sin pesos (38 MB en disco) | No disponible | 1,5563 BPB text8; 99,67% en Test-600; 95,0% en Path B con Qwen | MIT | HF + GitHub + WASM |
| Qwen2.5-0.5B | 0,5B | No disponible | 52,1% / 29,2% / 22,5% en Astra-48/Test-120/0.10; 80% fabricaciones trampa | Apache 2.0 (según repositorio Qwen) | HF, ampliamente disponible |
| SubwordGPT 4,39M | 4,39M | No disponible | 16,8 MiB (compresión) | No disponible en la información | No disponible en la información |
| KN-6 (baseline de compresión) | No aplica | No aplica | 8/8 en comparativa de ALANA | No disponible | Implementación de referencia |

## Limitaciones y advertencias

- Sesgos: el modelo se entrena con circuitos discretos y shards curados (212 documentos en `kb.alana11`); la cobertura temática es estrecha y puede sesgar las respuestas hacia el dominio incluido.
- Alucinación: el autor declara 0/1.200 fabricaciones en modo 0-turn; fuera de ese modo (Path B con Qwen) se detectaron 57/398 corrupciones, por lo que la garantía no es total.
- Idioma: los artefactos publicados (modelo y shard) están en español; el multilingüe está etiquetado pero no hay evaluación publicada en en, de, ru o ja.
- Licencia: MIT permite uso comercial, pero 93 teoremas Lean 4 y los manifiestos SHA-256 se ofrecen "tal cual" y el autor es investigador independiente sin revisión por pares en la información disponible.
- Contexto: no se declara ventana de contexto ni gestiona conversaciones largas generales; la complejidad O(1) por turno no equivale a memoria ilimitada.
- Benchmarks: los resultados son auto-reportados con 10 manifiestos SHA-256 del autor; no hay evaluaciones estándar (MMLU, HumanEval, GSM8K) ni comparación con transformers de referencia.
- Madurez: 0 descargas y 0 likes en HF; creado el 24 de diciembre de 2026. No hay soporte de tool calling, agentes generales, visión ni audio; no es un sustituto de un LLM de propósito general.

## Enlaces

- Hugging Face: https://huggingface.co/luisagreda-aidev/alana
- Demo WASM en Spaces: https://huggingface.co/spaces/luisagreda-aidev/alana-demo
- Código fuente y teoremas Lean 4: https://github.com/luisagreda-aidev/alana
- Preprint en Zenodo (DOI): https://doi.org/10.5281/zenodo.25588514
- Preprint en inglés: `alana_paper_en.pdf` (19 pp.)
- Preprint en español: `alana_paper_es.pdf` (16 pp.)
- ORCID del autor: https://orcid.org/0009-0005-0761-9337
