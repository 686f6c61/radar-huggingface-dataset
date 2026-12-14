# chronarion/derpk31pro-means

## Resumen

Derpk31pro-means es un repositorio de artefactos auxiliares para el modelo Kimi K3.1 Pro de Moonshot AI, publicado por el usuario chronarion. No se trata de un modelo entrenado de forma independiente, sino de dos tablas de tensores que contienen la salida media de cada experto enrutado del modelo base, capa por capa. Estas tablas alimentan la herramienta derpk31pro, un runner de inferencia que sirve Kimi K3.1 Pro en hardware modesto (una sola DGX Station) sustituyendo las elecciones de experto mas debiles por su salida media ponderada, lo que reduce aproximadamente a la mitad el coste computacional del descarte.

El modelo base es un transformer de tipo mixture-of-experts (MoE) con 92 capas, cada una con 896 expertos, lo que suma 82.432 expertos en total. El repositorio ocupa 1,2 GB y contiene dos ficheros safetensors de 591 MB cada uno: una tabla de medias directas (`k31-expert-means.safetensors`) y una tabla reajustada (`k31-fmeans.safetensors`) optimizada para el uso real que hace derpk31pro de las medias, con una reduccion de KLD de aproximadamente el 12 % respecto a la primera.

Es relevante porque documenta una tecnica de compresion de inferencia poco habitual: en lugar de cuantizar pesos o podar expertos, se aproxima la contribucion de expertos descartados mediante una media precalculada, manteniendo la estructura del modelo intacta y operando sobre el checkpoint oficial en formato MXFP4. La licencia de las tablas es la Kimi K3 License, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tablas de medias de expertos para un transformer MoE (modelo base: Kimi K3.1 Pro) |
| Parametros totales | no disponible (el repositorio contiene solo tablas, no pesos del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los tensores se almacenan en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Kimi K3 License (license_name: kimi-k3-license, copyright 2026 Moonshot AI) |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado, sino dos tablas derivadas del checkpoint oficial de Kimi K3.1 Pro. Cada tensor corresponde a una capa MoE, de `L1` a `L92`, con forma `[896, 3584]` en bfloat16. La fila *e* de la capa *n* es la salida media del experto *e* en el espacio latente enrutado de esa capa (antes de la proyeccion ascendente de la salida enrutada), promediada sobre todos los tokens del texto de medicion que seleccionaron dicho experto.

Las medias se obtuvieron ejecutando el checkpoint oficial (expertos en MXFP4 con activaciones de 8 bits) capa por capa con el runner de referencia de derpk31pro (`tools/runner`, flag `--save-means`) sobre 64 ventanas de texto variado: codigo, chat, documentos, matematicas y otros dominios, excluidos del conjunto de evaluacion KLD de derpk31pro para que las metricas sean fuera de muestra. En total se registraron 192,9 millones de selecciones. Todos los expertos salvo uno (el experto 368 de la capa 62) fueron seleccionados al menos una vez; esa fila queda a cero.

La tabla reajustada (`k31-fmeans.safetensors`) se ajusta especificamente para el uso que derpk31pro hace de las medias: cada fila se entrena sobre las selecciones que los niveles de derpk31pro sustituyen por la media, ponderadas por el cuadrado del peso de enrutamiento (normalizado por la salida enrutada del token), y el error se mide despues de la RMSNorm y la proyeccion ascendente posteriores a los expertos. El ajuste empleo 425.984 tokens de calibracion de once tipos de texto, incluyendo texto multilingue, codigo y chat, sin solapamiento con las filas de evaluacion KLD. En el runner de referencia reduce el KLD aproximadamente un 12 % frente a la primera tabla, a la misma velocidad. Los perfiles `default` y `nortx` de derpk31pro leen esta tabla; los perfiles `fast` leen la primera.

## Capacidades

- Aproximacion de expertos descartados: permite sustituir la contribucion de un experto no seleccionado por su salida media ponderada, reduciendo a la mitad el coste del descarte segun el autor.
- Servicio de Kimi K3.1 Pro en hardware limitado: el runner derpk31pro sirve el modelo base en una sola DGX Station.
- Dos variantes de tabla: una de medias directas para perfiles `fast` y una reajustada para perfiles `default` y `nortx`.
- Integracion mediante variable de entorno `MEANS_DIR` en la configuracion de derpk31pro.
- El repositorio no aporta capacidades propias de generacion: estas dependen integramente del modelo base Kimi K3.1 Pro.

## Casos de uso

- Despliegue de Kimi K3.1 Pro en una unica DGX Station: las tablas permiten a derpk31pro omitir expertos debiles sin perder del todo su contribucion, haciendo viable servir un MoE de gran tamano en hardware acotado.
- Evaluacion de tecnicas de aproximacion de expertos: investigadores pueden comparar el KLD con y sin tablas de medias para medir el coste real del descarte de expertos.
- Perfilado de rendimiento en produccion: los perfiles `fast` usan la tabla de medias directas para priorizar velocidad, mientras que `default` y `nortx` usan la reajustada para priorizar calidad.
- Investigacion sobre enrutamiento MoE: las tablas permiten analizar que expertos se seleccionan con mas frecuencia y como se distribuye la carga entre las 92 capas.
- Reproducibilidad de experimentos: el runner de referencia con `--save-means` permite regenerar las tablas sobre otros corpus y comparar con las publicadas.
- Ajuste fino de calibracion: la tabla reajustada documenta el proceso de calibracion sobre 425.984 tokens, util como referencia para adaptar la tecnica a otros modelos MoE.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Selecciones de experto medidas | 192,9 millones |
| Expertos cubiertos | 82.431 de 82.432 (el experto 368 de la capa 62 nunca fue seleccionado) |
| Reduccion de KLD de la tabla reajustada frente a la directa | aproximadamente 12 % |
| Tokens de calibracion de la tabla reajustada | 425.984 |
| Ventanas de texto de medicion | 64 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- El repositorio en si ocupa 1,2 GB y no requiere GPU para almacenarse; los tensores se cargan en memoria al servir el modelo base.
- El modelo base Kimi K3.1 Pro esta pensado para ejecutarse en una sola DGX Station segun el autor, lo que implica un sistema con GPU de clase profesional (A100 o superior); no se detalla la VRAM exacta.
- No se especifica si el modelo base cabe en GPU de consumo (RTX 4090 u otras); no disponible.
- Opciones de despliegue: runner de referencia de derpk31pro (`tools/runner`) y los perfiles `default`, `nortx` y `fast` del propio derpk31pro. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor solo indica que la tabla reajustada mantiene la misma velocidad que la directa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| derpk31pro-means (este repo) | tablas de 82.432 expertos | no disponible | aproximacion de expertos descartados | Kimi K3 License | Hugging Face |
| Kimi K3.1 Pro (modelo base) | no disponible | no disponible | MoE con expertos MXFP4 | Kimi K3 License | Hugging Face |
| Alternativas de compresion MoE (poda, cuantizacion) | no disponible | no disponible | poda o cuantizacion de pesos | variable | no disponible |

No se dispone de informacion sobre modelos comparables directos en la documentacion proporcionada.

## Limitaciones y advertencias

- Las tablas no constituyen un modelo autonomo: sin el checkpoint de Kimi K3.1 Pro y el runner derpk31pro no son utilizables.
- La aproximacion por medias introduce error respecto a la salida exacta del experto; el autor cuantifica una reduccion de KLD del 12 % con la tabla reajustada, pero no se publican metricas de tareas downstream.
- El experto 368 de la capa 62 tiene fila cero porque nunca fue seleccionado en el corpus de medicion; su descarte no aporta nada, igual que sin tablas.
- Las medias dependen del corpus de medicion (64 ventanas de texto variado); su comportamiento en dominios muy distintos (por ejemplo, idiomas no representados) no esta caracterizado.
- La licencia Kimi K3 License es de tipo "other" y hereda las restricciones del modelo base; deben revisarse los terminos antes de cualquier uso comercial.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, y procede de un autor individual (chronarion), no de Moonshot AI; la validacion independiente es limitada.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de contexto o idioma del modelo base en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/chronarion/derpk31pro-means
- Modelo base Kimi K3.1 Pro: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Repositorio de derpk31pro en GitHub: https://github.com/chronarion/derpk31pro
