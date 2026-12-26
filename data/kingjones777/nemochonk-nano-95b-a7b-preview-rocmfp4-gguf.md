# kingjones777/NemoChonk-Nano-95B-A7B-Preview-ROCmFP4-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-ROCmFP4-GGUF es una cuantización GGUF de tipo mixto ROCMFP4/MXFP4 del modelo Mistral 5 Nano Preview (NemoChonk), un mixture of experts de 95.200 millones de parámetros totales y 6.700 millones activos. La publica el usuario kingjones777 como cuantización del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, con el objetivo de hacerlo ejecutable en equipos AMD Ryzen AI Max+ ("Strix Halo", gfx1151) con 128 GiB de memoria unificada.

El paquete pesa 49,70 GiB repartidos en dos ficheros GGUF y suma los 98.492.739.727 parámetros que declara el Hub. No es un GGUF estándar: usa tensores ROCmFP4 (tipo GGUF 101) conviviendo con MXFP4, por lo que necesita el motor Super Roc (0.26.6 o superior) y no carga en llama.cpp, Ollama ni otros lectores GGUF convencionales.

Su relevancia radica en que demuestra inferencia de un MoE de casi 100.000 millones de parámetros en hardware de escritorio AMD mediante memoria unificada, cuantización de 4 bits incompatible con herramientas habituales y decodificación especulativa nativa del propio modelo. El autor publica cifras medidas de prompt processing de 2.639 tok/s y generación de 91,9 tok/s en un Ryzen AI Max+ 395.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) sobre transformer, con bloque empotrado de multi-token prediction |
| Parámetros totales | 98.492.739.727 (94,2B según el Hub); el autor indica 95,2B en el modelo base |
| Parámetros activos | 6.700.000.000 (6,7B) |
| Longitud de contexto | 65.536 tokens (configuración del recipe medido) |
| Tipos de cuantización | ROCmFP4 (GGUF type 101), etiqueta Q4_ROCMFP4_FAST; tensores MXFP4; mira el tipo Q4 en el nombre del fichero |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | GGUF en dos shards (44,41 GB + 8,95 GB), más vision add-on BF16 de 3,34 GB opcional |

## Arquitectura y entrenamiento

El modelo base es un mixture of experts de 95,2B parámetros totales con 6,7B activos por token, según los datos del autor. Incorpora un bloque interno de multi-token prediction que actúa como red de borradores: propone dos tokens por paso y permite decodificación especulativa sin modelo draft externo. En esta cuantización, los tensores se almacenan en ROCmFP4 con tensores MXFP4 residuales, un formato numérico diseñado para los motores GPU AMD y que requiere el ejecutable Super Roc.

No se dispone de información sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni si hubo etapas de RLHF, DPO o ajuste por instrucciones: la model card de la cuantización no los detalla. Tampoco se documenta la metodología de calibración para cuantizar de BF16 a ROCMFP4/MXFP4; el autor solo indica que todos los ajustes usados están en `superroc-recipe.json` y que los números publicados se midieron sobre este fichero concreto.

## Capacidades

- Generación de texto conversacional con razonamiento previo a la respuesta (el modelo "piensa" antes de contestar, según la model card).
- Mixture of experts con activación dispersa de 6,7B parámetros por token, lo que reduce el coste de cómputo por token frente a un modelo denso del mismo tamaño.
- Decodificación especulativa nativa mediante el bloque MTP, configurada a 2 tokens de borrador.
- Compatible con endpoints (tag `endpoints_compatible`): expone API OpenAI-compatible tipo `/v1/chat/completions` y `/v1/models` a través de Super Roc.
- Aritmética y razonamiento básicos; la model card incluye un ejemplo de cálculo ("Compute 23 times 14 minus 29").
- Capacidad de visión en preview: existe un add-on de visión con proyector BF16 de 3,34 GB para Strix Halo, desacoplado del paquete de texto.
- Idiomas soportados no disponibles; el comportamiento multilingüe no está confirmado más allá del texto en inglés del ejemplo.

## Casos de uso

- Asistente conversacional local en equipos Ryzen AI Max+: el modelo cabe en 49,70 GiB de los 128 GiB de memoria unificada y genera a 91,9 tok/s en Lemonade, suficiente para chat interactivo sin salida a la nube.
- Procesado de documentos largos: con 65.536 tokens de contexto y prompt processing de 2.639 tok/s en prompts de 16.384 y 32.768 tokens, se puede hacer pregunta-respuesta sobre informes o contratos de decenas de páginas.
- Investigación sobre cuantización de bajo rango en GPUs AMD: el uso de tensores ROCmFP4 con precisión mixta MXFP4 permite evaluar la degradación de calidad de un MoE de 95B en 4 bits sobre gfx1151.
- Generación de código en entornos sin GPU NVIDIA: el modelo api-compatible se puede enchufar a clientes que hablen con endpoints OpenAI, siempre dentro de una LAN o máquina local.
- Evaluación de decodificación especulativa: el bloque MTP integrado permite medir ganancias de rendimiento con borradores de 2 tokens sin gestionar un modelo draft independiente.
- Laboratorio de agentes con razonamiento multi-paso: el modo de razonamiento previo y la ventana de 65K son adecuados para tareas de planificación moderadas, con la limitación de que no hay tool calling documentado.
- Exploración de multimodalidad local (preview): con el proyector de visión BF16, se puede alimentar imágenes junto a texto, aunque el autor solo publica rendimiento de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K ni similares) en la información disponible. La model card solo reporta rendimiento en inferencia, medido sobre este fichero en Strix Halo (Ryzen AI Max+ 395, gfx1151, 128 GiB):

| Métrica | Valor | Entorno |
|---|---|---|
| Prompt processing (16K y 32K tokens) | 2.639 tok/s | Super Roc 0.26.6, build ROCm 10.2, perfil de rendimiento |
| Generación | 91,9 tok/s | Lemonade, mediana de tres primeras peticiones sin caché |
| Generación greedy | 79,5 tok/s | Directamente en el motor, build ROCm 10.2 |
| Generación con muestreo | 79,8 tok/s | Directamente en el motor, build ROCm 10.2 |
| Prompt processing en Lemonade (14.600–17.300 tokens) | 2.285 tok/s | Build ROCm 7.13 del motor |

El autor advierte de que los números corresponden al texto y a unos ajustes concretos (`--recipe auto` con drafting MTP de 2 tokens y 65.536 de contexto). No hay datos publicados para otras GPUs AMD (RDNA 3, RDNA 3.5, RDNA 4), pese a que existe una build preview de Super Roc para ellas.

## Requisitos de hardware

- **VRAM/memoria:** 49,70 GiB de pesos en ROCmFP4/MXFP4; el hardware objetivo es un Ryzen AI Max+ 395 con 128 GiB de memoria unificada. El autor indica que GPUs con menos memoria pueden mantener algunas capas en memoria del sistema a costa de velocidad, sin cifras publicadas. Añade aparte el proyector de visión de 3,34 GB en BF16 si se usa multimodalidad.
- **GPU objetivo:** AMD Strix Halo (gfx1151, Ryzen AI Max+). Build preview funcional sobre RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 adicional (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201).
- **GPU NVIDIA:** no hay soporte documentado; el formato ROCmFP4 es específico de la pila ROCm.
- **Cabe en consumer GPU:** no en GPUs de consumo con 16–24 de VRAM; sí en la clase de memoria unificada de Strix Halo o en GPUs AMD con 48+ GB de VRAM, aunque sin datos.
- **Despliegue:** obligatoriamente Super Roc 0.26.6+ vía contenedor `ghcr.io/kingjones30/superroc:0.26.6` o archivo de release Linux x86-64; el servidor expone API OpenAI-compatible. No funciona en llama.cpp, Ollama, vLLM ni TGI porque no reconocen el tipo GGUF 101.
- **Latencia y throughput:** ver la tabla de la sección anterior; generación en el rango de 80–92 tok/s y prompt processing por encima de 2.200 tok/s en Strix Halo.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Cuantización | Licencia | Hardware target |
|---|---|---|---|---|---|---|
| NemoChonk 95B A7B ROCmFP4 GGUF (este) | 95,2B | 6,7B | 65.536 tokens | ROCmFP4 + MXFP4 | Mistral 5 Ecosystem Open-Weight | AMD Strix Halo, RDNA 3/3.5/4 |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B | 6,7B | no disponible | BF16 sin cuantizar | Mistral 5 Ecosystem Open-Weight | GPU de datacenter |
| Alternativas GGUF cuantizadas en 4 bits (llama.cpp) | depende del modelo | no disponible | no disponible | Q4_K_M, Q4_0, MXFP4 estándar | varía | CPU, CUDA, Metal, ROCm genérico |
| Super Roc en formato ROCmFP4 para otros modelos | no disponible | no disponible | no disponible | ROCmFP4 | varía | AMD RDNA 3/3.5/4 |

La diferencia frente a la versión BF16 es exclusivamente de huella de memoria (49,70 GiB frente a decenas de vez eso en precisión completa) y de soporte de herramienta: mientras el resto del ecosistema GGUF usa Q4_K_M o MXFP4 estándar, este fichero exige un motor propio. No se han publicado comparativas de calidad frente a otras cuantizaciones.

## Limitaciones y advertencias

- **Compatibilidad de motor:** no carga en llama.cpp, Ollama, vLLM, TGI ni en interfaces gráficas habituales; el formato ROCmFP4 (type 101) solo lo lee Super Roc. Esto limita la portabilidad del repositorio a una única herramienta.
- **Sin benchmarks de calidad:** no se reportan MMLU, HumanEval ni otras métricas; no se puede cuantificar el impacto de la cuantización de 4 bits frente al modelo base sin evaluar uno mismo.
- **Alucinaciones y sesgos:** se trata de un modelo en vista previa y los datos de entrenamiento, sesgos y comportamiento idiomático no están documentados; los idiomas distintos del inglés no están confirmados.
- **Multimodalidad limitada:** la visión requiere el add-on y solo está anunciada para Strix Halo; las mediciones de rendimiento son de texto únicamente.
- **Licencia restrictiva:** mistral-5-ecosystem-open-weight-license es una licencia comunitaria que no es OSI ni puramente permisiva; hay que revisar `LICENSE.md` antes de cualquier uso comercial.
- **Contexto:** el recipe medido fija 65.536 tokens, pero es una configuración de runtime del motor, no necesariamente la ventana nativa del modelo base.
- **Hardware muy específico:** las cifras publicadas solo valen para Ryzen AI Max+ 395 con gfx1151; en otras tarjetas AMD no hay datos de rendimiento y el soporte es preview.
- **Calidad de cuantización:** no se documenta el proceso de calibración ni la pérdida respecto al BF16, por lo que conviene verificarla antes de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/NemoChonk-Nano-95B-A7B-Preview-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Guía del add-on de visión: https://huggingface.co/kingjones777/NemoChonk-Nano-95B-A7B-Preview-ROCmFP4-GGUF/blob/main/vision/VISION.md
- Vídeo de rendimiento: https://huggingface.co/kingjones777/NemoChonk-Nano-95B-A7B-Preview-ROCmFP4-GGUF/resolve/main/media/nemochonk-nano-95b-a7b.mp4
- Repositorio Super Roc: https://github.com/kingjones30/superroc
- Release Super Roc 0.26.6: https://github.com/kingjones30/superroc/releases/tag/v0.26.6
- Build preview AMD 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Guía de instalación: https://github.com/kingjones30/superroc/blob/main/docs/INSTALL.md
- Informe de resultados por GPU: https://github.com/kingjones30/superroc/issues/4
- Imagen de contenedor: ghcr.io/kingjones30/superroc:0.26.6
- Licencia del modelo: https://huggingface.co/kingjones777/NemoChonk-Nano-95B-A7B-Preview-ROCmFP4-GGUF/blob/main/LICENSE.md
