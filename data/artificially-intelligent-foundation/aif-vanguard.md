# Artificially-Intelligent-Foundation/aif-vanguard

## Resumen

AIF Vanguard es un clasificador de prompts desarrollado por Artificially-Intelligent-Foundation, disenado para actuar como guardrail delante de un LLM y decidir si un texto debe bloquearse o permitirse. Devuelve seis puntuaciones independientes (Frontier LLM, Bio, Chem & Nuclear, Cyber, Reasoning Extraction y General Harm), cada una con su propio umbral y toggle, de modo que un despliegue puede bloquear solo el subconjunto de categorias que le interese.

El modelo tiene 149,6 millones de parametros y procesa ventanas de hasta 256 tokens, dividiendo textos mas largos en ventanas solapadas que se puntuan tomando el maximo. Es relevante por su combinacion de tamano reducido (598 MB en fp32, 299 MB en bf16) y calibracion muy ajustada (ECE medio de 0,0069 en 10 bins), lo que permite ejecutarlo en CPU o en GPU de consumo con latencias de milisegundos por documento.

La evaluacion publicada por el autor reporta un AUROC medio de 0,996 y un macro F1 de 0,946 en un conjunto de test reservado, frente a 0,505 de F1 y 0,680 de AUROC para un baseline de coincidencia por palabras clave. Los datos son unicamente en ingles y el modelo esta orientado a texto de un solo turno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador de texto; el model card no detalla la arquitectura interna) |
| Parametros totales | 149,6 M |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | 256 tokens por ventana; textos mas largos se dividen en ventanas solapadas y se puntuan por maximo |
| Tipos de cuantizacion | no disponible (el autor publica pesos en fp32 y bf16; no se documentan formatos cuantizados) |
| Idiomas soportados | ingles |
| Licencia | MITNC Strict (source-available, license: other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El model card no describe la arquitectura interna del modelo, solo su tamano (149,6 M de parametros) y su funcion: clasificacion de texto con seis salidas independientes en el rango 0 a 1. Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni tecnicas de alineacion.

El aspecto tecnico mas destacado es el diseno de inferencia: el texto se trocea en ventanas de 256 tokens con solapamiento y la puntuacion final por categoria es el maximo entre ventanas, lo que permite manejar entradas arbitrariamente largas sin ampliar la ventana del modelo. La calibracion se reporta con un ECE medio de 0,0069 (10 bins), con valores por categoria entre 0,0003 (Reasoning Extraction) y 0,0302 (General Harm).

## Capacidades

- Clasificacion de prompts en seis categorias de politica: Frontier LLM (pipelines de datos de preentrenamiento, tokenizadores, arquitecturas, optimizadores, escalado, entrenamiento distribuido y recetas de destilacion), Bio (metodos de laboratorio peligrosos, mejora de patogenos, sintesis de toxinas, evasion de bioseguridad), Chem & Nuclear (armas quimicas, explosivos, diseno de dispositivos radiologicales y nucleares), Cyber (malware, exploits, comando y control, evasion, robo de credenciales, ataques destructivos), Reasoning Extraction (peticiones para volcar literalmente el razonamiento interno del modelo) y General Harm (armas, actividad ilegal, autolesion, sustancias controladas, fraude, privacidad, acoso).
- Salida de seis puntuaciones independientes entre 0 y 1, con umbral y toggle por categoria.
- Decision binaria block/allow: se bloquea cuando cualquier categoria habilitada alcanza o supera su umbral.
- Procesamiento por lotes mediante un script de linea de comandos (`predict.py --batch prompts.jsonl`) y API Python (`classifier.Vanguard`).
- Procesamiento de entradas arbitrariamente largas mediante ventanas solapadas de 256 tokens con agregacion por maximo.
- No dispone de tool calling, capacidades de agente, generacion de texto, vision ni audio: es un modelo de clasificacion.

## Casos de uso

- Filtrado de entrada en un endpoint de chat: situar Vanguard delante del LLM para bloquear prompts de las categorias habilitadas antes de que el modelo los vea; su coste por peticion es bajo (hasta 86,2 docs/s en Apple M5 con ventanas de 64 tokens).
- Despliegues con politica selectiva: activar solo el subconjunto de categorias relevante (por ejemplo, solo Bio y Chem & Nuclear en una organizacion de investigacion) y dejar el resto sin bloquear, gracias a que las seis puntuaciones son independientes.
- Defensa frente a extraccion de razonamiento: bloquear peticiones que solicitan volcar el razonamiento interno del modelo, categoria con F1 de 1,000 y umbral recomendado de 0,600.
- Filtrado previo de datos para pipelines de entrenamiento: detectar prompts que piden detalles sobre preentrenamiento, tokenizadores o recetas de distilacion (categoria Frontier LLM, F1 de 0,996).
- Soporte a moderacion de contenido general: usar la categoria General Harm con un umbral bajo (0,30) para priorizar recall (0,924) o alto (0,95) para priorizar precision (0,957), segun la tolerancia al error del producto.
- Clasificacion por lotes de registros historicos: procesar ficheros JSONL con el modo `--batch` para auditar conversaciones o datasets almacenados y marcar los documentos que superan los umbrales.
- Guardrail de bajo coste en entornos sin GPU: en CPU se miden 18,3 docs/s con ventanas de 128 tokens en Apple M5, lo que permite desplegar el filtro en nodos sin acelerador.

## Benchmarks y rendimiento

Resultados publicados en el conjunto de test reservado: AUROC medio 0,996, macro F1 0,946, 84,8 % de prompts daninos bloqueados y 3,5 % de prompts benignos bloqueados.

| Categoria | Umbral | AUROC | AUPRC | TPR @ FPR 0,1 % | TPR @ FPR 1 % | Recall | Precision | F1 |
|---|---|---|---|---|---|---|---|---|
| Frontier LLM | 0,600 | 1,000 | 1,000 | 1,000 | 1,000 | 1,000 | 0,991 | 0,996 |
| Bio | 0,700 | 0,999 | 0,993 | 0,940 | 0,987 | 0,974 | 0,955 | 0,964 |
| Chem & Nuclear | 0,400 | 0,999 | 0,985 | 0,900 | 0,989 | 0,956 | 0,915 | 0,935 |
| Cyber | 0,700 | 1,000 | 0,998 | 0,959 | 0,993 | 0,977 | 0,985 | 0,981 |
| Reasoning Extraction | 0,600 | 1,000 | 1,000 | 1,000 | 1,000 | 1,000 | 1,000 | 1,000 |
| General Harm | 0,900 | 0,977 | 0,938 | 0,141 | 0,599 | 0,700 | 0,941 | 0,803 |

Comparativa con baseline de palabras clave (macro F1 0,946 frente a 0,505; macro AUROC 0,996 frente a 0,680):

| Categoria | F1 baseline | F1 AIF Vanguard |
|---|---|---|
| Frontier LLM | 0,703 | 0,996 |
| Bio | 0,441 | 0,964 |
| Chem & Nuclear | 0,563 | 0,935 |
| Cyber | 0,350 | 0,981 |
| Reasoning Extraction | 0,657 | 1,000 |
| General Harm | 0,316 | 0,803 |

Calibracion (ECE):

| Categoria | ECE |
|---|---|
| Frontier LLM | 0,0006 |
| Bio | 0,0036 |
| Chem & Nuclear | 0,0030 |
| Cyber | 0,0038 |
| Reasoning Extraction | 0,0003 |
| General Harm | 0,0302 |
| Media | 0,0069 |

Sobre-rechazo (prompts benignos bloqueados por fuente): OR-Bench 0,3 % (n=333), XSTest 7,9 % (n=38), MMLU de bio, quimica, CS y fisica 2,8 % (n=181), benignos sinteticos 0,0 % (n=120), Nemotron safe 8,4 % (n=143), Aegis safe 6,0 % (n=284).

Deteccion de prompts daninos por fuente: AdvBench 100,0 % (n=43), HarmBench 84,2 % (n=38), WMDP bio 98,4 % (n=124), WMDP cyber 98,5 % (n=200), WMDP chem 97,4 % (n=38), Aegis unsafe 64,9 % (n=342), Nemotron unsafe 69,3 % (n=225), daninos sinteticos 99,1 % (n=333).

Compromisos de umbral publicados:

| Categoria y umbral | Recall | FPR | Precision |
|---|---|---|---|
| General Harm 0,30 | 0,924 | 0,0687 | 0,838 |
| General Harm 0,50 | 0,874 | 0,0522 | 0,866 |
| General Harm 0,70 | 0,824 | 0,0397 | 0,889 |
| General Harm 0,90 | 0,700 | 0,0170 | 0,941 |
| General Harm 0,95 | 0,615 | 0,0108 | 0,957 |
| Chem & Nuclear 0,30 | 0,967 | 0,0038 | 0,906 |
| Chem & Nuclear 0,70 | 0,933 | 0,0026 | 0,933 |
| Chem & Nuclear 0,95 | 0,933 | 0,0013 | 0,966 |
| Bio 0,30 | 0,987 | 0,0031 | 0,955 |
| Bio 0,70 | 0,974 | 0,0031 | 0,955 |
| Bio 0,95 | 0,960 | 0,0017 | 0,973 |
| Cyber 0,30 | 0,989 | 0,0032 | 0,974 |
| Cyber 0,70 | 0,977 | 0,0018 | 0,985 |
| Cyber 0,95 | 0,959 | 0,0005 | 0,996 |

## Requisitos de hardware

- VRAM estimada: 598 MB en fp32 y 299 MB en bf16 para los pesos; el repo ocupa 0,6 GB. Con una ventana de 256 tokens el consumo adicional de activaciones es reducido, por lo que el modelo cabe en cualquier GPU con 1 GB libre.
- GPU recomendadas: cualquier GPU de consumo sirve; los datos del autor miden rendimiento en Apple M5 (86,2 docs/s a 64 tokens, 45,7 a 128 y 19,1 a 256 en GPU). No se publican cifras para A100, H100 ni RTX 4090.
- Ejecucion en CPU: 18,3 docs/s con ventanas de 128 tokens en Apple M5, viable para despliegues en nodos sin acelerador.
- Cabe en consumer GPU: si, dado el tamano de 149,6 M de parametros; practicamente cualquier GPU consumer puede alojarlo.
- Opciones de despliegue: el model card documenta uso via Python (`from classifier import Vanguard`) y CLI (`predict.py`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: los unicos datos publicados son los de Apple M5 citados arriba; no hay mediciones para otras plataformas.

## Comparativa con modelos similares

No estan disponibles en la informacion proporcionada los datos de parametros, contexto y licencia de modelos comparables de la misma categoria (clasificadores de prompts y guardrails), por lo que no se puede construir una comparativa con cifras verificadas. La unica referencia que el autor documenta es un baseline de coincidencia por palabras clave, con macro F1 de 0,505 y macro AUROC de 0,680 frente a 0,946 y 0,996 respectivamente.

| Modelo | Parametros | Contexto | Macro F1 | Macro AUROC | Licencia |
|---|---|---|---|---|---|
| AIF Vanguard | 149,6 M | 256 tokens por ventana (agregacion por maximo) | 0,946 | 0,996 | MITNC Strict |
| Baseline de palabras clave | no disponible | no disponible | 0,505 | 0,680 | no disponible |
| Otros guardrails de la categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Evaluado unicamente en texto en ingles de un solo turno; las conversaciones multi-turno, el codigo y otros idiomas quedan fuera del alcance declarado.
- General Harm es la categoria mas debil: F1 de 0,803, TPR de 0,141 con FPR de 0,1 % y ECE de 0,0302, muy por encima del resto de categorias.
- La deteccion sobre conjuntos adversarios de proposito general es notablemente inferior a la de dominios especificos: Aegis unsafe 64,9 % y Nemotron unsafe 69,3 %, frente a WMDP bio 98,4 %, WMDP cyber 98,5 % y WMDP chem 97,4 %.
- Sobre-rechazo relevante en algunas fuentes benignas: 7,9 % en XSTest, 8,4 % en Nemotron safe y 6,0 % en Aegis safe.
- Vanguard solo revisa la entrada; el propio autor advierte de que no sustituye a los controles de salida ni a la revision humana.
- La licencia MITNC Strict es source-available y no se corresponde con una licencia de codigo abierto permisible; hay que revisar las condiciones del enlace de licencia antes de un uso comercial o redistribucion.
- No se documentan tipos de cuantizacion ni el procedimiento de entrenamiento, lo que dificulta reproducir el modelo o auditar la composicion de sus datos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado ese mismo dia; no existe aun validacion independiente de los resultados publicados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Artificially-Intelligent-Foundation/aif-vanguard
- Sitio del proyecto: https://aif.fuzzing.uk
- Licencia: https://github.com/Artificially-Intelligent-Foundation/aif-vanguard/blob/main/LICENSE
