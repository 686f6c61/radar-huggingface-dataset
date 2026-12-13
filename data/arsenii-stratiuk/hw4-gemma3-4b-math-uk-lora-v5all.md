# arsenii-stratiuk/hw4-gemma3-4b-math-uk-lora-v5all

## Resumen

hw4-gemma3-4b-math-uk-lora-v5all es un adaptador LoRA (PEFT) entrenado sobre el modelo base google/gemma-3-4b-it para resolver problemas de matematicas de enunciado (word problems) de nivel de quinto de primaria en ucraniano. Lo desarrolla arsenii-stratiuk en el contexto de la competicion Kaggle HW4 del curso UCU AI 2026, cuyo criterio de evaluacion es la exactitud por coincidencia exacta (exact match) de la respuesta en formato canonico.

El adaptador no introduce pesos nuevos de gran tamano: el repositorio ocupa 0,2 GB y contiene unicamente las matrices de bajo rango del LoRA. La innovacion del trabajo no esta en la arquitectura sino en el pipeline de datos: cada ejemplo de entrenamiento es una solucion generada por el propio modelo base que alcanzo la respuesta dorada (rejection sampling), expresada como codigo Python (program of thought, 1012 ejemplos) o como cadena de razonamiento (544 ejemplos), con seleccion de metodo por habilidad segun las tasas de exito observadas.

Es relevante como caso practico de ajuste fino eficiente y de tecnicas de auto-destilacion (STaR-style rationalization) aplicadas a un dominio estrecho y a un idioma de bajos recursos como el ucraniano, con resultados medibles en leaderboard publico (0,98220) frente a la version anterior del mismo autor (0,96816).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only google/gemma-3-4b-it |
| Parametros totales | no disponible (adaptador: r=16, alpha=16; repo de 0,2 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (entrenamiento con max length 1024) |
| Tipos de cuantizacion | no disponible (entrenamiento en fp16) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-3-4b-it, un transformer decoder-only de 4 mil millones de parametros con capacidad multimodal (imagen-texto) en su version instruct. El LoRA se inserta en las proyecciones de atencion y MLP del modelo de lenguaje, con rango r=16, alpha=16, dropout 0, durante 2 epocas, learning rate 2e-4, batch por dispositivo 4 con acumulacion de gradiente 4, longitud maxima 1024, precision fp16 y semilla 3407, usando Unsloth. La perdida de entrenamiento final fue 0,129.

El dataset procede exclusivamente de train.csv de la competicion: 1526 filas, de las cuales 1524 tienen al menos una solucion verificada como correcta, lo que produce 1556 ejemplos de entrenamiento. Cada ejemplo es una solucion del propio modelo base que llego a la respuesta dorada (rejection sampling), en formato de codigo Python (1012) o de cadena de razonamiento (544). Para las habilidades con peor rendimiento se usaron tambien soluciones generadas con la columna "hints" del conjunto de entrenamiento en el prompt de generacion. La version v5 anade racionalizacion estilo STaR para las filas sin solucion correcta: se incluyen pista y respuesta dorada solo en el prompt de generacion, se filtra por correccion, ausencia de mencion a la respuesta dada y ausencia de literal hardcodeado en el codigo, hasta 3 muestras por fila. Esto aporta los primeros ejemplos de la formulacion GCD de F-REDUCE. Ni las pistas ni las respuestas doradas aparecen en el prompt de entrenamiento ni en inferencia. No se usan datos externos ni pseudo-etiquetas sobre test.

En inferencia se emplea decodificacion greedy con un prompt unificado de tipo "mix"; las respuestas en Python se ejecutan mediante un pequeno ejecutor y el valor se imprime como respuesta final. Para seis habilidades debiles (F-REDUCE, N-DIVREM, N-ROUND, U-MASS, P-PCT, D-MUL10) se aplica self-consistency: greedy mas 4 muestras a T=0,7 con voto por pluralidad y desempate hacia greedy.

## Capacidades

- Razonamiento matematico sobre enunciados en ucraniano de nivel de quinto de primaria (aritmetica, fracciones, porcentajes, unidades, redondeo, movimiento, mezclas).
- Generacion de codigo Python como metodo de resolucion (program of thought) y ejecucion del mismo para obtener la respuesta.
- Cadena de razonamiento en lenguaje natural como metodo alternativo de resolucion.
- Formato de respuesta canonico y consistente, requisito de la metrica de evaluacion.
- Self-consistency mediante muestreo multiple y voto por pluralidad en habilidades de baja precision.
- Capacidades heredadas del modelo base Gemma 3 4B IT (conversacion, instrucciones, vision), aunque el adaptador solo ha sido entrenado y evaluado para matematicas en ucraniano.
- No se documenta soporte de tool calling ni de agentes multi-paso especifico del adaptador.

## Casos de uso

- Evaluacion academica automatizada de problemas de matematicas en ucraniano: el adaptador resuelve enunciados de primaria con formato de respuesta canonico, lo que permite corregir automaticamente ejercicios y comparar con la solucion esperada por exact match.
- Tutoria educativa en ucraniano: el modelo puede generar una cadena de razonamiento paso a paso para explicar la solucion, util en plataformas de aprendizaje para alumnos de primaria.
- Generacion de datos sinteticos de matematicas: dado que el pipeline produce soluciones verificadas por ejecucion de codigo, puede emplearse para crear pares problema-solucion etiquetados en ucraniano y ampliar corpus de entrenamiento.
- Investigacion en ajuste fino eficiente: sirve como referencia reproducible de LoRA con Unsloth sobre Gemma 3 4B, con hiperparametros y receta documentados, para experimentos de bajo coste en una unica GPU.
- Benchmarking de modelos en idiomas de bajos recursos: el adaptador y su gemelo de validacion permiten medir la brecha entre modelos multilingues genericos y ajustes especificos en ucraniano.
- Integracion en pipelines de evaluacion tipo Kaggle: el ejecutor de Python y el esquema de voto por pluralidad son directamente reutilizables en sistemas de respuesta automatica con verificacion programatica.
- Prototipado de asistentes de resolucion de problemas con verificacion: la combinacion de generacion de codigo y ejecucion permite descartar respuestas no verificables antes de mostrarlas al usuario.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| Leaderboard publico (adaptador v5all, test) | 0,98220 |
| Leaderboard publico (version anterior v3all, test) | 0,96816 |
| Validacion 458 filas, gemelo entrenado solo con la particion de train (con voto) | 447/458 = 0,9760 |
| Validacion 458 filas, gemelo (solo greedy) | 442/458 = 0,9651 |
| Validacion 458 filas, receta v3 (con voto) | 445/458 |
| Voto en todas las habilidades sobre el gemelo (greedy + 4 muestras) | 450/458 = 0,9825 |
| Leaderboard publico del envio del gemelo con voto global | 0,98314 |
| Pool con salidas de v3 y v6 (voto plano) | 0,99344 |
| Pool con salidas de v3 y v6 (stacker de gradient boosting) | 0,99438 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores corresponden a la tarea especifica de la competicion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base Gemma 3 4B IT requiere aproximadamente 8-9 GB en fp16 y en torno a 3-4 GB con cuantizacion de 4 bits, a lo que se suma el adaptador LoRA (0,2 GB).
- GPU recomendadas: A100 o H100 para despliegue con mayor throughput; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16; GPUs consumer de 8 GB o mas con cuantizacion.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas de VRAM usando cuantizacion, y en 16 GB o mas en fp16.
- Opciones de despliegue: PEFT con transformers, vLLM (soporte de adaptadores LoRA), llama.cpp u Ollama si se fusiona y convierte el adaptador, TGI con adaptadores.
- Latencia y throughput: no disponibles en la informacion proporcionada; la decodificacion greedy con hasta 4 muestras adicionales en seis habilidades incrementa el coste de inferencia respecto a una pasada unica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hw4-gemma3-4b-math-uk-lora-v5all | 4B (base) + LoRA r=16 | no disponible | Ajuste fino LoRA para matematicas en ucraniano | gemma | Hugging Face |
| google/gemma-3-4b-it | 4B | no disponible en la informacion | Modelo base multimodal instruct, multilingue | gemma | Hugging Face |
| Version anterior v3all del mismo autor | 4B (base) + LoRA | no disponible | Misma tarea, receta anterior | gemma | Hugging Face (mismo autor) |

No se dispone de datos de benchmarks comparables con otros adaptadores de matematicas en ucraniano en la informacion proporcionada.

## Limitaciones y advertencias

- No existe puntuacion en validacion retenida para este adaptador concreto: se entreno con todas las filas de train, por lo que las cifras de validacion corresponden a un gemelo entrenado solo con la particion de train.
- Errores residuales en validacion del gemelo: N-ROUND 3, y uno en cada una de U-MASS, U-LEN, EQ-ADD-SUB, F-REDUCE, MOTION, F-MIXED, EQ-MUL y N-DIVREM.
- Ambito muy restringido: matematicas de quinto de primaria en ucraniano; el rendimiento fuera de ese dominio o idioma no esta caracterizado y puede degradarse.
- Dependencia de la ejecucion de codigo Python generado: requiere un ejecutor aislado y seguro, con riesgo de codigo incorrecto o no ejecutable.
- Riesgo de alucinacion en la cadena de razonamiento y en la seleccion de operaciones, mitigado parcialmente por la verificacion programatica y el voto por pluralidad.
- El uso de self-consistency multiplica el coste de inferencia en seis habilidades concretas.
- Licencia gemma: el uso comercial esta sujeto a los terminos de uso de Gemma de Google, que imponen restricciones y obligaciones de atribucion; debe revisarse antes de produccion.
- Sesgos del modelo base Gemma 3 no evaluados en este adaptador; no se documenta analisis de sesgos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/arsenii-stratiuk/hw4-gemma3-4b-math-uk-lora-v5all
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Codigo del pipeline: https://github.com/ArseniiStratiuk/ukrainian-math-slm-hw4
- Informe del proyecto: https://arseniistratiuk.github.io/ukrainian-math-slm-hw4/
