# 1bit-MONSTER/ZR1-1.5B-GGUF

## Resumen

ZR1-1.5B-GGUF es la coleccion de builds cuantizados en formato GGUF (y un contenedor NPU en formato Q4NX) del modelo Zyphra/ZR1-1.5B, un modelo de razonamiento de 1.777.088.000 parametros con arquitectura Qwen2ForCausalLM entrenado con aprendizaje por refuerzo sobre problemas verificados de codigo y matematicas. La publica el usuario 1bit-MONSTER, que convierte y empaqueta los pesos directamente desde la revision fijada del modelo base (Zyphra/ZR1-1.5B@6108a26d0cd7), sin reutilizar conversiones previas.

La relevancia de este repositorio no esta en el modelo en si, sino en la evaluacion de calidad de cada nivel de cuantizacion: el autor mide divergencia KL y coincidencia de top-1 frente a la referencia BF16 en 16 ventanas de 512 tokens de wikitext-2, y concluye que ZR1 es sensible a la cuantizacion y que solo el nivel de 8 bits cumple el umbral declarado (KLD <= 0,03 y top-1 >= 95 %). Se distribuye bajo licencia MIT y ocupa 11,2 GB en total en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 1.777.088.000 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (en los ejemplos de ejecucion se usa `-c 4096`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q4_0, Q3_K_M, Q2_K (GGUF); Q4_K tiles con tensores de 8 bits en el contenedor NPU Q4NX |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) y contenedor NPU Q4NX (`model.q4nx` + `plan.json` + 8 ELFs de kernel) |

## Arquitectura y entrenamiento

El modelo base ZR1-1.5B usa la arquitectura Qwen2ForCausalLM, un transformer decoder-only denso de 1.777 millones de parametros. Segun la model card, se trata de un modelo pequeno de razonamiento entrenado con aprendizaje por refuerzo sobre problemas verificados de codigo y matematicas. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas adicionales como DPO o RLHF mas alla del RL sobre problemas verificados.

Una particularidad tecnica importante es el tokenizador: utiliza tokens especiales de estilo DeepSeek (por ejemplo, el token de inicio de secuencia `<｜begin▁of▁sentence｜>`) y **no** ChatML. Esto implica que hay que enviar prompts en bruto o con los tokens especiales propios del modelo, en lugar de aplicar una plantilla de chat ChatML. Los ficheros de configuracion y tokenizador del upstream se incluyen sin cambios para que tanto los GGUF como el contenedor NPU sean autocontenidos.

## Capacidades

- Generacion de texto conversacional en un modelo de tipo base/razonamiento.
- Razonamiento y resolucion de problemas matematicos, con entrenamiento especifico en problemas verificados.
- Generacion y resolucion de problemas de codigo.
- Razonamiento en varios pasos, orientado a tareas de tipo razonamiento (etiquetas think propias del modelo base, segun la model card).
- Soporte de cuantizacion en multiples niveles para despliegue en CPU, GPU y NPU.
- Ejecucion en NPU mediante el contenedor Q4NX con kernels ELF compilados para la geometria concreta del modelo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Razonamiento matematico en local: desplegar el GGUF Q8_0 con `llama-server` para resolver problemas de matematicas verificables en entornos sin GPU dedicada, aprovechando que el modelo fue entrenado con RL sobre problemas verificados.
- Asistente de codigo en estaciones de trabajo: usar el nivel Q6_K o Q5_K_M en un servidor llama.cpp local para generacion y depuracion de codigo, con la advertencia de que por debajo de 8 bits la coincidencia de top-1 cae por debajo del 90 %.
- Evaluacion de cuantizacion en pipelines de investigacion: el repositorio incluye mediciones de KLD y top-1 por nivel, lo que permite reproducir y comparar el impacto de cada cuantizacion sobre la calidad del modelo.
- Despliegue en NPU (por ejemplo, plataformas con acelerador NPU tipo Strix Halo): el contenedor `npu-container-q8/` permite ejecutar el modelo con `1bit forward-serve` reduciendo el uso de CPU del host por peticion, aunque en el driver actual la ruta host-GEMM decodifica mas rapido.
- Prototipado de agentes de razonamiento de bajo coste: al ser un modelo de 1,5B con contexto configurable (los ejemplos usan 4096 tokens), es adecuado para pruebas de pipelines de razonamiento multi-paso en entornos con recursos limitados.
- Benchmarking de motores de inferencia: los datos de `llama-bench` (pp512 / tg128) publicados para seis niveles permiten comparar rendimiento entre cuantizaciones en hardware concreto (Strix Halo, payload 1bit OS llama.cpp, HRX0).
- Integracion en servidores compatibles con llama.cpp (Lemonade u otros): basta con el fichero GGUF, sin dependencias adicionales del contenedor NPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se publican metricas de calidad de cuantizacion (KLD y coincidencia de top-1 frente a BF16 en 16 ventanas de 512 tokens de wikitext-2) y de rendimiento de inferencia:

| Fichero | Tamano | KLD medio vs BF16 | Same top-1 | Nota |
|---|---|---|---|---|
| ZR1-1.5B-Q8_0.gguf | 1.807 MiB | 0,0028 | 97,2 % | Recomendado; unico que cumple el umbral |
| ZR1-1.5B-Q6_K.gguf | 1.396 MiB | 0,0195 | 92,9 % | KLD pasa, top-1 no |
| ZR1-1.5B-Q5_K_M.gguf | 1.226 MiB | 0,0398 | 89,8 % | |
| ZR1-1.5B-Q4_K_M.gguf | 1.066 MiB | 0,1274 | 82,2 % | Fichero 4-bit original |
| ZR1-1.5B-IQ4_XS.gguf | 972 MiB | 0,1003 | 85,1 % | Mas pequeno y mejor que Q4_K_M |
| ZR1-1.5B-Q4_0.gguf | 1.017 MiB | 0,2131 | 78,0 % | |
| ZR1-1.5B-Q3_K_M.gguf | 882 MiB | 0,2574 | 75,8 % | Con perdida |
| ZR1-1.5B-Q2_K.gguf | 718 MiB | 0,8402 | 57,9 % | Muy con perdida; solo experimentos |

Rendimiento medido con `llama-bench` (pp512 / tg128 en tok/s) en Strix Halo, payload 1bit OS llama.cpp, HRX0, 2026-11-27, una ventana en una maquina compartida:

| Fichero | pp512 (tok/s) | tg128 (tok/s) |
|---|---|---|
| Q6_K | 7350 | 133 |
| Q5_K_M | 8006 | 152 |
| IQ4_XS | 8028 | 175 |
| Q4_0 | 8969 | 174 |
| Q3_K_M | 6737 | 164 |
| Q2_K | 3642 | 201 |

No hay cifras de calidad publicadas para el contenedor NPU (`npu-container-q8/`): la model card indica explicitamente que no existe todavia instrumento de medida para ese formato y que la medicion esta en cola.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,8 GB para Q8_0, 1,4 GB para Q6_K, 1,2 GB para Q5_K_M, 1,0-1,1 GB para Q4_K_M/Q4_0, 0,97 GB para IQ4_XS, 0,88 GB para Q3_K_M y 0,7 GB para Q2_K (tamanos de fichero; el consumo real anade estado de contexto y buffers).
- GPU recomendadas: no se especifican en la informacion disponible; el modelo cabe en cualquier GPU consumer actual por tamano, pero no hay datos de rendimiento en GPU publicados.
- Cabe en GPU consumer: si, por tamano de pesos (1-2 GB), aunque no hay mediciones de latencia en GPU en la informacion disponible.
- Opciones de despliegue: llama.cpp (`llama-server -m ZR1-1.5B-Q4_K_M.gguf -c 4096`), servidores basados en llama.cpp como Lemonade, motor 1bit en ruta GGUF (`1bit serve -m ZR1-1.5B-Q8_0.gguf --device hrx`), y motor 1bit en ruta NPU (`1bit forward-serve -m npu-container-q8/model.q4nx -p 18110`).
- Latencia y throughput: medidos solo en Strix Halo con llama-bench (ver tabla anterior); en la ruta NPU, la model card indica que hoy reduce el uso de CPU del host por peticion, pero que la ruta host-GEMM decodifica mas rapido en el driver actual.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos comparativos con otros modelos de la misma categoria (tamano ~1,5B orientados a razonamiento). La comparativa interna entre niveles de cuantizacion del propio modelo si esta disponible y se refleja en las tablas de benchmarks.

| Aspecto | ZR1-1.5B-GGUF (Q8_0) | Alternativas ~1,5B de razonamiento |
|---|---|---|
| Parametros | 1,777 B | no disponible |
| Contexto | no disponible | no disponible |
| Rendimiento en benchmarks de tarea | no disponible | no disponible |
| Licencia | MIT | no disponible |
| Disponibilidad | GGUF y contenedor NPU en el Hub | no disponible |

## Limitaciones y advertencias

- Sensibilidad a la cuantizacion: solo Q8_0 cumple el umbral de calidad declarado (KLD <= 0,03 y top-1 >= 95 %). Q4_K_M, el fichero 4-bit original, cae a 0,1274 de KLD y 82,2 % de top-1; Q2_K es practicamente inutilizable para produccion (57,9 % de top-1).
- El tokenizador no usa ChatML sino tokens especiales de estilo DeepSeek; aplicar una plantilla de chat ChatML produce entradas incorrectas.
- No hay datos publicados de calidad para el contenedor NPU Q4NX; la model card no hace ninguna afirmacion de calidad sobre el.
- No hay resultados de benchmarks de tareas (razonamiento, matematicas, codigo) en la informacion disponible, por lo que no se puede verificar el rendimiento real en esas capacidades.
- Idiomas soportados no disponibles: no se puede asumir un buen rendimiento multilingue.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero aplicables a un modelo de 1,5B.
- Licencia MIT: permisiva para uso comercial, sin restricciones adicionales conocidas, aunque conviene revisar la licencia del modelo base Zyphra/ZR1-1.5B.
- El rendimiento medido corresponde a un hardware concreto (Strix Halo) y a una unica ventana en una maquina compartida; no debe extrapolarse sin validacion.
- No existe todavia paquete Loom de ZR1-1.5B; el repositorio solo ofrece GGUF y contenedor NPU.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/ZR1-1.5B-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZR1-1.5B
- Perfil del autor: https://huggingface.co/1bit-MONSTER
- Repositorio del autor en GitHub: https://github.com/1bit-MONSTER
