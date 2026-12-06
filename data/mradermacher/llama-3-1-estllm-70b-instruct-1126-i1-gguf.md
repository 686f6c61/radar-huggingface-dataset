# mradermacher/Llama-3.1-EstLLM-70B-Instruct-1126-i1-GGUF

## Resumen

Llama-3.1-EstLLM-70B-Instruct-1126-i1-GGUF es una distribucion de cuantizaciones GGUF generadas por mradermacher a partir del modelo tartuNLP/Llama-3.1-EstLLM-70B-Instruct-1126, un ajuste fino del modelo Llama 3.1 de 70.000 millones de parametros desarrollado por el grupo de investigacion en tecnologia del lenguaje de la Universidad de Tartu (tartuNLP). El modelo base esta especializado en estonio e ingles y se distribuye bajo la licencia comunitaria de Llama 3.1.

El repositorio no contiene pesos originales en safetensors, sino un conjunto de ficheros GGUF cuantizados con la tecnica i1 (imatrix) de mradermacher, que aplica una matriz de importancia para preservar mejor la calidad en tasas de compresion agresivas. Esto permite ejecutar un modelo de 70B en hardware mucho mas modesto que el requerido por los pesos en precision completa o bf16, que rondarian los 140 GB.

La relevancia de esta ficha es doble: por un lado documenta un modelo especializado en una lengua de bajos recursos como el estonio, y por otro muestra el ecosistema de cuantizacion comunitaria que hace viable el despliegue local de modelos grandes. El repositorio acumula unas 8.000 descargas, lo que indica un uso real pese a su nicho linguistico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.1) |
| Parametros totales | 70.553.706.496 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama 3.1, presumiblemente 128.000 tokens, sin confirmar) |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | estonio (et), ingles (en) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | GGUF (multiples ficheros por cuantizacion) |

## Arquitectura y entrenamiento

El modelo subyacente es un ajuste fino instructivo de Llama 3.1 70B, por lo que conserva la arquitectura transformer decoder-only de Meta, con atencion por grupos (GQA) y normalizacion RMSNorm. El ajuste lo realiza tartuNLP con el objetivo de reforzar las capacidades en estonio manteniendo el rendimiento en ingles. No se dispone en la informacion proporcionada de detalles sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el ajuste.

La contribucion tecnica de este repositorio concreto es la cuantizacion i1 (imatrix) de mradermacher, que calcula una matriz de importancia a partir de datos de calibracion y la usa para ponderar la cuantizacion de cada tensor. Segun las notas del autor, las cuantizaciones IQ de tamano comparable suelen superar a las no-IQ, y se incluye el fichero imatrix (0,1 GB) para que terceros puedan generar sus propias cuantizaciones. El repositorio tambien enlaza una version con cuantizaciones estaticas (sin imatrix) en un repositorio hermano.

## Capacidades

- Generacion de texto conversacional multi-turno en estonio e ingles.
- Razonamiento y respuesta a instrucciones, al ser un modelo ajustado para seguir indicaciones (Instruct).
- Generacion de codigo y tareas de programacion heredadas de Llama 3.1 70B.
- Matematicas y razonamiento de varios pasos, con calidad propia de un modelo de 70B.
- Capacidades multilingues limitadas a estonio e ingles segun la model card; el resto de idiomas no estan garantizados.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni modo de razonamiento extendido (thinking mode); estas capacidades dependerian del modelo base y no estan confirmadas para este ajuste.
- No se documenta vision ni audio.

## Casos de uso

- Procesamiento de lenguaje natural en estonio: redaccion, resumen y traduccion asistida entre estonio e ingles, aprovechando el ajuste especifico de tartuNLP para una lengua de bajos recursos donde los modelos genericos rinden peor.
- Atencion al cliente en estonio: despliegue de un asistente conversacional multi-turno con cuantizaciones Q4_K_M o Q5_K_M, que caben en una unica GPU de 48 GB o en dos de 24 GB, manteniendo calidad cercana al modelo completo.
- Generacion y revision de documentacion tecnica bilingue: el modelo puede redactar en ingles y adaptar el contenido al estonio, util para administraciones publicas y empresas estonias.
- Analisis de textos largos: si se confirma la ventana de 128.000 tokens heredada de Llama 3.1, serviria para resumir informes o expedientes extensos en estonio.
- Investigacion linguistica: generacion de corpus sinteticos y evaluacion de fenomenos morfologicos del estonio, gracias a la disponibilidad de cuantizaciones ligeras para experimentacion rapida.
- Despliegue en infraestructura local sin conexion: al distribuirse en GGUF, puede ejecutarse con llama.cpp u Ollama en entornos aislados, relevante para organismos que no pueden enviar datos a la nube.
- Fine-tuning posterior sobre el modelo cuantizado o sobre el base: el fichero imatrix incluido permite generar cuantizaciones propias adaptadas a un dominio concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (tamano de fichero como referencia): i1-IQ1_S unos 15,4 GB; i1-IQ2_M unos 24,2 GB; i1-IQ3_M unos 32,0 GB; i1-IQ4_XS unos 38,0 GB; i1-Q4_K_M unos 42,6 GB; i1-Q5_K_M unos 50,0 GB; i1-Q6_K unos 58,0 GB. Hay que sumar el espacio para el contexto KV cache.
- GPU recomendadas: A100 80 GB o H100 para cuantizaciones altas con contexto largo; A100 40 GB o dos RTX 4090 (24 GB cada una) para Q4_K_M; RTX 3090/4090 individuales solo para las cuantizaciones mas bajas (IQ1, IQ2) y con contexto reducido.
- En GPU de consumo: es posible con cuantizaciones IQ1/IQ2 en una RTX 4090 o 3090, aunque el autor advierte que IQ1 esta pensado "para los desesperados" y Q2_K_S es de calidad muy baja.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints tipo OpenAI a traves de herramientas de inferencia. vLLM y TGI no consumen GGUF de forma nativa en todas sus versiones, por lo que requeririan los pesos originales.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Llama-3.1-EstLLM-70B-Instruct-1126 (i1-GGUF) | 70,5B | no disponible | et, en | llama3.1 | GGUF |
| Llama-3.1-70B-Instruct (Meta) | 70,5B | 128.000 (segun Meta) | multilingue | llama3.1 | safetensors, GGUF comunitario |
| Llama-3.1-EstLLM-70B-Instruct-1126 (estatico, mradermacher) | 70,5B | no disponible | et, en | llama3.1 | GGUF |
| tartuNLP/Llama-3.1-EstLLM-70B-Instruct-1126 (original) | 70,5B | no disponible | et, en | llama3.1 | safetensors |

La diferencia principal frente al Llama 3.1 original es la especializacion en estonio; frente a la version estatica del mismo autor, la variante i1 usa matriz de importancia y suele ofrecer mejor calidad por byte. No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: hereda los sesgos de Llama 3.1 y del corpus de ajuste de tartuNLP; no se documentan evaluaciones de sesgo en la informacion disponible.
- Alucinacion: como todo modelo generativo de gran tamano, puede producir afirmaciones incorrectas con aparente seguridad, especialmente en dominios especializados.
- Cobertura linguistica: solo estonio e ingles estan declarados; el uso en castellano u otros idiomas no esta garantizado y probablemente degrade la calidad.
- Calidad de las cuantizaciones bajas: el propio autor advierte que IQ1_S es "para los desesperados" y Q2_K_S es de "calidad muy baja"; para produccion conviene Q4_K_M o superior.
- Licencia: la Llama 3.1 Community License impone restricciones, incluida la obligacion de mencionar "Built with Llama" y condiciones adicionales para entidades con mas de 700 millones de usuarios mensuales; revisar el texto completo antes de uso comercial.
- Contexto: la longitud de contexto efectiva de este ajuste no esta confirmada en la informacion disponible; no asumir 128.000 tokens sin verificarlo.
- Repositorio grande: 753,2 GB en total por acumular todas las cuantizaciones; conviene descargar solo el fichero necesario.
- Soporte de tool calling y agentes: no confirmado para este ajuste concreto.

## Enlaces

- Repositorio GGUF i1: https://huggingface.co/mradermacher/Llama-3.1-EstLLM-70B-Instruct-1126-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Llama-3.1-EstLLM-70B-Instruct-1126-GGUF
- Modelo base original: https://huggingface.co/tartuNLP/Llama-3.1-EstLLM-70B-Instruct-1126
- Pagina de descargas del autor: https://hf.tst.eu/model#Llama-3.1-EstLLM-70B-Instruct-1126-i1-GGUF
- Guia de uso de GGUF citada por el autor: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
