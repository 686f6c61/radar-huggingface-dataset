# mradermacher/eunoia-1.7b-GGUF

## Resumen

Eunoia-1.7b es un modelo de lenguaje de 1.728 millones de parametros desarrollado por Noumenon Labs, orientado a generacion de texto conversacional y ajustado mediante tecnicas de *behavior-tuning*. La version aqui descrita es una cuantizacion estatica en formato GGUF realizada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles.

El modelo parte de una arquitectura transformer de tipo denso (no MoE), con un unico idioma declarado (ingles) y una licencia de tipo "other" cuya condiciones concretas no se detallan en la informacion disponible. Su relevancia actual radica en que ofrece una alternativa ligera (por debajo de 2.000 millones de parametros) para despliegues locales de conversacion, con un abanico amplio de cuantizaciones que van desde 0,9 GB (Q2_K) hasta 3,6 GB (f16).

El repositorio de cuantizaciones acumula 2.022 descargas desde su publicacion el 30 de noviembre de 2026, lo que indica un interes moderado pero sostenido dentro del ecosistema de modelos pequenos para inferencia local. No se han publicado en la informacion proporcionada datos sobre longitud de contexto, composicion del dataset de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (no MoE) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Other (condiciones no detalladas en la informacion disponible) |
| Formato de pesos | GGUF (cuantizaciones); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

La informacion disponible confirma que se trata de un transformer denso de 1.728 millones de parametros, sin indicios de arquitectura MoE, SSM ni hibrida. El modelo base (noumenon-labs/eunoia-1.7b) se distribuye con la libreria transformers y pesos en safetensors; la version de mradermacher es una conversion a GGUF con cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf).

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, la posible aplicacion de RLHF o DPO, ni innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.). Las etiquetas de la model card indican "conversational" y "behavior-tuning", lo que sugiere un ajuste orientado al comportamiento conversacional, pero sin mas detalle sobre la metodologia. Tampoco se documenta la longitud de contexto soportada.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta "conversational" del modelo.
- Ajuste de comportamiento (*behavior-tuning*), orientado a respuestas con un estilo o conducta determinada, aunque no se especifica cual.
- Generacion de texto general mediante el pipeline text-generation de transformers.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues limitadas al ingles segun el campo language.

## Casos de uso

- Chatbot local de bajo consumo: con cuantizaciones Q4_K_M (1,2 GB) el modelo cabe en GPUs de consumo modestas y permite desplegar un asistente conversacional en ingles sin conexion a la nube.
- Prototipado rapido de interfaces conversacionales: gracias a su tamano reducido, se puede iterar sobre prompts y flujos de dialogo en una estacion de trabajo sin necesidad de infraestructura dedicada.
- Evaluacion de tecnicas de behavior-tuning: util como modelo de referencia para investigadores que quieran estudiar como se comporta un ajuste de conducta en un modelo de menos de 2.000 millones de parametros.
- Filtrado y clasificacion de texto conversacional: al ser un modelo pequeno y rapido en cuantizacion Q4_K_S, puede emplearse en tareas de etiquetado o generacion de respuestas breves dentro de pipelines por lotes.
- Despliegue en dispositivos con recursos limitados: la version Q2_K (0,9 GB) permite ejecucion en CPU o en GPUs integradas, util para demos en portatiles o entornos embebidos.
- Base para fine-tuning posterior: al estar disponible el modelo base en safetensors y las cuantizaciones en GGUF, se puede partir del original para ajustes especificos y luego cuantizar de nuevo con llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~0,9 GB; Q4_K_M ~1,2 GB; Q6_K ~1,5 GB; Q8_0 ~1,9 GB; f16 ~3,6 GB (mas overhead de contexto y cache KV).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para cuantizaciones bajas; RTX 3060, RTX 4060, RTX 4090 o superiores para cuantizaciones altas y contextos largos.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas modernas (GTX 1650 en adelante) con cuantizaciones Q4 o Q5; en CPU tambien es viable con Q2_K o Q3_K_S.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; el modelo base puede servirse con transformers, vLLM o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| eunoia-1.7b (este) | 1.728 M | No disponible | Other | GGUF / safetensors | Behavior-tuning, solo ingles |
| Qwen2.5-1.5B | 1.500 M | 32.768 tokens (segun documentacion publica de Qwen) | Apache 2.0 | GGUF / safetensors | Multilingue, contexto largo |
| Llama 3.2 1B | 1.200 M | 128.000 tokens (segun documentacion publica de Meta) | Llama 3.2 Community License | GGUF / safetensors | Multilingue, contexto muy largo |
| SmolLM2-1.7B | 1.700 M | 8.192 tokens (segun documentacion publica de Hugging Face) | Apache 2.0 | GGUF / safetensors | Entrenado en datos abiertos |

Nota: los datos de contexto y licencia de los modelos comparativos provienen de sus documentaciones publicas; no se dispone de resultados de benchmarks de eunoia-1.7b para comparar rendimiento.

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta capacidad multilingue.
- Licencia "other" sin condiciones detalladas en la informacion disponible: es imprescindible revisar los terminos del modelo base antes de cualquier uso comercial.
- Riesgo de alucinacion inherente a modelos de este tamano, especialmente en tareas de conocimiento factual.
- No se documenta longitud de contexto, tool calling ni capacidades de agente, por lo que no es adecuado para flujos agenticos complejos sin validacion previa.
- El ajuste de comportamiento (*behavior-tuning*) puede introducir sesgos de estilo o conducta no documentados; se recomienda evaluacion cualitativa antes de produccion.
- Las cuantizaciones Q2_K y Q3_K_S reducen la calidad; para produccion se recomienda Q4_K_M o superior.
- No hay informacion sobre sesgos conocidos ni sobre el dataset de entrenamiento, lo que dificulta la evaluacion de riesgos.

## Enlaces

- Repositorio Hugging Face (cuantizaciones GGUF): https://huggingface.co/mradermacher/eunoia-1.7b-GGUF
- Modelo base: https://huggingface.co/noumenon-labs/eunoia-1.7b
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/eunoia-1.7b-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#eunoia-1.7b-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
