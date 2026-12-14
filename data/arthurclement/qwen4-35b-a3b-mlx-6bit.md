# arthurclement/Qwen4-35B-A3B-MLX-6bit

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen (Alibaba). Esta ficha describe la cuantizacion de 6 bits para Apple Silicon publicada por el usuario arthurclement, que adapta los pesos del modelo base al formato MLX y al runtime Kapitsa. El modelo resuelve tareas de generacion de texto, conversacion e imagen-a-texto, y su interes principal reside en que permite ejecutar un MoE de gran tamano en hardware de consumo de Apple con una ventana de contexto muy amplia.

La particularidad de este pack es que cuantiza los expertos enrutados a 6 bits (frente a los 4 bits del pack de nace-ai del que deriva), manteniendo el resto de capas en 8 bits, el `block_inject_weight` de hiperconexion en bf16 y la vision en bf16. El resultado ocupa 43,6 GB en disco y 29,2 GB de pesos en memoria, lo que permite cargarlo en un Mac de 64 GB con unos 780K tokens de contexto por defecto.

Es relevante ahora porque el ecosistema MLX y los runtimes especializados como Kapitsa estan permitiendo llevar modelos MoE de escala media-alta a equipos locales, algo impensable hace poco. Aun asi, se trata de un pack de cuantizacion sin benchmarks publicados frente al modelo en bf16, por lo que su validacion cualitativa esta pendiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con hiperconexiones y cabeza MTP (multi-token prediction) |
| Parametros totales | 35B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | A3B (aproximadamente 3B activos, segun nombre; sin verificar) |
| Longitud de contexto | 780K tokens por defecto en Mac de 64 GB (1M con el pack de 4 bits, 480K con el de 8 bits) |
| Tipos de cuantizacion | Expertos enrutados a 6 bits grupo 64; resto de capas lineales a 8 bits grupo 64; tabla PLE n-gram a 4 bits grupo 32; hiperconexion y vision en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), con ficheros separados `mtp.safetensors` y `ple.safetensors` |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40 capas de decoder mas una capa MTP. Cada capa contiene expertos enrutados con proyecciones `gate_up_proj` de forma [256, 1024, 2048] y `down_proj`, ademas de un tensor de hiperconexion `block_inject_weight` de forma [4, 8192]. Incorpora una cabeza MTP (multi-token prediction) y una tabla PLE (probabilistic lookup embedding) de n-gramas, que el runtime Kapitsa explota para decodificacion especulativa y aceleracion. La parte de vision se mantiene en bf16.

El proceso de cuantizacion, descrito en el script `tools/qwen4_requant_experts_8bit.py` del repositorio, parte del pack de 4 bits de nace-ai (revision `cfe69183`) y del modelo original `Qwen/Qwen4-35B-A3B` en la revision `c06f0c19`. Para cada una de las 40 capas y la capa MTP se separa la proyeccion `gate_up_proj` en mitades gate y up, y se cuantizan gate, up y `down_proj` con cuantizacion afin de redondeo al mas cercano de MLX a 6 bits con grupo 64. Antes de escribir cada capa se verifica que los expertos de 4 bits de nace-ai, una vez desquantizados, coinciden con las rebanadas bf16 con error relativo inferior al 25 %, lo que confirma la orientacion y la separacion gate/up. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni sobre si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento y respuesta a instrucciones (pipeline `conversational`).
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`), con torre de vision en bf16.
- Prediccion multi-token (MTP) que acelera la decodificacion en el runtime Kapitsa.
- Aprovechamiento de la tabla PLE de n-gramas para decodificacion especulativa.
- Soporte de API compatible con OpenAI a traves de `kapitsa serve` en `/v1`.
- Capacidades multilingues: no disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede mantener conversaciones multi-turno con contexto muy largo (hasta 780K tokens por defecto en un Mac de 64 GB), lo que permite cargar documentos extensos o historiales completos sin truncar.
- Analisis de documentos largos: gracias a la ventana de contexto ampliada, se pueden procesar manuales, expedientes o bases de codigo completas en una sola pasada para resumir, extraer entidades o responder preguntas sobre el contenido.
- Descripcion y analisis de imagenes: al soportar imagen-a-texto, se puede usar para generar descripciones, extraer informacion de capturas o clasificar contenido visual acompanado de instrucciones textuales.
- Prototipado de aplicaciones compatibles con OpenAI: mediante `kapitsa serve`, se puede apuntar cualquier cliente que hable el protocolo OpenAI al endpoint local, lo que facilita integrar el modelo en herramientas existentes sin reescribir codigo.
- Desarrollo y pruebas sin conexion: al ejecutarse en local sobre Apple Silicon, es adecuado para entornos con requisitos de privacidad o sin acceso a la nube, manteniendo los datos en el equipo.
- Experimentacion con cuantizacion y MLX: el pack incluye el script de conversion y el fichero `conversion.json` con tamanos y sha256 de cada fichero, lo que lo convierte en una base util para estudiar el efecto de la cuantizacion de expertos a 6 bits frente a 4 y 8 bits.
- Evaluacion comparativa de packs de cuantizacion: al existir packs de 4, 6 y 8 bits del mismo modelo, sirve para medir el equilibrio entre calidad y consumo de memoria en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta el error relativo de Frobenius de los pesos de los expertos enrutados frente a bf16, medido sobre las 41 capas:

| Pack | Error relativo |
|---|---|
| nace-ai 4 bits | 8,6 % a 9,5 % |
| Este pack de 6 bits | 2,25 % a 2,49 % |
| Pack de 8 bits | 0,73 % a 0,82 % |

Se trata de una medida en el espacio de pesos; no se ha ejecutado divergencia KL ni benchmarks contra el modelo en bf16. El autor indica que el pack ha sido aceptado por `kapitsa doctor` (Kapitsa 0.2.43, M5 Max, 64 GB) con la cabeza MTP, y que el pack de 8 bits, construido con el mismo script, ha sido servido y responde correctamente.

## Requisitos de hardware

- Pesos en memoria: 29,2 GB (el repositorio ocupa 43,6 GB en disco).
- Memoria recomendada: Mac de 64 GB para obtener unos 780K tokens de contexto por defecto.
- Cabe en Apple Silicon de gama alta; el autor lo ha validado en un M5 Max de 64 GB. No se indica compatibilidad con GPUs NVIDIA ni con CUDA.
- Opciones de despliegue: runtime Kapitsa (`brew install nace-ai/tap/kapitsa` y `kapitsa serve --model arthurclement/Qwen4-35B-A3B-MLX-6bit`), que expone una interfaz web en el puerto 8000 y una API compatible con OpenAI en `/v1`.
- No se indica soporte para vLLM, llama.cpp, Ollama ni TGI; el formato es MLX y depende de las particularidades del runtime Kapitsa (ficheros `mtp.safetensors` y `ple.safetensors`, `block_inject_weight` en bf16).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision de expertos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (6 bits) | 35B totales, A3B activos (sin verificar) | 780K por defecto en 64 GB | 6 bits grupo 64 | Apache 2.0 | MLX / Kapitsa |
| nace-ai/Qwen4-35B-A3B-MLX-4bit | 35B totales, A3B activos | 1M por defecto en 64 GB | 4 bits | Apache 2.0 | MLX / Kapitsa |
| arthurclement/Qwen4-35B-A3B-MLX-8bit | 35B totales, A3B activos | 480K por defecto en 64 GB | 8 bits | Apache 2.0 | MLX / Kapitsa |
| Qwen/Qwen4-35B-A3B (bf16) | 35B totales, A3B activos | no disponible | bf16 | Apache 2.0 | Pesos originales |

Los tres packs derivan del mismo modelo base y comparten arquitectura y licencia; las diferencias estan en la precision de los expertos, el error relativo de pesos y el contexto maximo que cabe en 64 GB. No se dispone de comparaciones de rendimiento en tareas entre ellos.

## Limitaciones y advertencias

- No se han ejecutado benchmarks ni divergencia KL frente al modelo en bf16; la calidad real de la cuantizacion a 6 bits no esta medida mas alla del error de pesos.
- El recuento de parametros (35B totales, A3B activos) procede del nombre del modelo y no esta verificado.
- El pack depende del runtime Kapitsa y de su version (validado con 0.2.43); otras herramientas MLX o LM Studio pueden rechazar los tensores de hiperconexion o no encontrar los ficheros `mtp.safetensors` y `ple.safetensors`.
- El contexto maximo depende de la memoria disponible: 780K en 64 GB con este pack, menos con el de 8 bits (480K) y mas con el de 4 bits (1M).
- No hay informacion sobre sesgos, riesgo de alucinacion ni comportamiento multilingue especifico de este pack; deben evaluarse por separado en el modelo base.
- El pack tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validacion de la comunidad.
- Licencia Apache 2.0, que permite uso comercial; conviene revisar igualmente las condiciones del modelo base y del pack de nace-ai del que deriva.

## Enlaces

- Pack de 6 bits en Hugging Face: https://huggingface.co/arthurclement/Qwen4-35B-A3B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack de 4 bits de nace-ai: https://huggingface.co/nace-ai/Qwen4-35B-A3B-MLX-4bit
- Pack de 8 bits del mismo autor: https://huggingface.co/arthurclement/Qwen4-35B-A3B-MLX-8bit
- Runtime Kapitsa: `brew install nace-ai/tap/kapitsa`
