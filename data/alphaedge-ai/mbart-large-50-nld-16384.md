# alphaedge-ai/mbart-large-50-nld-16384

## Resumen

`alphaedge-ai/mbart-large-50-nld-16384` es una version podada (trimmed) del modelo `facebook/mbart-large-50` de Meta AI, optimizada para neerlandes mediante la reduccion del vocabulario del tokenizador de 250.054 a 16.384 tokens. El autor del repositorio es alphaedge-ai, y la tecnica de trimming procede del blog de Hugging Face de Loick Bourdois y colaboradores. El resultado es un modelo un 39,19% mas pequeno en numero de parametros (371.617.792 frente a 611.129.542) y con una huella de memoria notablemente menor.

La operacion realizada es exclusivamente de reduccion de vocabulario: se conservan los 52 codigos de idioma de mBART-50 (`ar_AR` ... `sl_SI`) y el token `<mask>`, manteniendo el formato original del tokenizador `[lang_code] X [eos]`. El modelo esta etiquetado como `text2text-generation` en la libreria `transformers` y se distribuye bajo licencia MIT. Es relevante para despliegues en produccion de traduccion y generacion de texto en neerlandes donde el ahorro de memoria y el tamano reducido del embedding compensan la perdida de cobertura linguistica en otros idiomas.

Al tratarse de un modelo podado a partir de mBART-50, hereda la arquitectura seq2seq encoder-decoder original, pero no se ha realizado un fine-tuning adicional especifico para neerlandes: el ajuste consiste unicamente en el recorte del vocabulario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (seq2seq), base mBART-50 |
| Parametros totales | 371.617.792 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo ocupa 3,2 GB) |
| Idiomas soportados | nl (neerlandes); se conservan los 52 codigos de idioma de mBART-50 |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del vocabulario | 16.384 tokens (reduccion del 93,45% frente a 250.054) |
| Modelo base | facebook/mbart-large-50 |
| Dataset de minado | lbourdois/fineweb-2-trimming (200.000 textos) |

## Arquitectura y entrenamiento

El modelo es un Transformer encoder-decoder de tipo seq2seq, heredado de `facebook/mbart-large-50` (arquitectura mBART-50, paper arXiv:2008.00401, Tang et al., 2020). No se ha entrenado desde cero: la unica modificacion respecto al modelo base es el recorte del vocabulario del tokenizador y de la matriz de embeddings correspondiente, pasando de 250.054 a 16.384 tokens. Los parametros restantes (encoder, decoder y matrices de atencion) se mantienen tal como estaban en el modelo original.

El proceso de seleccion de tokens se realizo mediante minado sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, orientado al idioma neerlandes (`nl`). Se conservan los 52 codigos de idioma de mBART-50 y el token `<mask>`, y se respeta el formato original del tokenizador `[lang_code] X [eos]`. No se documenta en la informacion disponible ningun proceso de RLHF, DPO ni fine-tuning adicional tras el recorte.

## Capacidades

- Generacion de texto y traduccion automatica en neerlandes mediante el formato seq2seq de mBART-50.
- Traduccion multilingue potencial: al conservarse los 52 codigos de idioma, el modelo puede recibir codigos de otros idiomas, aunque el autor advierte que el rendimiento fuera del neerlandes puede degradarse por la eliminacion de tokens no usados en `nl`.
- Generacion condicionada por codigo de idioma (`[lang_code] X [eos]`).
- Uso como base para fine-tuning en tareas seq2seq en neerlandes (resumen, parafraseo, generacion).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento en la informacion disponible.

## Casos de uso

- Traduccion neerlandes-ingles en produccion: el modelo puede integrarse en un pipeline `transformers` con `AutoModel` y `AutoTokenizer`, usando el codigo `nl_NL` como prefijo y el codigo de destino correspondiente. El ahorro del 39,19% en parametros reduce los requisitos de memoria frente a mBART-50 completo.
- Traduccion ingles-neerlandes para sitios web y documentacion: al conservarse el tokenizador original con formato `[lang_code] X [eos]`, el modelo encaja en flujos existentes de mBART-50 sin cambios en el codigo de inferencia.
- Generacion de resumenes en neerlandes: el modelo puede afinarse con datos de resumen en `nl` aprovechando su naturaleza seq2seq y su menor tamano para iterar mas rapido en fine-tuning.
- Procesamiento de contenido editorial en neerlandes: parafraseo, reescritura y normalizacion de textos en un servicio por lotes donde el coste de memoria por instancia es critico.
- Despliegue en entornos con GPU de gama media: al reducir el vocabulario a 16.384 tokens, la matriz de embeddings disminuye de forma sustancial, lo que permite servir el modelo en GPUs con menos VRAM que las necesarias para mBART-50 completo.
- Base para modelos especializados en neerlandes: al ser un modelo MIT y de menor tamano, es adecuado como punto de partida para fine-tuning en dominios concretos (legal, medico, atencion al cliente) en neerlandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Como referencia, el repo ocupa 3,2 GB en safetensors con 371.617.792 parametros, lo que sugiere un requisito de VRAM en el entorno de varios GB en precision completa o media, pero no se documenta una cifra concreta.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible de forma explicita; el modelo es un 39,19% mas pequeno que mBART-50, lo que reduce los requisitos frente al original.
- Opciones de despliegue: la model card muestra uso con `transformers` (`AutoModel` y `AutoTokenizer`). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mbart-large-50-nld-16384 | 371.617.792 | 16.384 | nl (52 codigos conservados) | MIT | Version podada de mBART-50 para neerlandes |
| facebook/mbart-large-50 | 611.129.542 | 250.054 | 50 idiomas | MIT | Modelo base original |
| mBART-50 podado a 32.768 tokens (segun blog de trimming) | 388,4M (dato del blog) | 32.768 | multilingue | MIT | Otra variante de trimming citada en el blog |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento degradado fuera del neerlandes: el autor advierte explicitamente que el modelo puede no funcionar bien en otros idiomas, ya que se eliminaron tokens no usados habitualmente en `nl`.
- Alucinacion: no se documenta una evaluacion especifica de alucinacion; al ser un modelo seq2seq de traduccion y generacion, existe riesgo de generar contenido incorrecto en contextos abiertos.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible; al heredar los pesos de mBART-50, puede arrastrar los sesgos del modelo original.
- Longitud de contexto: no disponible en la informacion proporcionada.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base `facebook/mbart-large-50` (tambien MIT segun la informacion disponible).
- Caveat de produccion: el modelo no ha sido fine-tuneado especificamente para neerlandes; el recorte de vocabulario es la unica modificacion, por lo que la calidad depende del rendimiento original de mBART-50 en ese idioma.
- Repositorio con pocas descargas (29) y 0 likes en el momento de la consulta: no hay evidencia comunitaria de validacion en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-nld-16384
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Blog de introduccion al trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper mBART-50: https://arxiv.org/abs/2008.00401
