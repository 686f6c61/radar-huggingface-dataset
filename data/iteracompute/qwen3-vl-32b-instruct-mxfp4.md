# IteraCompute/Qwen3-VL-32B-Instruct-MXFP4

## Resumen

IteraCompute/Qwen3-VL-32B-Instruct-MXFP4 es una cuantizacion en formato OCP MXFP4 del modelo multimodal Qwen3-VL-32B-Instruct de Qwen (Alibaba), un modelo denso de vision-lenguaje de 32B parametros con arquitectura Qwen3VLForConditionalGeneration. La cuantizacion reduce el checkpoint original en BF16 de 62,13 GiB a 19,45 GiB (-68,7%), lo que permite desplegar un VLM de 32B en una unica GPU de 24 GB (Blackwell, Marlin W4A16 o AMD ROCm).

La relevancia de esta build radica en su estrategia de preservacion selectiva: mantiene en BF16 nativo todos los tensores del vision encoder y del DeepStack Merger (351 tensores, `model.visual.*`), los embeddings no atados, el `lm_head` y todas las QK-Norms y Layer Norms, de modo que las tareas sensibles a precision (OCR fino, coordenadas espaciales, GUI grounding, graficos densos) no sufren ruido de cuantizacion. Solo se cuantizan las 448 proyecciones lineales 2D del bloque de texto, con busqueda MSE por micro-bloque de 32 pesos sobre escalas E8M0.

El resultado declarado es un SQNR medio de 18,948 dB (minimo 17,99 dB) y carga limpia en vLLM con `compressed-tensors`, con licencia Apache-2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (Qwen3VLForConditionalGeneration): 64 capas de texto densas (`hidden_size=5120`, `intermediate_size=25600`) + vision encoder con DeepStack Merger |
| Parametros totales | 32B (modelo base Qwen3-VL-32B-Instruct); el recuento no esta verificado en el repo |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | OCP MXFP4 (W4A16, group_size=32, escalas E8M0 con busqueda MSE de 3 candidatos); BF16 nativo en modulos sensibles; compatible con Marlin y ROCm |
| Idiomas soportados | Ingles, chino y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (5 shards, 1506 tensores), libreria vllm, formato `compressed-tensors` |

## Arquitectura y entrenamiento

El modelo base es un VLM denso de Qwen con dos componentes: un bloque de texto de 64 capas transformer (`hidden_size=5120`, `intermediate_size=25600`) y un vision encoder con DeepStack Merger (351 tensores bajo `model.visual.*`) que aporta capacidades nativas de OCR, comprension de GUI y video. El checkpoint cuantizado conserva 448 proyecciones lineales 2D cuantizadas (15,44 GiB) y 4,01 GiB en modulos BF16 nativos.

La innovacion tecnica de esta build es el esquema de cuantizacion: cada micro-bloque de 32 pesos busca entre tres candidatos de escala E8M0 (`{E_base - 1, E_base, E_base + 1}`) minimizando el error cuadratico medio, lo que produce un SQNR medio de 18,948 dB (RMSE aproximado del 11,29%) y un minimo de 17,99 dB. Ademas, se preservan al 100% en BF16 los 351 tensores del vision encoder y DeepStack Merger, los embeddings no atados de 152K, el `lm_head` y las 128 QK-Norms y Layer Norms, evitando degradacion en tareas de percepcion fina. El proceso se ejecuto desde el commit fijado `0cfaf48183f594c314753d30a4c4974bc75f3ccb` con cuantizacion en streaming, validacion estructural (`scripts/validate_artifact.py`), `SHA256SUMS` y `quantization-run.json`. No se dispone de detalles sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text).
- Comprension de imagen y video (pipeline `image-text-to-text`, tags de vision).
- OCR de alta precision, gracias a la preservacion en BF16 del vision encoder.
- GUI agent y grounding espacial: localizacion de elementos de interfaz y coordenadas.
- Comprension de graficos y documentos densos.
- Soporte multilingue: ingles, chino y otros idiomas (tag `multilingual`).
- Conversacional multi-turno (tag `conversational`).
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni modo thinking.

## Casos de uso

- Digitalizacion de documentos y OCR en produccion: el modelo procesa imagenes de documentos y extrae texto estructurado; la preservacion en BF16 del vision encoder evita errores de reconocimiento en tipografias pequenas y tablas densas.
- Agentes de interfaz grafica (GUI agents): gracias a las capacidades de grounding espacial y coordenadas, puede interpretar capturas de pantalla y decidir clics o rutas de navegacion en flujos automatizados de escritorio o web.
- Analisis de graficos y dashboards: interpreta graficos de barras, lineas y tablas para generar resumenes o responder preguntas sobre datos visualizados, sin la perdida de precision que introduciria cuantizar el encoder visual.
- Asistencia multimodal en atencion al cliente: gestiona conversaciones multi-turno con imagenes adjuntas (capturas de error, fotos de productos) en un unico GPU de 24 GB, lo que reduce coste de despliegue frente al BF16 de 62 GiB.
- Comprension de video para moderacion o indexacion: el modelo base soporta video; en esta build cuantizada puede ejecutarse en hardware consumer de gama alta (RTX 5090/4090) para extraer descripciones y etiquetas de clips.
- Despliegue en infraestructura AMD ROCm: al ser OCP MXFP4 con soporte ROCm, permite servir el VLM en GPUs AMD de 24 GB donde las builds NVFP4 no son viables.
- Evaluacion comparativa de fidelidad de cuantizacion: util como referencia para medir el impacto del SQNR (18,948 dB) en tareas de percepcion frente a la variante NVFP4 (20,464 dB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento declarados son metricas de fidelidad de cuantizacion:

| Metrica | Qwen3-VL-32B-Instruct (BF16) | MXFP4 (esta build) | NVFP4 (hermana) |
|---|---|---|---|
| Tamano safetensors | 62,13 GiB | 19,45 GiB (-68,7%) | 20,36 GiB (-67,2%) |
| SQNR lineal medio | Referencia | 18,948 dB | 20,464 dB |
| SQNR minimo | Referencia | 17,99 dB | No disponible |
| RMSE aproximado | Referencia | 11,29% | No disponible |

## Requisitos de hardware

- VRAM estimada para pesos: 19,45 GiB (20,88 GB) en MXFP4; el BF16 de referencia requiere 62,13 GiB.
- GPU recomendadas: 1x 24 GB en Blackwell, Marlin W4A16 (Ampere/Hopper) o AMD ROCm; el BF16 necesita 1x 80 GB A100/H100 o 2x 48 GB.
- Cabe en GPU consumer: si, en RTX 5090 (32 GB) y, con margen ajustado para KV cache, en RTX 4090 (24 GB) mediante Marlin W4A16.
- Opciones de despliegue: vLLM con `compressed-tensors` (soporte nativo declarado, carga sin avisos en las 64 capas densas); no se documentan otras opciones como llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/Qwen3-VL-32B-Instruct-MXFP4 | 32B denso | No disponible | MXFP4, 19,45 GiB | Apache-2.0 | Hugging Face (vLLM) |
| IteraCompute/Qwen3-VL-32B-Instruct-NVFP4 | 32B denso | No disponible | NVFP4, 20,36 GiB | Apache-2.0 | Hugging Face (vLLM) |
| Qwen/Qwen3-VL-32B-Instruct (BF16) | 32B denso | No disponible | BF16, 62,13 GiB | Apache-2.0 | Hugging Face |

La diferencia clave entre las dos builds cuantizadas es el compromiso entre fidelidad y versatilidad: NVFP4 ofrece mayor SQNR (20,464 dB frente a 18,948 dB) pero esta orientada a NVIDIA Blackwell, mientras que MXFP4 es un formato abierto OCP con soporte en Blackwell, Marlin (Ampere/Hopper) y AMD ROCm. No se dispone de comparativas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce ruido en las 448 proyecciones lineales del bloque de texto (SQNR medio 18,948 dB, RMSE aproximado del 11,29%), lo que puede degradar tareas de razonamiento o generacion de codigo frente al BF16.
- El recuento de parametros de 32B no esta verificado en el repo; no debe inferirse VRAM adicional a partir de el.
- No hay benchmarks publicados que cuantifiquen la perdida real en MMLU, HumanEval, OCR o grounding tras la cuantizacion.
- La longitud de contexto no se documenta en la informacion disponible, lo que impide planificar el consumo de KV cache en produccion.
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones especificas en esta build.
- Sesgos conocidos del modelo base no documentados en la informacion proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-VL-32B-Instruct.
- La carga requiere una version de vLLM con soporte para `compressed-tensors` y OCP MXFP4; no se documentan alternativas de inferencia.
- El soporte de tool calling y agentes multi-paso no esta confirmado para esta build en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IteraCompute/Qwen3-VL-32B-Instruct-MXFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Build hermana NVFP4: https://huggingface.co/IteraCompute/Qwen3-VL-32B-Instruct-NVFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
