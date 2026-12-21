# IteraCompute/Qwen3-VL-32B-Instruct-NVFP4

## Resumen

IteraCompute/Qwen3-VL-32B-Instruct-NVFP4 es una cuantizacion NVFP4 (W4A16) del modelo multimodal Qwen3-VL-32B-Instruct de Qwen, publicada por IteraCompute bajo licencia Apache-2.0. Se trata de un modelo denso de vision-lenguaje de 32B parametros con 64 capas de texto (`hidden_size=5120`, `intermediate_size=25600`) y un codificador visual con 351 tensores (`model.visual.*`) orientado a OCR, comprension de video y agentes GUI.

El checkpoint reduce el peso de 62,13 GiB en BF16 a 20,36 GiB (-67,2%), lo que permite desplegarlo en una unica GPU de 24-32 GB (RTX 5090, RTX 4090 o A100). La cuantizacion afecta a 448 proyecciones lineales 2D con formato NVFP4 E2M1 (`group_size=16`), escalas FP8-E4M3 por bloque y `weight_global_scale` en FP32, manteniendo en BF16 nativo el codificador visual completo, `embed_tokens`, `lm_head` y todas las normas QK/LayerNorm.

Su relevancia es practica: demuestra que un modelo de 32B con capacidades de vision y grounding GUI puede ejecutarse en hardware de consumo o en una sola A100 manteniendo una fidelidad de cuantizacion medida de 20,464 dB de SQNR medio, con soporte directo en vLLM mediante `compressed-tensors`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (Qwen3VLForConditionalGeneration); 64 capas de texto, `hidden_size=5120`, `intermediate_size=25600`, codificador visual con 351 tensores |
| Parametros totales | 32B (segun nombre del modelo base); recuento no verificado en la informacion disponible |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 E2M1 con `group_size=16`, escalas FP8-E4M3 y `weight_global_scale` FP32 (W4A16); modulos sensibles en BF16 nativo; formato `compressed-tensors` |
| Idiomas soportados | Ingles (en), chino (zh) y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (5 shards, 1.954 tensores; 20,36 GiB / 21,86 GB) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-VL-32B-Instruct, un transformer denso de 32B parametros con 64 capas de texto y un codificador visual integrado mediante DeepStack Merger. La arquitectura combina procesamiento de imagen y texto en un pipeline `image-text-to-text` con soporte nativo de OCR, comprension de video y grounding para agentes GUI. El checkpoint de IteraCompute no reentrena el modelo: es una cuantizacion post-entrenamiento derivada del commit `0cfaf48183f594c314753d30a4c4974bc75f3ccb` del repositorio oficial.

La cuantizacion aplica NVFP4 a 448 proyecciones lineales 2D (16,35 GiB), dejando 4,01 GiB en BF16 nativo. Los 351 tensores del codificador visual y DeepStack Merger, los 152K de `embed_tokens` y `lm_head` no atados, y las 128 normas QK/LayerNorm se preservan sin cuantizar para evitar degradacion en OCR fino, coordenadas espaciales y grounding GUI. Las escalas globales se cofusionan para permitir carga limpia en vLLM sin avisos en las 64 capas densas. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto multimodal: entrada de imagen y texto, salida de texto conversacional.
- Razonamiento y comprension visual: analisis de imagenes, graficos densos y diagramas.
- OCR de alta precision: el codificador visual se mantiene en BF16 para preservar detalles finos.
- Grounding espacial y agentes GUI: localizacion de elementos de interfaz y coordenadas.
- Comprension de video (segun etiquetas de la model card).
- Soporte multilingue: ingles, chino y otros idiomas.
- Integracion con vLLM mediante `compressed-tensors` para inferencia de produccion.
- Capacidad de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Digitalizacion de documentos con OCR: el modelo procesa imagenes de documentos y extrae texto estructurado; el codificador visual en BF16 evita perdida de precision en caracteres pequenos y tablas.
- Automatizacion de agentes GUI: con grounding espacial, puede identificar botones, campos y coordenadas en capturas de pantalla para controlar aplicaciones de escritorio o web.
- Analisis de graficos y dashboards: interpreta graficos densos y extrae valores o tendencias, util en informes financieros y paneles de monitorizacion.
- Atencion al cliente multimodal: gestiona conversaciones multi-turno con imagenes adjuntas (capturas de error, tickets, productos) en una unica GPU de 24 GB.
- Revision de video para moderacion o catalogacion: la comprension de video permite etiquetar contenido y detectar escenas relevantes en pipelines automatizados.
- Asistente de accesibilidad: describe imagenes y extrae texto de capturas para usuarios con discapacidad visual, desplegado en hardware de consumo.
- Verificacion de calidad en lineas de produccion: inspeccion visual de defectos con inferencia local en una RTX 4090 o A100, sin dependencia de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de fidelidad de cuantizacion:

| Metrica | Valor |
|---|---|
| Tamano safetensors | 20,36 GiB (21,86 GB) |
| Reduccion vs BF16 | -67,2% (frente a 62,13 GiB) |
| SQNR medio de proyecciones lineales | 20,464 dB |
| SQNR minimo | 20,42 dB |
| RMSE aproximado | 9,48% |
| Proyecciones cuantizadas | 448 |
| Shards / tensores | 5 / 1.954 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20,36 GiB solo de pesos; con overhead de KV cache y activaciones, se recomienda una GPU de 24-32 GB.
- GPU recomendadas: 1x RTX 5090 (32 GB), 1x RTX 4090 (24 GB) o 1x A100 (40/80 GB). El formato NVFP4 esta orientado a NVIDIA Blackwell (RTX 5090, PRO 6000, B200).
- Cabe en GPU de consumo: si, en RTX 4090 y RTX 5090 (24-32 GB).
- Opciones de despliegue: vLLM con `compressed-tensors` es la via soportada oficialmente. No se menciona soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.
- Alternativa cross-GPU: la variante MXFP4 hermana (19,45 GiB) soporta Blackwell, Marlin en Hopper/Ampere y AMD ROCm.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | GPU objetivo |
|---|---|---|---|---|---|
| Qwen/Qwen3-VL-32B-Instruct (BF16) | 32B | No disponible | BF16, 62,13 GiB | Apache-2.0 | 1x 80 GB A100/H100 o 2x 48 GB |
| IteraCompute/Qwen3-VL-32B-Instruct-NVFP4 (este) | 32B | No disponible | NVFP4 W4A16, 20,36 GiB | Apache-2.0 | 1x 24-32 GB RTX 5090/4090/A100 |
| IteraCompute/Qwen3-VL-32B-Instruct-MXFP4 | 32B | No disponible | MXFP4, 19,45 GiB | Apache-2.0 | 1x 24 GB Blackwell/Marlin/ROCm |

Las tres variantes comparten arquitectura y capacidades; difieren en formato de cuantizacion, fidelidad (20,464 dB NVFP4 frente a 18,948 dB MXFP4) y compatibilidad de hardware. No se dispone de comparativas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce ruido (RMSE aproximado del 9,48% en proyecciones lineales), aunque el SQNR medio de 20,464 dB es alto para 4 bits.
- El formato NVFP4 depende de NVIDIA Blackwell para maximo rendimiento; en Ampere u Hopper puede requerir rutas alternativas o perder eficiencia.
- El recuento de parametros de 32B proviene del nombre del modelo base y no esta verificado en la informacion disponible.
- No se han publicado evaluaciones de benchmarks del checkpoint cuantizado; el impacto real en tareas de OCR, GUI y video no esta medido publicamente.
- Riesgo de alucinacion inherente a modelos de lenguaje de 32B; no hay datos especificos de mitigacion en la model card.
- Idiomas: soporte confirmado para ingles y chino; el rendimiento en otros idiomas no esta documentado.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-VL-32B-Instruct.
- La longitud de contexto no esta disponible, lo que impide planificar cargas de trabajo con ventanas largas.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/IteraCompute/Qwen3-VL-32B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Variante MXFP4: https://huggingface.co/IteraCompute/Qwen3-VL-32B-Instruct-MXFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
