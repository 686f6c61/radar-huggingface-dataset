# Mihirt10/Llama-3.1-8B-Instruct-Vedic-GGUF

## Resumen

Llama-3.1-8B-Instruct-Vedic-GGUF es una redistribucion en formato GGUF del modelo instructivo Llama 3.1 8B de Meta, cuantizada con un metodo propio del autor (Mihirt10) denominado "Vedic" y orientada a ejecucion en dispositivos con poca memoria (portatiles con 8 GB de RAM y GPU de 4 GB de VRAM). El modelo base es `meta-llama/Llama-3.1-8B-Instruct`, un transformer denso de 8.030.261.312 parametros con 128.000 tokens de contexto nominales.

El problema que aborda es el desbordamiento de memoria de las cuantizaciones estandar Q4_K_M (4,58 GiB) y Q2_K (2,96 GiB) en equipos de gama baja. Los ficheros publicados reducen el peso a 2,87 GiB (variante para 8 GB) y 3,23 GiB (variante para 16 GB), acompanados de una implementacion propia del runtime llama.cpp llamada `vedic-llama.cpp` v1.0.0 con cuantizacion de cache KV (`kv_nq4_h`) y soporte de `-fa on`.

Su relevancia es limitada pero concreta: demuestra una via para desplegar un modelo de 8B en hardware de consumo con perdida controlada de perplejidad, aunque el ecosistema asociado (runtime, benchmarks y metodo) es externo al proyecto oficial de llama.cpp y la informacion publicada sobre el mismo es muy escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1, inferida del modelo base); el repositorio no documenta cambios arquitectonicos |
| Parametros totales | 8.030.261.312 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3.1 declara 128.000 tokens) |
| Tipos de cuantizacion | GGUF cuantizado con metodo propio "Vedic"; dos ficheros: `laptop-8gb` (2,87 GiB) y `laptop-16gb` (3,23 GiB); soporte de cuantizacion de cache KV `kv_nq4_h` y Flash Attention (`-fa on`) en el runtime vedic-llama.cpp; la model card menciona `imatrix` en los tags del Hub |
| Idiomas soportados | No disponible (no declarados en la model card del repositorio) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No hay informacion sobre entrenamiento: el repositorio es una cuantizacion del checkpoint instructivo oficial de Meta (`meta-llama/Llama-3.1-8B-Instruct`) y no documenta continuacion de preentrenamiento, fine-tuning, RLHF ni DPO propios. Los unicos cambios declarados son de compresion: cuantizacion con el esquema "Vedic", proteccion de capas tempranas y tardias, y un `output.weight` adicional que, segun el autor, anade aproximadamente 0,1 GiB respecto a la barrida de benchmarks congelada (`credibility-matrix-v1.0.md`).

La innovacion tecnica reclamada es doble. Por un lado, los ficheros propios: el autor reporta que su variante `laptop-8gb` obtiene menor perplejidad que el `Q2_K` estandar (9,33 frente a 9,45 en WikiText-2) con un fichero ligeramente mas pequeno (2,87 GiB frente a 2,96 GiB). Por otro lado, el runtime `vedic-llama.cpp` v1.0.0, bifurcacion/derivado de llama.cpp que anade cuantizacion de los tensores KV a 4 bits con factores de normalizacion (`kv_nq4_h`) y que el autor asocia a una implementacion de matematicas "sin multiplicadores" para IA en chip. Ninguno de estos datos ha sido verificado de forma independiente en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en formato instructivo y multi-turno, heredada del checkpoint `Llama-3.1-8B-Instruct`.
- Razonamiento general, codigo y matematicas: no hay evaluaciones publicadas en el repositorio para estas tareas, por lo que la capacidad es la del modelo base sin cambios declarados.
- Soporte de tool calling / function calling: el modelo base Llama 3.1 lo incluye; el repositorio no aporta plantilla de chat ni confirmacion de que el formato GGUF lo preserve.
- Uso como agente y razonamiento multi-paso: no documentado en el repositorio.
- Capacidades multilingues: no disponibles; el repositorio no lista idiomas.
- Modo thinking: no disponible.
- Vision: no disponible.
- Ejecucion local con tamano reducido: unica capacidad diferencial documentada, con dos perfiles de memoria dirigidos (4 GB VRAM / 8 GB RAM y 6 GB VRAM / 16 GB RAM).
- Compatibilidad con endpoints del Hub (`endpoints_compatible` en los tags).

## Casos de uso

- Asistentes locales en portatiles de 8 GB de RAM: el fichero `laptop-8gb` (2,87 GiB) permite cargar un instructivo de 8B sin recurrir a swap, algo que el autor reporta que ocurre con el `Q4_K_M` estandar (4,58 GiB).
- Pruebas de concepto en GPU de 4 GB de VRAM: la variante pequena cabe en el presupuesto de memoria de tarjetas de gama de entrada, util para validar prompts e integraciones antes de escalar a un despliegue mayor.
- Clasificacion y resumen de documentos en entornos sin conexion: al ejecutarse con llama.cpp sobre CPU o Metal sin llamadas a API, encaja en flujos de trabajo con datos sensibles que no pueden salir de la maquina.
- Generacion de codigo y autocompletado en IDE local: el modelo base rinde razonablemente en tareas de programacion; la cuantizacion agresiva lo hace viable en equipos de desarrollo modestos, con revalidacion necesaria de la calidad del codigo generado.
- Redaccion y reescritura de texto en tono conversacional: el formato instructivo del checkpoint base permite uso directo como chatbot de escritorio en herramientas lanzadas con `llama-completion`.
- Evaluacion comparativa de cuantizaciones: el par de ficheros publicados sirve para medir el compromiso entre perplejidad (WikiText-2) y velocidad (`tg128`) frente a `Q2_K` y `Q4_K_M` en un equipo Apple Silicon, replicando la tabla del autor.
- Experimentacion en entornos de investigacion sobre cuantizacion y caches KV de 4 bits: el tag `kv_nq4_h` y el runtime asociado permiten probar reducciones de memoria de la cache KV con el modelo base Llama 3.1 como referencia.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (equipo Apple M4 Pro, 24 GB, backend Metal GPU, metrica `tg128` en tokens por segundo y perplejidad en WikiText-2):

| Fichero | Tamano | WikiText-2 PPL | Metal GPU `tg128` |
|---|---:|---:|---:|
| Stock `Q4_K_M` (referencia) | 4,58 GiB | 7,08 | 44,32 tok/s |
| Stock `Q2_K` (referencia) | 2,96 GiB | 9,45 | 37,59 tok/s |
| `Llama-3.1-8B-Instruct-vedic-laptop-8gb.gguf` | 2,87 GiB | 9,33 | 49,72 tok/s (+32,3 % frente a Q2_K) |
| `Llama-3.1-8B-Instruct-vedic-laptop-16gb.gguf` | 3,23 GiB | 8,48 | 47,20 tok/s (+25,6 % frente a Q2_K) |

Advertencias sobre estos datos: el propio autor indica que los valores de perplejidad y velocidad proceden de una barrida congelada (`credibility-matrix-v1.0.md`) en la que los ficheros medidos pesaban 2,78 GiB y 3,07 GiB, mientras que los GGUF subidos en v1.0.0 anaden aproximadamente 0,1 GiB. Los numeros no son, por tanto, de los artefactos exactos publicados. No hay resultados publicados de MMLU, HumanEval, GSM8K ni otras tareas estandar, ni mediciones en GPU NVIDIA.

## Requisitos de hardware

- VRAM estimada para inferencia: los propios nombres y tamano de los ficheros fijan el objetivo en 4 GB de VRAM / 8 GB de RAM para `laptop-8gb` (2,87 GiB) y 6 GB de VRAM / 16 GB de RAM para `laptop-16gb` (3,23 GiB), sin contar la cache KV cuantizada a 4 bits que usa el runtime asociado.
- GPU recomendadas: no disponibles en la informacion proporcionada. El autor solo publica mediciones en un Apple M4 Pro de 24 GB con backend Metal. Los tags `edge-ai` y `laptop` apuntan a iGPU y GPU de gama baja.
- Tarjetas de consumo: si, cabe en especificaciones de 4 GB y 6 GB de VRAM con las variantes correspondientes, siempre que la cache KV se mantenga dentro del presupuesto.
- Opciones de despliegue: `vedic-llama.cpp` v1.0.0 (runtime de referencia del autor, con `-ngl 99 -fa on -ctk kv_nq4_h -ctv kv_nq4_h`); llama.cpp generico por tratarse de GGUF (la compatibilidad de las opciones `kv_nq4_h` fuera de este runtime no esta documentada); Ollama, vLLM y TGI no aparecen en la informacion disponible.
- Latencia y throughput estimados: segun la tabla del autor, 49,72 tok/s (`laptop-8gb`) y 47,20 tok/s (`laptop-16gb`) frente a 37,59 tok/s del `Q2_K` estandar en M4 Pro. No hay datos de latencia por peticion ni de rendimiento en CPU x86 o GPU NVIDIA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct-Vedic-GGUF (`laptop-8gb` / `laptop-16gb`) | 8.030 M | No disponible en el repo (base: 128.000) | WikiText-2 PPL 9,33 / 8,48; 49,72 / 47,20 tok/s en M4 Pro | llama3.1 | Hugging Face, 1461 descargas, 1 like |
| Llama 3.1 8B Instruct GGUF stock `Q4_K_M` (referencia del autor) | 8.030 M | 128.000 (base) | WikiText-2 PPL 7,08; 44,32 tok/s en M4 Pro | llama3.1 | Amplia, multiples repos comunitarios |
| Llama 3.1 8B Instruct GGUF stock `Q2_K` (referencia del autor) | 8.030 M | 128.000 (base) | WikiText-2 PPL 9,45; 37,59 tok/s en M4 Pro | llama3.1 | Amplia |
| Otros instructivos GGUF de 8B para hardware de gama baja | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a las tres referencias que aparecen en la propia model card; no se han aportado datos que permitan situar el modelo frente a alternativas de 7B-9B de otros laboratorios.

## Limitaciones y advertencias

- Sesgos: no documentados en el repositorio; los sesgos heredados del checkpoint base de Meta aplican intactos salvo que la cuantizacion los amplifique, algo no evaluado.
- Alucinacion: los ficheros pequenos operan en un regimen de perplejidad (8,48-9,33 en WikiText-2) muy por encima de `Q4_K_M` (7,08); se espera mayor tasa de errores factuales y de coherencia, aunque no hay evaluacion cuantitativa de generacion.
- Calidad y coherencia en contextos largos: no se ha medido; el autor solo publica la cuantizacion de cache KV a 4 bits (`kv_nq4_h`), que degrada la fidelidad de la atencion a medida que crece el contexto.
- Metodo de cuantizacion no verificado: "Vedic" e `imatrix` aparecen sin descripcion tecnica; no hay codigo que documente el esquema mas alla del runtime externo.
- Dependencia de un runtime comunitario: las opciones `-ctk kv_nq4_h -ctv kv_nq4_h` pertenecen a `vedic-llama.cpp`, un proyecto personal; el uso con llama.cpp estandar puede requerir recompilar o renunciar a esas optimizaciones, y no hay garantia de mantenimiento.
- Discrepancia de artefactos: los benchmarks de la model card se midieron sobre ficheros de 2,78 GiB y 3,07 GiB, no sobre los 2,87 GiB y 3,23 GiB subidos.
- Licencia: llama3.1 (Llama 3.1 Community License) impone restricciones de uso, inclusiones obligatorias de aviso de licencia y un umbral de 700 millones de usuarios mensuales que exige autorizacion expresa de Meta; la redistribucion cuantizada debe cumplir los terminos de uso aceptable del modelo base.
- Idiomas: no declarados; el comportamiento multilingue de la version cuantizada es desconocido.
- Trazabilidad escasa: repositorio creado el 2026-12-27 y actualizado el mismo dia, con 1 like y sin discusion ni verificaciones de terceros; el pipeline del Hub figura como no disponible.
- Soporte de tool calling en el artefacto: no confirmado; puede requerir plantilla de chat manual o plantillas compatibles con Llama 3.1.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Mihirt10/Llama-3.1-8B-Instruct-Vedic-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Runtime `vedic-llama.cpp` v1.0.0: https://github.com/mihirtailoraipm-ux/vedic-llama.cpp
- Notion Benchmark Hub (vedic-llama.cpp v1.0.0): https://gold-magician-df3.notion.site/vedic-llama-cpp-v1-0-0-Faster-Small-Memory-Local-LLMs-and-Multiplier-Free-AI-Chip-Math-442bd9a4a0d681bb897cc3202ff1ebea
- Licencia Llama 3.1 Community (referencia en el repositorio): archivo `llama3.1` asociado al modelo base
