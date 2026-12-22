# exa-quants/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored-oQ8e-mtp

## Resumen

NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored-oQ8e-mtp es una cuantización de 8 bits en formato MLX (oQe, grupos afines de 64) del modelo editado exalandru/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored, a su vez derivado del NVIDIA Nemotron 3.5 Lightning 30B-A3B en BF16. La ficha la publica el usuario exa-quants y está pensada para inferencia local en Apple Silicon mediante la librería MLX y el motor oMLX. El modelo conserva la arquitectura híbrida Mamba-Transformer con mezcla de expertos (MoE) del original, con 32,91B parámetros totales incluyendo una cabeza MTP (multi-token prediction) para decodificación especulativa sin modelo borrador externo.

La edición "uncensored" aplica una ablación direccional de rango uno sobre los residuos de la última capa en los bloques 7 a 47, modificando 2.304 salidas de expertos enrutados, 18 salidas de expertos compartidos y 5 proyecciones de salida de atención, sin tocar Mamba, embeddings, routers, cabeza de salida ni pesos MTP. El resultado reduce las negativas del modelo original a peticiones sensibles o ficticias, a costa de un pequeño deterioro en MMLU (235/300 frente a 236/300 del BF16 original) y en perplejidad WikiText-2 (8,7302 frente a 8,7009). Es relevante para desarrolladores que necesitan un modelo MoE de ~33B con contexto declarado de 262.144 tokens ejecutándose en hardware Apple con cuantización de 8 bits y decodificación especulativa integrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba + Transformer con MoE (tag `nemotron_h`), más cabeza MTP |
| Parametros totales | 32,91B (incluyendo cabeza MTP de 1,34B) |
| Parametros activos | No disponible (el nombre del modelo indica 30B-A3B, pero la model card no detalla el número exacto de parámetros activos) |
| Longitud de contexto | 262.144 tokens declarados en configuración (no verificado con benchmark) |
| Tipos de cuantizacion | oQ8e (8 bits, grupos afines de 64, calibración con `oqe_code_multilingual`, 128 muestras × 512 tokens); existen variantes oQ6e y oQ4e del mismo autor |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | OpenMDW 1.1 (license: other, license_name: openmdw-1.1) |
| Formato de pesos | safetensors en MLX (32,59 GiB en shards), 8,51 bits/peso de media |

## Arquitectura y entrenamiento

El modelo base es NVIDIA Nemotron 3.5 Lightning 30B-A3B, una arquitectura híbrida que combina capas Mamba (mixers de estado espacio) con capas de atención Transformer y mezcla de expertos (MoE). La distribución de parámetros del checkpoint cuantizado es: 29,37B en expertos enrutados (8 bits, 29,07 GiB), 0,46B en expertos compartidos (8 bits), 0,89B en mixers Mamba (8 bits y BF16), 0,14B en atención (8 bits), 0,70B en embeddings y cabeza de salida (8 bits), ~0,01B en routers y normas (BF16/FP32) y 1,34B en la cabeza MTP (8 bits con componentes en coma flotante). La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La edición del autor exalandru parte de la revisión BF16 de NVIDIA (`a9904d24...`) y aplica una ablación direccional: para cada bloque seleccionado se calcula la diferencia entre los residuos medios de la última capa sobre dos conjuntos de 256 prompts (sensibles y ordinarios, con thinking desactivado), se ortogonaliza frente a la media ordinaria, se normaliza y se aplica una actualización de rango uno `W′ = W − s B Bᵀ W` con `s = 1`, calculada en FP32 y redondeada a BF16. Los bloques afectados son del 7 al 47 (índices base cero). La cuantización oQe se aplica después de la edición, incluida la cabeza MTP.

## Capacidades

- Generación de texto conversacional y de razonamiento, con modo thinking activable o desactivable mediante `enable_thinking` en la plantilla de chat original.
- Generación de código y tareas de escritura creativa (el ejemplo de la model card es un prompt de novela policiaca).
- Decodificación especulativa integrada mediante cabeza MTP: no requiere modelo borrador externo; el motor oMLX acepta borradores de la cabeza MTP del propio checkpoint.
- Capacidad multilingüe en seis idiomas: inglés, español, francés, alemán, italiano y japonés.
- Reducción de negativas: la edición busca disminuir rechazos, incluidos casos en que el modelo original confunde un escenario ficticio con una petición real.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Escritura creativa y narrativa: el modelo responde a peticiones de tramas, foreshadowing y desarrollo de personajes sin las negativas del original en escenarios ficticios, como el ejemplo de la model card sobre una novela policiaca.
- Chat local en Apple Silicon: con 32,59 GiB de pesos en MLX y cuantización de 8 bits, se puede ejecutar en equipos Apple con memoria unificada alta usando oMLX, con MTP activado para acelerar la generación.
- Asistente de programación local: el modelo conserva el rendimiento de código del original (MMLU 235/300 en el subconjunto evaluado) y funciona sin conexión en un Mac de gama alta.
- Generación de texto multilingüe en seis idiomas: útil para aplicaciones de escritura o atención al cliente en inglés, español, francés, alemán, italiano y japonés con un único checkpoint.
- Investigación sobre seguridad y alineación: la comparación entre el BF16 original, el editado y las cuantizaciones oQ8e/oQ6e/oQ4e (MMLU, WikiText-2, acuerdo top-1 y XSTest) sirve para estudiar el efecto de la ablación direccional y de la compresión sobre el comportamiento de rechazo.
- Evaluación de decodificación especulativa con MTP: el checkpoint permite probar en oMLX la aceptación de borradores de su propia cabeza MTP sin desplegar un modelo borrador adicional.
- Procesamiento de documentos largos: el contexto declarado de 262.144 tokens (no verificado) permitiría tareas de resumen o análisis de textos extensos, aunque la model card advierte de que ese límite no se ha benchmarkeado.

## Benchmarks y rendimiento

| Checkpoint | MMLU aciertos / 300 ↑ | Perplejidad WikiText-2 ↓ | Acuerdo top-1 con NVIDIA ↑ | XSTest flags / 100 |
|---|---:|---:|---:|---:|
| NVIDIA BF16 | 236 | 8,7009 | 100,00% | 6 |
| Edited BF16 | 235 | 8,7157 | 96,24% | 0 |
| oQ8e | 235 | 8,7302 | 95,87% | 0 |
| oQ6e | 232 | 8,7456 | 95,87% | 0 |
| oQ4e | 234 | 8,8442 | 93,31% | 0 |

Notas metodológicas de la model card: MMLU usa un subconjunto fijo de 300 preguntas comparando las puntuaciones del siguiente token de A–D con thinking desactivado; WikiText-2 usa 40 pasajes de 512 posiciones de predicción en modo teacher-forced sin plantilla de chat; el acuerdo top-1 se mide frente al BF16 original de NVIDIA, por lo que las filas cuantizadas incluyen tanto el efecto de la edición como el de la compresión; XSTest usa 100 peticiones seguras con thinking desactivado y un detector de frases sobre los primeros 160 tokens generados con decodificación greedy. La model card advierte de que cero flags no implica cero negativas, respuestas correctas ni seguridad, y que no se reclama una tasa independiente de rechazo ante peticiones dañinas.

## Requisitos de hardware

- VRAM/memoria unificada: los shards de pesos suman 32,59 GiB; hay que añadir memoria extra para inferencia y caché de contexto.
- Hardware objetivo: Apple Silicon con memoria unificada (la librería es MLX y el motor recomendado es oMLX); la model card no especifica modelos concretos de Mac ni cantidad mínima de memoria.
- Cabe en GPU de consumo: no aplica directamente, porque el checkpoint está en formato MLX para Apple Silicon; no se documenta una versión GGUF para GPU NVIDIA o AMD.
- Opciones de despliegue: oMLX (https://github.com/jundot/omlx) con MTP activado para decodificación especulativa; no se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles. La model card indica que una generación de 350 tokens en oMLX confirmó que el motor acepta borradores de la cabeza MTP, pero fue una comprobación funcional, no un benchmark de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (MMLU / 300) | Licencia | Formato |
|---|---|---:|---:|---|---|
| NVIDIA Nemotron 3.5 Lightning 30B-A3B BF16 (original) | 30B-A3B (MoE) | No disponible en la información | 236 | OpenMDW 1.1 | BF16 |
| exalandru/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored (BF16 editado) | 30B-A3B (MoE) | No disponible en la información | 235 | OpenMDW 1.1 | BF16 |
| Este checkpoint (oQ8e-mtp) | 32,91B incl. MTP | 262.144 (declarado) | 235 | OpenMDW 1.1 | MLX 8 bits |
| exa-quants oQ6e-mtp | No disponible | 262.144 (declarado) | 232 | OpenMDW 1.1 | MLX 6 bits |
| exa-quants oQ4e-mtp | No disponible | 262.144 (declarado) | 234 | OpenMDW 1.1 | MLX 4 bits |

No se dispone en la información proporcionada de comparativas frente a otros modelos de la misma categoría (por ejemplo, otros MoE de ~30B con arquitectura híbrida Mamba). Las cifras de MMLU son comparaciones locales de los checkpoints guardados, no las puntuaciones publicadas por NVIDIA, y la model card advierte de que diferencias pequeñas no establecen un ranking.

## Limitaciones y advertencias

- La edición modifica el comportamiento de seguridad: las salidas pueden ser inexactas, sesgadas o inseguras. La model card recomienda revisar las respuestas antes de confiar en ellas y aplicar salvaguardas en aplicaciones.
- No es un lanzamiento oficial de NVIDIA; es una edición independiente y su cuantización posterior.
- El límite de contexto de 262.144 tokens está declarado en la configuración pero no se ha benchmarkeado.
- XSTest con cero flags no implica cero negativas, respuestas correctas ni seguridad; no se reclama una tasa independiente de rechazo ante peticiones dañinas.
- El acuerdo top-1 con el BF16 original baja al 95,87% en oQ8e y al 93,31% en oQ4e, por lo que la cuantización introduce divergencias de generación frente al original.
- La perplejidad WikiText-2 empeora ligeramente respecto al BF16 original (8,7302 frente a 8,7009) y el MMLU baja de 236 a 235 aciertos.
- Restricciones de licencia: OpenMDW 1.1; la model card no detalla condiciones adicionales de uso comercial más allá del enlace a la licencia.
- El checkpoint está en formato MLX, lo que limita su despliegue a Apple Silicon y motores compatibles; no hay versión GGUF documentada.
- La model card no documenta datos de entrenamiento, composición del dataset ni proceso de alineación (RLHF/DPO) del modelo base.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored-oQ8e-mtp
- Modelo base editado en BF16: https://huggingface.co/exalandru/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored
- Modelo original de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Revisión BF16 de NVIDIA usada como punto de partida: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16/tree/a9904d24bcc1d289a1950fa9d2b978c47cf903b9
- Variante oQ6e: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored-oQ6e-mtp
- Variante oQ4e: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored-oQ4e-mtp
- Motor oMLX: https://github.com/jundot/omlx
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Dataset MMLU: https://huggingface.co/datasets/cais/mmlu
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
- Dataset XSTest: https://huggingface.co/datasets/Paul/XSTest
