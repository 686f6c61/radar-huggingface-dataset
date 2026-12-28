# kapitoshkina-ai/CellGemma-E4B-E8-RANS3

## Resumen

CellGemma-E4B-E8-RANS3 es una release independiente y cuantizada del modelo google/cellgemma-e4b, desarrollada por kapitoshkina-ai (bespoke ontology). Se trata de un modelo de generación de texto orientado al dominio de célula única (single-cell), empaquetado con un stack de compresión nativa propio denominado E8-RANS, basado en codificación entrópica rANS sobre la retícula de Gosset E8. La ficha publicada corresponde a la ola 13 del proyecto, con identificador de release v2.1.0-stage-i-passive-3d-kvblk-v3-e8-kdl.

La relevancia del modelo reside menos en su calidad lingüística que en su encuadre de ingeniería: se distribuye sin binarios de pesos en GitHub, con un checkpoint de 9.661 GiB, verificación formal parcial en Lean 4 con nanoda, sellado NIST FIPS 205 (SLH-DSA-SHA2-256s) de 29.792 B y una batería de gates de auditoría interna (ISO 13485, ISO 27001, ISO 42001, ISO 5725-2). El modelo base conserva la licencia Apache-2.0 de Google.

Todo el contenido técnico de la model card es autorreportado por el autor del modelo y no se ha validado de forma independiente. No se publican cifras de parámetros, contexto efectivo ni benchmarks de calidad, por lo que la evaluación de su rendimiento real queda fuera del alcance de la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base google/cellgemma-e4b, familia Gemma 4 text); 42 capas según la model card, más 13 decodificadores Stage-2 |
| Parametros totales | No disponible (la model card no desglosa el conteo de parámetros; el checkpoint ocupa 9.661 GiB) |
| Parametros activos | No disponible (no se declara arquitectura MoE) |
| Longitud de contexto | 1.048.576 tokens según la model card (B=4..8 page leases de 4.096 x 256 tokens); no disponible en el modelo base |
| Tipos de cuantizacion | E8-RANS3 (codificación entrópica rANS sobre retícula E8); no disponible el detalle de bits por peso |
| Idiomas soportados | Inglés (tag `en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Libreria / runtime | bespoke-dsv41-cpp17 (C++17 bare-metal, sin Python) |
| Tamano del checkpoint | 9.661 GiB |
| Tamano del repositorio | 10.0 GB |
| Modelo base | google/cellgemma-e4b (relación: quantized) |
| Descargas | 226 |
| Likes | 1 |

## Arquitectura y entrenamiento

La arquitectura de partida es un transformer de la familia Gemma 4 con 42 capas más 13 decodificadores Stage-2, según se indica en la model card. Sobre ese modelo base, el autor aplica una capa de compresión propia: codificación entrópica rANS con cuantización sobre la retícula E8 de Gosset, denominada E8-RANS3, y un almacén de embeddings denominado Engram-E8-HiFi8 con filas de 280 B (396.026.528 filas, 110.887.427.840 B, 103,26 GiB canónicos). La vocabulario técnico de la model card se refiere a bloques KV de superpágina de 8.192 B (`KVBLKV03`) y a un mecanismo KDL con ortogonalidad entre ejecución y contaminación (`P_exec * P_taint == 0`).

El entrenamiento o fine-tuning efectivo no se detalla: la model card no indica número de tokens, composición del dataset, ni el uso de RLHF, DPO o supervisión de preferencias. Los únicos elementos verificables declarados son de auditoría interna: 30 claves de receipt bloqueadas, 48/48 mutantes, 5/5 teoremas en Lean 4 con nanoda (0 `sorry`), 26/26 gates CA-01..CA-21E, un sellado NIST FIPS 205 SLH-DSA-SHA2-256s de 29.792 B, un coeficiente Clopper-Pearson de 0,939497 y una concordancia de 225.113 células. También se menciona una ejecución en flota heterogénea (5x AMD Instinct MI50, 3x Tenstorrent Blackhole P150A, AMD EPYC 7542 de 26 núcleos), pero sin métricas de throughput ni de calidad.

## Capacidades

- Generación de texto en inglés, con foco declarado en el dominio de célula única (single-cell).
- Concordancia Kolmogorov de 225.113 células declarada en la model card como métrica de fidelidad de la cuantización.
- Ventana de contexto de 1.048.576 tokens según la model card, gestionada mediante page leases B=4..8 de tokens de 256.
- Runtime nativo en C++17 (bespoke-dsv41-cpp17) y soporte de flota multi-silicon: x86 (EPYC), AMD MI50 (`gfx906`), Tenstorrent Blackhole, TPU v6e y CUDA 13.0.
- Soporte declarado de decodificación de contexto con bloques KV de 8.192 B y verificación formal Lean 4 de las invariantes.
- No se declara soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Análisis de transcriptómica de célula única: generación y clasificación de texto asociado a matrices celulares, aprovechando el filtro de fidelidad de concordancia Kolmogorov declarado por el autor para verificar que la compresión E8 no distorsiona la salida.
- Despliegue en entornos air-gapped: el runtime C++17 bare-metal sin Python y el sello de integridad NIST FIPS 205 permiten verificar el binario y el checkpoint antes de cargarlos en una instalación aislada.
- Procesamiento de expedientes largos: la ventana declarada de 1.048.576 tokens, con page leases de 256 tokens, es adecuada para tareas de concatenación de informes sin trocear el contexto.
- Portabilidad en flotas heterogéneas: los repositorios de CUDA 13.0, TPU v6e y bare-metal permiten ejecutar el mismo modelo en MI50, Blackhole o aceleradores x86 con la misma cuantización.
- Integración en pipelines clínicos con requisitos documentales: la model card referencia ISO 13485 e ISO 27001, lo que encaja en procesos con trazabilidad y control de cambios.
- Evaluación de cuantización E8-RANS como objeto de investigación: el repositorio sirve para reproducir las métricas de concordancia y comparar fidelidad frente al modelo base google/cellgemma-e4b.
- Verificación de integridad de artefactos en cadena: el sellado SLH-DSA y los SHA512SUMS permiten auditar el checkpoint completo antes de desplegarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card sí incluye métricas de auditoría interna y de compressión, resumidas a continuación a título informativo y sin validación independiente:

| Metrica (autorreportada) | Valor |
|---|---|
| Concordancia Kolmogorov | 225.113 células |
| Mutantes superados | 48/48 |
| Gates CA-01..CA-21E | 26/26 |
| Teoremas Lean 4 + nanoda | 5/5 (0 sorry) |
| Coeficiente Clopper-Pearson | 0,939497 |
| Sello NIST FIPS 205 | 29.792 B (SLH-DSA-SHA2-256s) |
| Checkpoint | 9.661 GiB |

No hay cifras de latencia, throughput ni comparativas de calidad frente a modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta. El checkpoint declarado es de 9.661 GiB y la tabla Engram-E8-HiFi8 ocupa 103,26 GiB canónicos, por lo que la huella práctica es muy superior a la de un modelo de 4.000 M de parámetros en bf16.
- GPU recomendadas según la model card: 5x AMD Instinct MI50 (`gfx906`, 300 CUs, 128 GiB HBM2), 3x Tenstorrent Blackhole P150A (330 worker cores, 4,8 Tbps K_3) y CPU AMD EPYC 7542 de 26 núcleos; también hay repositorios de CUDA 13.0 y TPU v6e.
- GPU de consumo: no puede confirmarse. Los 9.661 GiB de checkpoint y los más de 100 GiB de la tabla de embeddings configuran un despliegue multi-acelerador y no encajan en una GPU de consumo estándar (RTX 4090 de 24 GiB) sin cuantización adicional no documentada.
- Opciones de despliegue: runtime propietario bespoke-dsv41-cpp17 (C++17 bare-metal). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. El formato safetensors se distribuye con cuantización E8-RANS3 propia.
- Latencia y throughput: no disponible. La model card menciona estabilidad de 0 ULP frente a B=1 en los page leases, pero no publica tiempos por token.
- Almacenamiento: el repositorio ocupa 10,0 GB en disco; el almacén Engram citado en la documentación supera los 100 GiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CellGemma-E4B-E8-RANS3 | No disponible | 1.048.576 (según model card) | E8-RANS3 | Apache-2.0 | Hugging Face (kapitoshkina-ai) |
| google/cellgemma-e4b (base) | No disponible | No disponible | No disponible | Apache-2.0 | Hugging Face (google) |
| CellGemma-E4B-E8-RANS4 (hermano) | No disponible | No disponible | E8-RANS4 | Apache-2.0 | Hugging Face (kapitoshkina-ai) |

La única comparativa posible con la información disponible es frente al propio modelo base y el hermano RANS4; no se dispone de datos de parámetros, contexto, rendimiento ni cuantización de esos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: el repositorio es una release independiente de un autor particular, con 226 descargas y 1 like; no hay evidencia de evaluación externa de calidad.
- Todas las métricas de auditoría (Lean 4, ISO, Clopper-Pearson, NIST FIPS 205, concordancia Kolmogorov) son autorreportadas y no se han verificado de forma independiente.
- No hay benchmarks publicados de calidad: no se puede inferir su rendimiento en razonamiento, código o matemáticas.
- Solo inglés: la model card únicamente declara el tag `en`; no hay información sobre soporte multilingüe.
- Riesgo de alucinación: no se documenta temperatura recomendada ni calibración; al ser un modelo de dominio (single-cell) sin evaluación de factualidad, no es adecuado para preguntas abiertas de conocimiento general sin verificación.
- Restricciones de licencia: la licencia del repo es Apache-2.0, pero la model card incluye un aviso de la familia Gemma indicando que el modelo de Google se rige por su propia licencia; deben cumplirse ambas al utilizarlo comercialmente.
- Stack no estándar: el runtime bespoke-dsv41-cpp17, la compresión E8-RANS3 y los formatos `.kvblk v3` / KDL no tienen interoperabilidad documentada con los ecosistemas de inferencia habituales, lo que complica la integración en producción.
- Huella de memoria muy alta: la tabla Engram-E8-HiFi8 (103,26 GiB) y el checkpoint (9.661 GiB) hacen inviable el despliegue en una única GPU de consumo.
- Contenido de la model card muy orientado a auditoría y marketing técnico: la mayor parte de los términos no presentan definiciones verificables ni pseudocódigo público.
- No se documenta el proceso de fine-tuning ni el dataset, por lo que no se puede evaluar la contaminación de benchmark ni el sesgo de los datos.

## Enlaces

- Hugging Face: https://huggingface.co/kapitoshkina-ai/CellGemma-E4B-E8-RANS3
- Repositorio hermano en HF: https://huggingface.co/kapitoshkina-ai/CellGemma-E4B-E8-RANS4
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- GitHub Track 1 (bare-metal): https://github.com/bespokeontology/cellgemma-e4b-e8-rans
- GitHub Track 2 (TPU v6e): https://github.com/bespokeontology/cellgemma-e4b-e8-rans-tpu
- GitHub Track 3 (CUDA 13.0): https://github.com/bespokeontology/cellgemma-e4b-e8-rans-cuda
- Fleet anchor: https://github.com/bespokeontology/dsv41-flash-1214-e8-rans
- Sitio del autor: https://bespokeontology.com
