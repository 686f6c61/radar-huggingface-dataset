# maxkornstein/Fairforth-K3.1

## Resumen

Fairforth K3.1 es una compilacion comprimida y no oficial de Kimi K3.1 Pro, el modelo de Moonshot AI, publicada por el usuario maxkornstein en Hugging Face. El modelo original pesa 1,561 TB y esta version lo reduce a 446 GB (446.102.562.112 bytes) manteniendo todos los expertos enrutados, lo que permite ejecutarlo en una sola maquina con unos 512 GB de memoria. No es un lanzamiento oficial de Moonshot y no ha sido revisado ni respaldado por el fabricante.

La compresion se basa en un codificador propio que almacena los expertos enrutados (395,5 GB) a aproximadamente 1,16 bits por peso original, mientras que el resto del modelo (50,6 GB) usa tipos GGUF estandar (Q6_K, Q8_0, BF16 y router F32). El modelo se distribuye en 11 archivos GGUF y requiere compilar el motor especifico del autor desde el codigo fuente.

Su relevancia actual radica en que es una de las pocas builds de Kimi K3.1 Pro que cabe en una maquina de 512 GB, frente a la build libre de 593 GB (KarLexAI, IQ1_S) que no entra en ese hardware. El autor publica mediciones de divergencia KL frente al modelo completo, aunque advierte que no son puntuaciones de tareas y que no ha medido velocidad ni uso de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Kimi K3.1 Pro de Moonshot AI) |
| Parametros totales | 452.464.355.488 |
| Parametros activos | no disponible |
| Longitud de contexto | probado hasta 16.384 tokens; contexto mayor sin probar |
| Tipos de cuantizacion | GGUF con codificador propio para expertos (~1,16 bits/peso); Q6_K, Q8_0, BF16 y router F32 para el resto |
| Idiomas soportados | no disponible |
| Licencia | Kimi K3.1-Pro License (other), copiada sin cambios del repositorio de Moonshot |
| Formato de pesos | GGUF en 11 partes (`Kimi-K3.1-Pro-B450-mmA-TVM10-000NN-of-00011.gguf`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Kimi K3.1 Pro en la documentacion proporcionada. La model card de esta build solo describe el proceso de compresion: se conservan todos los expertos enrutados, almacenados a unos 1,16 bits por peso original mediante un codificador propio del autor, mientras que el resto de los pesos se guarda en tipos GGUF estandar. El router se mantiene en F32. El resultado es un unico archivo fusionado con sha256 `13df72e366006fbc44a64dd3d72448cd7174862bc08b1e13b267b466782fb4fb`.

No se detallan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO, ya que esta build es una derivacion comprimida y no un reentrenamiento. La innovacion tecnica destacable es el codificador de expertos a ~1,16 bits por peso, que permite reducir el modelo de 1,561 TB a 446 GB manteniendo todos los expertos, frente a alternativas como REAP80-code que eliminan el 20 % de los expertos. El autor publica un motor propio de inferencia en GitHub (fairforth-k31-engine) necesario para ejecutar el modelo.

## Capacidades

- Generacion de texto conversacional y continuacion de prosa, segun las familias de texto evaluadas por el autor (chat, prose, long documents).
- Generacion de codigo: la build obtiene una divergencia KL de 0,167 nats/token frente al modelo completo en la familia code, con un 89,3 % de coincidencia en el token mas probable.
- Uso de herramientas (tools): divergencia de 0,419 nats/token y 80,8 % de coincidencia en el token mas probable. No obstante, el autor indica que las llamadas a herramientas no se han probado con este archivo.
- Razonamiento matematico: divergencia de 0,178 nats/token y 87,6 % de coincidencia en el token mas probable.
- Sesiones de agente: evaluado con sesiones de 16k tokens, con divergencia de 2,682 nats/token y 55,1 % de coincidencia en el token mas probable.
- Procesamiento de documentos largos: evaluado en la familia long documents, con divergencia de 0,310 nats/token.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Inferencia local de Kimi K3.1 Pro en una sola maquina: permite ejecutar el modelo completo (todos los expertos) en equipos con unos 512 GB de memoria, algo imposible con la build libre de 593 GB. Requiere compilar el motor del autor desde el codigo fuente.
- Generacion de codigo en entornos con requisitos de privacidad: al ejecutarse en local, el codigo no sale de la infraestructura propia; la familia code es donde la build esta mas cerca del modelo completo (0,68 de ratio frente a la build de 593 GB).
- Asistencia en tareas de matematicas y razonamiento: la divergencia en math es la mas baja en terminos relativos (ratio 0,47 frente a la build de 593 GB), lo que la hace adecuada para pipelines de resolucion de problemas donde no se dispone de GPU en la nube.
- Experimentacion e investigacion sobre compresion de modelos: la build y su motor sirven para estudiar tecnicas de cuantizacion extrema de expertos (~1,16 bits/peso) y medir su impacto en la fidelidad respecto al modelo original.
- Despliegue en estaciones de trabajo con multiples A40: el autor la probo en GPUs NVIDIA A40, por lo que encaja en entornos de laboratorio con ese hardware y 512 GB de RAM.
- Procesamiento de documentos largos en local: aunque en esta familia la build queda ligeramente por detras de la de 593 GB (ratio 1,05), sigue siendo viable para resumen y analisis de textos extensos dentro del limite probado de 16k tokens.
- Sesiones de agente de contexto medio: evaluada a 16k tokens con mejor ratio que la build de 593 GB (0,94), aunque el autor advierte que la variabilidad del propio modelo completo en esa prueba es alta (1,77 nats/token entre ejecuciones validas).

## Benchmarks y rendimiento

El autor no publica puntuaciones de tareas (MMLU, HumanEval, GSM8K, etc.). Publica mediciones de divergencia KL media respecto al modelo completo, en nats por token, sobre texto reservado, comparando tres builds:

| Familia | Esta build (446 GB) | Build libre 593 GB | Ratio (esta / 593 GB) | Token top: esta / 593 GB | Build libre 80 % (322-350 GB) | Supera a la de 593 GB |
|---|---|---|---|---|---|---|
| code | 0,167 | 0,246 | 0,68 | 89,3 % / 87,4 % | 0,970 | si |
| tools | 0,419 | 0,713 | 0,59 | 80,8 % / 75,1 % | 1,489 | si |
| math | 0,178 | 0,379 | 0,47 | 87,6 % / 81,5 % | 1,205 | si |
| chat | 0,228 | 0,286 | 0,80 | 82,4 % / 82,1 % | 1,805 | no (no supera el umbral de confianza) |
| prose | 0,274 | 0,268 | 1,03 | 80,7 % / 81,1 % | 3,579 | no |
| long documents | 0,310 | 0,296 | 1,05 | 79,9 % / 80,6 % | 2,553 | no |
| agent sessions (16k tokens) | 2,682 | 2,849 | 0,94 | 55,1 % / 51,4 % | 3,896 | si |

El autor advierte que estas cifras no son puntuaciones de tareas, que el modelo completo no es perfectamente repetible (diferencias de ~0,04 nats/token en textos cortos y 1,77 nats/token en sesiones de agente de 16k tokens) y que las pruebas se hicieron en GPUs NVIDIA A40 con texto que incluye marcado de chat parcialmente desconocido para el modelo. La velocidad no se ha medido.

## Requisitos de hardware

- Memoria: unos 512 GB de memoria de sistema (los datos de expertos ocupan 368 GiB; el archivo completo, 415 GiB).
- GPU: probado en NVIDIA A40. No se especifica el numero de GPUs ni la VRAM total necesaria.
- GPU de consumo: no cabe en GPUs de consumo; el autor indica explicitamente que no es para portatiles.
- Mac: no probado aun.
- Carga inicial: la primera carga verifica los 395 GB de datos de expertos; con cache de disco caliente tardo 26 s en la prueba del autor. La carga en frio desde disco no se ha cronometrado.
- Despliegue: requiere el motor propio del autor (fairforth-k31-engine) compilado desde el codigo fuente; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Fairforth K3.1 (esta build) | 452.464.355.488 | probado a 16k | 446 GB | Kimi K3.1-Pro License | Hugging Face, con motor propio | Todos los expertos, ~1,16 bits/peso en expertos |
| KarLexAI Kimi-K3.1-Pro-GGUF | mismo modelo base | no disponible | 592,7 GB (IQ1_S) | no disponible | Hugging Face | No cabe en 512 GB; peor divergencia en code, tools, math y agentes |
| REAP80-code | mismo modelo base, 80 % de expertos | no disponible | 322-350 GB | no disponible | Hugging Face | Elimina expertos; peor divergencia en las siete familias |
| Kimi K3.1 Pro original (Moonshot AI) | no disponible | no disponible | 1,561 TB | Kimi K3.1-Pro License | Hugging Face (moonshotai) | Referencia de fidelidad; no cabe en una sola maquina de 512 GB |

## Limitaciones y advertencias

- No es un lanzamiento oficial de Moonshot AI; el fabricante no ha revisado ni respaldado esta build.
- No se han medido puntuaciones de tareas (codigo, uso de herramientas, agentes); solo divergencia KL de un paso sobre texto.
- Las llamadas a herramientas no se han probado con este archivo.
- El contexto probado es de 16.384 tokens; contextos mas largos no estan validados.
- La velocidad de inferencia no se ha medido.
- No se ha probado en Mac.
- Requiere compilar el motor desde el codigo fuente; no hay aplicacion de un clic.
- Necesita unos 512 GB de memoria y una GPU (probado en A40); no es apto para portatiles ni GPUs de consumo.
- La primera carga verifica los 395 GB de expertos; la carga en frio desde disco no esta cronometrada.
- La licencia Kimi K3.1-Pro incluye una clausula de Model-as-a-Service (acuerdo separado con Moonshot por encima de 20 millones de dolares de ingresos en 12 meses) y una clausula de display; el uso comercial esta sujeto a esas condiciones.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/maxkornstein/Fairforth-K3.1
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Motor de inferencia: https://github.com/maximilian-kornstein/fairforth-k31-engine
- Contacto del autor: Maxkornstein04@gmail.com
