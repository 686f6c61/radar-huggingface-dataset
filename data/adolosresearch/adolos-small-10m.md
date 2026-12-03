# adolosresearch/adolos-small-10m

## Resumen

Adolos Small es un clasificador binario de phishing entrenado desde cero por Rodrigo Simon dentro del proyecto personal Adolos. El modelo estima la probabilidad de que una pagina web sea fraudulenta a partir de su URL y su HTML, sin ejecutar JavaScript. Con 8.547.073 parametros (8,5M) y un peso int8 de 9,2 MB, esta disenado para inferencia en CPU, incluso dentro de un navegador mediante ONNX Runtime Web.

El modelo se apoya en un tokenizador propio byte-level BPE de 8.192 tokens y una ventana maxima de 512 tokens (511 ids mas el token [CLS]). La salida es un unico logit que se transforma en probabilidad mediante sigmoide, y el `config.json` incluye dos umbrales calibrados: aviso en 0,823 (1% de falsos positivos en validacion) y bloqueo en 0,996 (0,1% de falsos positivos).

Su relevancia actual radica en la relacion entre coste computacional y utilidad practica: obtiene un AP de 0,988 y un ROC-AUC de 0,989 en el conjunto de test completo, y supera a clasificadores lineales y a Gemini 2.5 Pro en zero-shot en los benchmarks de PhreshPhish a bajas tasas de phishing, con un modelo tres ordenes de magnitud mas pequeno que GTE-large. Existe una variante mayor, Adolos Base (91,7M parametros), con mejor rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de clasificacion de texto sobre tokenizador byte-level BPE propio; arquitectura interna no detallada en la model card |
| Parametros totales | 8.547.073 (8,5M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (511 ids de entrada mas [CLS]) |
| Tipos de cuantizacion | int8 (`detector_int8.onnx`, 9,2 MB) y fp32 (`detector_fp32.onnx`, 34,3 MB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (int8 y fp32), tokenizador en JSON |

## Arquitectura y entrenamiento

La model card no detalla la topologia interna de la red (numero de capas, dimensiones ocultas, mecanismo de atencion). Lo que si se especifica es el pipeline completo: la entrada es el texto generado por la funcion `pagina_a_texto(url, html)`, que convierte la URL y el HTML estatico de la pagina en una secuencia de texto; esa secuencia se tokeniza con un BPE byte-level de vocabulario 8.192 y se trunca a 511 tokens, anadiendo [CLS] al inicio. La red produce un unico logit y la probabilidad de phishing se calcula como 1 / (1 + e^(−logit)).

El entrenamiento parte de cero (no es un fine-tuning de un modelo preentrenado) y utiliza el dataset PhreshPhish v1.0.1, complementado con paginas legitimas dificiles recopiladas por el autor. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion principal es la eficiencia: un modelo de 8,5M parametros que cabe en 9,2 MB en int8 y que puede ejecutarse en navegador con ONNX Runtime Web, manteniendo un AP de 0,988 en test.

## Capacidades

- Clasificacion binaria de phishing a partir de URL y HTML estatico, sin ejecutar JavaScript.
- Salida de un unico logit transformable en probabilidad calibrada mediante sigmoide.
- Dos umbrales operativos precalibrados en `config.json`: `umbral_aviso` (0,823) y `umbral_bloqueo` (0,996).
- Inferencia en CPU sin GPU, con pesos int8 de 9,2 MB.
- Ejecucion en navegador mediante ONNX Runtime Web.
- Deteccion de paginas de login fraudulentas: en 377 paginas legitimas con campo de contrasena no vistas en entrenamiento, avisa en el 5,0% de los casos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto: es exclusivamente un clasificador.

## Casos de uso

- Filtrado en navegador o extension: el modelo int8 de 9,2 MB puede cargarse con ONNX Runtime Web y evaluar cada pagina antes de mostrarla, usando `umbral_aviso` para advertir y `umbral_bloqueo` para bloquear.
- Pasarela de correo o mensajeria: clasificar enlaces entrantes antes de que el usuario haga clic, con el umbral de bloqueo calibrado a 0,1% de falsos positivos en validacion para minimizar interrupciones.
- Proteccion de endpoints en CPU: integrar el modelo en agentes de seguridad que no dispongan de GPU, aprovechando los 9,2 MB int8 y la latencia propia de un modelo de 8,5M parametros.
- Analisis por lotes de URL sospechosas: procesar listas de enlaces con el runtime ONNX en CPU para priorizar la revision manual de los casos con probabilidad intermedia.
- Senal auxiliar en sistemas antiphishing existentes: combinar la probabilidad del modelo con blocklists y antivirus como capa adicional, dado que la model card lo presenta explicitamente como complemento y no sustituto.
- Deteccion en entornos con recursos muy limitados: dispositivos embebidos o contenedores sin aceleracion, donde un modelo de 34,3 MB en fp32 o 9,2 MB en int8 es viable.
- Investigacion y reproduccion de benchmarks: el modelo y su tokenizador permiten reproducir los resultados de PhreshPhish a distintas tasas de phishing con un coste computacional minimo.

## Benchmarks y rendimiento

Resultados en el conjunto de test completo: AP de 0,988 y ROC-AUC de 0,989. Detecta el 59,6% del phishing con 0,1% de falsos positivos y el 30,2% con 0,01%. En 2.787 paginas legitimas dificiles de dominios no vistos en entrenamiento, avisa en el 3,7% y bloquea el 0,4%.

AP en los benchmarks de PhreshPhish por tasa de phishing (media sobre los conjuntos de benchmark; ± es la mayor distancia entre la media y los extremos de su intervalo de confianza bootstrap del 95%):

| Modelo | Parametros | 0,05% | 0,1% | 0,5% | 1% | 5% |
|---|---:|---:|---:|---:|---:|---:|
| Adolos Base | 91,7M | 0,638 ± 0,004 | 0,744 ± 0,004 | 0,894 ± 0,003 | 0,928 ± 0,002 | 0,971 ± 0,001 |
| GTE-large | 335M | 0,605 ± 0,005 | 0,688 ± 0,004 | 0,835 ± 0,004 | 0,876 ± 0,003 | 0,938 ± 0,002 |
| Adolos Small | 8,5M | 0,383 ± 0,005 | 0,486 ± 0,006 | 0,709 ± 0,005 | 0,786 ± 0,005 | 0,912 ± 0,002 |
| FFN | no disponible | 0,251 ± 0,005 | 0,337 ± 0,005 | 0,580 ± 0,006 | 0,681 ± 0,005 | 0,864 ± 0,003 |
| Linear (SVM) | no disponible | 0,223 ± 0,004 | 0,319 ± 0,005 | 0,583 ± 0,005 | 0,684 ± 0,005 | 0,861 ± 0,005 |
| Gemini 2.5 Pro, zero-shot | no disponible | 0,100 ± 0,001 | 0,178 ± 0,002 | 0,484 ± 0,004 | 0,625 ± 0,004 | 0,838 ± 0,003 |

Precision al detectar el 90% del phishing (solo medias):

| Modelo | 0,05% | 0,1% | 0,5% | 1% | 5% |
|---|---:|---:|---:|---:|---:|
| Adolos Base | 0,236 | 0,367 | 0,719 | 0,839 | 0,964 |
| GTE-large | 0,089 | 0,156 | 0,374 | 0,543 | 0,858 |
| Gemini 2.5 Pro, zero-shot | 0,039 | 0,072 | 0,261 | no disponible | no disponible |

## Requisitos de hardware

- VRAM: no requiere GPU; ejecucion en CPU con ONNX Runtime.
- Memoria en disco: 9,2 MB para `detector_int8.onnx` y 34,3 MB para `detector_fp32.onnx`.
- GPU recomendadas: no aplica; el modelo esta pensado para CPU y navegador.
- Cabe en cualquier GPU de consumo, pero no es necesario; tambien cabe en dispositivos embebidos.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider), ONNX Runtime Web en navegador, o cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles en la informacion proporcionada; con 8,5M parametros y 512 tokens de entrada se espera una latencia muy baja en CPU, pero no se han publicado cifras.
- Dependencias del ejemplo oficial: huggingface_hub 1.8.0, tokenizers 0.22.2, onnxruntime 1.32.0, selectolax 1.0.2 y NumPy 2.4.4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AP a 1% phishing | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Adolos Small | 8,5M | 512 tokens | 0,786 | Apache-2.0 | Hugging Face, ONNX |
| Adolos Base | 91,7M | no disponible | 0,928 | no disponible | Hugging Face |
| GTE-large | 335M | no disponible | 0,876 | no disponible | no disponible |
| Gemini 2.5 Pro (zero-shot) | no disponible | no disponible | 0,625 | propietaria | API de Google |

Adolos Small es el modelo mas pequeno de la comparativa y el unico con licencia Apache-2.0 confirmada y pesos ONNX publicos. Frente a clasificadores lineales (SVM) y FFN, mejora el AP en todas las tasas de phishing evaluadas. Frente a Gemini 2.5 Pro en zero-shot, lo supera en todas las tasas, aunque se trata de una comparacion entre un modelo especializado y un modelo generalista sin ajuste.

## Limitaciones y advertencias

- No garantiza seguridad y no sustituye a un antivirus ni a blocklists; la propia model card lo declara fuera de alcance.
- La entrada debe construirse exactamente con `pagina_a_texto(url, html)` y sin ejecutar JavaScript; cualquier desviacion en el preprocesado degrada la calibracion.
- Ventana limitada a 512 tokens: paginas largas se truncan, lo que puede perder senales relevantes del HTML.
- Rendimiento notablemente inferior a Adolos Base a bajas tasas de phishing: AP de 0,383 frente a 0,638 al 0,05%.
- En paginas legitimas dificiles avisa en el 3,7% de los casos y bloquea el 0,4%; en paginas de login con contrasena el aviso sube al 5,0%, con el coste de friccion para el usuario.
- No se documentan sesgos conocidos, composicion del dataset ni cobertura de idiomas; la model card no indica los idiomas soportados.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos calibrados por los umbrales.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; es un proyecto personal.
- El modelo se entreno sobre PhreshPhish v1.0.1 y paginas legitimas recopiladas por el autor; su generalizacion a dominios y tecnicas de phishing no representadas en ese dataset no esta garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adolosresearch/adolos-small-10m
- Adolos Base: https://huggingface.co/adolosresearch/adolos-base-92m
- Proyecto Adolos: https://adolos.dev
- Dataset PhreshPhish: https://huggingface.co/datasets/phreshphish/phreshphish
- Paper de referencia: arXiv:2507.10854 (https://arxiv.org/abs/2507.10854)
