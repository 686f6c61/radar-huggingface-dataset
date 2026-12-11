# anusoft/Hy-MT3-1.8B-4bit-mlx

## Resumen

Hy-MT3-1.8B-4bit-mlx es una conversion al formato MLX con cuantizacion de 4 bits del modelo de traduccion multilingue tencent/Hy-MT3-1.8B, desarrollado originalmente por Tencent. El repositorio lo mantiene el usuario anusoft y su unico aporte es el cambio de formato de pesos: el modelo, la arquitectura y los datos de entrenamiento son integramente del autor original. Con 1.791.080.448 parametros y un tamano de repositorio de aproximadamente 1 GB, esta pensado para ejecutar traduccion automatica en hardware Apple Silicon mediante la libreria mlx-lm.

El modelo cubre traduccion entre ingles, chino y tailandes (y combinaciones entre ellos), con pipeline declarado de traduccion. Su relevancia practica esta en que permite desplegar un traductor de calidad razonable en un portatil o Mac de sobremesa con memoria unificada modesta, sin GPU dedicada y sin depender de servicios en la nube.

La model card reporta mediciones propias de chrF sobre 100 frases de google/wmt24pp que situan a esta conversion por delante de translategemma-4b-it 4-bit (MLX) en las seis direcciones evaluadas, con menor consumo de memoria pico y mayor velocidad. Se trata de una muestra pequena con una sola metrica automatica, por lo que los datos deben interpretarse como indicativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | hunyuan_v1_dense (transformer denso, segun tag del repositorio) |
| Parametros totales | 1.791.080.448 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX); el modelo base admite otras conversiones via mlx_lm |
| Idiomas soportados | multilingual, en, zh, th |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (4-bit) |

## Arquitectura y entrenamiento

El modelo base tencent/Hy-MT3-1.8B emplea una arquitectura transformer densa identificada en los tags como hunyuan_v1_dense, con aproximadamente 1.800 millones de parametros. Esta conversion mantiene esa arquitectura intacta y solo aplica cuantizacion de 4 bits con la herramienta de conversion de mlx-lm (`python -m mlx_lm convert --hf-path tencent/Hy-MT3-1.8B --mlx-path <out> -q --q-bits 4`).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si el modelo original uso RLHF, DPO u otras tecnicas de alineacion; la model card de esta conversion remite a la del modelo fuente para esos detalles. Tampoco se documentan innovaciones tecnicas especificas de decodificacion o atencion mas alla de la propia conversion a MLX. La unica aportacion tecnica verificable de este repositorio es la cuantizacion a 4 bits y su empaquetado para inferencia en Apple Silicon.

## Capacidades

- Traduccion automatica multilingue entre ingles, chino y tailandes, en ambas direcciones y en pares cruzados (th→zh, zh→th).
- Generacion de texto condicionada por plantilla de chat (`apply_chat_template`) con instrucciones en lenguaje natural sobre el idioma destino y el formato de salida.
- Salida controlada: la model card ejemplifica instrucciones para que el modelo devuelva solo la traduccion sin explicaciones adicionales.
- Decodificacion greedy reproducible con temperatura 0.0, adecuada para tareas de traduccion donde se busca determinismo.
- Ejecucion local en Apple Silicon mediante mlx-lm, sin necesidad de GPU dedicada.
- Soporte de cuantizacion adicional o conversion a otros formatos partiendo del modelo base (no incluido en este repositorio).
- No se documentan capacidades de tool calling, razonamiento multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Traduccion de documentacion tecnica en local: el modelo puede traducir manuales o README del ingles al chino o al tailandes en un Mac, sin enviar contenido propietario a servicios externos, gracias a su ejecucion offline con mlx-lm.
- Localizacion de interfaz de usuario y cadenas de producto: con decodificacion greedy y una instruccion de "solo salida traducida", encaja en pipelines que necesitan respuestas deterministas y formato limpio para su insercion directa en ficheros de recursos.
- Atencion al cliente multilingue en el borde: puede integrarse en una aplicacion de escritorio o servicio local para traducir mensajes entrantes en ingles, chino o tailandes antes de que los procese un agente humano o un sistema posterior.
- Procesamiento de contenido en dispositivos Apple: al ocupar aproximadamente 1,4 GB de memoria pico y alcanzar 38-64 tok/s en un M1 Max, es viable en portatiles para traducir articulos, correos o notas de forma interactiva.
- Preprocesamiento de corpus para investigacion: util para generar traducciones preliminares de conjuntos de datos en-wmt o similares antes de una revision humana, especialmente en pares con poca cobertura de herramientas comerciales como th↔zh.
- Prototipado de sistemas de traduccion en cadena: sirve como componente traductor dentro de pipelines mas amplios (transcripcion, traduccion, sintesis) en entornos de desarrollo sobre macOS, donde MLX ofrece integracion nativa con el hardware.
- Evaluacion comparativa de cuantizaciones: al existir el modelo base en otros formatos, este repositorio permite medir la perdida de calidad de la cuantizacion 4-bit frente a precision completa en tareas de traduccion.

## Benchmarks y rendimiento

La model card incluye mediciones de chrF (sacrebleu, mayor es mejor) sobre 100 frases de google/wmt24pp, con decodificacion greedy en un Apple M1 Max, mlx-lm 0.32.2 y mlx 0.32.5. El autor advierte que es una muestra pequena y una sola metrica automatica.

| Direccion | translategemma-4b-it 4-bit (MLX) | este modelo |
|---|---|---|
| en→th | 42,3 | 47,8 |
| en→zh | 29,7 | 35,5 |
| th→en | 44,5 | 48,0 |
| zh→en | 44,8 | 48,6 |
| th→zh | 20,8 | 25,1 |
| zh→th | 37,7 | 41,4 |
| Memoria pico | ~2,6 GB | ~1,4 GB |
| Velocidad | 16-24 tok/s | 38-64 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BLEU en WMT oficial) en la informacion disponible. Las cifras de chrF anteriores son las unicas aportadas y no se midieron en iPhone ni iPad.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 1,4 GB de memoria pico en inferencia 4-bit, segun la medicion del autor en un M1 Max.
- Hardware objetivo: Apple Silicon con memoria unificada; el autor midio en M1 Max y no verifico en iPhone ni iPad.
- GPU dedicadas (A100, H100, RTX 4090): no aplica directamente, ya que el formato MLX esta orientado a Apple Silicon; para CUDA habria que reconvertir el modelo base.
- Cabe en equipos consumer Apple: si, con holgura en cualquier Mac con al menos 8 GB de memoria unificada, dado el consumo de ~1,4 GB.
- Despliegue: mlx-lm (libreria declarada); otras opciones como llama.cpp, Ollama, vLLM o TGI requeririan convertir el modelo base a GGUF u otro formato, no incluido en este repositorio.
- Rendimiento: 38-64 tok/s en M1 Max con decodificacion greedy, frente a 16-24 tok/s de la alternativa comparada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento (chrF, media de las 6 direcciones) |
|---|---|---|---|---|---|
| Hy-MT3-1.8B-4bit-mlx (este) | 1,8 B | no disponible | Apache-2.0 | MLX 4-bit | ~41,1 |
| translategemma-4b-it 4-bit (MLX) | 4 B (aprox., segun nombre) | no disponible | no disponible | MLX 4-bit | ~36,6 |
| tencent/Hy-MT3-1.8B (base) | 1,8 B | no disponible | Apache-2.0 | safetensors | no disponible en esta ficha |

La comparativa se limita a los dos modelos medidos por el autor; no se dispone de datos de otros traductores comparables (por ejemplo, NLLB o M2M-100) en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion se basa en 100 frases de un unico dataset y una sola metrica automatica (chrF); no hay validacion con evaluadores humanos ni con BLEU/COMET en WMT oficial.
- El modelo solo cubre de forma declarada ingles, chino y tailandes; no se garantiza calidad en otros idiomas pese a la etiqueta "multilingual".
- No se documenta la longitud de contexto soportada, lo que impide planificar su uso en documentos largos sin pruebas previas.
- Al ser una cuantizacion 4-bit, es esperable cierta perdida de calidad frente al modelo base en precision completa; el autor no cuantifica esa diferencia.
- Riesgo de alucinacion y de anadir explicaciones o contenido no solicitado si no se usa una instruccion estricta de salida; el ejemplo de la model card insiste en limitar la respuesta a la traduccion.
- Sesgos: no se documentan sesgos conocidos del modelo base ni de esta conversion.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar la model card del modelo original por si anade condiciones adicionales sobre datos de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria independiente.
- No verificado en iPhone ni iPad; el rendimiento medido corresponde a un unico equipo (M1 Max).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anusoft/Hy-MT3-1.8B-4bit-mlx
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Dataset de evaluacion: https://huggingface.co/datasets/google/wmt24pp
- Libreria de inferencia: mlx-lm (https://github.com/ml-explore/mlx-lm)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
