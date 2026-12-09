# eval-apply/silvann_tq_D8E4_minicpm5_15b_a2.5b

## Resumen

silvann_tq_D8E4_minicpm5_15b_a2.5b es un empaquetado cuantizado del modelo openbmb/MiniCPM5-15B-A2.5B, un transformer de tipo mezcla de expertos (MoE) con 15 000 millones de parametros totales y 2500 millones activos por token. Lo publica el usuario eval-apply dentro del ecosistema SiLVANN (Eval-Apply Generalized Interpreter), una herramienta de evaluacion e interpretacion de modelos que incluye su propia libreria de redes neuronales y su propio runtime de inferencia. Este repositorio no modifica los pesos del modelo original: solo cambia como se almacenan, aplicando una cuantizacion mixta TurboQuant con escala por fila y una rotacion Hadamard bloqueada con signos a lo largo del eje de entrada de cada matriz.

El resultado es un pack de unos 7,7 GB (repositorio de 8,3 GB) en el que los expertos enrutados se guardan a 4 bits por peso y el resto de matrices densas a 8 bits, mientras que el router, las normalizaciones y los tensores pequenos se conservan sin perdida. El autor verifico el pack contra la ejecucion original en transformers en fp32: el siguiente token en seis posiciones de un prompt de prueba y una continuacion greedy de ocho tokens coinciden con los del original, y los cinco logits mayores de la referencia se desvian 0,45 de media.

Su relevancia es doble. Por un lado, demuestra una via practica para reducir aproximadamente a la mitad el espacio de un MoE de 15B sin degradar la generacion greedy en la prueba realizada. Por otro, su utilidad queda condicionada al runtime propietario de SiLVANN: el formato silvann-packed-v3 no lo lee transformers, de modo que no es un sustituto directo del modelo base para quien trabaje con el stack estandar de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) heredado de openbmb/MiniCPM5-15B-A2.5B; empaquetado con codec TurboQuant y rotacion Hadamard bloqueada |
| Parametros totales | 15 000 millones (heredados del modelo base) |
| Parametros activos | 2500 millones (heredados del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta D8E4: expertos enrutados a 4 bits/peso, matrices densas a 8 bits/peso, escala por fila; router, normas y tensores pequenos sin perdida |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | silvann-packed-v3 (pack.json, layers/NNN/, global.pkl); no compatible con transformers |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos con 15B parametros totales y 2,5B activos, segun la nomenclatura del modelo base openbmb/MiniCPM5-15B-A2.5B. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO, ya que la model card de este repositorio solo describe el proceso de empaquetado.

La innovacion tecnica de este repositorio es el codec de cuantizacion. Cada matriz se rota a lo largo de su eje de entrada mediante una rotacion Hadamard bloqueada combinada con signos, lo que reparte la energia de los valores y reduce los valores atipicos antes de cuantizar. Sobre esa base se aplica TurboQuant con una escala por fila y una politica de anchura por tensor: 4 bits para los expertos enrutados (la mayor parte del peso parametrico de un MoE) y 8 bits para las matrices densas. El router, las normalizaciones y los tensores de menor tamano se mantienen en precision original. El autor valido el resultado comparando contra transformers en fp32: coincidencia del siguiente token en seis posiciones y de una continuacion greedy de ocho tokens, con una desviacion media de 0,45 en los cinco logits mayores.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base MiniCPM5-15B-A2.5B.
- Razonamiento y respuesta a instrucciones, segun las capacidades del modelo base (no detalladas en la informacion disponible).
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, vision o audio: no disponible.
- Inferencia exclusivamente a traves del runtime de SiLVANN; no es ejecutable con transformers ni con los runners habituales de GGUF.

## Casos de uso

- Evaluacion comparativa de cuantizacion: usar el pack para medir la degradacion real de un MoE de 15B al pasar los expertos a 4 bits, comparando logits y generaciones contra el modelo en fp32, tal como hizo el autor en la validacion.
- Investigacion sobre rotaciones Hadamard en cuantizacion: el pack sirve como referencia reproducible de una politica D8E4 con rotacion bloqueada y escala por fila para estudiar su efecto en la distribucion de activaciones y pesos.
- Despliegue en entornos con VRAM limitada dentro del ecosistema SiLVANN: con 7,7 GB de pesos, el modelo cabe en GPUs de consumo de 12-16 GB, lo que permite ejecutar un MoE de 15B en hardware que no admitiria el checkpoint original en precision alta.
- Pruebas de regresion de runtimes de inferencia: al incluir una verificacion documentada contra transformers en fp32, el pack puede usarse como caso de prueba para validar la correcta implementacion de codecs de cuantizacion en otras herramientas.
- Analisis de interpretabilidad: el runtime SiLVANN esta orientado a la interpretacion de modelos, de modo que el pack permite estudiar el comportamiento de los expertos enrutados con pesos comprimidos.
- Prototipado de asistentes conversacionales en local: siempre que el contexto del modelo base sea suficiente para la tarea, el tamano reducido del pack facilita iterar en una sola GPU de consumo sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de calidad aportada por el autor es la verificacion contra transformers en fp32: coincidencia del siguiente token en seis posiciones de un prompt de prueba, coincidencia de una continuacion greedy de ocho tokens y desviacion media de 0,45 en los cinco logits mayores de la referencia.

## Requisitos de hardware

- VRAM estimada: unos 7,7 GB solo para los pesos; con overhead de runtime y cache KV, el consumo real sera superior y depende de la longitud de contexto, que no esta documentada.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, el pack es apto para GPUs de consumo con 12 GB o mas (por ejemplo, RTX 3060 de 12 GB, RTX 4070 Ti, RTX 4090) y para GPUs de datacenter como A100 o H100 si se busca mayor throughput.
- Cabe en GPU de consumo: si, en principio, por el tamano de los pesos (7,7 GB); la viabilidad final depende del consumo del runtime SiLVANN y del contexto configurado.
- Opciones de despliegue: exclusivamente el runtime de SiLVANN. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato silvann-packed-v3 no lo lee transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| silvann_tq_D8E4_minicpm5_15b_a2.5b | 15B / 2,5B | no disponible | Apache 2.0 | silvann-packed-v3 (~7,7 GB) | Runtime SiLVANN |
| openbmb/MiniCPM5-15B-A2.5B (modelo base) | 15B / 2,5B | no disponible | Apache 2.0 | safetensors (transformers) | Ecosistema Hugging Face |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion relevante es contra el modelo base: mismos parametros y licencia, pero distinto formato, distinto tamano en disco y distinto runtime. No se dispone de informacion sobre otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- El formato silvann-packed-v3 solo lo lee el runtime de SiLVANN; no es cargable con transformers, vLLM, llama.cpp, Ollama ni TGI, lo que limita su adopcion fuera de ese ecosistema.
- La validacion de calidad es limitada: seis posiciones de un prompt y una continuacion de ocho tokens no garantizan el comportamiento en generaciones largas, tareas de razonamiento o contextos extensos.
- Los expertos a 4 bits pueden degradar tareas sensibles a la precision numerica (matematicas, codigo) de forma no capturada por la prueba greedy realizada.
- No hay informacion sobre sesgos, riesgo de alucinacion ni limitaciones idiomaticas especificas de este pack; habria que remitirse al modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el autor del pack no ofrece garantias sobre el; la responsabilidad del modelo original recae en openbmb.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (8 de diciembre de 2026), por lo que no cuenta con validacion de la comunidad.
- No se documentan la longitud de contexto, los idiomas soportados ni el pipeline, datos necesarios para planificar un despliegue en produccion.

## Enlaces

- Repositorio del pack: https://huggingface.co/eval-apply/silvann_tq_D8E4_minicpm5_15b_a2.5b
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
