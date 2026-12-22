# dtt-jp/jwtd-zenz

## Resumen

`dtt-jp/jwtd-zenz` es un repositorio hub de la serie `jwtd-zenz`, formada por modelos derivados de la familia `zenz-v3.1`, `zenz-v3.2` y `zenz-v3.5` de Miwa-Keita, especializados en conversion kana-kanji para motores de entrada (IME) en japones. El autor, `dtt-jp`, aplica ajuste fino adicional sobre esos modelos base utilizando el conjunto de datos de errores de entrada de Wikipedia japonesa (JWTD, Japanese Wikipedia Typing error Dataset), con el objetivo de reducir errores de conversion en escenarios reales de escritura.

La serie se distribuye en GGUF y esta pensada para ejecucion en CPU mediante `llama-server`, con variantes de tamano `small` (99,1 MB en Q8_0) y `xsmall` (27,7 MB en Q8_0), lo que permite integrarla en entornos de escritorio o servidores sin GPU. El repositorio actua como pagina agregadora y publica una tabla comparativa de precision (Acc@1) y tasa de error de caracteres (MinCER) sobre AJIMEE-Bench (200 preguntas), junto con mediciones de latencia en CPU.

Su relevancia actual reside en que demuestra que el ajuste fino con datos especificos de errores de escritura mejora la consistencia de la conversion (MinCER) en modelos pequenos, aunque con un impacto mixto en precision segun la generacion base y la ronda de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia zenz-v3.x, orientado a conversion kana-kanji en IME) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M (GGUF) |
| Idiomas soportados | japones (ja) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se proporciona informacion detallada sobre la arquitectura interna de los modelos `zenz-v3.x` en la documentacion disponible. Se trata de modelos de lenguaje de pequeno tamano orientados a la tarea de conversion kana-kanji (lectura a escritura) para IME, ejecutables en CPU.

El proceso de entrenamiento consiste en ajuste fino adicional (additional training) de los modelos base `Miwa-Keita/zenz-v3.1`, `zenz-v3.2` y `zenz-v3.5` sobre el dataset JWTD (Japanese Wikipedia Typing error Dataset). El autor indica dos rondas: `r1` entrenada con JWTD v2 y `r2` entrenada con JWTD v2 + v1. No se especifica el numero de tokens, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

Un caveat importante documentado por el propio autor: los datos de entrenamiento de `r1` y `r2` incluyen todas las particiones del dataset (incluido `test.jsonl`), lo que solapa con el rango de datos original de AJIMEE-Bench. Por tanto, las puntuaciones publicadas deben interpretarse como valores de referencia medidos en el mismo entorno CPU y no como una evaluacion ciega.

## Capacidades

- Conversion kana-kanji para motores de entrada (IME) en japones.
- Generacion de texto restringida a la tarea de conversion de lectura a escritura.
- Ejecucion en CPU mediante `llama-server` con cuantizaciones GGUF (F16, Q8_0, Q5_K_M).
- Soporte de decodificacion determinista (`temperature=0.0`) en las evaluaciones publicadas.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue: solo japones.

## Casos de uso

- Integracion en IME de escritorio: el modelo convierte lecturas en kana a texto kanji en tiempo real; con Q8_0 en `small` la latencia media medida es de 255-260 ms y p50 de 200-209 ms en CPU de 4 hilos, adecuada para sugerencias en un editor.
- IME en dispositivos de bajos recursos: la variante `xsmall` en Q8_0 ocupa 27,7 MB y ofrece latencias de 76-79 ms (p50 de 60-63 ms), viable en equipos sin GPU.
- Correccion de errores de escritura en textos japoneses: el ajuste fino con JWTD reduce el MinCER (por ejemplo, `jwtd-zenz-v3.1-small-r1` en Q5_K_M alcanza 1,07 % frente al 1,95 % del base), lo que lo hace util para tareas de normalizacion de texto.
- Servicio de conversion por lotes en servidor: con `llama-server` y cuantizacion Q8_0 se pueden procesar lotes de lecturas kana a kanji en CPU, sin necesidad de acelerador.
- Evaluacion comparativa de IME: el repositorio publica tablas de Acc@1 y MinCER sobre AJIMEE-Bench que permiten seleccionar la variante (base, r1, r2) segun el equilibrio precision/error deseado.
- Prototipado de frontales de entrada japoneses: al ser GGUF y ejecutable con llama.cpp, se puede embeker en aplicaciones de escritorio o web sin dependencias de GPU.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre AJIMEE-Bench (200 preguntas), medidos en Kaggle CPU (4 hilos, `llama-server`, `temperature=0.0`, sin restriccion de diccionario). Se muestran las variantes Q8_0 de la serie `small` y `xsmall`:

| Modelo | Tipo | Acc@1 | MinCER | Latencia media | p50 | Tamano |
|---|---|---:|---:|---:|---:|---:|
| zenz-v3.1-small | Base | 87,00 % (174/200) | 1,92 % | 257,4 ms | 203,6 ms | 99,1 MB |
| jwtd-zenz-v3.1-small-r1 | r1 | 86,00 % (172/200) | 1,15 % | 259,3 ms | 208,9 ms | 99,1 MB |
| jwtd-zenz-v3.1-small-r2 | r2 | 84,00 % (168/200) | 1,16 % | 255,2 ms | 203,2 ms | 99,1 MB |
| zenz-v3.2-small | Base | 84,50 % (169/200) | 13,88 % | 259,8 ms | 201,0 ms | 99,1 MB |
| jwtd-zenz-v3.2-small-r2 | r2 | 80,00 % (160/200) | 3,41 % | 255,7 ms | 200,3 ms | 99,1 MB |
| zenz-v3.1-xsmall | Base | 70,00 % (140/200) | 4,71 % | 78,9 ms | 61,8 ms | 27,7 MB |
| jwtd-zenz-v3.1-xsmall-r2 | r2 | 74,50 % (149/200) | 3,44 % | 76,7 ms | 60,9 ms | 27,7 MB |
| zenz-v3.2-xsmall | Base | 69,50 % (139/200) | 10,21 % | 78,4 ms | 63,1 ms | 27,7 MB |
| jwtd-zenz-v3.2-xsmall-r2 | r2 | 70,00 % (140/200) | 5,18 % | 78,0 ms | 60,8 ms | 27,7 MB |
| zenz-v3.5-xsmall | Base | 74,50 % (149/200) | 3,52 % | 47,0 ms | 37,0 ms | 55,7 MB |
| jwtd-zenz-v3.5-xsmall-r2 | r2 | 73,00 % (146/200) | 16,83 % | 48,4 ms | 38,7 ms | 55,7 MB |

Notas del autor: los datos de entrenamiento de `r1` y `r2` incluyen todas las particiones del dataset (incluido `test.jsonl`), con solapamiento con AJIMEE-Bench; las puntuaciones son valores de referencia en el mismo entorno CPU. No se publican resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el escenario documentado; los modelos estan disenados para ejecucion en CPU. El peso en disco va de 20,0 MB (Q5_K_M xsmall) a 183,2 MB (F16 small).
- GPU recomendadas: no se especifican. Al ser modelos de menos de 200 MB, caben en cualquier GPU consumer (RTX 4090, RTX 3060, iGPU) y tambien en CPU.
- Cabe en GPU consumer: si, con margen amplio; tambien en CPU de 4 hilos.
- Opciones de despliegue: `llama-server` (llama.cpp) con GGUF; el autor reporta mediciones con `llama-server` en Kaggle CPU. No se documentan otros backends (vLLM, TGI, Ollama) en la informacion disponible.
- Latencia y throughput estimados: segun las tablas, entre 47 y 364 ms por consulta en CPU de 4 hilos segun modelo y cuantizacion; p50 de 37 a 282 ms.

## Comparativa con modelos similares

Comparativa dentro de la propia serie (valores Q8_0, AJIMEE-Bench 200 preguntas):

| Modelo | Parametros | Contexto | Acc@1 | MinCER | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| zenz-v3.1-small (base) | no disponible | no disponible | 87,00 % | 1,92 % | no disponible en la informacion | Hugging Face |
| jwtd-zenz-v3.1-small-r1 | no disponible | no disponible | 86,00 % | 1,15 % | CC BY-SA 4.0 | Hugging Face |
| jwtd-zenz-v3.1-small-r2 | no disponible | no disponible | 84,00 % | 1,16 % | CC BY-SA 4.0 | Hugging Face |
| zenz-v3.2-small (base) | no disponible | no disponible | 84,50 % | 13,88 % | no disponible en la informacion | Hugging Face |
| jwtd-zenz-v3.2-small-r2 | no disponible | no disponible | 80,00 % | 3,41 % | CC BY-SA 4.0 | Hugging Face |
| zenz-v3.1-xsmall (base) | no disponible | no disponible | 70,00 % | 4,71 % | no disponible en la informacion | Hugging Face |
| jwtd-zenz-v3.1-xsmall-r2 | no disponible | no disponible | 74,50 % | 3,44 % | CC BY-SA 4.0 | Hugging Face |

No se dispone de comparativas con otros modelos de IME (por ejemplo, otros sistemas de conversion kana-kanji) en la informacion proporcionada.

## Limitaciones y advertencias

- Solapamiento de datos: los modelos `r1` y `r2` se entrenaron con todas las particiones de JWTD (incluido `test.jsonl`), lo que solapa con AJIMEE-Bench; las metricas publicadas no constituyen una evaluacion ciega.
- El ajuste fino no mejora siempre la precision: en `v3.1-small` baja de 87,00 % (base) a 86,00 % (r1) y 84,00 % (r2); en `v3.2-small` baja de 84,50 % a 80,00 %; en `v3.5-xsmall` baja de 74,50 % a 73,00 %. La mejora se concentra en MinCER (consistencia de la conversion).
- En `jwtd-zenz-v3.5-xsmall-r2` el MinCER empeora notablemente (16,83 % frente a 3,52 % del base).
- El modelo esta especializado exclusivamente en japones y en la tarea de conversion kana-kanji; no es un modelo de proposito general.
- Licencia CC BY-SA 4.0: permite uso comercial, pero impone atribucion y compartir-al-igual sobre obras derivadas.
- No se documentan sesgos especificos, riesgos de alucinacion ni limites de contexto en la informacion disponible.
- El repositorio hub tiene 0 descargas y 0 likes en el momento de la consulta; el tamano del repo figura como 0.0 GB, por lo que los pesos residen en los repositorios de cada variante, no en este hub.

## Enlaces

- Repositorio hub: https://huggingface.co/dtt-jp/jwtd-zenz
- Coleccion jwtd-zenz-r2: https://huggingface.co/collections/dtt-jp/jwtd-zenz-r2-6b29e1266ba5b0bd3692a1af
- jwtd-zenz-v3.1-small-r1: https://huggingface.co/dtt-jp/jwtd-zenz-v3.1-small-r1
- jwtd-zenz-v3.1-small-r2: https://huggingface.co/dtt-jp/jwtd-zenz-v3.1-small-r2
- jwtd-zenz-v3.2-small-r2: https://huggingface.co/dtt-jp/jwtd-zenz-v3.2-small-r2
- jwtd-zenz-v3.1-xsmall-r2: https://huggingface.co/dtt-jp/jwtd-zenz-v3.1-xsmall-r2
- jwtd-zenz-v3.2-xsmall-r2: https://huggingface.co/dtt-jp/jwtd-zenz-v3.2-xsmall-r2
- jwtd-zenz-v3.5-xsmall-r2: https://huggingface.co/dtt-jp/jwtd-zenz-v3.5-xsmall-r2
- Modelo base zenz-v3.1-small: https://huggingface.co/Miwa-Keita/zenz-v3.1-small
- Modelo base zenz-v3.2-small: https://huggingface.co/Miwa-Keita/zenz-v3.2-small
- Modelo base zenz-v3.1-xsmall: https://huggingface.co/Miwa-Keita/zenz-v3.1-xsmall
- Modelo base zenz-v3.2-xsmall: https://huggingface.co/Miwa-Keita/zenz-v3.2-xsmall
- Modelo base zenz-v3.5-xsmall: https://huggingface.co/Miwa-Keita/zenz-v3.5-xsmall
- Benchmark AJIMEE-Bench: https://huggingface.co/datasets/azooKey/AJIMEE-Bench
