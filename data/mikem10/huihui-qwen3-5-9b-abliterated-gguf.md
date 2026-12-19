# MikeM10/Huihui-Qwen3.5-9B-abliterated-GGUF

## Resumen

Huihui-Qwen3.5-9B-abliterated-GGUF es una cuantizacion en formato GGUF del modelo Huihui-Qwen3.5-9B-abliterated, una variante "abliterated" (sin mecanismos de rechazo) del Qwen3.5-9B. El repositorio lo publica el usuario MikeM10, aunque la model card indica que las cuantizaciones fueron generadas por mradermacher a partir del modelo base de huihui-ai. El modelo cuenta con 8.953.803.264 parametros (~8,95B) y licencia Apache 2.0.

La relevancia de esta ficha radica en que ofrece una version cuantizada en GGUF de un modelo de ~9B parametros sin censura, pensada para ejecucion local en hardware de consumo mediante llama.cpp, Ollama o motores compatibles con GGUF. El repo ocupa 82,6 GB e incluye 14 ficheros GGUF con cuantizaciones desde Q2_K (3,7 GB) hasta f16 (18,0 GB), ademas de dos ficheros mmproj (multi-modal) que sugieren soporte de entrada multimodal en el modelo base.

No se dispone de informacion sobre la longitud de contexto, la arquitectura interna detallada ni los datos de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-9B; arquitectura interna no detallada en la informacion) |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (segun metadatos) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones) y safetensors en el modelo base |
| Tamano del repo | 82,6 GB |
| Pipeline | no disponible |
| Libreria | transformers |
| Modelo base | huihui-ai/Huihui-Qwen3.5-9B-abliterated |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. Se sabe que deriva de Qwen3.5-9B, un modelo de ~8,95B parametros, y que ha sido sometido a un proceso de "abliteration" por parte de huihui-ai, una tecnica de edicion de pesos que elimina o reduce la direccion de rechazo en los modelos de lenguaje para disminuir las negativas a peticiones. No se especifican datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

Las cuantizaciones GGUF fueron generadas por mradermacher con quantize_version 2 y output_tensor_quantised 1, e incluyen ficheros mmproj (multi-modal supplement) que indican que el modelo base soporta entrada multimodal (probablemente vision). Existen tambien cuantizaciones ponderadas/imatrix en el repositorio mradermacher/Huihui-Qwen3.5-9B-abliterated-i1-GGUF.

## Capacidades

- Generacion de texto conversacional en ingles (tag "conversational").
- Modelo "abliterated" / "uncensored": reduce los rechazos del modelo original ante peticiones sensibles.
- Soporte multimodal: la presencia de ficheros mmproj-Q8_0 y mmproj-f16 indica capacidad de entrada multimodal (imagenes) en el modelo base.
- Compatible con endpoints (tag "endpoints_compatible").
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- Capacidades multilingues: solo se declara ingles ("en"); no se confirma soporte de otros idiomas.

## Casos de uso

- Inferencia local en hardware de consumo: las cuantizaciones Q4_K_S (5,4 GB) y Q4_K_M (5,7 GB) permiten ejecutar el modelo en GPUs de 8-12 GB de VRAM mediante llama.cpp u Ollama, ideal para desarrollo y pruebas sin depender de la nube.
- Generacion de texto conversacional en ingles sin filtros: el proceso de abliteration lo hace adecuado para aplicaciones donde se requiere reducir rechazos ante contenido sensible, como investigacion de seguridad o generacion creativa sin restricciones.
- Analisis de imagenes con cuantizacion multimodal: usando los ficheros mmproj junto con un GGUF de texto, se puede realizar descripcion de imagenes o extraccion de informacion visual en local.
- Prototipado de pipelines de IA generativa: al ser compatible con endpoints y con la libreria transformers, se puede integrar en entornos de desarrollo para validar flujos conversacionales antes de pasar a modelos mayores.
- Evaluacion de tecnicas de abliteration: investigadores pueden comparar el comportamiento del modelo abliterated frente al Qwen3.5-9B original usando las distintas cuantizaciones (desde Q2_K hasta f16) para medir el impacto de la cuantizacion en la calidad.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse completamente en local con GGUF, es adecuado para aplicaciones donde los datos no pueden salir del entorno, como analisis de documentos internos en ingles.
- Fine-tuning o adaptacion: el modelo base en safetensors (huihui-ai/Huihui-Qwen3.5-9B-abliterated) puede servir como punto de partida para ajuste fino con transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano del fichero GGUF, aproximado):
  - Q2_K: 3,7 GB
  - Q3_K_S: 4,4 GB; Q3_K_M: 4,7 GB; Q3_K_L: 4,9 GB
  - IQ4_XS: 5,2 GB
  - Q4_K_S: 5,4 GB; Q4_K_M: 5,7 GB (recomendados por el autor como "fast")
  - Q5_K_S: 6,4 GB; Q5_K_M: 6,6 GB
  - Q6_K: 7,5 GB
  - Q8_0: 9,6 GB
  - f16: 18,0 GB
  - Ficheros mmproj (multimodal): 0,7 GB (Q8_0) y 1,0 GB (f16), que se suman a la cuantizacion de texto.
- GPU recomendadas: no se especifican en la informacion. Por tamano de pesos, las cuantizaciones Q4_K_S/Q4_K_M caben en GPUs consumer de 8-12 GB (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4090). Las cuantizaciones Q8_0 y f16 requieren GPUs de 16-24 GB o superiores (RTX 4090 24 GB, A100, H100).
- Cabe en consumer GPU: si, las cuantizaciones Q2_K a Q5_K_M caben en GPUs de 8-12 GB; Q6_K y Q8_0 requieren 12-16 GB o mas.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, y motores compatibles con GGUF. El tag "endpoints_compatible" sugiere compatibilidad con endpoints tipo API. No se confirma soporte de vLLM o TGI para GGUF en la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables explicitos en la informacion proporcionada. Como referencia estructural, el modelo deriva de Qwen3.5-9B (huihui-ai/Huihui-Qwen3.5-9B-abliterated), del cual es una cuantizacion GGUF; no se conocen en la informacion otros modelos de la misma categoria con datos comparables.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-Qwen3.5-9B-abliterated-GGUF (este) | ~8,95B | no disponible | apache-2.0 | GGUF | Hugging Face (MikeM10) |
| Huihui-Qwen3.5-9B-abliterated (base) | ~8,95B | no disponible | apache-2.0 | safetensors | Hugging Face (huihui-ai) |
| Qwen3.5-9B (original) | ~8,95B | no disponible | apache-2.0 | safetensors | Hugging Face (Qwen) |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; el proceso de abliteration puede alterar el comportamiento del modelo y su alineacion.
- Riesgo de alucinacion: no se cuantifica en la informacion; los modelos abliterated pueden presentar mayor tendencia a generar contenido no verificado al reducirse los mecanismos de rechazo.
- Limitaciones de contexto o idioma: solo se declara ingles ("en"); la longitud de contexto no esta disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base es una modificacion de Qwen3.5-9B; conviene revisar la licencia original en https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad; no hay benchmarks publicados; las cuantizaciones de baja calidad (Q2_K, Q3_K_M) pueden degradar el rendimiento; el autor del repo (MikeM10) no es el generador original de las cuantizaciones (mradermacher); el contenido "uncensored" puede ser inadecuado para aplicaciones comerciales con requisitos de moderacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MikeM10/Huihui-Qwen3.5-9B-abliterated-GGUF
- Modelo base (huihui-ai): https://huggingface.co/huihui-ai/Huihui-Qwen3.5-9B-abliterated
- Cuantizaciones imatrix (mradermacher): https://huggingface.co/mradermacher/Huihui-Qwen3.5-9B-abliterated-i1-GGUF
- Pagina de cuantizaciones GGUF (mradermacher): https://huggingface.co/mradermacher/Huihui-Qwen3.5-9B-abliterated-GGUF
- Licencia del modelo original: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos (mradermacher): https://huggingface.co/mradermacher/model_requests
