# barha/url-phishing-alora

## Resumen

`barha/url-phishing-alora` es un adaptador aLoRA (Activated LoRA) sobre el modelo base `ibm-granite/granite-4.1-8b` de IBM, publicado por el usuario barha el 23 de diciembre de 2026. Su unica tarea es clasificar si una URL es de phishing analizando unicamente su texto, sin abrir ni resolver el enlace, y devolver un JSON con la forma `{"phishing": true}` o `{"phishing": false}`. El turno de usuario esperado es `Link:` seguido de la URL en la linea siguiente, que coincide con el formato del "link lane" de Granite Switch for Security.

Tecnicamente es un adaptador de rango 32 y alpha 64 aplicado sobre los modulos de atencion y MLP (`q`, `k`, `v`, `o`, `gate`, `up` y `down_proj`) del Granite 4.1 de 8.000 millones de parametros, con invocacion condicionada a la cabecera de asistente mediante las etiquetas think del formato de chat de Granite (tokens de invocacion `[100264, 78191, 100265]`). El entrenamiento es muy ligero: una epoca, como maximo 45 minutos (10,2 minutos registrados), con 6.811 URL de entrenamiento, de las cuales 3.382 son phishing.

Su relevancia practica es alta para un adaptador de nicho: en el conjunto de test de 3.772 URL alcanza F1 de 0,9659 y accuracy de 0,9658 con umbral 0,5, frente a F1 de 0,6204 y accuracy de 0,7203 del modelo base con prompting, lo que supone una mejora de unos 34 puntos de F1 a umbral fijo. El repositorio ocupa 0,4 GB, la licencia es Apache 2.0 y las descargas y likes registrados son cero en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA activado por token (aLoRA) sobre `ibm-granite/granite-4.1-8b` (transformer decoder-only); biblioteca `peft` |
| Parametros totales | No disponible para el adaptador; el modelo base `granite-4.1-8b` es de 8B |
| Parametros activos | No aplica (no es un modelo MoE; los datos del adaptador son r=32, alpha=64 sobre 7 matrices por capa) |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada en la ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT; libreria indicada: `peft`) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 32 con alpha 64 sobre las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` de cada capa de `ibm-granite/granite-4.1-8b` en la revision `1504002f650e656a0a3789d99574df12e3e94ed0`. Se trata de un aLoRA (Activated LoRA), una variante en la que el adaptador se activa solo cuando aparecen los tokens de invocacion, en este caso la cabecera de asistente (`alora_invocation_tokens` `[100264, 78191, 100265]`). La ventaja de este mecanismo es que permite compartir una unica pasada de prefill (prefill unico) con el resto de comprobaciones del "link lane" de Granite Switch for Security, de modo que tanto el adaptador como el guardian base evaluan el mismo enlace sin duplicar el calculo del contexto.

El entrenamiento consistio en una sola epoca, con lotes de 16 y perdida calculada unicamente sobre la respuesta (`{"phishing": true|false}`). Los datos provienen del conjunto de paginas web phish de Hannousse y Yahiouche (Mendeley Data, 2021, CC BY 4.0) en la copia `pirocheto/phishing-url` en el commit `1375d45`. Se tomo el split de `train` y se elimino cada decima fila para formar el split de desarrollo (766 URL), sobre el que se eligio el umbral de corte; ademas se descartaron 81 URL identicas a alguna del split de desarrollo o del de test. El resultado son 6.811 URL de entrenamiento, 3.382 de ellas phishing. No se documenta RLHF, DPO ni entrenamiento adicional del modelo base.

## Capacidades

- Clasificacion binaria de phishing a partir del texto de la URL, sin necesidad de resolver, abrir ni descargar el enlace.
- Salida estructurada en JSON con las claves `{"phishing": true}` o `{"phishing": false}`, adecuada para ser parseada por automatizaciones.
- Invocacion selectiva mediante tokens de cabecera de asistente (aLoRA), lo que permite coexistir con el modelo base y con otras comprobaciones en un mismo prefill.
- Integracion con el "link lane" de Granite Switch for Security: el prompt esperado es la linea `Link:` seguida de la URL.
- Evaluacion en pocos minutos y en una sola epoca, lo que facilita reentrenar el adaptador con nuevos corpora de phishing.
- No se documentan capacidades de tool calling, agentes, vision, audio, multiidioma ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Filtrado de enlaces en correo corporativo: el adaptador clasifica en una sola pasada cada URL extraida de un mensaje y, con su precision de 0,9658 en test, rechaza enlaces sospechosos sin ejecutar ninguna peticion de red peligrosa.
- Analisis previo en pasarelas de mensajeria (Slack, Teams, ChatOps): permite marcar automaticamente enlaces enviados por usuarios en canales internos y mostrar un aviso antes de que se haga clic.
- Revision de comentarios y publicaciones en plataformas UGC: un servidor puede invocar el adaptador sobre cada URL publicada y aplicar moderacion automatica antes de la visualizacion publica.
- Enriquecimiento en SIEM/SOAR: en un flujo de triaje de incidentes, el adaptador clasifica las URL presentes en eventos y alertas para priorizar las que presentan mayor riesgo, sin depender de listas negras externas.
- Reentrenamiento periodico con nuevos corpus: la naturaleza de aLoRA sobre un Granite 8B permite adaptar el clasificador a nuevos patrones de phishing con una epoca y un coste de entrenamiento minimo, lo que reduce el tiempo de puesta al dia frente a reentrenar un modelo completo.
- Segunda opinion en pipelines con Granite Switch for Security: el adaptador usa el mismo formato de prompt que el link lane, de modo que puede consumir el mismo prefill y combinar su veredicto con el del guardian base para reducir falsos negativos.

## Benchmarks y rendimiento

Datos comparando el adaptador con el modelo base con prompting sobre el criterio del link lane. El corte del adaptador es 0,67 y el del base es 0,01 (los umbrales que maximizan la accuracy de desarrollo en cada caso); se incluyen tambien los valores a umbral 0,5.

| Conjunto | Modelo | F1 | Accuracy | TP | FP | FN | N |
|---|---|---|---|---|---|---|---|
| Dev | Adaptador (corte 0,67) | 0,9627 | 0,9648 | 348 | 9 | 18 | 766 |
| Dev | Adaptador (0,5) | 0,9604 | 0,9621 | 352 | 15 | 14 | 766 |
| Dev | Base (corte 0,01) | 0,7640 | 0,8081 | 238 | 19 | 128 | 766 |
| Dev | Base (0,5) | 0,6131 | 0,7298 | 164 | 5 | 202 | 766 |
| Test | Adaptador (corte 0,67) | 0,9625 | 0,9629 | 1796 | 50 | 90 | 3772 |
| Test | Adaptador (0,5) | 0,9659 | 0,9658 | 1825 | 68 | 61 | 3772 |
| Test | Base (corte 0,01) | 0,7596 | 0,7993 | 1196 | 67 | 690 | 3772 |
| Test | Base (0,5) | 0,6204 | 0,7203 | 862 | 31 | 1024 | 3772 |
| Test primeros 1000 | Adaptador (0,5) | 0,9611 | 0,9590 | 506 | 19 | 22 | 1000 |
| Test primeros 1000 | Base (0,5) | 0,5974 | 0,6940 | 227 | 5 | 301 | 1000 |
| Test, host en entrenamiento | Adaptador (0,5) | 0,9918 | 0,9906 | 666 | 7 | 4 | 1169 |
| Test, host en entrenamiento | Base (0,5) | 0,7102 | 0,7417 | 370 | 2 | 300 | 1169 |
| Test, host nuevo | Adaptador (0,5) | 0,9516 | 0,9547 | 1159 | 61 | 57 | 2603 |
| Test, host nuevo | Base (0,5) | 0,5665 | 0,7107 | 492 | 29 | 724 | 2603 |

## Requisitos de hardware

- El adaptador en si ocupa 0,4 GB en safetensors; el coste real de inferencia lo determina el modelo base `granite-4.1-8b` que se carga encima.
- VRAM estimada para el modelo base en BF16: alrededor de 16 GB (8B de parametros mas margen de activaciones). No se detallan cuantizaciones del adaptador en la ficha, pero al ser PEFT es compatible con cuantizar el base (4 bits) si se usa una ruta de carga compatible con peft.
- GPU recomendadas: A100 40/80 GB, H100 u otras tarjetas con 24 GB o mas de VRAM para ejecucion en precision completa del base. En consumer GPU, una RTX 4090 (24 GB) permite servir el base en BF16 con margen limitado; una RTX 3090 (24 GB) en condiciones similares.
- Despliegue: libreria `peft` sobre `transformers` para cargar el adaptador sobre el base. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.
- Latencia y throughput: no disponibles. La unica referencia temporal en la ficha es el tiempo de entrenamiento (10,2 minutos en una epoca con 6.811 ejemplos), no de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| barha/url-phishing-alora | Adaptador aLoRA sobre Granite 8B | Adaptador r=32; base 8B | No disponible | F1 0,9659 en test (3.772 URL) | Apache 2.0 | Hugging Face (0 descargas, 0 likes al consultar) |
| ibm-granite/granite-4.1-8b con prompt (baseline del autor) | LLM generalista | 8B | No disponible | F1 0,6204 en test a umbral 0,5 | No indicada en la informacion disponible | Hugging Face (modelo base) |
| Clasificadores de URL especificos (p. ej. basados en features lexicas) | Modelo discriminativo | No disponible | No aplica | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada mas alla del baseline del modelo base que el propio autor reporta.

## Limitaciones y advertencias

- El adaptador clasifica unicamente por el texto de la URL: no contempla analisis de contenido, reputacion de dominio, edad del registro, certificados TLS ni comportamiento en tiempo de ejecucion. URLs legitimas con texto ofuscado o, al contrario, ataques por contenido alojado en dominios limpios, pueden escapar del clasificador.
- Sobre host nuevos (no vistos en entrenamiento) el F1 a umbral 0,5 baja a 0,9516 frente a 0,9918 sobre hosts conocidos; conviene vigilar la deriva en dominios emergentes.
- El umbral de decision esta calibrado sobre el split de desarrollo del propio dataset; en produccion puede requerir recalibracion. Los umbrales de mayor accuracy del adaptador (0,67) y del base (0,01) no son coincidentes.
- El dataset de entrenamiento y evaluacion procede de un unico corpus (Hannousse y Yahiouche, 2021); no se documento evaluacion en otros corpus, lo que limita la generalizacion a distribuciones distintas de phishing.
- El repositorio registra 0 descargas y 0 likes y un historial de creacion de un solo dia; es un adaptador experimental sin adopcion publica verificable.
- No se documentan sesgos linguisticos, sesgos por TLD o por longitud de URL; el riesgo de alucinacion es acotado por la salida binaria estructurada, pero la ausencia de un esquema estricto de validacion de JSON puede requerir parsing defensivo por parte del cliente.
- Licencia Apache 2.0 declarada en la ficha del adaptador; hay que verificar que los terminos del modelo base y del dataset de entrenamiento (CC BY 4.0) se cumplan en el uso comercial, incluyendo la atribucion de la fuente de datos.
- Requiere cargar el modelo base de 8B completo; no es desplegable por si solo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/barha/url-phishing-alora
- Modelo base Granite 4.1 8B: https://huggingface.co/ibm-granite/granite-4.1-8b
- Copia del dataset: https://huggingface.co/datasets/pirocheto/phishing-url (commit 1375d45)
- Dataset original (Mendeley Data, 2021, Hannousse y Yahiouche): no disponible como enlace en la informacion proporcionada
- Granite Switch for Security (repositorio o documentacion): no disponible como enlace en la informacion proporcionada
