# jadrens/nexime-qwen3-0.6b-m1-pinyin

## Resumen

NexIME Qwen3-0.6B M1 Pinyin es una familia de modelos de decodificacion neuronal para motores de entrada (IME) de pinyin chino, construida sobre el modelo base Qwen3-0.6B-Base y publicada por el desarrollador jadrens. El modelo resuelve el problema de desambiguacion contextual de pinyin a caracteres chinos: dado un flujo de pinyin (escritura completa o doble pinyin), predice la frase china completa mas probable en funcion del contexto previo. Esta pensado para integrarse en NexIME sobre llama.cpp y ejecutarse en CPU y dispositivos moviles con NPU/GPU.

Tecnicamente es un transformer decoder-only de Qwen3 con 596.246.528 parametros totales (aproximadamente 0,6 mil millones), afinado sobre unos 44,7 millones de muestras de contexto chino y pinyin procedentes de 26 corpus y lexicos depurados. Se publica exclusivamente en formato GGUF con cuantizaciones imatrix (Q4_K_M, Q5_K_M, Q8_0) y licencia Apache 2.0, lo que facilita su despliegue en entornos de bajos recursos.

Su relevancia actual reside en que demuestra que un modelo de menos de mil millones de parametros puede superar a IMEs comerciales y de referencia (CyIME, Xime) en precision top-1 de frase completa, manteniendo latencias de decodificacion en CPU del orden de 0,5 a 0,9 segundos por clausula. La familia incluye tres variantes publicadas (dos con cuatro esquemas de pinyin y una dedicada al teclado ChiBoard de 14 teclas) y una cuarta aun en entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-0.6B-Base) |
| Parametros totales | 596.246.528 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (imatrix) |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B-Base, un transformer decoder-only denso de aproximadamente 0,6 mil millones de parametros. El ajuste fino se realizo sobre entre 44.735.464 y 44.775.876 muestras multi-dominio de contexto chino mas pinyin, agregadas a partir de 26 corpus y lexicos depurados. La tarea de entrenamiento es la decodificacion de pinyin a caracteres con contexto previo, es decir, un problema de generacion condicionada en el que el modelo recibe la secuencia de pinyin y el contexto textual y produce la frase china correspondiente.

Las variantes se diferencian en dos ejes: el conjunto de esquemas de pinyin soportados (pinyin completo o quanpin, mas doble pinyin xiaohe, ziranma y microsoft en las variantes 4scheme; solo ChiBoard de 14 teclas en la variante chiboard) y la tasa de erratas simuladas durante el entrenamiento (5 % o 20 %). La variante con 5 % de erratas prioriza precision sobre texto limpio, mientras que la de 20 % esta optimizada para tolerancia a tecleo ruidoso en movil. Las cuantizaciones se generaron con imatrix, lo que preserva mejor la calidad en tamanos reducidos. No se detalla en la informacion disponible si hubo RLHF o DPO, ni la composicion exacta de cada corpus.

## Capacidades

- Decodificacion de pinyin a caracteres chinos a nivel de frase completa con desambiguacion contextual multi-turno.
- Soporte de pinyin completo (quanpin) y doble pinyin en los esquemas xiaohe, ziranma y microsoft (variantes 4scheme).
- Soporte del esquema ChiBoard de 14 teclas (variante chiboard).
- Tolerancia a erratas de tecleo, ajustable segun variante (5 % o 20 % de ruido simulado).
- Funcionamiento en modo puramente neuronal, sin base de datos de lexico ni fusion hibrida (hybrid=false).
- Inferencia en CPU y en dispositivos moviles con NPU/GPU.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido; el modelo esta especializado en la tarea de IME.

## Casos de uso

- Motor de entrada de escritorio en Linux, Windows o macOS: el modelo se integra en NexIME sobre llama.cpp y decodifica frases completas de pinyin con contexto, superando en precision top-1 a IMEs de referencia en prosa formal y tecnica (88,89 % frente a 71,51 % de CyIME en el informe de gobierno de 2026).
- Teclado de movil con tecleo ruidoso: la variante M1_4scheme_20pct mantiene un 50,0 % de top-1 incluso con un 20 % de erratas por pulsacion, lo que la hace adecuada para pantallas tactiles pequenas y usuarios con fat-finger.
- Entrada de texto en dispositivos de bajos recursos: con cuantizacion Q4_K_M (378,48 MiB) el modelo cabe en CPU y NPU moviles, permitiendo IME neuronal sin conexion a la nube.
- Teclados compactos de 14 teclas: la variante M1_chiboard_20pct esta dedicada al esquema ChiBoard, util para wearables, mandos y teclados reducidos.
- Procesamiento por lotes de texto pinyin para normalizacion o transcripcion: el modelo puede convertir grandes volumenes de pinyin generado por herramientas (por ejemplo, pypinyin) a caracteres con desambiguacion contextual.
- Investigacion en IME neuronal: los informes de evaluacion y configuraciones de ejecucion incluidos permiten reproducir los benchmarks y comparar estrategias de cuantizacion y tolerancia a erratas.
- Asistencia a la escritura en chino para hablantes no nativos que teclean en pinyin: la decodificacion a nivel de frase reduce la necesidad de seleccionar caracteres manualmente.

## Benchmarks y rendimiento

Benchmark de clausulas reales limpias (728 clausulas, pinyin completo, sin contexto, Q4_K_M, hybrid=false):

| Fuente de texto | Clausulas | M1_4scheme_5pct top-1 / top-5 (CharAcc) | M1_4scheme_20pct top-1 / top-5 (CharAcc) | CyIME top-1 / top-5 (CharAcc) | Xime top-1 (CharAcc) |
|---|---:|---|---|---|---|
| Ensayo 冰灯 (Harbin) | 262 | 54,96 % / 68,70 % (85,53 %) | 51,15 % / 68,70 % (84,01 %) | 55,73 % / 60,31 % (85,83 %) | 22,14 % (70,93 %) |
| Informe de gobierno 2026 | 351 | 88,89 % / 95,44 % (97,71 %) | 88,60 % / 94,02 % (97,59 %) | 71,51 % / 78,63 % (94,88 %) | 52,99 % (89,87 %) |
| linux.do post 1 | 59 | 74,58 % / 93,22 % (95,77 %) | 72,88 % / 89,83 % (95,01 %) | 54,24 % / 57,63 % (93,10 %) | 23,73 % (81,11 %) |
| linux.do post 2 | 56 | 76,79 % / 87,50 % (97,01 %) | 76,79 % / 85,71 % (96,12 %) | 64,29 % / 67,86 % (94,93 %) | 35,71 % (83,21 %) |
| Total | 728 | 74,59 % / 85,03 % (93,11 %) | 72,94 % / 83,93 % (92,38 %) | 63,87 % / 69,51 % (91,48 %) | 38,19 % (81,83 %) |

Benchmark held-out M1_eval (942 clausulas quanpin con contexto y erratas, Q4_K_M, typo_tolerant=true):

| Subconjunto | Clausulas | M1_4scheme_5pct top-1 / top-5 (CharAcc) | M1_4scheme_20pct top-1 / top-5 (CharAcc) | CyIME top-1 / top-5 (CharAcc) |
|---|---:|---|---|---|
| clean (0 % erratas) | 314 | 78,66 % / 88,22 % (90,72 %) | 79,30 % / 88,54 % (90,60 %) | 67,52 % / 75,16 % (82,91 %) |
| 5pct (5 % erratas) | 314 | 67,52 % / 78,03 % (85,14 %) | 70,70 % / 80,89 % (86,46 %) | 43,31 % / 57,32 % (68,40 %) |
| 20pct (20 % erratas) | 314 | 39,17 % / 52,55 % (67,67 %) | 50,00 % / 63,69 % (72,01 %) | 9,87 % (no disponible) |

Latencia en CPU (AMD Ryzen 7 4800U, 6 hilos): 578,9 ms de mediana para M1_4scheme_20pct en ejecucion individual y 861,4 ms de mediana para M1_4scheme_5pct ejecutandose en paralelo con un segundo demonio de benchmark.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo esta pensado para inferencia en CPU. El tamano de los GGUF es de 378,48 MiB (Q4_K_M), 423,98 MiB (Q5_K_M) y 610,03 MiB (Q8_0).
- GPU recomendadas: no se especifican; cualquier GPU con al menos 1 GB de memoria libre puede alojar las cuantizaciones, pero los benchmarks publicados son de CPU.
- Cabe en GPU de consumo: si, practicamente cualquier GPU consumer reciente (RTX 4090, RTX 3060, etc.) puede cargar las cuantizaciones, aunque el diseno objetivo es CPU y NPU/GPU moviles.
- Opciones de despliegue: llama.cpp y el demonio qwen-pinyin-daemon de NexIME; el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia estandar, aunque no se detalla.
- Latencia y throughput: mediana de 578,9 ms a 861,4 ms por clausula en CPU Ryzen 7 4800U con 6 hilos; no se publican datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (top-1, 728 clausulas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexIME Qwen3-0.6B M1 (5pct) | 596 M | no disponible | 74,59 % | Apache 2.0 | GGUF en Hugging Face |
| NexIME Qwen3-0.6B M1 (20pct) | 596 M | no disponible | 72,94 % | Apache 2.0 | GGUF en Hugging Face |
| CyIME | no disponible | no disponible | 63,87 % | no disponible | IME de referencia |
| Xime | no disponible | no disponible | 38,19 % | no disponible | Binarios Android |

No se dispone de datos de parametros ni contexto de CyIME y Xime en la informacion proporcionada; la comparacion se limita a la precision top-1 en el benchmark de clausulas limpias.

## Limitaciones y advertencias

- El modelo solo soporta chino (zh); no esta pensado para otros idiomas ni para generacion de texto general.
- La evaluacion se realizo con pinyin generado por pypinyin; los errores de polifonia en la etiquetacion afectan a todos los sistemas por igual y no se corrigen.
- La comparacion con Xime es aproximada: solo se evaluo su diccionario pinyin_simp sobre librime y se registro unicamente top-1.
- La variante M1_chiboard_5pct no esta publicada aun (en entrenamiento en el momento de la model card).
- La precision cae de forma notable con ruido alto: en el subconjunto de 20 % de erratas, M1_4scheme_5pct baja a 39,17 % de top-1.
- El rendimiento en CPU puede variar segun el hardware y la concurrencia; las latencias publicadas corresponden a un Ryzen 7 4800U con 6 hilos.
- No se documentan sesgos especificos, riesgo de alucinacion en el sentido generativo ni limitaciones de contexto; al ser un modelo especializado en IME, el riesgo principal es la decodificacion incorrecta de frases ambiguas.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las obligaciones de atribucion y las condiciones del modelo base Qwen3-0.6B-Base.

## Enlaces

- Hugging Face: https://huggingface.co/jadrens/nexime-qwen3-0.6b-m1-pinyin
- Repositorio NexIME: https://github.com/jadrens/nexime
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Benchmarks incluidos en el repo: https://huggingface.co/jadrens/nexime-qwen3-0.6b-m1-pinyin/tree/main/benchmarks
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
