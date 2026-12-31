# BurnyCoder/fastgrok-s4-candB-angmuown-pe5-power2l-p97

## Resumen

`fastgrok-s4-candB-angmuown-pe5-power2l-p97` es un checkpoint de un transformer de juguete entrenado para estudiar el fenomeno del grokking en la tarea de suma modular con modulo 97. Lo publica BurnyCoder (Libor "Burny" Burian, Hypercurious Lab) como parte del proyecto abierto "Faster Grokking of Modular Addition in Toy Transformers". El modelo no es un asistente de proposito general: es un objeto de investigacion de mecanistica de interpretabilidad.

La tarea es `mod_add_power` con `modulus=97` y una fraccion de entrenamiento del 50 %, con lotes de 512. La arquitectura `power_2l` tiene 2 capas, `d_model=128`, 4 cabezas de atencion y 422 784 parametros totales. El metodo del candidato B combina "AngularMuown" con pesos posicionales PE5, `lr=0.06`, `wd=0.10`, `aux=1e-3`, ausencia de clipping y una perdida `log1p-CE`.

Su interes ahora mismo es que documenta una transicion rapida a generalizacion: `T_train99=210` pasos, primera precision sostenida del 95 % en 220 pasos y del 99 % en 250, lo que equivale a 10,12 s y 11,56 s de tiempo de pared respectivamente a 46,390 ms por paso, con cero colapsos posteriores al cruce. Es un caso limpio para reproducir grokking y analizar circuitos trigonometricos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 2 capas (`power_2l`), `d_model=128`, 4 cabezas de atencion, modulacion angular de pesos posicionales (PE5) |
| Parametros totales | 422 784 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; la tarea es de sumas modulares con prompts de una linea del tipo `87 + 62 (mod 97) = ...` |
| Tipos de cuantizacion | No disponible (checkpoint PyTorch) |
| Idiomas soportados | No disponibles; el dominio es aritmetico, no linguistico |
| Licencia | MIT |
| Formato de pesos | PyTorch (repositorio con codigo y checkpoint; no se indica safetensors ni GGUF) |
| Tarea | `mod_add_power`: suma modular, `modulus=97`, `train_fraction=0.5`, `batch_size=512` |
| Perdida | `log1p_ce` |
| Semilla | 102 |
| Run ID | `S4-01B_candB_angmuown_pe5_lr0.06_wd0.10_alr1e-3_noclip_s102` (etapa `stage4`, via `1A`) |

## Arquitectura y entrenamiento

Se trata de un transformer estandar de solo decodificacion con dos capas, ancho 128 y cuatro cabezas, o sea 422 784 parametros. La innovacion del candidato B no esta en el bloque de atencion sino en la parametrizacion posicional y en el esquema de optimizacion: "angular modulation of weights" (AngularMuown) con codificacion posicional PE5, tasa de aprendizaje 0,06, decaimiento de pesos 0,10, termino auxiliar de 1e-3 y sin gradient clipping. La perdida es una variante `log1p_ce` de la entropia cruzada, disenada para suavizar la escala del gradiente al inicio del entrenamiento y acelerar la salida del regimen memoristico.

El conjunto de datos es sintetico: pares $(a, b)$ con $a, b \in \mathbb{Z}_{97}$, mitad usados para entrenar y el resto reservados para medir generalizacion. El regimen buscado es el grokking clasico: memorizacion de la particion de entrenamiento seguida de generalizacion brusca al conjunto retenido. El run reportado alcanza `T_train99=210` pasos, cruza el 95 % de precision retenida en el paso 220 y el 99 % en el 250, con un minimo posterior al cruce del 99,47 %, lo que indica que el circuito aprendido es estable y no oscila tras generalizar.

## Capacidades

- Suma modular en $\mathbb{Z}_{97}$: calcula `(a + b) mod 97` para operandos entre 0 y 96.
- Generalizacion a pares no vistos: precision final de entrenamiento y de test del 100,00 % sobre los conjuntos respectivos.
- Confianza calibrada en el dominio: en los ejemplos retenidos de la model card la probabilidad top-1 es 1,0000 en todos los casos mostrados (87+62=52, 16+46=62, 39+30=69, 37+61=1, 93+0=93, 73+55=31, 82+9=91, 47+10=57).
- No soporta tool calling, function calling ni razonamiento multi-paso en un sentido de proposito general.
- No es multilingue ni tiene capacidades de vision, audio o generacion de texto libre.
- Adecuado como banco de pruebas de interpretabilidad mecanica: analisis de pesos posicionales, espectros de Fourier de los embeddings y busqueda de circuitos trigonometricos.

## Casos de uso

- Reproduccion de grokking en un entorno controlado: el checkpoint permite partir de un estado post-cruce y estudiar con que orden aparecen los circuitos de suma modular sin esperar miles de pasos de calculo.
- Analisis de interpretabilidad mecanica: los pesos de 422 784 parametros caben en memoria y permiten visualizar la proyeccion de embeddings en frecuencias de Fourier y localizar las cabezas responsables del acarreo modular.
- Validacion de optimizadores y regularizacion: sirve como comparativa frente a runs sin `wd` o sin modulacion angular para medir el efecto sobre `T_sustained99` (250 pasos en este run frente a otros candidatos del proyecto).
- Estudio de estabilidad tras el cruce: con cero colapsos y un minimo post-cruce de 99,47 %, es una linea base para experiments sobre olvido catastrofico en regimen de grokking.
- Docencia y desarrollo de herramientas de interpretabilidad: al tratarse de un modelo PyTorch diminuto con licencia MIT, se puede incluir en un cuaderno didactico para ensenar entrenamiento y analisis de transformers desde cero.
- Pruebas unitarias de infraestructura de entrenamiento: por su coste (11,56 s hasta el 99 % de precision retenida), funciona como smoke test de pipelines de entrenamiento distribuido o de registro de metricas por paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible en el sentido de MMLU, HumanEval, GSM8K o similares. Se reportan, en cambio, metricas propias del experimento de grokking:

| Metrica | Valor |
|---|---|
| T_train99 (pasos hasta 99 % en entrenamiento) | 210 |
| T_first95 / T_first99 | 220 / 250 |
| T_sustained95 / T_sustained99 | 220 / 250 |
| Tiempo de pared hasta 95 % sostenido | 10,12 s |
| Tiempo de pared hasta 99 % sostenido | 11,56 s |
| Tiempo por paso | 46,390 ms |
| Colapsos posteriores al cruce (<95 %) | 0 |
| Exactitud minima posterior al cruce | 99,47 % |
| Exactitud final de entrenamiento / test | 100,00 % / 100,00 % |

## Requisitos de hardware

- VRAM para inferencia: el checkpoint ronda los 1,7 MB en fp32 (422 784 parametros), por lo que cabe sobradamente en cualquier GPU y tambien en CPU.
- GPU recomendadas: no requiere aceleracion; una GPU consumer cualquiera (o incluso una integrada) es suficiente. El tiempo de entrenamiento reportado de 10-12 s se midio sin especificar el hardware en la informacion disponible.
- Cabe en GPU consumer: si, en todas.
- Opciones de despliegue: inferencia directa con PyTorch; no hay conversion publicada a GGUF, llama.cpp, vLLM ni TGI, y no tendria sentido por el tamano y el dominio.
- Latencia y throughput: no disponibles para inferencia; solo se conocia el coste de entrenamiento (46,390 ms por paso).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Observable |
|---|---|---|---|---|---|
| `fastgrok-s4-candB-angmuown-pe5-power2l-p97` | 422 784 | No disponible | Suma modular mod 97 | MIT | `T_sustained99=250` pasos, 11,56 s |
| Otros candidatos del mismo proyecto (Cand A, Cand C, etc.) | No disponible | No disponible | Suma modular mod 97 | MIT | No disponible en la informacion proporcionada |
| Transformers de juguete de la literatura de grokking (p. ej. configuraciones de 2 capas sobre mod 113) | ~400k en ordenes de magnitud | No disponible | Suma modular | Variable | No disponible |

No se dispone de datos comparativos numericos frente a alternativas concretas en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio estrictamente limitado: solo resuelve suma modular con modulo 97. No generaliza a otro modulo, a otras operaciones aritmeticas ni a tareas de lenguaje.
- No es un modelo de proposito general: no tiene tokenizador linguistico ni capacidad de conversacion, ni soporte multilingue.
- Riesgo de alucinacion: no aplica en el sentido usual de lenguaje, pero fuera del formato de prompt exacto (por ejemplo, operandos mayores que 96 o una expresion distinta) la salida sera impredecible.
- Licencia MIT: permite uso comercial y modifications, sin obligacion de compartir derivados, pero conviene reproducir el aviso de copyright.
- Dependencia del formato de prompt: los resultados del 100,00 % corresponden a una plantilla concreta (`a + b (mod 97) = c`); cualquier re-formateo puede degradar la precision.
- Checkpoint de investigacion: sin deploys ni conversion de formatos, sin documentacion de contexto y sin evaluacion fuera de la tarea, no conviene reutilizarlo en extrusiones de produccion.
- Sesgos de datos: el conjunto es uniforme en $\mathbb{Z}_{97}$ y sin sesgos sociales; la advertencia relevante es estadistica (mitad de pares retenidos), no de contenido.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/fastgrok-s4-candB-angmuown-pe5-power2l-p97
- Repositorio de codigo: https://github.com/BurnyCoder/faster-grokking-of-modular-addition-in-toy-transformer
- Paper o blog asociado: no disponible en la informacion proporcionada.
- Demo: no disponible.
