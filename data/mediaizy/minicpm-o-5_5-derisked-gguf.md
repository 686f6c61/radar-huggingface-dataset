# mediaizy/MiniCPM-o-5_5-DERISKED-GGUF

## Resumen

MiniCPM-o 5.5 DERISKED en formato GGUF es una cuantizacion comunitaria de los pesos del modelo MiniCPM-o 5.5 de OpenBMB, en su variante DERISKED publicada por Blackfrost-Research. El modelo original es un modelo "omni" multimodal de 35.000 millones de parametros totales con arquitectura MoE (35B-A3B), es decir, unos 3.000 millones de parametros activos por token, con 40 capas y una combinacion hibrida de Gated DeltaNet y mezcla de expertos con 256 expertos enrutados y top-8.

El problema que resuelve esta publicacion concreta es el de disponer de pesos cuantizados en GGUF listos para llama.cpp-omni, con tres recetas distintas segun el caso de uso: una mezcla oficial replicada con matriz de importancia (mix_q3gud_im), un Q4_K_M estandar y una variante empaquetada en formato LES/LCO para streaming de expertos MoE. La relevancia radica en que permite desplegar un modelo multimodal de gran tamano en hardware consumer (a partir de 16 GB de VRAM con offload hibrido de capas MoE).

Es importante senalar que estos ficheros contienen unicamente los pesos del LLM, el tokenizer y la plantilla de chat; los codificadores de vision y audio, el TTS, el proyector y el componente token2wav no estan incluidos y deben obtenerse por separado desde el repositorio oficial openbmb/MiniCPM-o-5_5-gguf.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: Gated DeltaNet + MoE, 40 capas, 256 expertos enrutados con top-8 |
| Parametros totales | 35B (35B-A3B) |
| Parametros activos | Aproximadamente 3B (denominacion A3B) |
| Longitud de contexto | 32.768 tokens recomendados en servidor llama.cpp-omni (`-c 32768`); maximo real no disponible |
| Tipos de cuantizacion | Q3_K, Q4_K, Q6_K, F32; receta mixta mix_q3gud_im y Q4_K_M estandar; build LCO/LES con regiones I8 |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors BF16 en el modelo base); layout LES 1.0 para la variante LCO |

## Arquitectura y entrenamiento

El modelo base MiniCPM-o 5.5 emplea una arquitectura hibrida de Gated DeltaNet combinada con capas de mezcla de expertos. Tiene 40 capas y 256 expertos enrutados con seleccion top-8, lo que da un total de 35.000 millones de parametros con aproximadamente 3.000 millones activos por token. La variante DERISKED de Blackfrost-Research es una derivacion "training-free" (sin reentrenamiento) del modelo original de OpenBMB.

Esta publicacion no es un entrenamiento, sino una cuantizacion. Los tensores del LLM se extrajeron del prefijo `llm.*` del BF16 y se convirtieron a GGUF con el conversor de llama.cpp-omni. Para la receta mixta se genero una matriz de importancia con llama-imatrix usando wikitext-2-raw como texto de calibracion: 256 fragmentos de 512 tokens y 510 entradas de tensor recogidas. Los tipos por tensor se derivaron del cabecero del GGUF oficial mix_q3gud_im, y se verifico coincidencia exacta: 0 tensores faltantes, 0 extra, 0 discrepancias de forma o de tipo, con file_type 15. El build LCO repaqueta las regiones de expertos gate/up/down en un unico tensor en formato expert-major y anade metadatos `les.moe.*`, con la opcion `--thinking keep` para preservar la plantilla de chat de DERISKED.

## Capacidades

- Generacion de texto y razonamiento multi-turno con hasta 32.768 tokens de contexto (configuracion de servidor sugerida).
- Arquitectura MoE con 256 expertos y top-8, lo que permite una calidad de modelo de 35B con un coste de inferencia cercano a un modelo de 3B activos.
- Capacidades omni (vision y audio) siempre que se carguen los componentes adicionales vision, audio, tts y projector desde el repositorio oficial; el GGUF publicado solo incluye el LLM.
- Sintesis de voz (TTS) y salida de audio mediante los componentes externos token2wav, tts y projector.
- Plantilla de chat DERISKED con etiquetas think conservadas en la variante LCO.
- Soporte de decodificacion con atencion flash (`-fa on`) en llama.cpp-omni.

## Casos de uso

- Despliegue local de asistente multimodal con voz: combinando los GGUFs de LLM, vision, audio, TTS y projector en un `llama-omni-server`, se puede atender entrada de imagen y audio y devolver respuesta hablada en una GPU de 16 GB con offload hibrido de capas MoE.
- Atencion al cliente automatizada: la ventana de 32.768 tokens permite mantener conversaciones multi-turno largas con historial extenso y documentos de referencia sin truncar el contexto.
- Analisis de imagenes en local: con el componente vision cargado, el modelo describe e interpreta imagenes sin enviar datos a la nube, util en entornos con requisitos de privacidad.
- Prototipado e investigacion con cuantizacion: los tres builds (mix_q3gud_im de 14,44 GiB, Q4_K_M de 19,71 GiB y LCO/LES) permiten comparar calidad y rendimiento de recetas de cuantizacion en listas de trabajo academicas.
- Uso en entornos con poca memoria: el build mix_q3gud_im reduce el tamanio a 14,44 GiB, facilitando su ejecucion en estaciones de trabajo con 16 GB de VRAM o menos mediante offload parcial a CPU.
- Integracion en pipelines de llama.cpp-omni: el build LCO expone el layout expert_major_packed y los metadatos les.moe.*, disenado para el slot bank MoE (`--moe-slot-bank 256 --moe-decode-window 48`), adecuado para servidores con streaming de expertos desde disco.
- Evaluacion de derivaciones "derisked": util para investigadores que quieran comparar el comportamiento del modelo original de OpenBMB frente a la variante DERISKED de Blackfrost en las mismas condiciones de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta verificaciones de integridad de la cuantizacion (recuento de tensores, coincidencia de formas y tipos, y comprobacion byte a byte del empaquetado LCO con 653 tensores identicos), no mediciones de calidad como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia del LLM: aproximadamente 14,44 GiB para el build mix_q3gud_im, unos 19,71 GiB para Q4_K_M y LCO/LCO, a los que hay que sumar la memoria de los componentes vision, audio, TTS y projector.
- GPU recomendadas: la model card menciona que un Q4_K_M estandar puede arrancar en una GPU de 16 GB con offload hibrido de capas MoE, por ejemplo con `-ngl 99 -ncmoe 24`; para carga completa sin offload se necesita VRAM igual o superior al tamanio del fichero mas activaciones y contexto.
- Cabe en GPU consumer: si, con cuantizaciones Q3/Q4 y offload parcial de expertos MoE a CPU; el ajuste exacto depende de los componentes cargados y del contexto.
- Opciones de despliegue: llama.cpp-omni es el runtime requerido (`llama-omni-server`); un llama.cpp upstream generico puede no reconocer todos los tensores ni la metadata LES. El build LCO requiere una compilacion con soporte de LES/LCO y `--moe-slot-bank 256 --moe-decode-window 48`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Observaciones |
|---|---|---|---|---|---|
| MiniCPM-o 5.5 DERISKED GGUF (esta publicacion) | 35B totales, ~3B activos (MoE) | 32.768 recomendado | Apache-2.0 | GGUF (mix_q3gud_im, Q4_K_M, LCO) | Cuantizacion comunitaria no oficial; solo LLM, componentes multimodales aparte |
| openbmb/MiniCPM-o-5_5 (original) | 35B totales, ~3B activos (MoE) | no disponible en la informacion | Apache-2.0 | Safetensors / GGUF oficial | Modelo de referencia de OpenBMB |
| openbmb/MiniCPM-o-5_5-gguf (oficial) | 35B totales, ~3B activos (MoE) | no disponible en la informacion | Apache-2.0 | GGUF oficial con todos los componentes | Incluye vision, audio, TTS y projector |
| Blackfrost-Research/MiniCPM-o-5_5-DERISKED (base) | 35B totales, ~3B activos (MoE) | no disponible en la informacion | Apache-2.0 | Safetensors BF16 (16 shards) | Derivacion sin reentrenamiento de MiniCPM-o 5.5 |

## Limitaciones y advertencias

- Cuantizacion comunitaria no oficial: no esta publicada, avalada ni soportada por OpenBMB ni por Blackfrost Research; el uso en produccion debe contemplar la falta de soporte upstream.
- Los ficheros solo contienen LLM, tokenizer y plantilla de chat; sin los GGUFs de vision, audio, tts y projector el modelo no puede realizar tareas multimodales ni de sintesis de voz.
- Requiere llama.cpp-omni con soporte de `qwen35moe` y de las rutas omni de MiniCPM-o 5.5; un llama.cpp estandar puede fallar al cargar los tensores o la metadata LES.
- La variante LCO no es una cuantizacion de mayor calidad: es un repaqueteado del mismo Q4_K_M para el runtime de slot bank MoE, y solo debe usarse con builds que soporten LES/LCO.
- Las validaciones publicadas son de integridad estructural (0 tensores faltantes o extra, coincidencia de formas y tipos, 653 tensores identicos en LCO), no de calidad; no hay datos de benchmarks que permitan estimar el impacto de la cuantizacion en el rendimiento.
- La matriz de importancia se calibro con wikitext-2-raw, un corpus predominantemente en ingles; la calidad en castellano u otros idiomas no esta documentada y los idiomas soportados figuran como no disponibles.
- Riesgo de alucinacion y sesgos propios del modelo base: no evaluados en la informacion disponible.
- El offload hibrido de expertos MoE a CPU puede provocar paginacion WDDM o errores de falta de memoria si el reparto de capas y el contexto no estan ajustados al hardware real.
- La licencia Apache-2.0 se hereda de los pesos de origen; conviene revisar ademas los terminos de los componentes oficiales cargados por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mediaizy/MiniCPM-o-5_5-DERISKED-GGUF
- Modelo base DERISKED: https://huggingface.co/Blackfrost-Research/MiniCPM-o-5_5-DERISKED
- Modelo original OpenBMB: https://huggingface.co/openbmb/MiniCPM-o-5_5
- GGUFs oficiales con componentes multimodales: https://huggingface.co/openbmb/MiniCPM-o-5_5-gguf
- Paper de MiniCPM-O: arXiv:2408.01800
- Paper de MiniCPM-o 5.5 (segun tag de la model card): arXiv:2604.27393
