# arthurclement/Qwen4-35B-A3B-MLX-8bit

## Resumen

Qwen4-35B-A3B-MLX-8bit es una cuantizacion en 8 bits del modelo Qwen4-35B-A3B de Alibaba Qwen, empaquetada para Apple silicon mediante el framework MLX. La publica el usuario arthurclement y sigue el mismo layout que la version de 4 bits de nace-ai, de modo que la herramienta Kapitsa puede cargarla con su cabecera MTP (multi-token prediction) y su tabla n-gram PLE. El paquete ocupa 51,9 GB en total y los pesos en memoria ascienden a 37,2 GB.

El modelo base es un MoE con 35B parametros totales y 3B activos por token, segun indica su nombre. Esta version concreta se distingue por mantener los expertos enrutados en 8 bits (grupo 64) en lugar de los 4 bits del pack de nace-ai, mientras que el resto de capas lineales tambien va en 8 bits, la tabla PLE en 4 bits y la vision y los tensores de hiperconexion en bf16. Es relevante para quienes ejecutan modelos grandes en Macs con memoria unificada y necesitan mas fidelidad numerica que la que ofrece una cuantizacion de 4 bits.

La ficha se basa unicamente en la model card del autor y en los metadatos de Hugging Face. No hay resultados de benchmarks ni datos de rendimiento medidos contra el modelo en bf16, por lo que las cifras de calidad se limitan al error de pesos reportado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) transformer, segun el nombre del modelo base; layout Qwen4 con hiperconexiones y cabecera MTP |
| Parametros totales | 35B (segun nombre del modelo base; recuento sin verificar) |
| Parametros activos | 3B (segun nombre del modelo base; recuento sin verificar) |
| Longitud de contexto | Aproximadamente 480K tokens por defecto en un Mac de 64 GB con Kapitsa; 1M con el pack de 4 bits |
| Tipos de cuantizacion | 8 bits grupo 64 en expertos enrutados y capas lineales; 4 bits grupo 32 en tabla PLE; bf16 en vision e hiperconexion |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con archivos separados mtp.safetensors y ple.safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos por token. La model card del pack cuantizado no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo original de Qwen y no se reproducen aqui. Lo que si documenta el autor es la estructura del empaquetado: 40 capas de decoder mas una capa MTP, con tensores de hiperconexion (`block_inject_weight`) que deben permanecer en bf16 para que Kapitsa los acepte.

La conversion parte del pack de 4 bits de nace-ai (revision cfe69183) y del modelo original Qwen/Qwen4-35B-A3B (revision c06f0c19). Para cada capa, el script `tools/qwen4_requant_experts_8bit.py` divide el tensor bf16 `mlp.experts.gate_up_proj` de forma [256, 1024, 2048] en mitades gate y up, y cuantiza gate, up y `down_proj` con cuantizacion afin de MLX por redondeo al mas cercano, 8 bits y grupo 64. Antes de escribir cada capa se verifica que los expertos de 4 bits desquantizados coincidan con las rebanadas bf16 (error relativo inferior al 25 %), lo que confirma la orientacion y el split gate/up. La innovacion principal es el layout compatible con la cabecera MTP y la tabla n-gram PLE de Kapitsa, que los cuants de mlx-community y LM Studio no conservan.

## Capacidades

- Generacion de texto y conversacion multi-turno, con pipeline declarado image-text-to-text.
- Procesamiento de imagenes y texto combinados (vision en bf16).
- Razonamiento y decodificacion con cabecera MTP (multi-token prediction), que acelera la generacion especulativa en Kapitsa.
- Soporte de contexto largo: aproximadamente 480K tokens por defecto en un Mac de 64 GB.
- Servidor compatible con la API de OpenAI en http://127.0.0.1:8000/v1, lo que habilita integracion con clientes existentes.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: con 37,2 GB de pesos y un contexto de unos 480K tokens, el modelo puede mantener conversaciones largas con historial extenso sin salir del equipo, usando `kapitsa serve` y la interfaz web integrada.
- Analisis de documentos extensos: la ventana de contexto permite cargar informes, libros o bases de codigo completas y hacer preguntas sobre ellos en una sola sesion, algo inviable con modelos de contexto corto.
- Procesamiento de imagenes y texto: al conservar la torre de vision en bf16, sirve para tareas de descripcion de imagenes, extraccion de datos de capturas o documentos escaneados y respuesta a preguntas visuales.
- Desarrollo asistido en local: el modelo puede integrarse en editores o herramientas CLI mediante el endpoint compatible con OpenAI, generando y revisando codigo sin enviar datos a la nube.
- Prototipado de agentes: la cabecera MTP y la API compatible con OpenAI permiten construir pipelines de varios pasos y decodificacion especulativa en un solo Mac, utiles para pruebas de concepto de agentes antes de pasar a produccion.
- Investigacion sobre cuantizacion: el pack incluye el script de conversion y el informe de error de pesos, lo que lo convierte en una referencia practica para estudiar el impacto de pasar de 4 a 8 bits en expertos enrutados.
- Inferencia privada y sensible: al ejecutarse integramente en hardware local, es adecuado para entornos donde los datos no pueden salir del dispositivo, como sanidad, legal o analisis financiero interno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta el error relativo de Frobenius de los pesos de los expertos enrutados frente a bf16, sobre las 41 capas:

| Pack | Error relativo |
|---|---|
| nace-ai 4 bits | 8,6 % a 9,5 % |
| Este pack de 8 bits | 0,73 % a 0,82 % |

El propio autor advierte que es una medida en espacio de pesos y que no se ha ejecutado divergencia KL ni ningun benchmark contra el modelo en bf16.

## Requisitos de hardware

- VRAM o memoria unificada: los pesos ocupan 37,2 GB; el paquete completo en disco son 51,9 GB.
- Hardware validado: M5 Max con 64 GB, con Kapitsa 0.2.43, cargando la cabecera MTP (profundidad 2) y respondiendo correctamente.
- En un Mac de 64 GB, Kapitsa ofrece aproximadamente 480K tokens de contexto por defecto; con el pack de 4 bits se alcanza 1M.
- No cabe en GPUs de consumo con 24 GB o menos (RTX 4090, etc.) en esta cuantizacion; esta pensado para Apple silicon con memoria unificada amplia.
- Despliegue: Kapitsa (`brew install nace-ai/tap/kapitsa` y `kapitsa serve --model arthurclement/Qwen4-35B-A3B-MLX-8bit`), con endpoint compatible con OpenAI. Los cuants de mlx-community y LM Studio no son compatibles con Kapitsa 0.2.43 porque cuantizan los tensores de hiperconexion y carecen de los archivos mtp y ple separados.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arthurclement/Qwen4-35B-A3B-MLX-8bit | 35B totales, 3B activos (sin verificar) | ~480K en 64 GB | 8 bits (expertos y lineales), 4 bits PLE, bf16 vision | Apache 2.0 | Hugging Face, requiere Kapitsa |
| nace-ai/Qwen4-35B-A3B-MLX-4bit | 35B totales, 3B activos (sin verificar) | 1M en 64 GB | 4 bits en expertos | Apache 2.0 | Hugging Face, requiere Kapitsa |
| Qwen/Qwen4-35B-A3B (bf16) | 35B totales, 3B activos (sin verificar) | no disponible | bf16 | Apache 2.0 | Hugging Face |

La diferencia principal entre el pack de 8 bits y el de 4 bits es la fidelidad de los expertos enrutados (error relativo de 0,73-0,82 % frente a 8,6-9,5 %) a cambio de menos contexto disponible en el mismo hardware. Frente al modelo bf16, el pack de 8 bits reduce el espacio en disco y memoria, aunque el autor no ha medido la degradacion en tareas reales.

## Limitaciones y advertencias

- No se ha ejecutado ningun benchmark ni calculo de divergencia KL contra el modelo en bf16; la calidad real de las respuestas tras la cuantizacion no esta verificada.
- El contexto maximo practico baja de 1M (pack de 4 bits) a unos 480K tokens en un Mac de 64 GB por el mayor tamano de los pesos.
- El modelo solo funciona con Kapitsa 0.2.43 o superior; los cuants de mlx-community y LM Studio no cargan por el tratamiento de los tensores de hiperconexion y la ausencia de archivos mtp y ple.
- El recuento de parametros (35B totales, 3B activos) procede del nombre del modelo y no esta verificado, segun advierte Hugging Face.
- No hay informacion sobre sesgos, idiomas soportados, riesgo de alucinacion o comportamiento en tool calling; se desconoce si el modelo base los documenta.
- Licencia Apache 2.0, que permite uso comercial, pero el pack modifica los archivos de nace-ai y conviene revisar el CHANGELOG y conversion.json para trazabilidad.
- El autor no reporta latencia ni throughput medidos; el rendimiento en produccion depende del hardware y de la version de Kapitsa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arthurclement/Qwen4-35B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack de 4 bits de referencia: https://huggingface.co/nace-ai/Qwen4-35B-A3B-MLX-4bit
- Herramienta Kapitsa: `brew install nace-ai/tap/kapitsa`
