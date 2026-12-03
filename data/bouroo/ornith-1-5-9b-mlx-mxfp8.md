# bouroo/Ornith-1.5-9B-mlx-mxfp8

## Resumen

Ornith-1.5-9B-mlx-mxfp8 es una cuantizacion nativa en formato MLX MXFP8 del modelo multimodal Ornith-1.5-9B, desarrollado originalmente por ornith-ai y empaquetado por el usuario bouroo para su ejecucion en Apple Silicon. Se trata de un modelo de generacion de texto e imagenes con arquitectura hibrida de atencion (`qwen3_5`), 9.409.813.744 parametros totales y una ventana de contexto de 262.144 tokens. El paquete pesa 10,15 GB en disco con un coste efectivo de 8,414 bits por peso.

El modelo resuelve el problema de desplegar un modelo multimodal de ~9.65B en un solo dispositivo Apple Silicon con la minima desviacion posible respecto al original en bf16. Frente a la variante de 4 bits del mismo autor (mxfp4), esta version sacrifica 3,2 GiB adicionales de huella en disco a cambio de mayor fidelidad en recuperacion de contexto largo, edicion fina de codigo y entradas multimodales, donde el error de cuantizacion se acumula a traves del torre de vision.

Es relevante ahora porque permite ejecutar un modelo de contexto muy largo con vision en Macs con memoria unificada, usando LM Studio 1.15.2 o mlx-vlm 0.8.0+, sin conversion adicional. La licencia MIT heredada del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_5` hibrida (atencion completa en 8 de 32 capas, atencion lineal en el resto) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (heredada del modelo base) |
| Tipos de cuantizacion | MXFP8, grupo de 32; cuerpo, embed y LM head en mxfp8; torre de vision y normas en fp16 |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), 202 tensores cuantizados mxfp8 y 558 tensores fp16 sin cuantizar |
| Tamano en disco | 9,46 GiB (10,15 GB) |
| Bits efectivos por peso | 8,414 |
| Libreria | mlx (mlx-vlm 0.8.0+) |
| Requisitos | Apple Silicon, LM Studio 1.15.2 con motor MLX verificado |

## Arquitectura y entrenamiento

La arquitectura es `qwen3_5`, un transformer hibrido que combina atencion completa en 8 de sus 32 capas con atencion lineal en las 24 restantes. Esta mezcla reduce el coste computacional y de memoria en contextos largos manteniendo la capacidad de recuperacion de informacion a distancia mediante las capas de atencion completa. El modelo incorpora ademas una torre de vision con 333 tensores en fp16 que procesa entradas de imagen.

Sobre el entrenamiento no se dispone de informacion en la documentacion proporcionada: no se detalla el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. El modelo base incluye una cabeza de borrador MTP (multi-token prediction) de 243M de parametros que esta cuantizacion omite deliberadamente: `mlx_vlm` elimina esas claves en su pase de sanitize y su presencia altera la heuristica de conversion de RMSNorm del cargador, por lo que se descartan a costa de perder el drafting especulativo. Las normas se pre-desplazan `+1` y las `conv1d` se pre-transponen al layout de MLX, de modo que el pase de sanitize del cargador es idempotente.

## Capacidades

- Generacion de texto conversacional y razonamiento.
- Procesamiento de imagen y texto combinados (modelo multimodal con torre de vision).
- Generacion y edicion de codigo, con fidelidad reforzada en ediciones finas segun el autor.
- Recuperacion en contexto largo gracias a los 262.144 tokens de ventana.
- Capacidades multilingues limitadas al ingles segun la model card.
- Soporte de chat completions via endpoint `/v1` en LM Studio.
- No se documenta soporte explicito de tool calling, function calling ni modo thinking en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos con imagenes: el modelo puede ingerir contratos, informes o papers de hasta 262K tokens junto con figuras y tablas, aprovechando la ventana larga y la torre de vision para responder preguntas sobre el contenido combinado.
- Asistente de codigo en local para desarrolladores con Mac: integrado via LM Studio o mlx-vlm, permite edicion fina de codigo sin enviar el codigo a servicios externos, lo que resulta adecuado por la licencia MIT y la ejecucion en un solo dispositivo.
- Revision de capturas de pantalla y diagramas tecnicos: la entrada multimodal permite describir, transcribir o depurar interfaces y esquemas graficos directamente desde la imagen.
- Procesamiento por lotes de documentacion con contexto largo: al caber en ~10 GiB de pesos, se puede mantener residente en memoria unificada y procesar secuencias largas de forma secuencial sin recargar el modelo.
- Prototipado de agentes conversacionales multi-turno: la ventana de 262K tokens permite conservar historiales extensos de conversacion con imagenes intercaladas, adecuado para demos y validacion de producto en hardware de sobremesa.
- Investigacion sobre cuantizacion: el paquete incluye scripts (`verify.py`, `quality.py`, `census.py`, `convert.py`) que permiten reproducir la receta y medir NLL/top-1, util para estudiar el impacto de MXFP8 frente a MXFP4 en modelos multimodales.

## Benchmarks y rendimiento

El autor publica metricas de calidad medidas con teacher forcing sobre generaciones greedy propias (3 prompts de codigo/razonamiento, 160 tokens cada uno):

| Metrica | mxfp8 | mxfp4 (referencia 4 bits) |
|---|---|---|
| NLL | 0,736 | 0,671 |
| Top-1 | 0,803 | 0,805 |
| 4-grama repetido mas largo | 1,4% | 1,2% |

| Verificacion | Resultado |
|---|---|
| Claves del arbol de parametros | 962/962, cero faltantes, cero extra, cero desajustes de dtype |
| Tiempo de carga en LM Studio | 14 s |
| Tamano residente | 9,48 GiB |
| Chat completions via `/v1` | si |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~9,48 GiB residentes en LM Studio; ~10 GiB de pesos en disco.
- Hardware objetivo: Apple Silicon (serie M) con memoria unificada suficiente; el autor no especifica un minimo exacto, pero se recomienda al menos 16 GB para dejar margen al sistema y al contexto.
- GPU dedicadas (A100, H100, RTX 4090): no aplica, el paquete es MLX y esta pensado para Apple Silicon.
- Cabe en GPU de consumo: si, en Macs con memoria unificada; no en GPUs NVIDIA/AMD por el formato MLX.
- Despliegue: mlx-vlm 0.8.0+ y LM Studio 1.15.2 con motor MLX (carga directa sin conversion). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se reporta un tiempo de carga de 14 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-9B-mlx-mxfp8 (este) | 9,41B | 262K | MLX MXFP8 | MIT | Multimodal, Apple Silicon, ~10,15 GB |
| Ornith-1.5-9B-mlx-mxfp4 | no disponible | 262K | MLX MXFP4 | MIT | Variante 4 bits del mismo autor, ~3,2 GiB menos, NLL 0,671 |
| ornith-ai/Ornith-1.5-9B (base) | 9,65B | 262K | bf16 | MIT | Modelo original sin cuantizar, incluye cabeza MTP |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; el rendimiento en castellano no esta garantizado.
- La cabeza MTP esta excluida, por lo que se pierde el drafting especulativo y el rendimiento de decodificacion puede ser inferior al del modelo base.
- En las tres pruebas medidas, MXFP8 no mejora el NLL frente a MXFP4 (0,736 frente a 0,671); su ventaja es la fidelidad en escenarios no cubiertos por esas pruebas (contexto largo, edicion fina, multimodal), no una mejora general demostrada.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan mitigaciones especificas.
- Sesgos conocidos: no documentados en la informacion disponible.
- Restricciones de licencia: MIT permite uso comercial, pero se hereda del modelo base y conviene verificar los terminos del modelo original.
- Dependencia estricta de mlx-vlm 0.8.0+ y del motor MLX de LM Studio 1.15.2; versiones anteriores pueden fallar en la carga de normas.
- El error de cuantizacion puede acumularse en entradas multimodales, ya que la torre de vision en fp16 alimenta un cuerpo de texto cuantizado.
- Solo 4 descargas y 1 like en el momento de la consulta: ecosistema de validacion muy reducido.

## Enlaces

- Hugging Face: https://huggingface.co/bouroo/Ornith-1.5-9B-mlx-mxfp8
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Variante 4 bits: https://huggingface.co/bouroo/Ornith-1.5-9B-mlx-mxfp4
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion disponible.
