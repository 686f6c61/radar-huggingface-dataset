# dakeldani/qwen4-35b-a3b-filibustero-GGUF

## Resumen

`dakeldani/qwen4-35b-a3b-filibustero-GGUF` es una coleccion de pesos cuantizados en formato GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario dakeldani el 11 de diciembre de 2026 y actualizada el 28 de diciembre de 2026. Se trata de una variante de terceros, no oficial, orientada a su ejecucion con llama.cpp y con compatibilidad anunciada con endpoints, lo que permite desplegarla en entornos de inferencia local y en servidores compatibles con la API de llama.cpp.

El modelo base es un transformer de arquitectura Mixture of Experts (MoE) con 35 mil millones de parametros totales y 3 mil millones de parametros activos por token, lo que reduce el coste computacional por token respecto a un modelo denso del mismo tamano. Los metadatos del Hub reportan 56.376.690.560 parametros de pesos completos, un dato que no coincide con los 35B que sugiere el nombre y que conviene verificar antes de planificar el despliegue.

Su relevancia practica reside en la combinacion de licencia Apache 2.0, disponibilidad en GGUF para llama.cpp y un numero de descargas moderado pero creciente (1.030 en el momento de la consulta). El acceso al repositorio esta restringido (gated) y requiere aceptar las condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) sobre transformer, segun las etiquetas del repositorio |
| Parametros totales | 35B segun el nombre del modelo; 56.376.690.560 segun metadatos de pesos del Hub (dato discrepante) |
| Parametros activos | 3B (segun el sufijo A3B del nombre) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cuantizacion GGUF de varias precisiones; los niveles concretos no estan disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria llama.cpp) |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Tamano del repositorio | 911.5 GB |
| Acceso | Restringido (gated), requiere aceptar condiciones |
| Descargas / likes | 1.030 descargas, 2 likes |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo emplea una arquitectura Mixture of Experts, con 35B de parametros totales y aproximadamente 3B activos por token, segun el nombre y las etiquetas del repositorio. En un MoE de este tipo, solo un subconjunto de los expertos se activa en cada paso de inferencia, de modo que el pico de memoria depende del total de parametros pero el coste de computo se aproxima al de un modelo denso de unos 3B. No se dispone de detalles sobre el numero de expertos, la estrategia de enrutamiento ni la top-k por token.

Tampoco hay informacion publicada sobre los datos de entrenamiento: no consta el volumen de tokens, la composicion del corpus, el idioma de los datos ni si se aplicaron tecnicas de alineacion como RLHF, DPO o RL. Del mismo modo, no se documentan innovaciones tecnicas concretas del modelo base, como decodificacion especulativa o mecanismos de atencion lineal. Los pesos publicados son cuantizaciones GGUF generadas por un tercero sobre el checkpoint base de Qwen, por lo que cualquier innovacion proveniria del entrenamiento original de Qwen4-35B-A3B y no de esta publicacion.

## Capacidades

- Generacion de texto autoregresiva, segun el pipeline `text-generation` declarado en el Hub.
- Razonamiento y generacion de codigo: no se documentan evaluaciones especificas, pero son capacidades esperables en la familia Qwen4; no disponibles como datos verificados.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el campo de idiomas del repositorio no esta informado.
- Capacidades especiales (modo de razonamiento, vision, audio): no disponibles; no hay etiquetas que indiquen modalidades adicionales.
- Ejecucion en llama.cpp y compatibilidad con endpoints, declarados mediante las etiquetas `llama.cpp` y `endpoints_compatible`.
- Cuantizacion para reducir huella de memoria, lo que habilita la inferencia en hardware de gama alta de consumo segun la precision elegida.

## Casos de uso

- Inferencia local en estaciones de trabajo: al estar en formato GGUF, el modelo se ejecuta directamente con llama.cpp o servidores derivados, sin necesidad de un stack de entrenamiento, y el MoE reduce el coste por token al activar solo una fraccion de los expertos.
- Servicio de texto en CPUs y GPU modestas: las cuantizaciones GGUF de menor precision permiten servir generacion de texto en equipos sin GPU dedicada, ajustando la precision a la memoria disponible.
- Prototipado de asistentes conversacionales: la licencia Apache 2.0 y la ausencia de cuotas de API permiten iterar sobre prompts y flujos conversacionales en un servidor propio durante el desarrollo.
- Backends compatibles con la API de llama.cpp u OpenAI: la etiqueta `endpoints_compatible` sugiere la integracion con clientes que hablan esos protocolos, lo que simplifica la sustitucion de un endpoint en aplicaciones existentes.
- Procesamiento por lotes de texto en entornos sin salida a internet: el modelo puede ejecutarse completamente en local, lo que resulta adecuado para tareas de clasificacion, resumen o generacion en entornos con restricciones de conectividad.
- Evaluacion y comparacion de cuantizaciones: dado que el repositorio ocupa 911.5 GB y agrupa multiples archivos, sirve para medir el impacto de cada nivel de cuantizacion en calidad y velocidad antes de elegir una variante definitiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de MMLU, HumanEval, GSM8K ni de comparativas frente a otros modelos, ni tampoco mediciones de latencia o throughput de esta cuantizacion concreta.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con 35B parametros totales, una cuantizacion a 4 bits requiere aproximadamente 18-20 GB de VRAM mas la sobrecarga de la clave-valor; una cuantizacion a 8 bits se situa en torno a 35-40 GB. En el caso de una carga completa de 56.376.690.560 parametros a 16 bits, el requisito se acercaria a los 113 GB. Estas cifras son estimaciones de calculo, no datos publicados en la ficha del modelo.
- GPU recomendadas: no disponibles. Por tamano, un A100 80 GB o un H100 admitirian precisiones altas; una RTX 4090 de 24 GB podria acomodar cuantizaciones de 4 bits dentro de su capacidad, sujeto a la sobrecarga de contexto.
- Compatibilidad con GPU de consumo: plausible en tarjetas de 24 GB con cuantizacion de 4 bits, aunque no confirmado por el autor.
- Despliegue: llama.cpp como libreria principal; Ollama y otros servidores derivados de llama.cpp son compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa generalizada y requeririan pesos safetensors no presentes en este repositorio.
- Latencia y throughput: no disponibles.
- Espacio en disco: el repositorio completo ocupa 911.5 GB, por lo que solo debe descargarse el archivo de la cuantizacion concreta que se vaya a usar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| dakeldani/qwen4-35b-a3b-filibustero-GGUF | 35B totales / 3B activos | No disponible | Apache 2.0 | GGUF | Cuantizacion de terceros, acceso gated |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos | No disponible | Apache 2.0 | Pesos originales | Checkpoint de referencia sobre el que se cuantiza |
| Otros modelos MoE de 30-40B | No disponible | No disponible | Variable | Variable | No se dispone de datos verificados para esta comparativa |

La unica comparacion solida es con el modelo base: esta publicacion se diferencia por ofrecer cuantizaciones GGUF listas para llama.cpp y por estar restringida a usuarios que aceptan las condiciones en el Hub, mientras que el modelo base se distribuye en su formato original.

## Limitaciones y advertencias

- Es una cuantizacion de terceros: la perdida de calidad asociada a los niveles de cuantizacion no esta medida ni publicada por el autor.
- El acceso es restringido (gated): no puede descargarse sin aceptar las condiciones en Hugging Face, lo que afecta a la automatizacion de pipelines.
- Discrepancia en el numero de parametros: el nombre indica 35B, pero los metadatos reportan 56.376.690.560 parametros de pesos, por lo que la huella real de memoria puede ser muy superior a la esperada. Conviene verificar la cifra antes de aprovisionar hardware.
- El repositorio ocupa 911.5 GB: una descarga completa es costosa e innecesaria si solo se busca una cuantizacion.
- No hay informacion sobre idiomas, longitud de contexto, benchmarks ni capacidades de tool calling, por lo que no debe asumirse ninguna de ellas sin verificacion empirica.
- Riesgo de alucinacion inherente a los modelos generativos; no hay evaluaciones publicadas de fidelidad en esta variante cuantizada.
- Sesgos: no disponibles; la composicion del dataset de entrenamiento del modelo base no esta documentada en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero es responsabilidad del usuario verificar que las condiciones del modelo base se cumplen al redistribuir pesos derivados.
- No se recomienda su uso en produccion sin validar calidad y estabilidad frente al modelo base sin cuantizar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/dakeldani/qwen4-35b-a3b-filibustero-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen/Qwen4-35B-A3B (referencia declarada en los metadatos como Qwen/Qwen4-35B-A3B)
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
