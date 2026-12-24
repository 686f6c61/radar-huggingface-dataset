# local-inference-lab/NemoChonk-Flash-422B-A24B-Preview

## Resumen

NemoChonk-Flash-422B-A24B-Preview es un modelo multimodal de texto e imagen de tipo mixture-of-experts (MoE) híbrido, desarrollado conjuntamente por Mistral y NVIDIA en el marco de la Nemotron Coalition y publicado bajo la Mistral 5 Ecosystem Open Weight License. El checkpoint cuenta con 422,1B de parámetros totales y 24,1B activos, distribuidos en 56 bloques que combinan atención lineal Gated Delta Product (GDP), capas Sparse MQA con expertos latentes y capas densas FFN.

El repositorio no distribuye pesos en formato convencional: publica paquetes firmados del runtime Flare (Rust, de NVIDIA) preparados para servir el modelo en una única GPU NVIDIA GB300 (TP=1) o en cuatro RTX PRO 6000 Blackwell (TP=4). El modelo soporta hasta 1.048.576 tokens de contexto, visión mediante un encoder Pixtral, tool calling y razonamiento, y expone una API compatible con OpenAI bajo el nombre `NemoChonk-Flash-422B-A24B-Preview`.

Su relevancia radica en la combinación de un contexto de un millón de tokens, arquitectura híbrida con atención lineal y MoE latente, y un formato de despliegue orientado a hardware Blackwell con cuantización MXFP4/MXFP8 nativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con atención lineal GDP, Sparse MQA y expertos latentes |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), MXFP8 (denso/MQA/FFN/shared/MTP/GDP), BF16 (down_gate, up_proj, decay/beta GDP, output_weight, tok_embeddings, visión Pixtral), FP8 (indexador DSA), MXFP4-CSF (planos de escala) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | Paquetes firmados de Flare (model.safetensors como primario de metadatos + ficheros companion content-addressed + publisher.json); no compatible con Transformers, vLLM, SGLang ni llama.cpp |

## Arquitectura y entrenamiento

El modelo se compone de 56 bloques: 16 GDP independientes, 4 FFN densas, 24 bloques GDP + MoE latente y 12 bloques Sparse MQA + MoE latente. El ancho oculto es de 5.632, con conexiones residuales anchas de 3 streams. Incluye 512 expertos enrutados MXFP4 con top-10, dimensión latente de 1.536 y hidden de experto de 7.168, más un experto compartido de 7.168. Las 12 capas Sparse MQA tienen 32 cabezas de query, 1 cabeza KV, head_dim de 256 y topk de 2.048 seleccionado por un indexador DSA FP8 de 8 cabezas y 128 dimensiones. Dispone de 40 capas de atención lineal GDP, una capa MTP de borrador, un encoder de visión Pixtral y un vocabulario de 262.144 entradas.

El checkpoint fue preentrenado conjuntamente por Mistral y NVIDIA a través de la Nemotron Coalition. No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La innovación técnica destacable es la combinación de atención lineal GDP con Sparse MQA y MoE latente, junto con decodificación especulativa MTP-7 adaptativa (anchuras 1, 2, 4, 8; token_capacity 256) y cuantización Blackwell MXFP8 con lanzamiento cero en línea.

## Capacidades

- Generación de texto y razonamiento, con soporte de modo de razonamiento mediante etiquetas think.
- Comprensión de imágenes mediante el encoder de visión Pixtral (pipeline image-text-to-text).
- Tool calling y function calling con el formato de Mistral.
- Razonamiento multi-paso y uso en agentes.
- Contexto largo de hasta 1.048.576 tokens por petición.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Decodificación especulativa MTP integrada para acelerar la generación.
- Servicio mediante API compatible con OpenAI.

## Casos de uso

- Análisis de documentos extensos y repositorios completos: con 1.048.576 tokens de contexto, el modelo puede procesar libros técnicos, expedientes legales o bases de código enteras en una sola petición sin troceado, reduciendo la pérdida de contexto entre fragmentos.
- Atención al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imágenes adjuntas (capturas de pantalla, fotos de producto o documentos) gracias a su encoder Pixtral y a la ventana de contexto larga.
- Agentes autónomos con tool calling: la integración de function calling y razonamiento multi-paso permite construir agentes que consulten APIs, ejecuten herramientas y planifiquen tareas encadenadas.
- Generación y revisión de código en producción: puede integrarse en pipelines de CI/CD para revisar pull requests, generar pruebas o explicar cambios, aprovechando el contexto largo para incluir el repositorio relevante.
- Extracción de información estructurada de documentos e imágenes: combinando visión y tool calling, el modelo puede extraer campos de facturas, formularios o informes y devolverlos como JSON mediante llamadas a funciones.
- Asistente de investigación y síntesis: el contexto de un millón de tokens permite resumir, comparar y responder preguntas sobre corpus de papers o informes técnicos completos.
- Servicio local en infraestructura DGX o estaciones Blackwell: el despliegue mediante Flare con API compatible con OpenAI permite sustituir servicios en la nube por inferencia local en GB300 o en 4× RTX PRO 6000.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye métricas de rendimiento del runtime Flare en la plataforma `gb300` (1× GB300, TP=1, C=64):

| Metrica | Valor |
|---|---|
| Prefill (21,5K) | 35,2K tok/s |
| Prefill (86K) | 34,9K tok/s |
| Decode C=1 | 120 steps/s (ITL p95 8,5 ms) |
| Decode Tetris | 386,6 tok/s (562,1 1s-pk) |
| Decode Math | 416,3 tok/s |
| Decode C=16 | 1.871 tok/s |
| Evaluaciones exactas | 540/540 (hotel-lights 30/30, lavd-test 10/10, needle-checksum 500/500) |
| KV en HBM | 3.352.256 tokens puros en HBM (52.379 páginas × 64, 384 slots de snapshot, layout fp8_ds_mla) |
| Memoria GPU | 218,74 GiB GPU + 5,91 GiB host mapeado (paquete de 220,16 GiB) |

## Requisitos de hardware

- VRAM estimada para inferencia: 220,16 GiB en el paquete `gb300` (218,74 GiB en GPU + 5,91 GiB de host mapeado); 263,73 GiB en el paquete `gb202`.
- GPU recomendadas: 1× NVIDIA GB300 256 GB (SM103) con Grace NVLink-C2C para `gb300-tp1`; 4× RTX PRO 6000 Blackwell 96 GB (SM120) en un solo host para `gb202-tp4`.
- No cabe en GPU de consumo: el tamaño del modelo y los requisitos de memoria lo excluyen de tarjetas consumer.
- Opciones de despliegue: exclusivamente el runtime Flare (`flare-inference` v0.7.6 o superior, instalable desde el repositorio APT firmado `https://ppa.local-inference-lab.ai`), en contenedor o como ejecutable `flare`. No es compatible con vLLM, SGLang, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: en `gb300` con C=64, prefill de 34,9K–35,2K tok/s, decode de 120 steps/s con C=1 (ITL p95 de 8,5 ms), 386,6 tok/s en Tetris, 416,3 tok/s en Math y 1.871 tok/s con C=16.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia estructural, el propio modelo se presenta como Mistral 5 Flash Preview, pero no se han facilitado cifras de otros modelos de la misma categoría (MoE multimodal de ~400B con contexto de un millón de tokens) para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El formato de pesos es propietario del runtime Flare: no se puede cargar en Transformers, vLLM, SGLang ni llama.cpp, lo que limita la portabilidad y obliga a usar el stack de NVIDIA.
- Requiere hardware Blackwell específico (GB300 o 4× RTX PRO 6000 Blackwell); no hay soporte documentado para otras GPU.
- La licencia `mistral-5-ecosystem-open-weight-license` es de tipo "other": deben revisarse sus términos antes de cualquier uso comercial.
- No se han publicado datos sobre idiomas soportados, sesgos conocidos ni tasas de alucinación.
- No se han publicado detalles del dataset de entrenamiento ni de las fases de alineación (RLHF/DPO), lo que dificulta evaluar riesgos de sesgo y seguridad.
- El repositorio tiene 0 descargas y solo 3 likes en el momento de la consulta, y la revisión es una preview: puede haber cambios incompatibles entre revisiones.
- Los ficheros de cada revisión son un paquete firmado; mezclar ficheros entre revisiones o renombrarlos invalida el paquete.
- El contexto de 1.048.576 tokens está limitado en la práctica por la memoria KV disponible: en `gb300` se reservan 3.352.256 tokens KV puros en HBM con concurrencia C=64, por lo que peticiones muy largas reducen la concurrencia efectiva.

## Enlaces

- Hugging Face: https://huggingface.co/local-inference-lab/NemoChonk-Flash-422B-A24B-Preview
- Revisión `gb202`: https://huggingface.co/local-inference-lab/NemoChonk-Flash-422B-A24B-Preview/tree/gb202
- README de plataforma `gb300`: https://huggingface.co/local-inference-lab/NemoChonk-Flash-422B-A24B-Preview/blob/gb300/README.md
- Runtime Flare (repositorio): https://github.com/NVIDIA/flare-local-inference
- Repositorio APT de Flare: https://ppa.local-inference-lab.ai
- Licencia: LICENSE.md en el repositorio de Hugging Face
