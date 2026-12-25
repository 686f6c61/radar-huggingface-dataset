# mradermacher/Quark-150M-32K-Base-GGUF

## Resumen

Quark-150M-32K-Base-GGUF es la coleccion de cuantizaciones en formato GGUF del modelo Quark-150M-32K-Base, publicado originalmente por empero-ai y cuantizado por mradermacher. Se trata de un modelo de lenguaje pequeno (small language model) de proposito investigador, con 165.156.224 parametros en sus pesos completos y una ventana de contexto de 32K tokens, segun indica el propio nombre del modelo.

El modelo original esta orientado a investigacion y se distribuye bajo licencia Apache 2.0. Esta version GGUF esta pensada para su uso con motores de inferencia locales compatibles con el formato GGUF (llama.cpp, Ollama, entre otros) y ofrece 12 variantes de cuantizacion que van desde 0,2 GB (Q2_K) hasta 0,4 GB (f16), lo que permite ejecutarlo en hardware muy modesto, incluidas CPU y GPU de consumo.

Su relevancia radica en combinar un tamano reducido (150M) con un contexto largo (32K) y una licencia permisiva, lo que lo convierte en una opcion interesante para experimentacion en entornos con recursos limitados, fine-tuning ligero e investigacion sobre modelos pequenos de contexto extendido. No obstante, al ser un modelo base y de investigacion, no cuenta con datos publicados de benchmarks ni de proceso de entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como quark, small-language-model, custom_code) |
| Parametros totales | 165.156.224 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K tokens (segun el nombre del modelo) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (modelo base en transformers) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (no se especifica si es un transformer estandar, un modelo hibrido u otra variante), aunque las etiquetas incluyen "quark", "small-language-model" y "custom_code", lo que sugiere una implementacion con codigo personalizado en el modelo base original de empero-ai. El modelo cuenta con 165.156.224 parametros totales y se distribuye como modelo base (sufijo "Base"), es decir, sin un proceso de ajuste por instrucciones declarado.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo procesos de RLHF, DPO u otras tecnicas de alineacion. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La unica informacion de entrenamiento implicita es la orientacion a investigacion ("research") y el idioma ingles. Los detalles de cuantizacion indican que las cuantizaciones son estaticas (no se ofrecen variantes weighted/imatrix en el momento de publicacion).

## Capacidades

- Generacion de texto en ingles como modelo base, sin ajuste por instrucciones declarado.
- Capacidad de manejar contextos de hasta 32K tokens, segun el nombre del modelo.
- Orientado a investigacion en modelos de lenguaje pequenos.
- Etiquetado como "conversational" en los metadatos del Hub, aunque al ser un modelo base no se garantiza un comportamiento conversacional afinado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun el campo language.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Investigacion academica sobre modelos pequenos: el modelo sirve como objeto de estudio para analizar el comportamiento de arquitecturas de 150M parametros con contexto de 32K, ejecutandose en una sola GPU de consumo o incluso CPU.
- Fine-tuning ligero y experimentacion: al ser un modelo base con licencia Apache 2.0, se puede ajustar en tareas especificas del ingles (clasificacion, generacion de texto) en entornos con recursos reducidos.
- Prototipado rapido de pipelines de generacion de texto: las cuantizaciones Q4_K_M y Q4_K_S (0,2 GB) permiten desplegar el modelo en entornos de desarrollo y validar flujos de generacion antes de pasar a modelos mayores.
- Evaluacion de motores de inferencia GGUF: las 12 variantes de cuantizacion permiten comparar la degradacion de calidad y rendimiento entre Q2_K, Q3, Q4, Q5, Q6, Q8_0 y f16 en herramientas como llama.cpp u Ollama.
- Experimentos de procesamiento de documentos largos: con una ventana de 32K tokens, se puede probar el procesamiento de textos extensos (articulos, informes) en ingles en un portatil o estacion de trabajo sin GPU dedicada.
- Educacion y aprendizaje: el modelo es adecuado para ilustrar conceptos de cuantizacion, despliegue local y evaluacion de modelos pequenos en cursos o talleres, dado su tamano reducido (0,2-0,4 GB por archivo GGUF).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,2 GB (Q2_K/Q3/Q4_K_S/IQ4_XS) y 0,4 GB (f16) solo para los pesos en formato GGUF; hay que anadir el overhead del contexto KV cache, que con 32K tokens puede ser significativo en comparacion con el tamano del modelo (no se proporcionan cifras exactas).
- GPU recomendadas: cualquier GPU de consumo con >= 1 GB de VRAM es suficiente para los pesos cuantizados; se puede ejecutar en CPU.
- Cabe en GPU de consumo: si, incluso en tarjetas de gama baja y en CPU, dado que el archivo mas grande (f16) ocupa 0,4 GB.
- Opciones de despliegue: llama.cpp, Ollama y otros motores compatibles con GGUF; el modelo base original usa la libreria transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento ni de especificaciones detalladas de modelos comparables de tamano similar (150M-200M de parametros) para establecer una comparativa rigurosa. La siguiente tabla resume lo conocido del modelo frente al hueco de informacion:

| Modelo | Parametros | Contexto | Licencia | Formato | Benchmarks |
|---|---|---|---|---|---|
| Quark-150M-32K-Base (GGUF) | 165.156.224 | 32K (segun nombre) | apache-2.0 | GGUF / transformers | no disponible |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo base ("Base"), no ajustado por instrucciones: es probable que no siga instrucciones ni mantenga un formato conversacional fiable sin fine-tuning adicional.
- Solo soporta ingles segun el campo language; no se garantiza comportamiento en castellano ni otros idiomas.
- Riesgo de alucinacion elevado por el tamano reducido (150M) y la falta de datos de alineacion (RLHF/DPO no documentados).
- La longitud de contexto de 32K proviene del nombre del modelo y no de una ficha tecnica detallada; el rendimiento real a contextos largos no esta verificado en la informacion disponible.
- Licencia Apache 2.0 permisiva, que en principio permite uso comercial, pero al tratarse de un modelo de investigacion y sin garantias de calidad, se recomienda evaluar su salida antes de emplearlo en produccion.
- El uso de cuantizaciones muy agresivas (Q2_K, Q3_K) degrada la calidad; el propio autor marca Q3_K_M como "lower quality".
- No hay datos publicados de benchmarks, datos de entrenamiento ni proceso de alineacion, lo que dificulta evaluar su rendimiento frente a alternativas.
- La informacion de la model card es escasa y el repositorio registra 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Quark-150M-32K-Base-GGUF
- Modelo base: https://huggingface.co/empero-ai/Quark-150M-32K-Base
- Pagina de descargas y vision general: https://hf.tst.eu/model#Quark-150M-32K-Base-GGUF
- FAQ y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de comparacion de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Web de nethype GmbH: https://www.nethype.de/
