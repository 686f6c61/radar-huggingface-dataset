# BunkerOfficial/Fern-LS3

## Resumen

Fern-LS3 es un verificador de memoria basado en un transformer con bucles (looped transformer) construido sobre ByteDance/Ouro-1.4B, un modelo base de 1.400 millones de parametros con arquitectura Universal Transformer de 4 iteraciones recurrentes (96 capas efectivas). Lo desarrolla BunkerOfficial como componente central del runtime de memoria local `fern-memory`, orientado a dar memoria a largo plazo a agentes de codigo (Claude Code, Cursor, Codex y similares) sin depender de servicios en la nube.

El modelo no es un generador de texto al uso: su funcion es puntuar y verificar candidatos de memoria frente a una consulta, resolviendo conflictos temporales y de supersesion (que dato es mas reciente, cual sustituye a cual) mediante una cabeza de energia por pares (CRAM Pairwise Slot Energy) de 1,10 millones de parametros con atencion a relaciones temporales. Incorpora tecnicas de computacion adaptativa: parada temprana Stop-Basin que reduce el numero medio de pasadas por el modelo de 4 a aproximadamente 2,27, y adaptadores de zona de 4,2 MB intercambiables en caliente para especializar el verificador por proyecto.

Es relevante porque aborda un problema practico poco cubierto: la verificacion de memoria multi-salto y temporal en asistentes de codigo locales, con entrenamiento sin retropropagacion a traves del tiempo (0-BPTT) que cabe en una unica RTX 4090 (unos 8 GB de VRAM en pico). La licencia Apache 2.0 y el formato de pesos estandar facilitan su integracion, aunque el ecosistema de herramientas asociado (`fern-memory`) es propio y poco extendido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (Universal Transformer), base Ouro-1.4B con 4 iteraciones recurrentes (96 capas efectivas); verificador con cabeza CRAM de energia por pares |
| Parametros totales | 1,4 mil millones (modelo base); cabeza CRAM adicional de 1,10 millones; adaptadores LoRA por bucle de rango 12 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 12,1 GB; la libreria declarada es `fern-memory`) |

## Arquitectura y entrenamiento

El modelo parte de Ouro-1.4B, un transformer con bucles que reutiliza el mismo bloque de parametros en 4 iteraciones (loops), lo que da 96 capas efectivas con un coste de parametros de 1,4 mil millones. Sobre esa base, Fern-LS3 anade LoRA por bucle (4 adaptadores de rango 12, con pesos maestros en FP32 y ancla elastica desacoplada), entrenados bucle a bucle con 0-BPTT real (sin retropropagacion a traves de las iteraciones), con un pico de unos 8,0 GB de VRAM en una RTX 4090. La version LS3.3 incorpora Recurrent Latent Erasure and Recovery (RLER) mediante consistencia Slot-JEPA antes del detachment (`rler_lambda = 0.25`, `rler_slot_drop = 0.30`) y borrado leve del estado lento entre bucles (`rler_b_drop = 0.10`), sin pesos ni coste de inferencia adicionales.

La cabeza de verificacion es una capa de energia por pares (`CramSlotEnergyLayer`, 1,10 M de parametros) con atencion a relaciones temporales de 4 cabezas (mas reciente, mas antiguo, igual), puerta de acoplamiento no negativa (`cram_alpha = 0.331`), acoplamientos semanticos por pares y de supersesion, y abstencion condicionada por salto aprendida de forma nativa (`unk_bias = 0.0`, `hop_none_bias = [+0.063, +0.017, +0.151, +0.144]`). El entrenamiento combina contraste de residuo lento con puerta de convergencia usando energia libre NLL invariante a desplazamiento (`-log_softmax`), y datos mixtos multi-dominio: prosa, resolucion de conflictos multi-salto y razonamiento conceptual libre sobre 48 repositorios de codigo disjuntos. La parada adaptativa Stop-Basin (`halt_thresh = 0.45`) reduce las pasadas medias a 2,27 sobre 4, con 0,0 % de error por parada prematura y ECE de 0,0347.

## Capacidades

- Verificacion de candidatos de memoria: puntua textos candidatos frente a una consulta, con posiciones y tamano de archivo, devolviendo puntuaciones de relevancia.
- Razonamiento temporal: distingue relaciones de tipo mas reciente, mas antiguo e igual entre candidatos, y resuelve supersesion de datos.
- Razonamiento multi-salto: maneja consultas que requieren encadenar dos o mas piezas de informacion.
- Abstencion aprendida: puede declarar que la informacion no esta disponible (recall de UNK) en lugar de forzar una respuesta.
- Computacion adaptativa: parada temprana por convergencia que reduce el coste medio de inferencia (1,76x mas rapido que usar los 4 bucles fijos).
- Adaptadores de zona intercambiables en caliente: especializacion por proyecto mediante adaptadores de 4,2 MB con intercambio en RAM en menos de 2 ms.
- Integracion como herramienta: se expone via MCP y CLI (`fern-memory`), y mediante API directa en Python (`load_fern_ls3_verifier`, `score_candidates`, `adapt_workspace`).
- Generacion de texto libre: no es su funcion principal; hereda las capacidades del modelo base Ouro-1.4B pero no se documentan en la model card.

## Casos de uso

- Memoria a largo plazo para agentes de codigo: integrado via MCP en Claude Code, Cursor, Codex u OpenCode, el verificador decide que fragmentos de memoria recuperar en cada turno, manteniendo contexto persistente entre sesiones sin enviar datos a la nube.
- Resolucion de conflictos en documentacion viva: cuando dos notas o registros se contradicen (por ejemplo, una migracion de base de datos en Q1 y otra en Q3), el modelo puntua cual es vigente usando sus relaciones temporales y de supersesion.
- Busqueda multi-salto en bases de conocimiento: consultas que requieren combinar informacion de varios documentos o repositorios se resuelven con la atencion multi-salto y la abstencion condicionada por salto.
- Organizacion de un grafo de energia multi-proyecto: los adaptadores de zona de 4,2 MB permiten especializar el verificador por repositorio y construir un grafo de prototipos con intercambio en caliente en menos de 2 ms.
- Anotacion contrastiva automatica: el comando `fern annotate` escribe metadatos de sidecar contrastivos para separar grupos de boilerplate que colisionan, sin modificar los repositorios fuente.
- Deteccion de confusiones y mantenimiento del grafo: `fern confusions` aisla pares de baja separacion y `fern evolve --auto-annotate` autorrepara mesetas usando un modelo local (Ollama/llama.cpp) o derivando a un agente.
- Evaluacion offline de recuperacion: la API directa en Python permite medir la calidad de un pipeline de recuperacion (RAG) sustituyendo el re-ranker por este verificador.

## Benchmarks y rendimiento

Resultados publicados en la model card (suites de verificacion sin filtracion, version LS3.3 con RLER y `unk_bias = 0.0`):

| Suite | Fern-LS2 | LS3.3 Fixed-4 | LS3.3 Stop-Basin adaptativo |
|---|---:|---:|---:|
| eval_2hop_180 (6 categorias reales) | 76,11 % | 95,00 % (AbsAUC 99,27 %) | 95,00 % (2,16 bucles, ECE 0,0347, 0,0 % parada prematura) |
| 41k Probe Main (48 pares 2-hop) | 37/48 | 38/48 | 38/48 |
| 41k Probe Sum (144) | 124/144 | 127/144 (38/46/43) | 123/144 (38/44/41, 2,37 bucles) |
| MAB-CR Single-Hop (200, 6k-262k) | 92,5 % | 95,5 % (100/94/94/94) | 96,0 % (100/96/96/92, 2,08 bucles) |
| MAB-CR Multi-Hop (200, 6k-262k) | 57,0 % | 62,5 % (72/62/62/54) | 57,0 % (64/58/54/52, 2,49 bucles) |

La reduccion media de pasadas es de 2,27 sobre 4 (1,76x mas rapido). No se han publicado resultados de benchmarks estandar de generacion (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM de entrenamiento: aproximadamente 8,0 GB en pico con 0-BPTT sobre una unica RTX 4090.
- VRAM de inferencia: no disponible de forma explicita; con un modelo base de 1,4 mil millones de parametros, la inferencia en FP16 requiere del orden de 3 GB para pesos, mas overhead de activaciones y de la cabeza CRAM.
- GPU recomendadas: RTX 4090 (validada para entrenamiento); cualquier GPU consumer con 8 GB o mas deberia ser suficiente para inferencia, aunque no se documenta oficialmente.
- Despliegue: el paquete `fern-memory` (instalable con `uv tool install fern-memory --torch-backend=auto`) gestiona la descarga y la ejecucion; el demonio `fern daemon start` mantiene el modelo caliente en VRAM con latencias de consulta de 160-260 ms.
- Opciones alternativas: no se documenta soporte para vLLM, llama.cpp, Ollama o TGI; la libreria declarada es `fern-memory` con backend PyTorch.
- Throughput: no disponible; solo se publica la latencia por consulta del demonio (160-260 ms).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fern-LS3 | 1,4 B (+ 1,10 M cabeza CRAM) | no disponible | Verificacion de memoria temporal y multi-salto | Apache 2.0 | Hugging Face + `fern-memory` |
| ByteDance/Ouro-1.4B | 1,4 B (4 bucles, 96 capas efectivas) | no disponible | Generacion de texto con razonamiento recurrente | no disponible en esta ficha | Hugging Face |
| Fern-LS2 | 1,4 B | no disponible | Verificacion de memoria (version anterior) | Apache 2.0 | Hugging Face |
| Re-rankers tipo BGE-reranker | 0,1-0,6 B | 512-8k tokens | Re-ranking de recuperacion | MIT/Apache 2.0 | Hugging Face, ampliamente soportados |

La comparacion con re-rankers genericos es cualitativa: Fern-LS3 anade razonamiento temporal y multi-salto y abstencion aprendida, pero carece de la madurez de ecosistema y del soporte de herramientas de los re-rankers establecidos. No se dispone de benchmarks cruzados entre ambos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Ouro-1.4B y entrenarse con 48 repositorios de codigo, puede heredar sesgos de ese corpus.
- Riesgo de alucinacion: aunque el modelo es un verificador y no un generador, la puntuacion de candidatos puede favorecer fragmentos incorrectos; la abstencion aprendida mitiga pero no elimina este riesgo (ECE de 0,0347 en la suite principal).
- Rendimiento en multi-salto: la suite MAB-CR Multi-Hop se queda en 57,0-62,5 %, muy por debajo del single-hop (95,5-96,0 %); no es fiable para cadenas de razonamiento largas.
- Idiomas: no se documenta que idiomas soporta; el entrenamiento descrito se centra en prosa y codigo, probablemente en ingles, sin confirmacion.
- Contexto: la longitud de contexto no esta publicada, lo que impide planificar su uso con documentos largos.
- Ecosistema: depende de la libreria `fern-memory` y de su CLI/MCP; no hay soporte documentado para servidores de inferencia estandar, lo que limita su integracion en infraestructuras existentes.
- Madurez: 57 descargas y 0 likes en Hugging Face; proyecto muy reciente (creado en diciembre de 2026) y de un unico autor, con riesgo de mantenimiento.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Ouro-1.4B, que no se detalla en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BunkerOfficial/Fern-LS3
- Modelo base: https://huggingface.co/ByteDance/Ouro-1.4B
- Version anterior: https://huggingface.co/BunkerOfficial/Fern-LS2
- Paquete `fern-memory` en PyPI: https://pypi.org/project/fern-memory/
- Sitio web del proyecto: https://www.coelfern.com
