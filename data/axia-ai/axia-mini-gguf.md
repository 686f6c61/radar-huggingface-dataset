# axia-ai/Axia-Mini-GGUF

## Resumen

Axia-Mini-GGUF es el repositorio de cuantizaciones GGUF del modelo Axia Mini, un asistente conversacional compacto de aproximadamente 4.169.800.704 parametros (4B) desarrollado por Axia AI. El modelo base es axia-ai/Axia-Mini, que segun la model card se obtuvo destilando DeepSeek V4.1 Flash 1214 sobre la arquitectura Nanbeige4.3-3B. El repositorio ofrece siete variantes GGUF (desde Q2_K hasta BF16) listas para ejecutar con llama.cpp.

La relevancia de este lanzamiento reside en su enfoque de despliegue local: con cuantizaciones de entre 1,76 GB (Q2_K) y 4,43 GB (Q8_0), el modelo cabe en equipos de consumo y permite inferencia en CPU o GPU modesta. La arquitectura Nanbeige4.3 emplea capas con bucles (looped layers), una innovacion estructural que el autor advierte que requiere una version reciente de llama.cpp con soporte para Nanbeige4.3.

El modelo esta orientado a generacion de texto conversacional en ingles y ruso, con licencia Apache 2.0, lo que facilita su uso comercial y su integracion en pipelines propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nanbeige4.3 (transformer con capas en bucle / looped layers) |
| Parametros totales | 4.169.800.704 (aproximadamente 4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de llama-server usa -c 4096) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0, BF16 |
| Idiomas soportados | en, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio derivado; el modelo base usa Safetensors + LoRA) |

## Arquitectura y entrenamiento

Axia Mini se construye sobre Nanbeige4.3-3B, una arquitectura de tipo transformer que incorpora capas en bucle (looped layers), un mecanismo por el cual ciertos bloques se reutilizan varias veces en el calculo, lo que permite aumentar la profundidad efectiva sin incrementar proporcionalmente el numero de parametros. El modelo resultante tiene aproximadamente 4,17B de parametros totales.

Segun la model card, Axia Mini se destila a partir de DeepSeek V4.1 Flash 1214 sobre la base Nanbeige4.3-3B. No se proporcionan detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal. La unica indicacion tecnica relevante es que el chat template debe mantenerse embebido en el archivo GGUF y que se requiere una build reciente de llama.cpp con soporte Nanbeige4.3.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y ruso.
- Razonamiento y respuesta a preguntas generales, segun el prompt de sistema sugerido ("You are a helpful, precise assistant").
- Instrucciones de persona configurables mediante prompt de sistema (persona Axia Mini).
- Compatibilidad con endpoints estilo OpenAI a traves de llama-server (`/v1/chat/completions`).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Asistente local en CPU: con la cuantizacion Q4_K_M (2,57 GB) el modelo puede ejecutarse en un portatil sin GPU dedicada mediante llama-server, sirviendo como asistente conversacional offline para consultas generales.
- Chatbot embebido en aplicaciones de escritorio: el formato GGUF y la licencia Apache 2.0 permiten distribuir el modelo dentro de una aplicacion de escritorio que exponga un endpoint local compatible con OpenAI.
- Prototipado rapido de agentes conversacionales: al exponer `/v1/chat/completions`, se puede conectar a frameworks de orquestacion que esperen una API estilo OpenAI, aunque sin tool calling nativo documentado.
- Despliegue en entornos con RAM limitada: la variante Q2_K (1,76 GB) o Q3_K_M (2,17 GB) permite ejecutar el modelo en dispositivos con 4 GB de RAM o menos, priorizando velocidad de carga sobre calidad.
- Traduccion y asistencia bilingue ingles-ruso: el soporte declarado de ambos idiomas lo hace adecuado para tareas de traduccion o atencion en esos idiomas.
- Re-cuantizacion y ajuste fino: la variante BF16 (8,34 GB) sirve como referencia para generar nuevas cuantizaciones o para experimentar con adaptadores LoRA sobre el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia segun cuantizacion: Q2_K 1,76 GB; Q3_K_M 2,17 GB; Q4_K_M 2,57 GB; Q5_K_M 2,99 GB; Q6_K 3,42 GB; Q8_0 4,43 GB; BF16 8,34 GB (mas overhead de contexto y KV cache).
- GPU recomendadas: no se especifican modelos concretos; las variantes Q5_K_M a Q8_0 se recomiendan para GPU o sistemas con RAM alta, y Q2_K a Q4_K_M para CPU.
- Cabe en GPU de consumo: si, practicamente cualquier GPU con 6-8 GB de VRAM puede ejecutar las cuantizaciones Q4_K_M a Q8_0; las variantes Q2_K y Q3_K_M pueden correr incluso en CPU.
- Opciones de despliegue: llama.cpp (llama-server), con soporte obligatorio para la arquitectura Nanbeige4.3 en una build reciente. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Axia-Mini-GGUF | ~4,17B | no disponible | Apache 2.0 | GGUF | Destilado de DeepSeek V4.1 Flash 1214 sobre Nanbeige4.3-3B |
| Nanbeige4.3-3B | ~3B | no disponible | no disponible | Safetensors | Modelo base de la arquitectura |
| Alternativas de ~4B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de informacion suficiente para una comparativa cuantitativa con modelos de la misma categoria; los unicos datos verificables son el modelo base Nanbeige4.3-3B y el propio Axia Mini.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al ser un modelo destilado de un modelo mayor, puede heredar sesgos del modelo profesor y del dataset de destilacion.
- Riesgo de alucinacion: inherente a modelos de ~4B; no se han publicado evaluaciones de fidelidad.
- Limitaciones de contexto o idioma: solo se declaran ingles y ruso; el contexto maximo no esta documentado (el ejemplo usa 4096 tokens, pero no confirma el limite real).
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios; no hay restricciones adicionales documentadas.
- Caveats para produccion: requiere una build reciente de llama.cpp con soporte Nanbeige4.3; el chat template debe permanecer embebido en el GGUF; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion; no se documentan capacidades de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/axia-ai/Axia-Mini-GGUF
- Modelo base (Safetensors + LoRA + docs): https://huggingface.co/axia-ai/Axia-Mini
- Modelo base de arquitectura: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Sitio web de Axia AI: https://axia-ai.xyz
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
