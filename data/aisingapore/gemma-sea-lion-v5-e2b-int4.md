# aisingapore/Gemma-SEA-LION-v5-E2B-INT4

## Resumen

Gemma-SEA-LION-v5-E2B-INT4 es la variante cuantizada a 4 bits de Gemma-SEA-LION-v5-E2B, un modelo multimodal denso desarrollado por el AI Products Pillar de AI Singapore y financiado por el National Research Foundation de Singapur. Forma parte de la familia SEA-LION (Southeast Asian Languages In One Network), una coleccion de modelos disenada especificamente para dar cobertura de calidad a las lenguas del sudeste asiatico, una region tradicionalmente infrarrepresentada en los grandes modelos entrenados predominantemente en ingles y chino.

El modelo deriva de Gemma 4 E2B de Google y conserva su naturaleza multimodal any-to-any: acepta y produce texto, y mantiene los codificadores de vision y audio en BF16. La cuantizacion INT4 se aplica unicamente a la mayoria de las capas lineales mediante GPTQ simetrico con tamano de grupo 32, calibrado sobre datos de instrucciones del sudeste asiatico, lo que reduce el peso de los pesos de 10,2 GB (BF16) a 7,6 GB.

Con 5.123.178.051 parametros totales, una ventana de contexto de 128K tokens y licencia MIT, es relevante ahora porque ofrece capacidades multimodales y de razonamiento con etiquetas think en un paquete lo bastante ligero para desplegarse en hardware de gama media, manteniendo soporte nativo para birmano, chino, ingles, indonesio, filipino, malayo, tamil, tailandes y vietnamita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (base Gemma 4 E2B) |
| Parametros totales | 5.123.178.051 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | INT4 (GPTQ simetrico, group size 32) en capas lineales; BF16 en codificadores de vision y audio y embeddings por capa |
| Idiomas soportados | Birmano, chino, ingles, indonesio, filipino, malayo, tamil, tailandes, vietnamita |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo es un transformer denso multimodal derivado de Gemma 4 E2B. La arquitectura conserva los componentes multimodales del modelo base: codificadores de vision y audio que permanecen en BF16, junto con embeddings por capa tambien en BF16. Solo las capas lineales principales se cuantizan a INT4. El tokenizador, la plantilla de chat y los valores por defecto de muestreo no se modifican respecto al modelo base.

La cuantizacion se realizo con llm-compressor (proyecto de vLLM) aplicando GPTQ simetrico con tamano de grupo 32, calibrado sobre datos de instrucciones del sudeste asiatico. Para los detalles de entrenamiento del modelo original (composicion del dataset, numero de tokens, posible RLHF/DPO) la model card remite a la ficha de aisingapore/Gemma-SEA-LION-v5-E2B, que no forma parte de la informacion disponible. El modelo soporta modo de razonamiento con etiquetas think, activado por defecto y desactivable mediante el parametro enable_thinking.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de texto, imagen, audio y video, segun la ficha de Gemma 4 E2B-it).
- Modo de razonamiento explicito con etiquetas think, activado por defecto.
- Tool calling / function calling nativo, con parser gemma4 en vLLM.
- Soporte de agentes y razonamiento multi-paso mediante enable-auto-tool-choice.
- Capacidades multilingues en nueve idiomas del sudeste asiatico y globales: birmano, chino, ingles, indonesio, filipino, malayo, tamil, tailandes y vietnamita.
- Salida any-to-any: procesa y genera contenido en multiples modalidades.
- Compatible con endpoints de OpenAI a traves de vLLM.

## Casos de uso

- Atencion al cliente en el sudeste asiatico: el modelo gestiona conversaciones multi-turno en indonesio, malayo, tailandes o vietnamita con hasta 128K tokens de contexto, lo que permite adjuntar historiales largos o documentacion de producto sin truncar.
- Tramitacion documental y logistica regional: como muestra la model card, puede razonar sobre documentos de exportacion, tiempos de transito y riesgos de cadena de frio en rutas comerciales intra-ASEAN, respondiendo en el idioma del usuario y en formato estructurado.
- Procesamiento de imagenes y audio en entornos con recursos limitados: al mantener los codificadores multimodales en BF16 y cuantizar solo las capas lineales, es adecuado para transcripcion o descripcion de imagenes en despliegues de 7,6 GB de pesos.
- Asistentes con tool calling: integrable en agentes que consultan APIs (clima, inventario, reservas) mediante function calling, con el parser gemma4 de vLLM.
- Generacion y analisis de codigo con contexto largo: la ventana de 128K permite incluir repositorios o archivos extensos en una sola peticion, aunque el foco del modelo es multilingue regional mas que codigo puro.
- Investigacion linguistica y preservacion de lenguas minoritarias: util para tareas de traduccion, resumen y generacion en birmano, tamil o filipino, idiomas con escasa representacion en modelos generalistas.
- Despliegue en produccion con vLLM: el formato compressed-tensors y la receta oficial de vLLM permiten servir el modelo con API compatible con OpenAI en infraestructura de gama media.

## Benchmarks y rendimiento

La model card incluye una referencia grafica al leaderboard de SEA-LION (comparativa de precision completa frente a FP8 e INT4, fechada el 23 de noviembre de 2026), pero los valores numericos no estan disponibles en la informacion proporcionada.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- Pesos: 7,6 GB en INT4 (frente a 10,2 GB del modelo BF16).
- VRAM estimada para inferencia: aproximadamente 10-12 GB considerando pesos, cache KV y overhead del runtime con contexto moderado; el requisito crece con la longitud de contexto hasta 128K tokens.
- GPU recomendadas: A100, H100 o L40S para despliegues de produccion con contexto largo; RTX 4090 (24 GB) para inferencia comoda.
- GPU de consumo: cabe en tarjetas con 12-16 GB de VRAM (RTX 4070 Ti, RTX 4080, RTX 4090) para contextos moderados.
- Opciones de despliegue: vLLM es la via recomendada y documentada (con --reasoning-parser gemma4 y --tool-call-parser gemma4). SGLang 0.5.23 no puede cargar esta build cuantizada. Existe una version GGUF para llama.cpp en el repositorio hermano.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma-SEA-LION-v5-E2B-INT4 | 5.123 M | 128K | INT4 GPTQ | MIT | Esta ficha; pesos 7,6 GB |
| Gemma-SEA-LION-v5-E2B | 5.123 M | 128K | BF16 | MIT | Version completa; pesos 10,2 GB |
| Gemma-SEA-LION-v5-E2B-FP8 | 5.123 M | 128K | FP8 | MIT | Version FP8 del mismo modelo |
| Gemma-SEA-LION-v5-E2B-GGUF | 5.123 M | 128K | GGUF (llama.cpp) | MIT | Orientado a CPU y llama.cpp |

Las alternativas de otros desarrolladores (por ejemplo, modelos multilingues del sudeste asiatico de otros laboratorios) no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no ha sido alineado para seguridad; los desarrolladores deben aplicar su propio fine-tuning de seguridad y medidas de proteccion adicionales.
- No se ha evaluado la robustez frente a prompting adversarial.
- Riesgo de alucinacion: puede generar contenido irrelevante o elementos ficticios no fundamentados en el contexto, como muchos LLM.
- Posibles inconsistencias en las respuestas que requieren validacion por parte del usuario.
- La cuantizacion INT4 puede degradar ligeramente la calidad frente al modelo BF16, especialmente en tareas sensibles a la precision numerica.
- El soporte de SGLang 0.5.23 no esta disponible para esta build cuantizada; debe usarse vLLM.
- La licencia MIT permite uso comercial, pero los autores declinan toda responsabilidad por reclamaciones derivadas del uso de los pesos.
- Para sesgos y evaluacion de seguridad del modelo base, se remite a la ficha de google/gemma-4-E2B-it.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aisingapore/Gemma-SEA-LION-v5-E2B-INT4
- Modelo base BF16: https://huggingface.co/aisingapore/Gemma-SEA-LION-v5-E2B
- Version FP8: https://huggingface.co/aisingapore/Gemma-SEA-LION-v5-E2B-FP8
- Version GGUF: https://huggingface.co/aisingapore/Gemma-SEA-LION-v5-E2B-GGUF
- Coleccion SEA-LION v5: https://huggingface.co/collections/aisingapore/sea-lion-v5
- Sitio de SEA-LION: https://sea-lion.ai
- Modelo Gemma 4 E2B-it de Google: https://huggingface.co/google/gemma-4-E2B-it
- Receta de vLLM para gemma-4-E2B-it: https://recipes.vllm.ai/Google/gemma-4-E2B-it
- llm-compressor: https://github.com/vllm-project/llm-compressor
- Licencia MIT: https://mit-license.org/
