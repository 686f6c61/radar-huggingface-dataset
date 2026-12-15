# BunkerOfficial/Fern-LS3

## Resumen

Fern-LS3 es un verificador de memoria basado en un transformer con bucles ("looped transformer") y un modelo de energía, desarrollado por BunkerOfficial sobre el modelo base ByteDance/Ouro-1.4B. Se trata de un ajuste fino (warm-started desde Fern-LS2) que añade adaptadores LoRA por bucle, una capa de energía pairwise CRAM y un mecanismo de parada adaptativa ("Stop-Basin") para razonamiento temporal y multi-hop sobre conjuntos de pasajes candidatos.

Su tarea principal es la verificación de memoria: dada una pregunta y un conjunto de pasajes, selecciona el pasaje que la respalda o declina elegir uno (abstención). Forma parte del runtime local "Second-Brain" de la librería `fern-memory` y del instalador de escritorio Fern Desktop para Windows. Es relevante ahora porque propone una arquitectura de cómputo adaptativo (2,46 pasadas medias sobre 4 posibles) que reduce el coste de inferencia frente a un transformer de bucles fijo, manteniendo capacidades de abstención y resolución de conflictos temporales.

El repositorio ocupa 12,1 GB, la licencia es Apache 2.0 y el pipeline declarado es question-answering. Los idiomas soportados no están declarados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (Universal Transformer sobre Ouro-1.4B, 4 bucles, 96 capas efectivas) con capa de energía pairwise CRAM y parada adaptativa |
| Parametros totales | No disponible (modelo base Ouro-1.4B; capa CRAM 1,10 M; adaptadores LoRA 4 x rank-12; adaptadores de zona 4,2 MB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repo de 12,1 GB; el instalador indica 2,89 GB para LS3) |

## Arquitectura y entrenamiento

Fern-LS3 parte de ByteDance/Ouro-1.4B, un transformer con bucles tipo Universal Transformer de 4 iteraciones (96 capas efectivas). Sobre él se añaden adaptadores LoRA por bucle (4 x rank-12, con pesos maestros en FP32 y un ancla elástica desacoplada), entrenados bucle a bucle con 0-BPTT real y un pico de VRAM de unos 8,0 GB en una única RTX 4090. La variante LS3.3 incorpora Recurrent Latent Erasure and Recovery (RLER) mediante consistencia Slot-JEPA previa al desacoplamiento (`rler_lambda = 0.25`, `rler_slot_drop = 0.30`) y un borrado suave de estado lento entre bucles (`rler_b_drop = 0.10`), sin pesos ni sobrecoste de inferencia adicionales. El entrenamiento mezcla dominios: prosa, resolución de conflictos multi-hop y razonamiento conceptual sobre código de 48 repositorios disjuntos.

La capa `CramSlotEnergyLayer` (1,10 M de parámetros) implementa una atención temporal de 4 cabezas con relaciones `newer`, `older` y `same`, una puerta de acoplamiento no negativa (`cram_alpha = 0.331`), acoplamientos semánticos pairwise y de supersesión, y abstención condicionada por saltos aprendida de forma nativa (`unk_bias = 0.0`, `hop_none_bias = [+0.063, +0.017, +0.151, +0.144]`). El contraste de residuo lento con compuerta de convergencia usa energía libre NLL invariante a desplazamiento (`-log_softmax`) con `delta_sq` enmascarado. La parada adaptativa multi-señal (`halt_thresh = 0.45`) combina convergencia monotónica del mismo ganador desde el bucle 2, estabilidad de `need_next` con zona muerta, estabilidad de `span` y una guarda temprana de `NONE`, con un 0,0 % de errores de parada prematura en `eval_2hop_180` y un ECE de 0,0347. Además, se incluyen adaptadores de zona intercambiables en caliente de 4,2 MB (L0 a L4) que ajustan solo la cabeza de energía CRAM con un intercambio en RAM de menos de 2 ms.

## Capacidades

- Verificación de memoria: selección del pasaje de soporte o abstención explícita (`NONE`) ante evidencia insuficiente.
- Razonamiento temporal y multi-hop: atención con relaciones `newer`, `older` y `same` para resolver conflictos de fechas y supersesión de información.
- Cómputo adaptativo: parada temprana por bucle (media de 2,46 pasadas sobre 4), con reducción de coste de inferencia.
- Abstención calibrada: `Strict Abstention UNK` del 83,3 % (15/19 comprobaciones Gate-4) y ECE de 0,0347.
- Integración con agentes de código mediante MCP: conexión a Claude Code, Cursor, Codex, Antigravity y OpenCode a través de `fern-memory`.
- Grafo de energía multi-proyecto: adaptadores de zona por espacio de trabajo con prototipos laterales y anotaciones contrastivas.
- Generación de texto y question-answering (pipeline declarado en Hugging Face).
- No se declaran capacidades de visión, audio ni tool calling nativo más allá de la integración MCP descrita.

## Casos de uso

- Atención al cliente con memoria a largo plazo: el modelo puede verificar qué pasaje de un histórico de conversaciones respalda una respuesta y abstenerse cuando la evidencia es ambigua, gracias a la abstención condicionada por saltos.
- Razonamiento temporal sobre registros financieros: en el caso de demostración de Aster Farms, traza un anticipo a proveedor de 20.000 USD pagado en mayo y comprueba cuándo vencía la factura pendiente, usando las relaciones `newer`/`older` de la capa CRAM.
- Análisis de producto y analítica de usuarios: compara tasas de finalización en móvil con notas de versión y tickets de soporte para explicar por qué cayeron las finalizaciones cuando aumentaron los registros.
- Investigación con evidencia contradictoria: contrasta un aumento del 2 % en rendimiento de albahaca frente a un 50 % más de consumo de iluminación, resolviendo conflictos entre fuentes.
- Memoria de código para agentes de programación: el modelo se integra vía MCP en Claude Code, Cursor o Codex para dar memoria local de largo plazo entre sesiones, con un grafo de energía construido con `fern graph build`.
- Razonamiento sobre código de múltiples repositorios: entrenado sobre 48 repositorios disjuntos, puede seleccionar el fragmento de código relevante en consultas conceptuales libres.
- Exploración de grafos de conocimiento: Fern Desktop conecta pasajes relacionados en una línea temporal y permite explorar el grafo y hacer preguntas de seguimiento con citas.
- Servicio local de verificación de memoria: el daemon mantiene Fern-LS3 caliente en VRAM con latencias de consulta de 160 a 260 ms.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Adaptive MAB-CR Multi-Hop | 60,0 % |
| 41k Probe | 126/144 |
| Strict Abstention UNK | 83,3 % (15/19 Gate-4) |
| Errores de parada prematura en `eval_2hop_180` | 0,0 % |
| ECE | 0,0347 |
| Pasadas medias de Ouro-1.4B | 2,46 / 4,00 (1,63x más rápido) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM de entrenamiento: unos 8,0 GB de pico en una única RTX 4090 (0-BPTT).
- Tamaño de los archivos del modelo: 3,03 GB en total, de los cuales 2,89 GB corresponden a LS3, según el instalador de escritorio.
- Cabe en GPU de consumo: sí, el entrenamiento se documenta en RTX 4090; no se especifican requisitos de inferencia por cuantización.
- El instalador de Fern Desktop (177 MB) funciona en CPU y en GPU NVIDIA compatibles; el runtime de GPU puede añadir varios gigabytes.
- Opciones de despliegue: `fern-memory` (CLI, MCP y `fern tui`), `fern daemon start` para mantener el modelo en VRAM, y uso directo desde Python.
- Latencia: 160 a 260 ms por consulta con el daemon en marcha.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Fern-LS3 | No disponible (base 1.4B) | No disponible | Verificador de memoria con bucles y abstención | Apache 2.0 |
| ByteDance/Ouro-1.4B | 1.4B | No disponible | Looped transformer base | No disponible |
| BunkerOfficial/Fern-LS2 | No disponible | No disponible | Versión previa del verificador | No disponible |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- No se declaran los idiomas soportados; el entrenamiento descrito se centra en prosa y código en inglés, por lo que el rendimiento en castellano no está verificado.
- La longitud de contexto no está especificada, lo que impide dimensionar casos de uso con documentos largos.
- Riesgo de alucinación: mitigado parcialmente por la abstención nativa, pero no cuantificado en dominios fuera de los evaluados (`eval_2hop_180`, `41k Probe`).
- El modelo está diseñado como verificador sobre pasajes candidatos, no como generador general; su uso fuera de ese patrón no está validado.
- La librería `fern-memory` es específica del ecosistema Fern; la integración con otros frameworks (vLLM, TGI, llama.cpp) no está documentada.
- El instalador de escritorio es un beta público para Windows x64 y los proveedores de chat alojados reciben los prompts y el contexto enviado.
- Los datos de benchmarks son internos del autor y no comparables con suites estándar.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Ouro-1.4B.

## Enlaces

- Hugging Face: https://huggingface.co/BunkerOfficial/Fern-LS3
- Modelo base: https://huggingface.co/ByteDance/Ouro-1.4B
- Versión previa: https://huggingface.co/BunkerOfficial/Fern-LS2
- Paquete PyPI: https://pypi.org/project/fern-memory/
- Web del proyecto: https://www.coelfern.com
- Demo Aster Farms: https://coelfern.com/#demo
- Instalador Windows: https://github.com/TimothyBunker/fern-releases/releases/download/v0.2.0-beta.11/Fern-Setup-0.2.0-beta.11.exe
- Notas de versión: https://github.com/TimothyBunker/fern-releases/releases/tag/v0.2.0-beta.11
- Issues: https://github.com/TimothyBunker/fern-releases/issues/new/choose
