# mradermacher/Evo-1.0-flash-1.7B-GGUF

## Resumen

Evo-1.0-flash-1.7B es un modelo de lenguaje de 1.720.574.976 parametros (~1,7B) desarrollado por MessialOWO, publicado bajo licencia Apache 2.0. Se trata de un modelo afinado mediante LoRA y posteriormente fusionado (merged) sobre una base no especificada en la informacion disponible, orientado a generacion de texto conversacional y razonamiento con cadena de pensamiento (chain-of-thought). La ficha que nos ocupa corresponde a la cuantizacion GGUF realizada por mradermacher, que facilita su ejecucion en hardware de consumo mediante llama.cpp y derivados.

El modelo declara soporte para chino (zh) e ingles (en), y esta etiquetado como conversacional y de razonamiento paso a paso. Su tamano compacto de 1,7B parametros lo situa en la categoria de modelos ligeros aptos para despliegue en GPU de consumo, portatiles y entornos con recursos limitados, donde un modelo mayor resultaria inviable.

La relevancia actual de esta ficha radica en que ofrece una via practica para ejecutar un modelo conversacional con capacidades de razonamiento en formato GGUF, con un abanico amplio de cuantizaciones (desde Q2_K de 0,9 GB hasta f16 de 3,5 GB) que permiten ajustar el equilibrio entre calidad y consumo de memoria. No se dispone de informacion detallada sobre el proceso de entrenamiento ni sobre resultados de benchmarks en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decoder-only); detalles especificos no disponibles |
| Parametros totales | 1.720.574.976 (~1,7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); pesos originales en safetensors via transformers |

## Arquitectura y entrenamiento

La informacion disponible indica que Evo-1.0-flash-1.7B es un modelo de tipo transformer decoder-only afinado con LoRA y posteriormente fusionado con la base (etiqueta "merged" en la model card). El modelo base declarado en los metadatos es MessialOWO/Evo-1.0-flash-1.7B, que a su vez es el origen de las cuantizaciones. No se especifica en la documentacion proporcionada la arquitectura exacta (familia, numero de capas, dimensiones ocultas, mecanismo de atencion), el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Las etiquetas del modelo incluyen "chain-of-thought", lo que sugiere que fue entrenado o afinado para producir razonamiento paso a paso antes de la respuesta final. No se detalla si emplea etiquetas think explicitas ni el formato exacto de prompt recomendado. Las cuantizaciones GGUF fueron generadas por mradermacher con cuantizacion estatica (quantize_version 2, output_tensor_quantised 1); no se ofrecen variantes con imatrix o ponderadas en el momento de la publicacion.

## Capacidades

- Generacion de texto conversacional multi-turno en chino e ingles.
- Razonamiento con cadena de pensamiento (chain-of-thought), segun la etiqueta del modelo.
- Generacion de texto general y respuesta a instrucciones.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la documentacion.
- Capacidades multilingues limitadas a chino e ingles; no se declara soporte de castellano.
- Capacidades de vision, audio o multimodal: no disponibles.
- Modo thinking explicito: no confirmado; la etiqueta chain-of-thought sugiere razonamiento paso a paso, pero no se detalla el formato.

## Casos de uso

- Asistentes conversacionales ligeros en chino o ingles: el modelo puede gestionar dialogos multi-turno en entornos con poca memoria, al caber en cuantizacion Q4_K_M en torno a 1,2 GB, lo que permite desplegarlo en portatiles y dispositivos de borde.
- Razonamiento paso a paso en tareas acotadas: gracias a su orientacion chain-of-thought, resulta adecuado para problemas de logica sencilla, explicaciones didacticas y descomposicion de tareas donde no se requiere un modelo de gran escala.
- Prototipado rapido de aplicaciones de IA generativa: su reducido tamano y su licencia Apache 2.0 permiten iterar rapidamente en fases de desarrollo sin costes de infraestructura elevados.
- Procesamiento de texto en local con privacidad: al poder ejecutarse con llama.cpp u Ollama en hardware de consumo, es apto para escenarios donde los datos no deben salir del dispositivo.
- Generacion de contenido en ingles y chino: redaccion de borradores, resumenes y respuestas en estos dos idiomas, con la salvedad de que no se declara soporte de castellano.
- Educacion y experimentacion: util como modelo de referencia para estudiar el comportamiento de modelos pequenos con razonamiento CoT y para comparar el efecto de distintas cuantizaciones GGUF en la calidad de salida.
- Integracion en pipelines de generacion de texto por lotes: su bajo consumo permite ejecutar varias instancias en una sola GPU para tareas de clasificacion, extraccion o generacion masiva en ingles y chino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (aproximada, incluye overhead minimo):
  - Q2_K: ~0,9 GB de pesos; ~1,5-2 GB de VRAM total recomendada.
  - Q4_K_M: ~1,2 GB de pesos; ~2-2,5 GB de VRAM total recomendada.
  - Q6_K: ~1,5 GB de pesos; ~2,5-3 GB de VRAM total recomendada.
  - Q8_0: ~1,9 GB de pesos; ~3-3,5 GB de VRAM total recomendada.
  - f16: ~3,5 GB de pesos; ~4,5-5 GB de VRAM total recomendada.
- GPU recomendadas: cualquier GPU de consumo con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090) puede ejecutar las cuantizaciones Q4-Q8; para f16 se recomienda 6 GB o mas.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 4 GB o mas de VRAM; tambien puede ejecutarse en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama (previa importacion del GGUF), LM Studio, text-generation-webui, y servidores compatibles con la API de endpoints (el modelo esta etiquetado como endpoints_compatible). Para los pesos originales en safetensors, transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; en un modelo de 1,7B en cuantizacion Q4 se espera un throughput alto en GPU de consumo, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones oficiales en la informacion proporcionada. A continuacion se ofrece una comparacion estructural basica con alternativas de tamano similar, marcando como no disponible cualquier dato que no se haya podido verificar.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Evo-1.0-flash-1.7B (esta ficha) | ~1,7B | No disponible | Apache 2.0 | GGUF, safetensors | Chino e ingles, CoT, LoRA fusionado |
| Qwen2.5-1.5B | ~1,5B | 32K (segun documentacion publica de Qwen) | Apache 2.0 | GGUF, safetensors | Multilingue amplio |
| Llama 3.2 1B | ~1,2B | 128K (segun documentacion publica de Meta) | Llama 3.2 Community License | GGUF, safetensors | Multilingue, licencia con restricciones |
| Gemma 2 2B | ~2,6B | 8K (segun documentacion publica de Google) | Gemma Terms of Use | GGUF, safetensors | Multilingue, licencia con restricciones |

Los datos de contexto y licencia de los modelos comparados provienen de documentacion publica general y deben verificarse en sus fichas oficiales; no se dispone de comparaciones de rendimiento verificadas frente a Evo-1.0-flash-1.7B.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al ser un modelo afinado sobre una base no especificada, puede heredar sesgos de sus datos de entrenamiento.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano; la ausencia de benchmarks impide cuantificar su fiabilidad.
- Limitaciones de contexto e idioma: solo se declaran chino e ingles; no hay soporte confirmado de castellano. La longitud de contexto no esta documentada, lo que impide garantizar dialogos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, siempre que se conserve el aviso de licencia y atribucion. Conviene verificar la licencia del modelo base original, ya que la ficha solo declara la del modelo fusionado.
- Caveats para produccion: no se dispone de informacion sobre el proceso de entrenamiento, evaluaciones de seguridad, filtrado de datos ni alineacion; se recomienda realizar evaluaciones propias antes de desplegarlo en entornos criticos.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_M) pueden degradar notablemente la coherencia; para produccion se recomienda Q4_K_M o superior.
- No se ofrecen cuantizaciones con imatrix o ponderadas, lo que puede limitar la calidad en tamanos pequenos frente a otras alternativas.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/mradermacher/Evo-1.0-flash-1.7B-GGUF
- Modelo base: https://huggingface.co/MessialOWO/Evo-1.0-flash-1.7B
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#Evo-1.0-flash-1.7B-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Guia sobre tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion (mradermacher): https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
