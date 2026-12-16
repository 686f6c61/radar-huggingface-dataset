# mradermacher/MiniCPM5-2B-heretic-ara-i1-GGUF

## Resumen

MiniCPM5-2B-heretic-ara-i1-GGUF es una cuantizacion en formato GGUF, generada con el metodo imatrix, del modelo fesfes1/MiniCPM5-2B-heretic-ara, una variante "abliterated" (sin censura) de la familia MiniCPM5 de 2B parametros. El modelo base deriva de la arquitectura MiniCPM5 (etiquetada como compatible con llama) y ha sido entrenado sobre datasets de OpenBMB como Ultra-FineWeb, UltraData-Math, UltraData-Code y UltraData-SFT/RL, orientados a contexto largo, tool calling y despliegue en dispositivo. La licencia es Apache 2.0.

El autor de la cuantizacion es mradermacher, conocido por publicar versiones GGUF con imatrix de modelos populares para su uso en llama.cpp y derivados. La relevancia de esta ficha radica en que ofrece una version lista para inferencia local en hardware modesto (2B parametros), con soporte declarado de contexto largo y tool calling, y con el sesgo de seguridad del modelo original eliminado (uncensored/decensored).

No obstante, la informacion disponible es muy limitada: el repositorio tiene 0 descargas y 0 likes, no se publican benchmarks ni especificaciones detalladas de contexto o arquitectura en la model card, por lo que muchos campos de esta ficha quedan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo llama (etiqueta `llama`, familia MiniCPM5); detalles internos no disponibles |
| Parametros totales | 2B (1.552.110 parametros de pesos completos reportados en metadatos del Hub; el nombre indica 2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la etiqueta `long-context` sugiere soporte extendido, sin cifra publicada) |
| Tipos de cuantizacion | GGUF con imatrix: Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q4_0, Q4_1, Q4_K_S, Q4_K_M, IQ4_XS, small-IQ4_NL, Q5_K_S, Q5_K_M, Q6_K, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ1_S, IQ1_M |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion imatrix); el modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia MiniCPM5 de OpenBMB, etiquetada como arquitectura tipo llama (compatible con llama.cpp). No se dispone en la informacion proporcionada de detalles sobre el numero de capas, dimensiones de atencion, mecanismos de atencion (estandar o linear) ni si emplea tecnicas como decodificacion especulativa. El nombre "heretic-ara" indica que se trata de una variante abliterated (abliterated/uncensored), es decir, con las direcciones de rechazo eliminadas mediante tecnicas de abliteration, y "ara" hace referencia al autor del modelo base (fesfes1).

Los datasets declarados en la model card son de OpenBMB: Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code, UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609. Esto sugiere un pipeline de preentrenamiento con datos web filtrados, datos matematicos y de codigo, seguido de SFT y RL orientados a agentes. No se especifica el numero de tokens de entrenamiento, la composicion exacta ni si hubo RLHF o DPO. La cuantizacion imatrix realizada por mradermacher usa una matriz de importancia (imatrix) para mejorar la calidad de las cuantizaciones de baja precision.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento y generacion de codigo (por los datasets UltraData-Code y UltraData-Math).
- Soporte de tool calling / function calling (etiqueta `tool-calling`).
- Capacidades de agente y razonamiento multi-paso (datasets UltraData-SFT-Agent y UltraData-RL).
- Contexto largo (etiqueta `long-context`, sin cifra publicada).
- Orientado a despliegue on-device y edge-ai (etiqueta `on-device`, `edge-ai`).
- Variante sin censura (uncensored/decensored/abliterated): elimina los mecanismos de rechazo del modelo original.
- No se mencionan capacidades de vision, audio ni modo de pensamiento explicito.

## Casos de uso

- Asistente local en dispositivo: al ser un modelo de 2B parametros en GGUF, puede ejecutarse en portatiles y equipos de sobremesa con llama.cpp u Ollama, ofreciendo generacion de texto sin conexion y con baja huella de memoria.
- Agente de tool calling en pipelines ligeros: la etiqueta `tool-calling` y los datasets de agentes permiten integrarlo en flujos que invocan funciones o APIs, con la ventaja de un modelo pequeno que cabe en GPUs consumer.
- Generacion de codigo asistida en entornos con recursos limitados: el entrenamiento con UltraData-Code lo hace adecuado para autocompletado o generacion de fragmentos de codigo en IDE locales.
- Procesamiento de documentos largos en chino o ingles: la etiqueta `long-context` sugiere utilidad para resumen o extraccion sobre textos extensos, aunque la longitud exacta no esta publicada.
- Investigacion sobre modelos sin censura: la variante abliterated permite estudiar el comportamiento de modelos con los mecanismos de rechazo eliminados, util para analisis de seguridad y alineamiento.
- Prototipado rapido de aplicaciones de chat: su tamano reducido y formato GGUF facilitan iterar en local antes de escalar a modelos mayores.
- Educacion y experimentacion: ideal para aprender a desplegar modelos con llama.cpp, probar cuantizaciones imatrix y comparar calidad entre niveles de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: para un modelo de 2B parametros en GGUF, las cuantizaciones Q4_K_M rondarian aproximadamente 1,5-2 GB de memoria; Q8 o Q6 en torno a 2,5-3 GB; las cuantizaciones IQ2/IQ3 por debajo de 1,5 GB. Estas cifras son estimaciones basadas en el tamano del modelo, no datos publicados.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3050, RTX 4060, GTX 1660) puede ejecutar cuantizaciones Q4; GPUs de datacenter (A100, H100) no son necesarias pero funcionarian.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4-8 GB de VRAM, y tambien en CPU via llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF; el modelo base en transformers puede servirse con vLLM o TGI si se dispone de los pesos originales.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiniCPM5-2B-heretic-ara-i1-GGUF (este) | 2B | no disponible | Apache 2.0 | GGUF imatrix | Variante uncensored, en/zh |
| MiniCPM5-2B (base, OpenBMB) | 2B | no disponible | Apache 2.0 (segun familia) | safetensors/GGUF | Modelo original con alineamiento de seguridad |
| Qwen2.5-1.5B-Instruct | 1.5B | 32K (segun documentacion publica) | Apache 2.0 | safetensors/GGUF | Alternativa multilingue con contexto declarado |
| Llama-3.2-1B-Instruct | 1B | 128K (segun documentacion publica) | Llama 3.2 Community License | safetensors/GGUF | Alternativa pequena con contexto largo |

Nota: los datos de los modelos comparativos provienen de conocimiento general y no de la informacion proporcionada; deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Sesgos conocidos: al ser una variante abliterated, el modelo puede generar contenido que el modelo original rechazaria; no se han publicado evaluaciones de sesgo ni de seguridad.
- Riesgo de alucinacion: propio de modelos de 2B parametros; no hay benchmarks que cuantifiquen su fiabilidad.
- Limitaciones de contexto o idioma: solo se declaran ingles y chino; el espanol no esta soportado oficialmente. La longitud de contexto no esta publicada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la variante uncensored puede no ser apta para productos con requisitos de moderacion.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes, sin validacion comunitaria; no hay benchmarks ni evaluaciones de calidad publicadas. La cuantizacion imatrix puede degradar el rendimiento respecto al modelo base en tareas sensibles. El origen "heretic" implica que el modelo no ha pasado filtros de seguridad estandar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/MiniCPM5-2B-heretic-ara-i1-GGUF
- Modelo base: https://huggingface.co/fesfes1/MiniCPM5-2B-heretic-ara
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/MiniCPM5-2B-heretic-ara-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#MiniCPM5-2B-heretic-ara-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor: https://www.nethype.de/
