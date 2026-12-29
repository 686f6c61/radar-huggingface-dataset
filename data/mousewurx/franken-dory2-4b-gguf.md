# MouseWurX/Franken-Dory2-4B-GGUF

## Resumen

Franken-Dory2-4B-GGUF es una cuantizacion GGUF de mezcla mixta ("franken") generada por MouseWurX a partir de NVIDIA Nemotron-Labs Dory2.0 4B, un modelo denso con mecanismo de bucle (looped model) y 4.116.202.816 parametros. El problema que aborda es el empaquetado de pesos con precision heterogenea por capa para reducir el tamano manteniendo la fidelidad frente al modelo en BF16, sin reentrenar ni recuantizar desde cero: el autor compone cada parte a partir de fragmentos ya publicados por otros cuantizadores.

Es relevante porque permite ejecutar el modelo en llama.cpp (requiere un build que soporte Dory2, como Lamplight desde la release 56) en un espacio de 2,1 a 2,4 GB, apto para GPUs de consumo. El repositorio ocupa 4,5 GB en total y ofrece dos ficheros principales, 2.1GB-IQ3_M y 2.4GB-IQ4_XS, con una coincidencia de siguiente token del 91,4 % y del 94,2 % respecto al modelo completo. Segun la model card, mas del 99 % de los bytes provienen de los ficheros de Xylolabs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con bucle (looped model) |
| Parametros totales | 4.116.202.816 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de ejecucion usa `-c 16384`) |
| Tipos de cuantizacion | GGUF de precision mixta: IQ3_M (2,1 GB) e IQ4_XS (2,4 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | openmdw-1.1 (tag Hub: other) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es NVIDIA Nemotron-Labs Dory2.0 4B en BF16, un transformer denso con capas recurrentes por bucles: las capas centrales se ejecutan de una a cuatro veces por cada token. NVIDIA recomienda dos iteraciones por paso, configuracion que el autor aplica mediante `--override-kv dory2.num_loops=int:2`; sin ese ajuste el modelo corre cuatro bucles. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni fases de alineacion (RLHF o DPO).

La aportacion de este repositorio es puramente de empaquetado: un programa de "joining" (`splice.py`) selecciona porciones de ficheros GGUF ya existentes y las ensambla segun un plan por parte del modelo. El plan se ajusto con una evaluacion previa de cada componente realizada con $23,62 de computo alquilado (procedente de los ficheros "Wicked" del mismo autor). Los dos ficheros publicados son un epigrafe del plan; el autor indica que sus ficheros Wicked de igual tamano tienen entre un 5 % y un 15 % menos de error que estos.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento, con modo de pensamiento controlable mediante `enable_thinking` en las kwargs de la plantilla de chat.
- Llamada a herramientas (tool calling): en la prueba del autor acierta 45/48 (2.4GB-IQ4_XS) y 46/48 (2.1GB-IQ3_M) peticiones con el nombre y los valores correctos entre cuatro herramientas disponibles.
- Instrucciones y preguntas cortas: 12/12 correctas en ambos ficheros.
- Sin bucles infinitos en las 40 respuestas largas evaluadas (0/40 respuestas atascadas).
- Solo texto: no procesa imagenes ni audio.
- Compatible con servidor llama.cpp (`llama-server`) con plantilla Jinja.

## Casos de uso

- Asistente conversacional local en ingles: con 4,1 M de parametros y pesos de 2,1-2,4 GB cabe en una GPU de consumo y permite conversaciones multi-turno en equipos sin aceleradores dedicados.
- Generacion de codigo asistida en tiempo real: el modo de pensamiento desactivado (`enable_thinking: false`) reduce la latencia para autocompletado o respuestas rapidas en editores integrados.
- Agentes con llamadas a funciones: la tasa de acierto de tool calls (45-46 sobre 48) lo hace utilizable en flujos de dos o tres pasos donde el modelo debe elegir herramienta y argumentos.
- Procesamiento por lotes de texto corto: tareas como clasificacion, extraccion de campos o reformateo de documentos en ingles, con el bucle a 2 iteraciones para reducir coste por token.
- Prototipado de investigacion en inferencia con modelos recurrentes por bucles: permite experimentar con el parametro `num_loops` sin disponer de los pesos BF16 completos (8,2 GB).
- Despliegue en entornos aislados o edge: el fichero unico GGUF se distribuye con `llama-server` en contenedores sin dependencias de PyTorch ni CUDA pesado.
- Flujos de QA sobre corpora medicos o cientificos en ingles: la model card reporta entre un 7 % y un 14 % menos de error respecto a la cuantizacion equivalente de Xylolabs en medicina y ciencia con el fichero IQ4_XS.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a mediciones propias de fidelidad frente al modelo completo, no a benchmarks estandar.

| Metrica | Modelo completo (8,2 GB) | 2.4GB-IQ4_XS | 2.1GB-IQ3_M |
|---|---|---|---|
| Mismo siguiente token que el modelo completo | 100 % (referencia) | 94,2 % | 91,4 % |
| Preguntas cortas correctas | 12/12 | 12/12 | 12/12 |
| Tool calls correctas (de 48) | 46/48 | 45/48 | 46/48 |
| Respuestas largas atascadas (de 40) | 0/40 | 0/40 | 0/40 |

Error relativo frente al fichero de Xylolabs del mismo tamano (valores negativos = mejor; muestra de unos 5.200 palabras por fichero):

| Tipo de texto | 2.1 GB | 2.4 GB |
|---|---|---|
| Wikipedia | -14 % | -1 % |
| Codigo | -15 % | -17 % |
| Medicina | -8 % | -14 % |
| Ciencia | +2 % | -7 % |
| Matematicas | -4 % | -10 % |
| Tool calls | -2 % | -3 % |
| Media | -7 % | -9 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 2,1 GB (fichero IQ3_M) y 2,4 GB (IQ4_XS) solo para pesos; con contexto de 16K y overhead de KV cache hay que anadir entre 1 y 3 GB segun la longitud real de las secuencias.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; en el caso de los ficheros IQ4_XS e IQ3_M el margen es comodo en tarjetas de 8 GB o superiores.
- Cabe en GPU de consumo: si, por ejemplo RTX 3060, RTX 4060, RTX 4090, siempre que se use `-ngl 99` para descargar todas las capas.
- Opciones de despliegue: `llama-server` de Lamplight (build de llama.cpp de MouseWurX, release 56 o superior, que soporta Dory2); llama.cpp estandar aun no abre este formato segun la model card. No se reporta soporte de vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles. El autor reconoce explicitamente que no ha medido velocidad en GPUs domesticas.
- Comando de referencia: `llama-server -m Franken-Dory2-4B-2.4GB-IQ4_XS.gguf --jinja -ngl 99 -c 16384 --override-kv dory2.num_loops=int:2`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Franken-Dory2-4B-GGUF | 4,1 B densos | no disponible (ejemplo: 16K) | 94,2 % de coincidencia de siguiente token (IQ4_XS) | openmdw-1.1 | GGUF, necesita build compatible con Dory2 |
| Xylolabs NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF | 4,1 B densos | no disponible | referencia de comparacion: Franken tiene entre un 7 % y un 9 % menos de error medio | no disponible | GGUF |
| Wicked Dory2.0 4B GGUF (MouseWurX) | 4,1 B densos | no disponible | entre un 5 % y un 15 % menos de error que Franken segun la model card | no disponible | GGUF, build Lamplight |
| NVIDIA Nemotron-Labs Dory2.0 4B BF16 | 4,1 B densos | no disponible | modelo completo, 8,2 GB | no disponible | safetensors/BF16 |

## Limitaciones y advertencias

- Solo ingles: no se han validado capacidades multilingues.
- Modelo solo texto: no hay vision ni audio.
- La model card no ha evaluado tareas reales, conversaciones largas, velocidad en GPUs domesticas ni iteraciones distintas de dos bucles.
- Las mediciones de fidelidad se basan en cerca de 5.200 palabras por fichero, de modo que diferencias de pocos puntos porcentuales pueden ser ruido; el fichero IQ3_M queda ligeramente por detras en ciencia.
- No es un lanzamiento oficial de NVIDIA ni de Xylolabs; el autor afirma que ninguno lo respalda, y mas del 99 % de los bytes proceden de los ficheros de Xylolabs.
- Requiere un build de llama.cpp que soporte Dory2 (Lamplight 56+); con llama.cpp estandar no abre el fichero.
- Sin `--override-kv dory2.num_loops=int:2` el modelo corre cuatro bucles, lo que aumenta el coste computacional por token.
- Riesgo de alucinacion: no se reportan mediciones de alucinacion en la informacion disponible; en tool calls falla entre 2 y 3 de cada 48.
- Licencia openmdw-1.1: hay que revisar condiciones comerciales en el fichero LICENSE del repositorio antes de uso en produccion.
- El autor recomienda Wicked Dory2.0 4B sobre estos ficheros si se busca la mejor calidad al mismo tamano.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MouseWurX/Franken-Dory2-4B-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Ficheros de Xylolabs: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Alternativa recomendada: https://huggingface.co/MouseWurX/Wicked-Dory2.0-4B-GGUF
- Programa de union y planes: https://huggingface.co/MouseWurX/Franken-Dory2-4B-GGUF/tree/main/make
- Licencia: https://huggingface.co/MouseWurX/Franken-Dory2-4B-GGUF/blob/main/LICENSE
- Build de llama.cpp para Dory2: https://github.com/MouseWurX/lamplight/releases
- Perfil del autor en Hugging Face: https://huggingface.co/MouseWurX
