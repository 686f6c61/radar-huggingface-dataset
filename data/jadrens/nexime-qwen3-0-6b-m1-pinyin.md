# jadrens/nexime-qwen3-0.6b-m1-pinyin

## Resumen

NexIME Qwen3-0.6B M1 Pinyin es una familia de modelos de decodificacion neuronal para motores de entrada (IME) de pinyin chino, derivada de Qwen/Qwen3-0.6B-Base y publicada por el usuario jadrens. El modelo resuelve el problema de la desambiguacion contextual de pinyin a caracteres chinos: dada una secuencia de silabas pinyin (con o sin errores de tecleo), predice la frase completa en caracteres, superando a los diccionarios estaticos tradicionales en frases largas y contextos ambiguos.

Se distribuye exclusivamente en formato GGUF con cuantizaciones Q4_K_M, Q5_K_M y Q8_0 generadas con imatrix, pensadas para ejecutarse en CPU y en NPU/GPU de movil mediante llama.cpp. La familia incluye cuatro variantes que cubren pinyin completo (quanpin), doble pinyin (xiaohe, ziranma, microsoft) y el layout ChiBoard de 14 teclas, con dos niveles de tolerancia a errores de tecleo (5% y 20%). Con aproximadamente 44,7 millones de muestras de entrenamiento en 26 corpus y lexicos, es relevante ahora porque demuestra que un modelo de 0,6B de parametros puede ofrecer precision competitiva o superior a IMEs comerciales en inferencia puramente neuronal, sin base de datos lexica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-0.6B-Base) |
| Parametros totales | 0,6B (modelo base Qwen/Qwen3-0.6B-Base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (imatrix) |
| Idiomas soportados | zh (chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B-Base, un transformer decoder-only de 0,6B de parametros, y se ajusta para la tarea de decodificacion de pinyin a caracteres chinos. El entrenamiento emplea entre 44.735.464 y 44.775.876 muestras de contexto+pinyin de dominio multiple, extraidas de 26 corpus y lexicos depurados. Las variantes se diferencian por el esquema de entrada (quanpin + doble pinyin xiaohe/ziranma/microsoft, o el layout ChiBoard de 14 teclas) y por la tasa de errores de tecleo simulados durante el entrenamiento (5% o 20%).

La innovacion principal es el uso de un modelo neuronal pequeno como decodificador de IME en modo puramente neuronal (hybrid=false, sin consulta a base de datos lexica), con tolerancia explicita a errores de tecleo controlada por parametros de inferencia (typo_tolerant, typo_penalty). Las cuantizaciones se generaron con imatrix para preservar la precision en un rango de 378,48 MiB (Q4_K_M) a 610,03 MiB (Q8_0). No se dispone de informacion sobre el proceso de ajuste (RLHF, DPO u otros) ni sobre la composicion detallada del dataset.

## Capacidades

- Decodificacion de pinyin a caracteres chinos a nivel de frase completa con desambiguacion contextual.
- Soporte de pinyin completo (quanpin) y doble pinyin en los esquemas xiaohe, ziranma y microsoft.
- Soporte del layout ChiBoard de 14 teclas en las variantes chiboard.
- Tolerancia a errores de tecleo (fat-finger) con variantes entrenadas al 5% y al 20% de ruido.
- Inferencia puramente neuronal sin dependencia de diccionarios o bases de datos lexicas.
- Ejecucion en CPU y en NPU/GPU de movil mediante llama.cpp.
- Generacion de texto en chino (pipeline text-generation).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Teclado de movil en chino: integrar el GGUF Q4_K_M (378,48 MiB) en una aplicacion de IME Android o iOS mediante llama.cpp para decodificar frases completas en dispositivo, con la variante 20pct para tolerar errores de pulsacion en pantallas pequenas.
- IME de escritorio en Linux/Windows: usar la variante 4scheme_5pct con llama.cpp en CPU para usuarios de quanpin o doble pinyin que escriben prosa formal, donde el modelo alcanza 88,89% Top-1 en texto gubernamental.
- Entrada en teclados de 14 teclas: desplegar la variante chiboard_5pct o chiboard_20pct en dispositivos con layout ChiBoard, aprovechando el entrenamiento especifico sobre ese esquema.
- Correccion de errores de tecleo en tiempo real: activar typo_tolerant=true en la inferencia para recuperar la frase correcta cuando el usuario pulsa teclas adyacentes, con la variante 20pct que retiene 50,0% Top-1 con un 20% de ruido.
- Sistemas de accesibilidad: ofrecer prediccion de frase completa a usuarios con dificultades motoras que generan muchos errores de tecleo, usando la variante de alta tolerancia en un dispositivo de bajo consumo.
- Evaluacion e investigacion en IME neuronal: emplear los informes eval_report_*.json y los benchmarks incluidos para comparar decodificadores neuronales frente a diccionarios estaticos como CyIME o Xime en modo puramente neuronal.
- Integracion en pipelines de texto chino: usar el modelo como componente de normalizacion pinyin-a-hanzi en tareas de procesamiento de lenguaje, aprovechando su licencia Apache 2.0 para uso comercial.

## Benchmarks y rendimiento

Benchmark de clausulas limpias reales (728 clausulas, pinyin completo, sin contexto, Q4_K_M, hybrid=false):

| Fuente | Clausulas | M1_4scheme_5pct Top-1 / Top-5 (CharAcc) | M1_4scheme_20pct Top-1 / Top-5 (CharAcc) | CyIME Top-1 / Top-5 (CharAcc) | Xime Top-1 (CharAcc) |
|---|---:|---|---|---|---|
| Ensayo 冰灯 | 262 | 54,96% / 68,70% (85,53%) | 51,15% / 68,70% (84,01%) | 55,73% / 60,31% (85,83%) | 22,14% (70,93%) |
| Informe de gobierno 2026 | 351 | 88,89% / 95,44% (97,71%) | 88,60% / 94,02% (97,59%) | 71,51% / 78,63% (94,88%) | 52,99% (89,87%) |
| linux.do post 1 | 59 | 74,58% / 93,22% (95,77%) | 72,88% / 89,83% (95,01%) | 54,24% / 57,63% (93,10%) | 23,73% (81,11%) |
| linux.do post 2 | 56 | 76,79% / 87,50% (97,01%) | 76,79% / 85,71% (96,12%) | 64,29% / 67,86% (94,93%) | 35,71% (83,21%) |
| Total | 728 | 74,59% / 85,03% (93,11%) | 72,94% / 83,93% (92,38%) | 63,87% / 69,51% (91,48%) | 38,19% (81,83%) |

Benchmark held-out M1_eval quanpin (942 clausulas con contexto y errores, Q4_K_M, hybrid=false):

| Subconjunto | Clausulas | M1_4scheme_5pct Top-1 / Top-5 (CharAcc) | M1_4scheme_20pct Top-1 / Top-5 (CharAcc) | CyIME Top-1 / Top-5 (CharAcc) |
|---|---:|---|---|---|
| clean (0% errores) | 314 | 78,66% / 88,22% (90,72%) | 79,30% / 88,54% (90,60%) | 67,52% / 75,16% (82,91%) |
| 5pct (5% errores) | 314 | 67,52% / 78,03% (85,14%) | 70,70% / 80,89% (86,46%) | 43,31% / 57,32% (68,40%) |

Latencia medida en CPU AMD Ryzen 7 4800U con --threads 6: 578,9 ms de mediana para M1_4scheme_20pct (ejecucion en solitario) y 861,4 ms para M1_4scheme_5pct (ejecucion concurrente con un segundo daemon de 6 hilos).

## Requisitos de hardware

- VRAM/RAM estimada: 378,48 MiB para Q4_K_M, 423,98 MiB para Q5_K_M y 610,03 MiB para Q8_0; el modelo cabe holgadamente en cualquier dispositivo con menos de 1 GB de memoria disponible.
- GPU recomendadas: no se especifican; el modelo esta disenado para CPU y NPU/GPU de movil. Cualquier GPU consumer (RTX 4090, RTX 3060, etc.) puede ejecutarlo sin problemas por su tamano reducido.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y en dispositivos moviles.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), qwen-pinyin-daemon (herramienta del autor), y cualquier runtime compatible con GGUF. vLLM, TGI y Ollama no se mencionan en la informacion disponible.
- Latencia y throughput: 578,9 ms de mediana en CPU Ryzen 7 4800U con 6 hilos para M1_4scheme_20pct; 861,4 ms para M1_4scheme_5pct en ejecucion concurrente. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Top-1 (728 clausulas limpias) | Licencia | Formato |
|---|---|---|---|---|---|---|
| NexIME M1_4scheme_5pct | IME neuronal | 0,6B | no disponible | 74,59% | Apache 2.0 | GGUF |
| NexIME M1_4scheme_20pct | IME neuronal | 0,6B | no disponible | 72,94% | Apache 2.0 | GGUF |
| CyIME | Diccionario/IME | no disponible | no disponible | 63,87% | no disponible | binario |
| Xime | Diccionario/IME | no disponible | no disponible | 38,19% | no disponible | binario Android |

## Limitaciones y advertencias

- Solo soporta chino (zh); no esta entrenado para otros idiomas.
- El benchmark de pinyin se genero con pypinyin, por lo que errores de polifonia afectan a todos los sistemas por igual.
- La comparacion con Xime es aproximada: Xime solo distribuye binarios Android y se evaluo su diccionario pinyin_simp sobre librime, registrando solo Top-1.
- Los resultados se obtuvieron en modo puramente neuronal (hybrid=false, sin fusion con lexico SQLite); el rendimiento con fusion lexica no se documenta.
- Riesgo de alucinacion en frases fuera de dominio o con pinyin muy ruidoso; la precision cae con el nivel de errores (67,52%-70,70% Top-1 con 5% de errores frente a 78,66%-79,30% sin errores).
- La longitud de contexto no esta documentada, lo que limita el diseno de entradas muy largas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-0.6B-Base debe verificarse por separado.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- El modelo esta especializado en decodificacion de pinyin; no es un modelo de proposito general y no se documentan capacidades de razonamiento, codigo o tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/jadrens/nexime-qwen3-0.6b-m1-pinyin
- Repositorio NexIME: https://github.com/jadrens/nexime
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
