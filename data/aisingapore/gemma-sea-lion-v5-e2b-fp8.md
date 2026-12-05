# aisingapore/Gemma-SEA-LION-v5-E2B-FP8

## Resumen

Gemma-SEA-LION-v5-E2B-FP8 es la version cuantizada a FP8 del modelo multimodal denso Gemma-SEA-LION-v5-E2B, desarrollado por el AI Products Pillar de AI Singapore y financiado por el National Research Foundation de Singapur. Forma parte de la familia SEA-LION (Southeast Asian Languages In One Network), una coleccion de modelos disenada especificamente para dar cobertura de calidad a las lenguas del sudeste asiatico, una region tradicionalmente infrarepresentada en los grandes modelos fundacionales.

El modelo parte de la arquitectura Gemma 4 (tag `gemma4`) y se presenta como un sistema any-to-any con capacidades de entrada y salida de imagen y texto, ademas de soporte de audio y video heredado de la familia base. Con 5.123.178.051 parametros totales y una ventana de contexto de 128K tokens, esta pensado para tareas de generacion, razonamiento, tool calling y comprension multimodal en nueve idiomas: birmano, chino, ingles, indonesio, filipino, malayo, tamil, tailandes y vietnamita.

La relevancia de esta version concreta reside en su eficiencia de despliegue: los pesos ocupan 8,4 GB frente a los 10,2 GB del modelo en BF16, manteniendo el tokenizador, la plantilla de chat y los valores por defecto de muestreo sin cambios. Esto facilita servir el modelo en GPUs con menos memoria sin renunciar a la cobertura linguistica regional ni al modo de razonamiento, bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (Gemma 4) |
| Parametros totales | 5.123.178.051 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | FP8 (capas lineales con escalas estaticas por tensor); versiones adicionales BF16, INT4 y GGUF del modelo base |
| Idiomas soportados | Birmano, chino, ingles, indonesio, filipino, malayo, tamil, tailandes, vietnamita |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo es un LLM denso multimodal construido sobre la arquitectura Gemma 4, con un codificador de vision y otro de audio que se mantienen en BF16 tras la cuantizacion. La mayor parte de las capas lineales del modelo de lenguaje se almacenan en FP8 con escalas estaticas por tensor, calibradas sobre datos de instrucciones del sudeste asiatico, y las activaciones se cuantizan a FP8 en inferencia con esas mismas escalas. La cuantizacion se realizo con llm-compressor, la herramienta del ecosistema vLLM.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO; la model card remite a la ficha del modelo base (Gemma-SEA-LION-v5-E2B) para el proceso de entrenamiento completo. La innovacion tecnica destacable de esta version es la cuantizacion FP8 calibrada especificamente con datos regionales, que reduce el peso en disco y en memoria sin alterar la interfaz de uso (tokenizador, plantilla de chat y defaults de muestreo identicos al modelo BF16).

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de pensamiento activado por defecto (desactivable mediante `enable_thinking: False`).
- Entrada y salida multimodal: imagen y texto (pipeline any-to-any), con soporte de audio y video heredado de la familia Gemma 4 segun la ficha de google/gemma-4-E2B-it.
- Tool calling y function calling nativo, con parser `gemma4` en vLLM y soporte de eleccion automatica de herramienta.
- Razonamiento agentico y encadenamiento de pasos con contexto largo de hasta 128K tokens.
- Cobertura multilingue en nueve idiomas del sudeste asiatico, chino e ingles.
- Capacidad de generar razonamiento separado del contenido final (campo `reasoning` en la respuesta).

## Casos de uso

- Atencion al cliente en mercados del sudeste asiatico: el modelo gestiona conversaciones multi-turno en indonesio, malayo, tailandes o vietnamita con hasta 128K tokens de contexto, lo que permite incorporar historiales largos y bases de conocimiento extensas en la misma ventana.
- Automatizacion documental multimodal: al aceptar imagen y texto, puede extraer datos de facturas, formularios o albaranes escaneados y devolver la informacion estructurada en el idioma local del operador.
- Asistentes de comercio transfronterizo: con tool calling puede consultar APIs de logistica, aduanas o tipos de cambio y componer respuestas en el idioma del usuario, como ilustra el ejemplo de exportacion de durian de Medan a Singapur de la model card.
- Generacion de codigo y soporte tecnico en ingles y lenguas regionales: util para equipos de desarrollo distribuidos que necesitan asistencia en su idioma nativo sin perder calidad en ingles.
- Analisis de contenido audiovisual: gracias al soporte de audio y video, puede transcribir y resumir reuniones o material formativo en lenguas del sudeste asiatico.
- Despliegue en infraestructura limitada: con 8,4 GB de pesos en FP8 puede servirse en una sola GPU de gama alta de consumo o profesional, lo que abarata prototipos y entornos de investigacion.
- Sistemas de moderacion y clasificacion multilingue: su cobertura de nueve idiomas permite construir filtros o etiquetadores que funcionen de forma homogenea en toda la region.

## Benchmarks y rendimiento

La model card incluye una imagen del leaderboard de SEA-LION comparando el modelo en precision completa frente a las versiones FP8 e INT4 (fecha 23 de noviembre), pero los valores numericos no estan disponibles en el texto proporcionado.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,4 GB solo para pesos en FP8; con cache KV para 128K tokens y overhead de runtime, se recomienda al menos 16-24 GB para contextos largos.
- GPU recomendadas: A100, H100 o L40S para produccion con contexto completo; RTX 4090 o RTX 6000 Ada para cargas moderadas.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas (RTX 4080/4090, RTX 5080) para contextos cortos o medios.
- Opciones de despliegue: vLLM es la via documentada y soportada; SGLang 0.5.23 no puede cargar esta build cuantizada. Para llama.cpp u Ollama debe usarse la version GGUF del modelo base.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma-SEA-LION-v5-E2B-FP8 | 5,1B | 128K | MIT | safetensors FP8 | Version cuantizada, 8,4 GB |
| Gemma-SEA-LION-v5-E2B | 5,1B | 128K | MIT | safetensors BF16 | Version completa, 10,2 GB |
| Gemma-SEA-LION-v5-E2B-INT4 | 5,1B | 128K | MIT | safetensors INT4 | Mayor compresion, posible perdida de calidad |
| Gemma-SEA-LION-v5-E2B-GGUF | 5,1B | 128K | MIT | GGUF | Compatible con llama.cpp y Ollama |

No se dispone de datos de benchmarks comparativos con modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no ha sido alineado para seguridad; los desarrolladores deben aplicar su propio fine-tuning de seguridad y medidas de proteccion adicionales.
- No se ha evaluado la robustez frente a prompting adversarial.
- Riesgo de alucinacion: como otros LLM, puede generar contenido irrelevante o ficticio no fundamentado en el contexto.
- Puede producir inconsistencias que requieren validacion humana en entornos de produccion.
- La cuantizacion FP8 puede introducir degradaciones de calidad respecto al modelo BF16, especialmente en tareas sensibles a la precision numerica.
- SGLang 0.5.23 no soporta esta build cuantizada; el despliegue esta limitado a vLLM en la informacion disponible.
- La licencia MIT permite uso comercial, pero el autor declina cualquier responsabilidad derivada del uso de los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aisingapore/Gemma-SEA-LION-v5-E2B-FP8
- Modelo base BF16: https://huggingface.co/aisingapore/Gemma-SEA-LION-v5-E2B
- Version INT4: https://huggingface.co/aisingapore/Gemma-SEA-LION-v5-E2B-INT4
- Version GGUF: https://huggingface.co/aisingapore/Gemma-SEA-LION-v5-E2B-GGUF
- Coleccion SEA-LION v5: https://huggingface.co/collections/aisingapore/sea-lion-v5
- Sitio oficial SEA-LION: https://sea-lion.ai
- Modelo Gemma 4 base: https://huggingface.co/google/gemma-4-E2B-it
- Receta de vLLM para Gemma 4: https://recipes.vllm.ai/Google/gemma-4-E2B-it
- Herramienta de cuantizacion llm-compressor: https://github.com/vllm-project/llm-compressor
- Licencia MIT: https://mit-license.org/
