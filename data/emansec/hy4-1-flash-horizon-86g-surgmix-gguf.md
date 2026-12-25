# Emansec/Hy4.1-Flash-Horizon-86G-SurgMix-GGUF

## Resumen

Hy4.1-Flash Horizon 86G · SurgMix es una redistribución GGUF del modelo Hy4.1-flash, publicada por Emansecia Labs (usuario Emansec) el 24 de diciembre de 2026. Se deriva directamente de la cuantización Q4_K_M de AngelSlim/Hy4.1-flash-GGUF y aplica dos técnicas sin entrenamiento adicional: una recompresión selectiva de pesos orientada a reducir la huella en VRAM y una edición quirúrgica de 3.728 bytes destinada a mitigar el sobrepensamiento del modelo en modo think.

El problema que resuelve es concreto: la versión original Q4_K_M ocupa 97,77 GiB en su primer shard, lo que provoca desalojo de expertos MoE a RAM del host en GPUs de 96 GiB cuando crece el contexto. Esta variante reduce el shard 1 a 85,87 GiB manteniendo 20.992 de 20.992 expertos residentes en VRAM hasta 128K en FP16 y 256K en KV Q8, además de reducir entre un 38% y un 71% los tokens de razonamiento en tareas de tool calling y contexto largo.

Es relevante porque demuestra que es posible mejorar el rendimiento práctico de un MoE de muy gran escala con intervenciones de ingeniería sobre pesos, sin reentrenamiento, manteniendo precisión bit-exacta en atención, MLA, indexador DSA, routers y expertos compartidos. El modelo es de texto, multilingüe en inglés, chino y portugués.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (routers + expertos compartidos + expertos MoE; MLA y indexador DSA), 512 expertos por capa |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | Hasta 256K (validado a 242K con 6/6 needles); residencia en VRAM completa a 128K FP16 y 256K Q8 |
| Tipos de cuantizacion | GGUF; Q8_0 en atención, MLA, indexador DSA, routers y expertos compartidos; Q4_K en expertos MoE principales; base Q4_K_M |
| Idiomas soportados | Inglés (en), chino (zh), portugués (pt) |
| Licencia | Other (sin detalle en la información disponible) |
| Formato de pesos | GGUF (repositorio de 92,6 GB; shard 1 de 85,873 GiB y shard 2 de 59,01 GiB) |

## Arquitectura y entrenamiento

El modelo base es un MoE con 512 expertos y mecanismos de atención MLA (multi-head latent attention) y un indexador DSA. La variante Horizon 86G es el resultado de una compresión "PureDense" que mantiene bit-exactos en Q8_0 todos los tensores sensibles (atención, MLA, indexador DSA, routers y expertos compartidos) y conserva el 84,6% de los expertos MoE principales (104 de 123) bit-exactos en Q4_K, evitando doble cuantización. Según la model card, el shard 2 (Engram, 59,01 GiB) se transmite fila a fila desde NVMe/RAM y no ocupa VRAM.

La segunda intervención es una edición de 3.728 bytes guiada por una auditoría empírica de 30 pruebas sobre código, matemáticas, tool calling y contextos de 96K a 242K. Concretamente, se ajustaron 116 expertos asociados a sobrepensamiento en `blk.{12..41}.exp_probs_b.bias` (464 bytes) y se aplicó un factor de escala de 1,50x sobre `output.weight[120030]`, el token asociado a la etiqueta think (3.264 bytes). No se ejecutó ningún tipo de reentrenamiento ni RLHF adicional: todo el trabajo es cirugía de pesos posterior a la cuantización.

## Capacidades

- Generación de texto, razonamiento de múltiples pasos y modo think con control del presupuesto de tokens.
- Escritura y depuración de código en varios lenguajes, con pruebas específicas en Rust (problema Fenwick) y en evaluación de perplejidad de código (CODE PPL 1,9370).
- Razonamiento matemático, incluyendo problemas tipo AIME.
- Tool calling y function calling, con formato XML limpio en pruebas de JSON anidado.
- Flujos agénticos de horizonte largo (hasta 256K), con 6/6 needles validados a 242K.
- Multilingüe: inglés, chino y portugués, con comportamiento estable respecto a fugas de caracteres CJK.
- Modo de razonamiento ajustado por pesos para reducir tokens de la etiqueta think en contextos largos y tool calling.
- No se mencionan capacidades de visión ni de audio.

## Casos de uso

- Agentes de programación en contexto largo: con 256K de ventana y residencia total de expertos en VRAM, el modelo puede mantener repositorios enteros y sesiones multi-paso sin recargar expertos desde RAM, lo que evita los cuellos de botella por PCIe.
- Tool calling en producción: la reducción del 71% en tokens de la etiqueta think en pruebas de JSON anidado abarata las llamadas encadenadas y mejora la latencia en pipelines de automatización.
- Asistencia de código en IDE sobre GPU individual: al caber en una tarjeta de 96 GiB (Blackwell G4 / RTX PRO 6000), permite despliegues locales con análisis de código extenso sin recurrir a la nube.
- Razonamiento matemático con presupuesto de tokens acotado: en AIME, el modelo resuelve el problema en 927 tokens frente a 1.130 en la base, útil cuando se aplican límites estrictos de cómputo por pregunta.
- Atención a clientes multilingüe (en/zh/pt): la ventana de 256K permite arrastrar historial largo y documentación de producto en una sola conversación.
- Análisis de documentos extensos con síntesis: la validación de needles a 242K respalda el trabajo sobre informes técnicos, expedientes o transcripciones largas.
- Despliegue en estaciones con memoria unificada: el shard 2 se transmite desde NVMe/RAM, lo que reduce el requisito mínimo de VRAM a aproximadamente 86 GiB.
- Auditoría de sesgos de razonamiento y comparativas de cuantización: la propia model card documenta un protocolo experimental (ablaciones de compresión, tests CODE/KNOW/tool calling) reutilizable por investigadores.

## Benchmarks y rendimiento

| Métrica | Stock Q4_K_M (AngelSlim) | P1 PureDense (sin cirugía) | Horizon 86G · SurgMix | Delta |
|---|---|---|---|---|
| Huella shard 1 | 97,771 GiB | 85,873 GiB | 85,873 GiB | -11,90 GiB (-12,2%) |
| Expertos en VRAM 96 GiB @ 256K Q8 | Desalojo a RAM | 20.992/20.992 (100%) | 20.992/20.992 (100%) | Sin spill a CPU |
| CODE Top-1 Agreement | Referencia | 96,08% | 96,47% | +0,39 pp |
| CODE Perplexity | 2,1405 | 1,9516 | 1,9370 | Mínimo medido |
| KNOW Top-1 Agreement | Referencia | 95,69% | 96,47% | +0,78 pp |
| KNOW KLD (media/mediana) | Referencia | 0,0583 / 0,00053 | 0,0604 / 0,00046 | Mediana mejor |
| Tool calling T6 (tokens think) | 136t | 136t (8/8 XML limpio) | 40t (165,3 t/s) | -71% |
| AIME L6 (respuesta 50) | 1.130t (PASS) | 1.130t (PASS) | 927t (t=0,0) / 1.267t (t=0,9) | -18% (PASS en ambos) |
| Rust Fenwick R5 (límite 2.400t) | FAIL | FAIL | PASS (2.102t @ 0,0 / 2.057t @ 0,9) | Desbloqueado |
| Override de estado a 242K | Desalojo | 784t (90,3 t/s) | 487t (93,7 t/s) | -38% |
| Fugas CJK / bucles léxicos | 0 / bajo | 0 / ≤3 | 0 / ≤2 | Sin degradación |

Datos de configuración: GPU Blackwell G4 de 96 GiB, parámetros `--kv q8 --mtp`. Rendimiento declarado entre 72 y 165 tok/s en una única G4 Blackwell. No hay resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 86 GiB para el shard 1 (expertos MoE) son el mínimo funcional para residencia completa; el shard 2 (59,01 GiB) se transmite desde NVMe o RAM y no requiere VRAM.
- GPU recomendadas: NVIDIA Blackwell G4 / RTX PRO 6000 de 96 GiB, con residencia total a 128K FP16 y 256K Q8. En estaciones con memoria unificada puede ser viable si se garantizan ~86-100 GB disponibles.
- GPU de consumo: no cabe en tarjetas de consumo (RTX 4090, 24 GB) ni en configuraciones estándar sin offload masivo; no se reportan pruebas en ese escenario.
- Opciones de despliegue: la model card referencia `maya-hy4` (runtime propio, con flags `--kv q8 --mtp`). Son compatibles las herramientas GGUF habituales (llama.cpp, Ollama, vLLM en GGUF), pero no se publican configuraciones validadas para ellas en la información disponible.
- Rendimiento estimado: 72–165 tok/s en una única G4 Blackwell; 90,3–93,7 tok/s en la prueba de override a 242K; 165,3 tok/s en tool calling T6.
- Espacio en disco: repositorio de 92,6 GB; se recomienda además almacenamiento rápido (NVMe) para el streaming del shard 2.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Estado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash (AngelSlim Q4_K_M) | MoE de 512 expertos por capa (total no disponible) | Hasta 256K | Base de referencia; desaloja expertos en GPU de 96 GiB | Other | Hugging Face (AngelSlim/Hy4.1-flash-GGUF) |
| Hy4.1-Flash Horizon 86G P1 PureDense | Misma arquitectura | Hasta 256K | Sin cirugía anti-sobrepensamiento; CODE PPL 1,9516 | Other | No publicado como modelo separado en la información disponible |
| Hy4.1-Flash Horizon 86G · SurgMix (este) | Misma arquitectura | Hasta 256K | CODE PPL 1,9370, tool calling 40t, residencia 100% en VRAM | Other | Hugging Face (Emansec/Hy4.1-Flash-Horizon-86G-SurgMix-GGUF) |

No se identifican en la información proporcionada otros modelos comparables de terceros; se recomienda usar los dos registros anteriores como comparativa directa.

## Limitaciones y advertencias

- El modelo es una redistribución derivada de AngelSlim/Hy4.1-flash-GGUF; la licencia "other" no se detalla en la información disponible, por lo que debe consultarse en el repositorio base antes de uso comercial.
- La cirugía de pesos modifica el comportamiento del modelo (reduce el presupuesto de razonamiento en modo think). Aunque las métricas reportadas mejoran, usuarios con necesidad de razonamiento exhaustivo o en dominios fuera de código/matemáticas/tool calling pueden ver recortada la profundidad de análisis.
- Las pruebas son de un autor único (Emansecia Labs) con una sola GPU (Blackwell G4 de 96 GiB) y no han sido replicadas por terceros; los números son declarativos y no verificados de forma independiente.
- Dependencia de hardware: residencia total en VRAM asume 96 GiB. En GPUs con menos memoria, el shard 1 puede volver a desalojar expertos, anulando las ventajas.
- Riesgo de alucinación: no se documentan evaluaciones de hallucination rate ni de fiabilidad factual general; aplican las limitaciones típicas de un MoE Q4_K.
- Idiomas: soporte explícito en inglés, chino y portugués; el castellano no está listado como idioma evaluado, por lo que su rendimiento no está garantizado.
- El uso de etiquetas think controlado por pesos puede interactuar de forma no prevista con integraciones externas que dependan de la pasada de razonamiento.
- El shard 2 (Engram) se transmite desde NVMe/RAM: exige almacenamiento rápido y puede introducir latencia basada en I/O en contexto largo.
- No se reportan evaluaciones sobre contextos por encima de 242K pese a declarar 256K.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Emansec/Hy4.1-Flash-Horizon-86G-SurgMix-GGUF
- Modelo base: https://huggingface.co/AngelSlim/Hy4.1-flash-GGUF
- Organización del autor: https://emansecia.com
- No se han encontrado papers, blogs, repos de código ni demos adicionales en la información disponible.
