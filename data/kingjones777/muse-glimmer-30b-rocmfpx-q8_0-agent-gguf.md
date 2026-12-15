# kingjones777/Muse-Glimmer-30B-ROCmFPX-Q8_0-AGENT-GGUF

## Resumen

Muse-Glimmer-30B-ROCmFPX-Q8_0-AGENT-GGUF es una cuantización de 8 bits del modelo multimodal Muse-Glimmer-30B (desarrollado por meta-models), publicada por el usuario kingjones777 y empaquetada en formato GGUF para su uso con llama.cpp. Se trata de un modelo de imagen-a-texto con 27.854.794.240 parámetros en pesos completos, pensado para ejecutarse en hardware AMD Strix Halo (Ryzen AI Max+ 395, GPU Radeon 8060S, arquitectura gfx1151) mediante el formato de tensores ROCmFPX, que solo existe en un fork específico de llama.cpp.

El modelo base incorpora arquitectura `muse-glimmer` (no soportada por llama.cpp upstream), proyector de visión, parser de chat, soporte de tool calling y decodificación especulativa con un cabezal DFlash. La cuantización está orientada a un perfil "AGENT" con contexto configurable de hasta 131.072 tokens, y el autor reporta métricas medidas en hardware real: 254,8 tok/s de procesamiento de prompt, 6,76 tok/s de generación sin drafter y 11,31 tok/s con DFlash activo.

Su relevancia radica en que permite ejecutar un modelo de 30B multimodal en un equipo de escritorio con memoria unificada de 128 GB, algo que requiere un runtime parcheado y una cuantización específica de arquitectura AMD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | muse-glimmer (transformer multimodal con proyector de vision; detalles internos no disponibles) |
| Parametros totales | 27.854.794.240 (27,85B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (configurado en los comandos de ejemplo del autor) |
| Tipos de cuantizacion | Q8_0_ROCMFPX_AGENT (ftype 115), BPW efectivo 8,39; la familia incluye tambien ROCmFP4-FAST (ftype 103) y ROCmFP4-STRIX (ftype 105) |
| Idiomas soportados | ingles (segun metadatos del Hub) |
| Licencia | other |
| Formato de pesos | GGUF (llama.cpp fork ROCmFPX); proyector de vision en GGUF BF16 separado (mmproj) |

## Arquitectura y entrenamiento

La arquitectura es `muse-glimmer`, una arquitectura multimodal que no forma parte de llama.cpp upstream. El autor indica que ejecutarla de extremo a extremo requiere tres piezas independientes: el grafo de texto, el proyector de visión y el parser de chat, todas incluidas en el parche `patches/muse-glimmer-complete.patch` (20 ficheros, 81.968 bytes). No se dispone de detalles sobre el número de capas, tipo de atención ni mecanismo exacto de fusión multimodal.

La cuantización se realizó a partir de un GGUF BF16 de 55.725.514.112 bytes (revisión `a4e59da52a7bc87ae7251dd5545c0dd437c44b68`), con la cabeza de salida y los embeddings de tokens fijados explícitamente a q8_0. El modelo base incluye soporte de modo de razonamiento (etiquetas think, activable por petición mediante `chat_template_kwargs.enable_thinking`) y decodificación especulativa con cabezal DFlash, no MTP. No se dispone de información sobre el dataset de entrenamiento, número de tokens, composición ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con proyector de visión BF16 separado; el autor reporta que la visión funciona con `-fa off` mediante el proyector construido por la etapa 2 del parche.
- Tool calling / function calling: el autor reporta 4/8 llamadas correctas en modo `required` y 0/8 en modo `auto` en sus mediciones.
- Modo de razonamiento opcional (etiquetas think) activable por petición.
- Decodificación especulativa mediante cabezal DFlash (hasta 11,31 tok/s en prosa frente a 7,22 tok/s sin drafter).
- Parser de chat con salida limpia sin fuga de tokens de control.
- Contexto largo de hasta 131.072 tokens.
- Capacidades multilingües: no disponibles (solo inglés según los metadatos).

## Casos de uso

- Asistente local de código en estación de trabajo AMD Strix Halo: el modelo puede ejecutarse con `llama-server` o Super Roc y servir peticiones de generación de código con tool calling, aprovechando el contexto de 131.072 tokens para incluir varios ficheros del repositorio en el prompt.
- Atención al cliente multilingüe: no recomendado como caso principal por el soporte exclusivo de inglés; sí es viable para atención en inglés con conversaciones multi-turno largas gracias al contexto extendido y a la caché de prompt (el autor mide 4.864 de 4.896 tokens reutilizados en el segundo turno).
- Análisis de documentos con imágenes: el proyector de visión permite describir capturas, diagramas o documentos escaneados en inglés, integrándolo en pipelines de extracción de información.
- Agentes autónomos con múltiples pasos: el soporte de tool calling y el modo de razonamiento permiten construir agentes que encadenan llamadas a herramientas; conviene forzar el modo `required` porque el autor reporta 0/8 aciertos en modo `auto`.
- Evaluación e investigación de cuantizaciones ROCmFPX: el repositorio sirve como referencia reproducible para comparar ftypes (Q8_0 frente a ROCmFP4-FAST/STRIX) en términos de BPW, velocidad y longitud de aceptación especulativa.
- Despliegue en memoria unificada de 128 GB: permite mantener el modelo de 27,23 GiB junto con el proyector de visión y el contexto largo en un único equipo sin GPU dedicada de gran VRAM.
- Servidor local compatible con endpoints OpenAI: la etiqueta `endpoints_compatible` y el uso de `llama-server` con `--served-model-name` facilitan integrarlo en aplicaciones existentes que ya consumen una API compatible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica mediciones de rendimiento en hardware concreto (Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.2, una petición a la vez, medidas el 2026-11-24):

| Metrica | Valor |
|---|---|
| Tamano del modelo | 27,23 GiB (29.235.965.312 bytes) |
| BPW efectivo | 8,39 |
| Tiempo de carga | 37 s |
| Prompt tok/s (p1k) | 254,8 |
| Prompt tok/s (p8k) | 271,8 |
| Generacion tok/s (p1k) | 6,76 |
| Generacion tok/s (p8k) | 5,74 |
| Generacion de codigo tok/s | 7,4 (media de 2 prompts) |
| Decode sin drafter | 7,22 tok/s (mediana de 3) |
| Decode con DFlash (prosa) | 11,31 tok/s |
| Tool calls (required / auto) | 4/8 / 0/8 |
| Cache de prompt turno 2 | 4.864 / 4.896 tokens |
| Contexto cargado | 131.072 tokens |
| Vision en Super Roc | no soportada por esa build |

Comparativa interna de cuantizaciones de la misma familia (según el autor):

| Build | ftype | Tamano | BPW | Prosa (tok/s) | Code-transform (tok/s) | Accept len (code) |
|---|---:|---:|---:|---:|---:|---:|
| ROCmFP4-FAST | 103 | 13,80 GiB | 4,25 | 15,07 | 39,35 | 7,12 |
| ROCmFP4-STRIX | 105 | 14,17 GiB | 4,39 | 14,96 | 37,55 | 6,80 |
| Q8_0_ROCMFPX | 111 | 26,85 GiB | 8,28 | 11,31 | — | 2,65 |
| Q8_0_ROCMFPX_AGENT | 115 | 27,23 GiB | 8,39 | 11,27 | — | 2,51 |

## Requisitos de hardware

- VRAM/unified memory: el fichero ocupa 27,23 GiB; con proyector BF16 y contexto de 131.072 tokens conviene disponer de al menos 40-48 GB de memoria unificada. El autor lo probó en un Ryzen AI Max+ 395 con 128 GB.
- GPU recomendadas: exclusivamente AMD Strix Halo (Ryzen AI Max+ 395, Radeon 8060S, gfx1151). No hay soporte documentado para NVIDIA ni para GPU AMD de escritorio.
- GPU de consumo: no cabe en GPUs de consumo convencionales (RTX 4090 de 24 GB, RTX 3090 de 24 GB) por tamaño; en AMD de consumo no hay soporte del formato ROCmFPX.
- Despliegue: requiere el fork `kingjones30/ROCmFPX` de llama.cpp (compilado con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151`), o bien Super Roc 0.20.2, o Lemonade configurado con el binario de Super Roc. llama.cpp stock no carga el fichero.
- Latencia y throughput: 254,8-271,8 tok/s de prompt, 5,74-7,4 tok/s de generación, 11,31 tok/s con DFlash en prosa; tiempo de carga 37 s.
- Nota de rendimiento: el propio autor recomienda las builds de 4 bits si se prioriza velocidad (unas 3,5 veces el throughput de code-transform de las de 8 bits y menos de la mitad de tamaño).

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base que permitan compararlo con alternativas de la misma categoría. A modo de referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-30B-ROCmFPX-Q8_0-AGENT (este) | 27,85B | 131.072 | other | GGUF ROCmFPX, solo Strix Halo |
| Muse-Glimmer-30B (base, BF16) | 27,85B | no disponible | other | GGUF BF16, 55,7 GB |
| ROCmFP4-FAST de la misma familia | 27,85B (cuantizado) | 131.072 | other | GGUF ROCmFPX, 13,80 GiB |
| ROCmFP4-STRIX de la misma familia | 27,85B (cuantizado) | 131.072 | other | GGUF ROCmFPX, 14,17 GiB |

No hay información disponible sobre modelos comparables de otros autores con arquitectura o licencia equivalentes.

## Limitaciones y advertencias

- Licencia `other`: no se especifican los términos exactos de uso comercial; es imprescindible revisar la licencia del modelo base meta-models/Muse-Glimmer-30B antes de cualquier despliegue en producción.
- Idioma: solo inglés según los metadatos; no apto para producción en castellano u otros idiomas.
- Compatibilidad de runtime muy restringida: solo funciona con el fork ROCmFPX con la arquitectura `muse-glimmer` y los tipos de tensor ROCmFP4; llama.cpp upstream no lo carga.
- Hardware restringido a gfx1151 (Strix Halo); no hay soporte documentado en otras GPU.
- Visión: el autor reporta que funciona con `-fa off` pero que la build de Super Roc 0.20.2 no la soporta; la disponibilidad real de visión depende fuertemente del runtime elegido.
- Tool calling: 0/8 aciertos en modo `auto`; es necesario forzar el modo `required` y validar las llamadas.
- Rendimiento de generación bajo en 8 bits (5,7-7,4 tok/s); para uso interactivo el autor recomienda builds de 4 bits.
- Riesgo de alucinación no evaluado en la información disponible; no hay benchmarks de fidelidad ni de seguridad.
- Sesgos: no disponibles; no se documenta ninguna evaluación de sesgo.
- El repositorio pesa 33,1 GB, lo que implica un coste de almacenamiento y descarga considerable.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Muse-Glimmer-30B-ROCmFPX-Q8_0-AGENT-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Fork ROCmFPX con soporte muse-glimmer: https://github.com/kingjones30/ROCmFPX
- ROCmFPX original: https://github.com/charlie12345/ROCmFPX
- Super Roc (motor de inferencia para Strix Halo): https://github.com/kingjones30/superroc
- Documentación de integración con Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
