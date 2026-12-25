# litert-community/Nemotron-3-Nano-30B-A3B

## Resumen

Nemotron-3-Nano-30B-A3B es un modelo de generacion de texto de tipo mezcla de expertos (MoE) con 30.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, desarrollado originalmente por NVIDIA y redistribuido por la comunidad LiteRT en formato LiteRT-LM para ejecucion local en dispositivos Apple. Combina capas de atencion con capas Mamba2 en una arquitectura hibrida, lo que reduce el coste de atencion en contextos largos frente a un transformer puro.

Esta ficha cubre la conversion a LiteRT-LM publicada por litert-community, que incluye seis ficheros `.litertlm` cuantizados en int4 y mixed int4 con ventanas de contexto de 2.048 y 4.096 tokens. El interes practico es que permite ejecutar un modelo de 30B en la GPU de un Mac mediante una sola instalacion de `pip`, con un rendimiento medido de 118,0 tokens/s en decodificacion y 1.266 tokens/s en prefill sobre un Apple M5 Max de 64 GB, con un pico de memoria de 21,2 GB.

El modelo soporta seis idiomas (ingles, espanol, frances, aleman, japones e italiano) y modo de razonamiento activado por defecto mediante etiquetas think. Su licencia es la NVIDIA Nemotron Open Model License, que condiciona el uso comercial a los terminos del acuerdo de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba2 + atencion, mezcla de expertos (MoE) |
| Parametros totales | 30.000 millones (30B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 2.048 o 4.096 tokens segun fichero (ventana de contexto del modelo base: no disponible en la informacion proporcionada) |
| Tipos de cuantizacion | int4 (bloques de 32) y mixed int4 (mezcla de 4 y 8 bits) |
| Idiomas soportados | Ingles, espanol, frances, aleman, japones, italiano |
| Licencia | nvidia-nemotron-open-model-license |
| Formato de pesos | LiteRT-LM (`.litertlm`); el modelo base esta en BF16 safetensors |

## Arquitectura y entrenamiento

El modelo es un MoE hibrido que alterna capas de atencion con capas Mamba2 (state space model). Los tags de la model card (`mamba2`, `hybrid`, `moe`, `reasoning`) confirman esta combinacion. Al activar solo unos 3.000 millones de parametros por token de un total de 30.000 millones, el coste de inferencia se acerca al de un modelo de 3B denso, pero con la capacidad representacional de uno de 30B.

Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO) no estan disponibles en la informacion proporcionada. La conversion a LiteRT-LM fue realizada por litert-community a partir de `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16`. Los pesos cuantizados a 4 bits, salvo la matriz de salida final (`lm_head`), se redondearon usando las matrices de importancia publicadas por bartowski y unsloth en sus versiones GGUF del mismo modelo. El fichero `litertlm_manifest.json` detalla las excepciones a la cuantizacion de 4 bits.

## Capacidades

- Generacion de texto en seis idiomas: ingles, espanol, frances, aleman, japones e italiano.
- Razonamiento con modo de pensamiento (thinking) activado por defecto; se puede desactivar con `ThinkingConfig(enable_thinking=False)`.
- Aritmetica basica y resolucion de problemas matematicos: en GSM8K obtiene 95 de 100 con thinking desactivado y 40 de 40 con thinking activado sobre las primeras 40 preguntas.
- Copia exacta de cadenas largas: 12 de 12 numeros de 48 digitos reproducidos correctamente.
- Recuperacion de informacion en contexto: localiza un numero en un texto de unos 1.500 tokens tanto con thinking activado como desactivado.
- Conversaciones multi-turno: resuelve correctamente un chat de tres turnos (suma, nombre, suma duplicada).
- Ejecucion local en GPU de Apple mediante LiteRT-LM (backend WebGPU) y en CPU.
- No se documenta soporte de tool calling, function calling, vision ni audio en la informacion proporcionada.

## Casos de uso

- **Asistente local en Mac para desarrolladores**: el modelo se ejecuta con una sola instalacion de `pip` y responde a 118 tokens/s en un M5 Max, lo que permite tener un asistente de codigo y consultas tecnicas sin enviar datos a la nube.
- **Prototipado de razonamiento matematico en local**: con thinking activado obtiene 40 de 40 en GSM8K, adecuado para validar pipelines de resolucion de problemas antes de desplegar modelos mas grandes.
- **Procesamiento de documentos con contexto medio**: la ventana de 4.096 tokens cubre la mayoria de articulos, correos largos e informes; el modelo localiza correctamente datos dentro de textos de unos 1.500 tokens.
- **Aplicaciones multilingues en entornos europeos**: soporte de espanol, frances, aleman e italiano permite atender a usuarios en cuatro idiomas europeos sin cambiar de modelo.
- **Generacion de codigo asistida en entornos sin conexion**: el formato LiteRT-LM permite ejecutarlo completamente en local, util en entornos con restricciones de red o de confidencialidad.
- **Chatbots de atencion al cliente multi-turno**: el modelo mantiene el estado a lo largo de tres turnos (suma, nombre, operacion derivada) y dispone de hasta 4.096 tokens de contexto para conversaciones medianas.
- **Procesamiento de texto japones en aplicaciones de traduccion o resumen**: es uno de los pocos modelos MoE hibridos que incluye japones entre sus idiomas soportados.
- **Evaluacion comparativa de cuantizacion**: los ficheros int4 y mixed int4 permiten medir el trade-off velocidad/precision (118,0 frente a 108,1 tokens/s; 95 frente a 94 aciertos en GSM8K sin thinking).

## Benchmarks y rendimiento

Datos medidos con LiteRT-LM 0.21.0, decodificacion greedy, sobre la GPU de un Apple M5 Max de 64 GB:

| Prueba | int4 GPU file | mixed GPU file |
|---|---:|---:|
| GSM8K, thinking off | 95 de 100 | 94 de 100 |
| GSM8K, thinking on (primeras 40 preguntas) | 40 de 40 | 40 de 40 |
| 8 preguntas cortas, thinking on | 8 de 8 | 8 de 8 |
| 8 preguntas cortas, thinking off | 8 de 8 | 7 de 8 |
| Numero a encontrar en ~1.500 tokens | acierta | acierta |
| Chat de tres turnos | acierta | acierta |
| Copia de 12 numeros de 48 digitos | 12 de 12 | 12 de 12 |
| Log-likelihood medio del siguiente token (60 textos, 4.800 tokens) | -1,471 | -1,436 |

El mixed GPU file dio la misma respuesta que el fichero `mixed_int4_ekv4096` en 167 de 168 casos; en un chat de tres turnos con thinking activado ambos respondieron 291 a 17 x 23 (lo correcto es 391). Esa misma conversacion no se probo con el int4 GPU file.

## Requisitos de hardware

- **VRAM/memoria estimada**: 21,2 GB de pico para el int4 GPU file (medido en un M5 Max de 64 GB); 21,8 GB para el mixed GPU file; 23,0 GB para `mixed_int4_ekv4096`.
- **Tamanos de fichero**: int4 GPU file 19,8 GB; mixed GPU file y `mixed_int4_ekv4096` 20,6 GB; los cuatro ficheros antiguos (int4 y mixed int4 con contexto 2.048 y 4.096) 17,8 GB los int4 y 20,6 GB los mixed.
- **GPU recomendadas**: Apple M5 Max con 64 GB de memoria unificada, validada por el autor de la conversion. El rendimiento en GPUs de NVIDIA (A100, H100, RTX 4090) no esta disponible; el autor indica explicitamente que las GPU files no se probaron en Windows ni Linux.
- **Cabe en consumer GPU**: si, en Apple Mac de gama alta con al menos 32 GB de memoria unificada (solo validado en M5 Max de 64 GB). No hay datos para RTX 4090 ni otras consumer GPUs.
- **Opciones de despliegue**: LiteRT-LM 0.21.0 mediante `pip install litert-lm==0.21.0` (Python 3.11 o superior); el modelo base puede usarse con herramientas estandar para safetensors (vLLM, llama.cpp, TGI), aunque las cuantizaciones publicadas aqui son especificas de LiteRT-LM.
- **Latencia y throughput medidos** (M5 Max, 1.024 tokens de entrada, 256 de salida, contexto 2.048): prefill 1.266 tokens/s e int4 GPU file, 1.265 tokens/s el mixed GPU file; decodificacion 118,0, 108,1 y 83,9 tokens/s para int4 GPU, mixed GPU y `mixed_int4_ekv4096`, respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponible en LiteRT-LM |
|---|---|---|---|---|---|
| Nemotron-3-Nano-30B-A3B (LiteRT-LM) | 30B | 3B | 2.048-4.096 (ficheros LiteRT) | NVIDIA Nemotron Open Model License | Si |
| Nemotron-Labs-Cascade-3-30B-A3B | no disponible | no disponible | no disponible | no disponible | Si (en litert-community) |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | 30B | 3B | no disponible | NVIDIA Nemotron Open Model License | Version base en BF16 safetensors |

Los datos de benchmarks comparativos con modelos equivalentes (Llama, Qwen, Gemma del mismo tamano) no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El int4 GPU file tiene una calidad ligeramente inferior al mixed GPU file en log-likelihood del siguiente token (-1,471 frente a -1,436) y falla en una pregunta de multiplicacion en conversacion multi-turno con thinking (responde 291 a 17 x 23).
- No se ha validado en Macs distintos del M5 Max ni en Macs con menos de 64 GB de memoria.
- No se ha validado en GPUs reales de Windows ni Linux; las GPU files no se probaron con LiteRT-LM 0.19.1, y el autor advierte de fallos silenciosos en un modelo de estructura de grafo equivalente.
- Hay que mantener la cache de GPU desactivada (`cache_dir=":nocache"`) en Mac con LiteRT-LM 0.19.1, porque una cache heredada de una ejecucion anterior produjo respuestas incorrectas.
- Los ficheros de contexto 2.048 y 4.096 limitan drasticamente la ventana de trabajo frente al modelo base; no hay fichero LiteRT-LM con contexto superior a 4.096.
- La licencia NVIDIA Nemotron Open Model License impone condiciones especificas para uso comercial (consultar el enlace del acuerdo de NVIDIA); no es una licencia permisiva tipo Apache 2.0.
- El modo thinking esta activado por defecto, lo que aumenta el consumo de tokens y la latencia si no se desactiva explicitamente.
- En thinking mode, el runtime hace prefill de nuevo tras cada respuesta, con el coste asociado.
- No se documentan sesgos conocidos del modelo en la informacion disponible; el riesgo de alucinacion en tareas de conocimiento abierto no esta medido.
- Solo se validan las pruebas descritas (GSM8K parcial, aritmetica basica, copia de cadenas); no hay evaluaciones de HumanEval, MMLU ni otros benchmarks estandar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/Nemotron-3-Nano-30B-A3B
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Repositorio relacionados de cuantizaciones GGUF: https://huggingface.co/bartowski/nvidia_Nemotron-3-Nano-30B-A3B-GGUF y https://huggingface.co/unsloth/Nemotron-3-Nano-30B-A3B-GGUF
- Modelo de la familia en LiteRT-LM: https://huggingface.co/litert-community/Nemotron-Labs-Cascade-3-30B-A3B
- Paper de referencia: arxiv:2512.20848
