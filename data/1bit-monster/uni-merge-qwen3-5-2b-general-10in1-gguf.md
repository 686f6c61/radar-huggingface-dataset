# 1bit-MONSTER/Uni-Merge-Qwen3.5-2B-General-10in1-GGUF

## Resumen

Uni-Merge-Qwen3.5-2B-General-10in1-GGUF es la conversion a formato GGUF del checkpoint fusionado inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1, un modelo denso de 2B parametros construido sobre Qwen/Qwen3.5-2B mediante la fusion de diez checkpoints comunitarios con la tecnica CADS-Flow. El trabajo de cuantizacion y publicacion lo firma 1bit-MONSTER, que convierte los safetensors en BF16 desde el repositorio fuente y genera dos variantes: Q8_0 (cuantizacion "peak" publicitada) y Q4_K_M (advertencia explicita de calidad por debajo del umbral del 95 % mismo top-1).

El checkpoint original combina atencion lineal gated delta-net con atencion completa en 24 capas, con ventana de contexto de 262.144 tokens y vocabulario de 248.320 entradas. La variante GGUF es exclusivamente de texto: el torre de vision multimodal del modelo base queda excluida, y el bloque MTP (multi-token prediction) aparece integrado en el fichero GGUF sin archivo mmproj o MTP separado.

Es relevante como opcion de despliegue local para entornos con hardware modesto o CPU, ya que el archivo Q8_0 ocupa 1.980,47 MiB y el Q4_K_M 1.261,69 MiB, con trazabilidad completa de hashes SHA-256 de origen, conversion y cuantizacion. Al ser un modelo recien publicado (diciembre de 2026) con 0 descargas y 0 likes, la validacion independiente en produccion es practicamente inexistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido denso: atencion lineal gated delta-net + atencion completa (Qwen3_5ForConditionalGeneration / qwen35) |
| Parametros totales | 1.942.653.248 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q8_0 (97,941 % mismo top-1 frente a BF16) y Q4_K_M (89,118 % mismo top-1, por debajo del umbral del 95 %) |
| Idiomas soportados | No disponible (no declarados en la model card; la plantilla y el tokenizador son identicos a los de Qwen3.5) |
| Licencia | Apache-2.0 (sujeta a las licencias upstream de los diez checkpoints fusionados) |
| Formato de pesos | GGUF (tambien disponible el repositorio fuente en safetensors BF16) |

Detalles adicionales de arquitectura extraidos de la documentacion: 24 capas, dimension oculta 2.048, 8 cabezas de atencion y 2 cabezas KV en la atencion completa, 16 cabezas key/value en la atencion lineal, vocabulario de 248.320 tokens.

## Arquitectura y entrenamiento

El modelo es un decodificador denso de 2B parametros con arquitectura hibrida que alterna capas de atencion lineal gated delta-net (16 cabezas key/value) con capas de atencion completa estandar (8 cabezas de atencion y 2 cabezas KV). Este diseno permite mantener una ventana de 262.144 tokens con coste de estado decreciente en las capas lineales, lo que reduce la memoria de clave/valor frente a un transformer atencion-completa equivalente. La plantilla de chat y el tokenizador son byte a byte identicos al modelo base Qwen3.5 en la revision fuente.

El entrenamiento del checkpoint original no se detalla en la informacion disponible: el modelo se obtiene por fusion (model merging) de diez checkpoints comunitarios especialistas sobre Qwen/Qwen3.5-2B usando CADS-Flow. No constan datos de tokens de entrenamiento, composicion del dataset ni procesos de RLHF o DPO. La innovacion principal es precisamente el proceso de merge, ademas de las mejoras de atencion del propio Qwen3.5. La conversion a GGUF se realizo con convert_hf_to_gguf.py (commit ba8cc9a5a2155a051af9c2b2cec977bc6ffd44df) en modo BF16 y posterior llama-quantize; el bloque MTP esta presente en el GGUF y la torre de vision se ha eliminado.

## Capacidades

- Generacion de texto conversacional a partir de una plantilla y tokenizador identicos a Qwen3.5.
- Razonamiento multi-paso y modos de pensamiento: la documentacion del proyecto 1bit-MONSTER evalua el modelo con "thinking off" como configuracion de referencia, por lo que el modo de razonamiento (etiquetas think) esta soportado.
- Contexto largo: hasta 262.144 tokens declarados, permitido por la atencion lineal hibrida.
- Capacidades multilingues: no disponibles (la model card no lista idiomas; solo se puede inferir el comportamiento del tokenizador de Qwen3.5).
- Vision multimodal: NO soportada en esta variante GGUF (la torre de vision se excluyo expresamente).
- Soporte de tool calling / function calling: no declarado en la informacion disponible.
- Soporte de agentes: no declarado en la informacion disponible.
- Prediccion multi-token (MTP): el bloque MTP esta presente en el GGUF, aunque no se documenta la API de uso.

## Casos de uso

- Asistente conversacional local en CPU: el Q4_K_M ocupa 1.261,69 MiB y el Q8_0 1.980,47 MiB, permitiendo desplegar un chatbot de 2B parametros con contexto muy largo en maquinas sin GPU dedicada, usando llama-server.
- Analisis de documentos extensos en local: la ventana de 262.144 tokens permite procesar libros, actas, contratos o volcados de logs sin trocear, siempre que la memoria disponible aguante el cache KV.
- Prototipado de pipelines RAG en entornos sin GPU: la cuantizacion Q8_0 mantiene un 97,941 % de mismo top-1 frente a BF16, lo que la hace apta para evaluar calidad de respuestas en pruebas sinteticas antes de escalar a modelos mayores.
- Evaluacion de tecnicas de model merging: el repositorio documenta hashes y metricas de fidelidad de cuantizacion, sirviendo como caso reproducibile para investigar CADS-Flow y la degradacion por cuantizacion.
- Despliegue en entornos air-gapped: el fichero GGUF es autocontenido (sin mmproj ni archivos auxiliares), faciliando distribuirlo a plantas o redes aisladas sin dependencias de descargas adicionales.
- Ejecucion con el motor HRX de 1bit-MONSTER: la model card incluye la ruta "1bit serve -m ... --device hrx" como via oficial de ejecucion con aceleracion propietaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica tecnicamente medida y documentada es la fidelidad de cuantizacion frente al BF16 de referencia:

| Fichero | Tamano (B) | Mismo top-1 vs BF16 | Peor de 8 chunks | Veredicto |
|---|---:|---|---:|---|
| Uni-Merge-Qwen3.5-2B-General-10in1-Q8_0.gguf | 2.076.675.488 | 97,941 ± 0,314 % | 97,255 % | PASS — cuantizacion peak publicitada |
| Uni-Merge-Qwen3.5-2B-General-10in1-Q4_K_M.gguf | 1.322.978.720 | 89,118 ± 0,690 % | 89,118 % | FAIL (<95 %; advertencia explicita) |

Metodologia: llama-perplexity --kl-divergence en CPU con 4 hilos (commit ba8cc9a5a2155a051af9c2b2cec977bc6ffd44df), corpus wikitext-2, 8 chunks de 512 tokens = 2.040 tokens evaluados. La referencia BF16 pesa 3.897.388.448 B (sha256 6ed557baf3d0cff9543f9f4448c87a42480a7498d095bd6b63b9b1888e8e9ede). Adicionalmente, un test de ruta Loom local sobre una copia Q4_K_M con layout partido (24 prompts × 24 tokens, greedy, thinking off) dio un mismo top-1 por posicion del 93,28 % (472/506), tambien por debajo del umbral del 95 % de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: Q8_0 aproximadamente 1.980,47 MiB solo de pesos; Q4_K_M aproximadamente 1.261,69 MiB. Hay que sumar el cache KV segun la longitud de contexto (crece con el contexto efectivo pero la atencion lineal reduce la fraccion correspondiente; valor exacto no disponible).
- GPU recomendadas: no documentadas en la model card; el modelo se ha validado en CPU (4 hilos para las mediciones de cuantizacion) y con la ruta "hrx" propietaria de 1bit-MONSTER. No se indican GPU concretas como A100, H100 o RTX 4090.
- Cabe en GPU consumer: si, cualquier GPU con 3 GB o mas de VRAM puede cargar el Q4_K_M; una tarjeta con 6-8 GB o mas permite ademas cache KV extendido. No hay datos especificos del autor sobre RTX 4060, 4090, etc.
- Opciones de despliegue: llama.cpp (llama-server -m archivo.gguf -c 4096), "1bit serve -m ... --device hrx", y cualquier loader GGUF compatible con la arquitectura qwen35. No se documenta soporte en vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles (las mediciones publicadas no reportan tok/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato disponible | Notas |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-2B-General-10in1 (este GGUF) | 1.942.653.248 (denso) | 262.144 | Apache-2.0 | GGUF (Q8_0, Q4_K_M), safetensors BF16 | Fusion de 10 checkpoints con CADS-Flow; sin vision en GGUF |
| inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1 | Igual (checkpoint fuente) | 262.144 | Apache-2.0 | Safetensors BF16 | Incluye la torre de vision original |
| Qwen/Qwen3.5-2B | No disponible | No disponible | Apache-2.0 | No disponible | Modelo base sobre el que se construye el merge |
| Otras cuantizaciones GGUF de 2B (Llama, Gemma, Qwen) | 1,5-3B | Variable | Variable | GGUF | No hay datos comparativos en la informacion proporcionada |

No se dispone de comparativas cuantitativas con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Q4_K_M esta declarado oficialmente por debajo del umbral de calidad de 1bit-MONSTER: 89,118 % de mismo top-1 frente a BF16, y 93,28 % en el test de ruta Loom. Para usos sensibles a la fidelidad del modelo deberia usarse Q8_0 (97,941 %).
- El modelo es texto unicamente en este GGUF: no puede procesar imagenes aunque el checkpoint fuente original soporte multimodalidad.
- Sin benchmarks publicados de calidad (MMLU, HumanEval, etc.): no hay evidencia externa sobre razonamiento, codigo o matematicas.
- Es una fusion empirica de diez checkpoints comunitarios sin trazabilidad publica del proceso de entrenamiento ni de los datasets. El riesgo de alucinacion no ha sido evaluado.
- Idiomas no declarados: no se garantiza calidad en castellano ni en otros idiomas distintos del comportamiento de Qwen3.5.
- Soporte de tool calling, agentes y API de MTP no documentado; la plantilla de chat es la de Qwen3.5 pero el proyecto no describe integraciones.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha: no existe validacion independiente en produccion.
- La licencia Apache-2.0 esta sujeta a las licencias upstream de los diez checkpoints fusionados y del modelo base; hay que conservar atribuciones al redistribuir.
- El autor no especifica requisitos de GPU ni medidas de latencia, por lo que el despliegue en produccion requiere validacion propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Uni-Merge-Qwen3.5-2B-General-10in1-GGUF
- Repositorio del modelo fuente: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1
- Revision fijada del modelo fuente: eef1090758d8150b534431821e2dec3d1289f34a
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Perfil del autor: https://huggingface.co/inclusionAI
- Repositorio del cuantizador: https://github.com/1bit-MONSTER
- No se proporcionan enlaces a papers, blogs, demos ni otros repositorios en la informacion disponible.
