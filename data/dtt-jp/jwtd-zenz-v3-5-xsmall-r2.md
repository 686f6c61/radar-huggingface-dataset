# dtt-jp/jwtd-zenz-v3.5-xsmall-r2

## Resumen

`jwtd-zenz-v3.5-xsmall-r2` es un ajuste fino del modelo `Miwa-Keita/zenz-v3.5-xsmall`, desarrollado por el usuario `dtt-jp`, orientado a la conversion kana-kanji para motores de entrada (IME) en japones. El modelo parte de la familia Zenz/Zenzai, especializada en conversion de lectura fonetica a texto kanji, y anade un epoch de entrenamiento sobre el dataset JWTD v2 + v1 (1.664.115 lineas de errores de entrada de Wikipedia japonesa).

La arquitectura es `zenz_hc4` (custom_code, requiere `modeling_zenz_hc.py`), un transformer compacto con pesos en safetensors de 59,5 MB y versiones GGUF entre 48,3 y 76,0 MB. Por su tamano reducido y latencia (en torno a 48-54 ms por consulta en CPU de 4 hilos), esta pensado para ejecutarse localmente en entornos de escritorio o moviles como parte de un IME.

Su relevancia radica en que cuantiza y distribuye un modelo de conversion kana-kanji de bajo coste computacional, aunque los datos de evaluacion del autor muestran que el ajuste con JWTD no mejora al modelo base en el benchmark AJIMEE-Bench y empeora notablemente el MinCER (de 3,52 % a 16,83 % en Q8_0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | zenz_hc4 (custom_code, requiere `modeling_zenz_hc.py`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M (GGUF); safetensors en el repo |
| Idiomas soportados | japones (ja) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (`model.safetensors`, 59,5 MB), GGUF (F16 76,0 MB, Q8_0 55,7 MB, Q5_K_M 48,3 MB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `zenz_hc4` del modelo base `Miwa-Keita/zenz-v3.5-xsmall`, una arquitectura de transformer compacta disenada especificamente para conversion kana-kanji en IME. La implementacion requiere codigo personalizado (`modeling_zenz_hc.py`) y, para ejecucion en GGUF, una build especifica de `azooKey/llama.cpp` (PR #1).

El ajuste fino se realizo sobre el dataset JWTD v2 + v1 (1.664.115 lineas), con preprocesado `01-prep-jwtd-v1-v2-cpu-v2`, batch size 32x2=64, learning rate 5e-5 y 1 epoch. Durante el entrenamiento se registro un `grad_norm: nan` en `epoch=0.5` que se recupero en el paso siguiente. El autor advierte que el conjunto de entrenamiento incluye todos los splits de JWTD v2 + v1, es decir, el rango de datos del que deriva AJIMEE-Bench, por lo que las metricas presentadas son valores de referencia sobre datos ya vistos.

## Capacidades

- Conversion kana-kanji (lectura fonetica japonesa a texto con kanji) para motores de entrada (IME).
- Correccion de errores de entrada en japones, orientada al dataset JWTD.
- Inferencia de baja latencia en CPU (en torno a 48-54 ms de media con 4 hilos).
- Ejecucion local en entornos de escritorio y moviles mediante GGUF.
- No dispone de generacion de texto general, razonamiento, codigo, matematicas, vision, tool calling ni capacidades de agente; el modelo esta especializado exclusivamente en conversion kana-kanji.
- Capacidades multilingues: solo japones.

## Casos de uso

- Motor de entrada (IME) en escritorio: el modelo convierte lecturas kana introducidas por el usuario en texto con kanji, con latencia en torno a 50 ms en CPU de 4 hilos, adecuada para la respuesta interactiva de un IME.
- IME en dispositivos moviles: las versiones GGUF Q5_K_M (48,3 MB) y Q8_0 (55,7 MB) caben en memoria de telefono y permiten conversion local sin conexion.
- Correccion de errores de entrada en japones: el ajuste con JWTD esta orientado a corregir errores tipicos de escritura en japones, aprovechable en funciones de autocorreccion o sugerencia.
- Integracion en teclados personalizados: al ser un modelo de 59,5 MB en safetensors y con implementacion en `modeling_zenz_hc.py`, puede integrarse en teclados de codigo abierto tipo azooKey.
- Evaluacion comparativa de cuantizaciones: las tres versiones GGUF (F16, Q8_0, Q5_K_M) permiten estudiar el compromiso entre tamano, latencia y precision en un caso real de IME.
- Investigacion sobre ajuste fino con JWTD: sirve como referencia para estudiar el efecto de un epoch de entrenamiento sobre JWTD en modelos Zenz de distinto tamano (xsmall, small).

## Benchmarks y rendimiento

Datos del autor sobre `azooKey/AJIMEE-Bench` (200 preguntas, Kaggle CPU de 4 hilos, `llama-server`, temperature=0,0, sin restriccion de diccionario). El autor advierte que el conjunto de entrenamiento incluye el rango de datos de origen del benchmark, por lo que son valores de referencia sobre datos vistos.

| Modelo | Cuantizacion | Acc@1 | MinCER | Velocidad media | p50 | Tamano |
|---|---|---|---|---|---|---|
| `zenz-v3.5-xsmall` | F16 | 76,50 % (153/200) | 3,20 % | 53,2 ms | 42,1 ms | 76,0 MB |
| `zenz-v3.5-xsmall` | Q8_0 | 74,50 % (149/200) | 3,52 % | 47,0 ms | 37,0 ms | 55,7 MB |
| `zenz-v3.5-xsmall` | Q5_K_M | 75,00 % (150/200) | 3,78 % | 54,5 ms | 43,8 ms | 48,3 MB |
| `jwtd-zenz-v3.5-xsmall-r2` | F16 | 73,00 % (146/200) | 16,55 % | 53,9 ms | 42,7 ms | 76,0 MB |
| `jwtd-zenz-v3.5-xsmall-r2` | Q8_0 | 73,00 % (146/200) | 16,83 % | 48,4 ms | 38,7 ms | 55,7 MB |
| `jwtd-zenz-v3.5-xsmall-r2` | Q5_K_M | 72,00 % (144/200) | 16,71 % | 54,9 ms | 43,8 ms | 48,3 MB |

Resumen de la serie completa (Q8_0 GGUF) segun el autor:

| Modelo | Tipo | Acc@1 | MinCER | Velocidad media | p50 | Tamano |
|---|---|---|---|---|---|---|
| `zenz-v3.1-small` | Base | 87,00 % (174/200) | 1,92 % | 257,4 ms | 203,6 ms | 99,1 MB |
| `jwtd-zenz-v3.1-small-r1` | r1 | 86,00 % (172/200) | 1,15 % | 259,3 ms | 208,9 ms | 99,1 MB |
| `jwtd-zenz-v3.1-small-r2` | r2 | 84,00 % (168/200) | 1,16 % | 255,2 ms | 203,2 ms | 99,1 MB |
| `zenz-v3.2-small` | Base | 84,50 % (169/200) | 13,88 % | 259,8 ms | 201,0 ms | 99,1 MB |
| `jwtd-zenz-v3.2-small-r2` | r2 | 80,00 % (160/200) | 3,41 % | 255,7 ms | 200,3 ms | 99,1 MB |
| `zenz-v3.1-xsmall` | Base | 70,00 % (140/200) | 4,71 % | 78,9 ms | 61,8 ms | 27,7 MB |
| `jwtd-zenz-v3.1-xsmall-r2` | r2 | 74,50 % (149/200) | 3,44 % | 76,7 ms | 60,9 ms | 27,7 MB |
| `zenz-v3.2-xsmall` | Base | 69,50 % (139/200) | 10,21 % | 78,4 ms | 63,1 ms | 27,7 MB |
| `jwtd-zenz-v3.2-xsmall-r2` | r2 | 70,00 % (140/200) | 5,18 % | 78,0 ms | 60,8 ms | 27,7 MB |
| `zenz-v3.5-xsmall` | Base | 74,50 % (149/200) | 3,52 % | 47,0 ms | 37,0 ms | 55,7 MB |
| `jwtd-zenz-v3.5-xsmall-r2` | r2 | 73,00 % (146/200) | 16,83 % | 48,4 ms | 38,7 ms | 55,7 MB |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el tamano de pesos (48,3-76,0 MB en GGUF, 59,5 MB en safetensors) permite inferencia en CPU sin GPU dedicada.
- GPU recomendadas: no disponibles; el autor evalua en CPU (Kaggle, 4 hilos).
- Cabe en cualquier GPU de consumo (incluso integradas) y en CPU de escritorio o movil.
- Opciones de despliegue: `llama.cpp` (requiere build con `azooKey/llama.cpp` PR #1 para `zenz_hc4`), `llama-server` para servidor local, y `transformers` con `modeling_zenz_hc.py` para el formato safetensors.
- Latencia y throughput: en CPU de 4 hilos, velocidad media de 48,4 ms (Q8_0), 53,9 ms (F16) y 54,9 ms (Q5_K_M), con p50 de 38,7 ms, 42,7 ms y 43,8 ms respectivamente.

## Comparativa con modelos similares

| Modelo | Tipo | Acc@1 (Q8_0) | MinCER | Velocidad media | Tamano | Licencia |
|---|---|---|---|---|---|---|
| `jwtd-zenz-v3.5-xsmall-r2` | r2 | 73,00 % | 16,83 % | 48,4 ms | 55,7 MB | CC BY-SA 4.0 |
| `zenz-v3.5-xsmall` (base) | Base | 74,50 % | 3,52 % | 47,0 ms | 55,7 MB | CC BY-SA 4.0 |
| `jwtd-zenz-v3.2-xsmall-r2` | r2 | 70,00 % | 5,18 % | 78,0 ms | 27,7 MB | CC BY-SA 4.0 |
| `jwtd-zenz-v3.2-small-r2` | r2 | 80,00 % | 3,41 % | 255,7 ms | 99,1 MB | CC BY-SA 4.0 |

## Limitaciones y advertencias

- El ajuste con JWTD no mejora al modelo base en AJIMEE-Bench: la precision baja de 74,50 % a 73,00 % (Q8_0) y el MinCER empeora de 3,52 % a 16,83 %, un incremento de casi cinco veces.
- El conjunto de entrenamiento incluye todos los splits de JWTD v2 + v1, el mismo rango de datos del que deriva AJIMEE-Bench, por lo que las metricas son sobre datos vistos y no generalizan de forma fiable.
- Durante el entrenamiento se produjo un `grad_norm: nan` en `epoch=0.5`, recuperado en el paso siguiente; conviene tenerlo en cuenta para reproducibilidad.
- Requiere codigo personalizado (`modeling_zenz_hc.py`) y, para GGUF, una build especifica de `llama.cpp` (`azooKey/llama.cpp` PR #1); no funciona con builds estandar.
- Licencia CC BY-SA 4.0: permite uso comercial pero obliga a compartir derivados bajo la misma licencia y a dar atribucion; ademas, el dataset JWTD es CC BY-SA 3.0, lo que anade obligaciones de atribucion.
- Solo soporta japones y solo conversion kana-kanji; no es un modelo de proposito general.
- Riesgo de alucinacion en kanji para lecturas ambiguas fuera del dominio de entrenamiento; no se han publicado evaluaciones fuera de AJIMEE-Bench.
- El alcance del recuento de parametros no esta verificado; no se debe inferir el tamano del modelo a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/dtt-jp/jwtd-zenz-v3.5-xsmall-r2
- Modelo base: https://huggingface.co/Miwa-Keita/zenz-v3.5-xsmall
- Hub de la serie: https://huggingface.co/dtt-jp/jwtd-zenz
- Coleccion r2: https://huggingface.co/collections/dtt-jp/jwtd-zenz-r2-6b29e1266ba5b0bd3692a1af
- Benchmark AJIMEE-Bench: https://github.com/azooKey/AJIMEE-Bench
- Build de llama.cpp requerida: `azooKey/llama.cpp` PR #1
