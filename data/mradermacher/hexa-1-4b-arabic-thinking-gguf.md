# mradermacher/Hexa-1-4B-Arabic-Thinking-GGUF

## Resumen

Hexa-1-4B-Arabic-Thinking-GGUF es la coleccion de cuantizaciones en formato GGUF del modelo Hexa1-4B-Arabic-Thinking, publicado originalmente por HexaAiCompany y convertido a GGUF por mradermacher. El modelo base es un modelo de 4.000 millones de parametros orientado a razonamiento y conversacion en arabe, afinado mediante LoRA sobre el dataset AdaMLLab/smolkalam-arabic-conversational-sft. Esta ficha describe la variante GGUF distribuida por mradermacher, que facilita la ejecucion local del modelo en CPUs, GPUs de consumo y entornos con llama.cpp u Ollama.

La relevancia de esta publicacion reside en que ofrece un modelo especializado en arabe con capacidad de razonamiento en un tamano de 4B, lo que permite desplegarlo en hardware modesto y en aplicaciones de inferencia local sin depender de APIs en la nube. El repositorio incluye cuantizaciones estaticas desde Q2_K hasta f16, cubriendo desde 2,1 GB hasta 8,5 GB, lo que amplia el rango de dispositivos compatibles.

La licencia Apache 2.0 permite uso comercial sin restricciones significativas, aunque se recomienda revisar las condiciones del modelo base original. El modelo esta etiquetado como compatible con endpoints y con capacidades conversacionales, y su idioma declarado es unicamente el arabe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla variante concreta en la informacion disponible) |
| Parametros totales | 4B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas) y safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base Hexa1-4B-Arabic-Thinking es un modelo de lenguaje de tipo transformer con aproximadamente 4.000 millones de parametros, segun la denominacion del propio modelo. La informacion disponible indica que se ha afinado mediante LoRA (adaptadores de bajo rango) sobre el dataset AdaMLLab/smolkalam-arabic-conversational-sft, orientado a conversacion en arabe. No se detallan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion completa del dataset ni si se emplearon tecnicas de RLHF o DPO.

La variante GGUF ha sido generada por mradermacher con cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf). No se indica que se hayan generado cuantizaciones ponderadas o con imatrix, y el autor senala que podrian no estar disponibles. El modelo incluye la etiqueta "reasoning", lo que sugiere soporte para modos de razonamiento, aunque no se detalla el mecanismo concreto en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en arabe.
- Razonamiento (etiqueta "reasoning" declarada por el autor).
- Conversacion multi-turno (etiqueta "conversational").
- Compatibilidad con endpoints de inferencia (etiqueta "endpoints_compatible").
- Soporte de inferencia local mediante GGUF y llama.cpp.
- No se dispone de informacion sobre soporte de tool calling, agentes, vision, audio, matematicas o codigo en la informacion proporcionada.
- Capacidades multilingues limitadas al arabe segun los metadatos del modelo.

## Casos de uso

- Atencion al cliente en arabe: el modelo puede gestionar conversaciones multi-turno en arabe gracias a su afinado conversacional con el dataset smolkalam-arabic-conversational-sft, siendo adecuado para chatbots de soporte en mercados araboparlantes desplegados en hardware local.
- Asistentes de razonamiento en arabe: la etiqueta "reasoning" indica que el modelo puede abordar tareas que requieren cadenas de razonamiento en arabe, como explicaciones paso a paso o resolucion de problemas planteados en ese idioma.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q4_K_S (2,7 GB) y Q4_K_M (2,8 GB) permiten ejecutar el modelo en GPUs de consumo o incluso en CPU, facilitando aplicaciones de inferencia local sin conexion.
- Prototipado rapido de aplicaciones en arabe: al estar disponible en GGUF con multiples niveles de cuantizacion, los desarrolladores pueden iterar rapidamente entre calidad y velocidad segun el hardware disponible.
- Educacion y tutoria en arabe: el modelo puede emplearse para generar explicaciones y respuestas conversacionales en arabe en plataformas educativas que requieran procesamiento local por privacidad.
- Integracion en pipelines con endpoints compatibles: la etiqueta "endpoints_compatible" sugiere que el modelo puede servirse a traves de servidores compatibles con la API de OpenAI, facilitando su integracion en aplicaciones existentes.
- Investigacion en modelos arabes de bajo coste: sirve como punto de partida para experimentar con tecnicas de cuantizacion y evaluacion de modelos de 4B en arabe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: desde aproximadamente 2,1 GB para Q2_K hasta 8,5 GB para f16 (tamanos de archivo indicados por el autor; el uso real de memoria suele ser ligeramente superior al tamano del archivo).
- Cuantizaciones recomendadas por el autor: Q4_K_S (2,7 GB, "fast, recommended") y Q4_K_M (2,8 GB, "fast, recommended"); Q8_0 (4,6 GB) como mejor calidad con velocidad buena; Q6_K (3,6 GB) con "very good quality".
- f16 (8,5 GB) calificado por el autor como "overkill".
- Cabe en GPUs de consumo: con cuantizaciones Q2_K a Q5_K_M es viable en GPUs con 4-8 GB de VRAM; Q8_0 y f16 requieren al menos 8-10 GB de VRAM.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers.
- No se dispone de datos de latencia ni throughput en la informacion proporcionada.
- No se especifican GPU recomendadas concretas (A100, H100, RTX 4090, etc.) en la informacion disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- Idioma limitado: el modelo solo declara soporte para arabe (ar); su rendimiento en otros idiomas no esta garantizado.
- Riesgo de alucinacion: como cualquier modelo de lenguaje de 4B, puede generar contenido incorrecto o inventado, especialmente en tareas de razonamiento complejas.
- El recuento de parametros (4B) proviene del nombre del modelo y no esta verificado; no debe inferirse el tamano real de pesos ni la VRAM a partir de el.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S, Q3_K_M) pueden degradar la calidad; el autor marca Q3_K_M como "lower quality".
- No se dispone de informacion sobre sesgos conocidos, longitud de contexto ni restricciones adicionales de licencia mas alla de Apache 2.0.
- Para uso en produccion se recomienda validar el modelo base original y sus condiciones, asi como evaluar el impacto de la cuantizacion en la tarea concreta.
- No hay datos de benchmarks que permitan estimar el rendimiento real frente a alternativas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Hexa-1-4B-Arabic-Thinking-GGUF
- Modelo base: https://huggingface.co/HexaAiCompany/Hexa1-4B-Arabic-Thinking
- Pagina de descarga del autor: https://hf.tst.eu/model#Hexa-1-4B-Arabic-Thinking-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Dataset de afinado: AdaMLLab/smolkalam-arabic-conversational-sft (referenciado en los metadatos; no se proporciona URL directa)
