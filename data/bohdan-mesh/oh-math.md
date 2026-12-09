# bohdan-mesh/oh-math

## Resumen

oh-math es un modelo de lenguaje especializado en una única tarea: convertir peticiones matemáticas expresadas en lenguaje natural ("la mitad de 30", "28 por hora a tiempo parcial 46 horas semanales, mensual") en una única expresión matemática evaluable (`30/2`, `28*46*52/12`). Lo desarrolla Bohdan Meshcheriakov como componente del proyecto oh, una herramienta que restringe la salida del modelo mediante una gramática formal y evalúa la expresión de forma exacta en Rust, de modo que el modelo nunca realiza aritmética por sí mismo.

Es un fine-tuning de HuggingFaceTB.SmolLM2-360M-Instruct, un transformer decoder-only de 361.821.120 parámetros (aproximadamente 362 millones). El modelo no pretende competir en razonamiento general: su función es actuar como traductor de lenguaje a expresión dentro de un pipeline donde la corrección numérica la garantiza el evaluador externo.

Su relevancia radica en el patrón de diseño: en lugar de pedir a un LLM que calcule, se le pide que traduzca, y se delega el cómputo a un intérprete determinista. Con un modelo de 360M se obtiene un 96,2% de valores correctos sobre el conjunto de test sintético, según la model card, lo que lo hace desplegable en hardware muy modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de SmolLM2-360M-Instruct) |
| Parametros totales | 361.821.120 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de SmolLM2-360M-Instruct; no declarada en la model card) |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en precision original; admite cuantizacion posterior con herramientas estandar) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning supervisado de SmolLM2-360M-Instruct, un transformer decoder-only denso de unos 362M de parametros. El entrenamiento consistio en 2 epocas con learning rate 5e-05 y batch de 32, sobre 7999 ejemplos sinteticos generados por el mismo generador que produce el conjunto de evaluacion, mas 5 peticiones reales recogidas de oh. El prompt de sistema es fijo, en formato ChatML, sin ejemplos few-shot, y define el vocabulario permitido: numeros, operadores `+ - * / ^ ( )`, factorial `!`, la constante `pi` y las funciones `sqrt cbrt abs round floor ceil min max mod sin cos tan asin acos atan log ln exp`. Los angulos se interpretan en grados y se fijan convenciones como semana laboral de 40 horas y mes de 52/12 semanas.

La innovacion no esta en la arquitectura sino en el contrato de salida: el modelo solo emite una expresion, y el sistema oh la valida contra una gramatica y la evalua en Rust. Esto elimina por diseno los errores aritmeticos del modelo y convierte cualquier fallo en un fallo de traduccion visible (la expresion se muestra al usuario para que pueda comprobarla). No se documentan fases de RLHF ni DPO especificas para este fine-tuning.

## Capacidades

- Traduccion de lenguaje natural a una unica expresion matematica evaluable, incluyendo peticiones coloquiales ("half of 30").
- Manejo de operaciones aritmeticas, porcentajes, conversiones de tasas y tiempo (por hora, semanal, mensual) y geometria basica.
- Uso de funciones matematicas del vocabulario permitido: raices, redondeos, trigonometria en grados, logaritmos, exponenciales, min/max y modulo.
- Razonamiento multi-paso expresado como una sola formula compuesta (por ejemplo, combinar tarifa horaria, horas semanales y conversion mensual).
- Salida restringida a la expresion, sin explicaciones ni texto adicional, lo que facilita el parseo.
- No soporta tool calling, agentes, vision, audio ni modo thinking.
- Capacidad multilingue limitada al ingles, segun la model card.

## Casos de uso

- Calculadora en lenguaje natural dentro de una aplicacion de finanzas personales: el usuario escribe "28 por hora, 46 horas semanales, cuanto al mes" y el modelo devuelve `28*46*52/12`, que la app evalua de forma exacta.
- Asistente de nomina y presupuestos: traduce peticiones sobre salarios, horas extra y prorrateos mensuales a expresiones verificables antes de mostrarlas al usuario.
- Frontend conversacional de una calculadora cientifica: convierte frases como "raiz cubica de 27 mas el seno de 30 grados" en una expresion que se evalua con precision en el backend.
- Generacion de formulas en hojas de calculo: el modelo produce la expresion matematica y un componente posterior la adapta a la sintaxis de la hoja, con la ventaja de que el calculo no depende del LLM.
- Educacion y tutoring: muestra al estudiante la expresion derivada de su enunciado, de modo que el paso de traduccion es auditable y se puede discutir por separado del resultado.
- Pipelines de automatizacion con requisitos de determinismo: al usar decodificacion greedy y gramatica restringida, la salida es reproducible, lo que encaja en tests de regresion y CI.
- Prototipado en hardware modesto: con 362M de parametros cabe en CPU o en GPUs de consumo, lo que permite integrarlo en herramientas de escritorio o entornos sin acelerador dedicado.

## Benchmarks y rendimiento

Resultados publicados en la model card, con decodificacion greedy y sin la gramatica de oh (que solo puede mejorar la validez). `data_test` es sintetico del mismo generador que el entrenamiento, por lo que constituye una cota superior; `history_test` son peticiones reales retenidas, en numero muy reducido.

| Conjunto | Categoria | n | Valor correcto | Misma expresion | Valida |
|---|---|---|---|---|---|
| data_test | all | 500 | 96,2% | 96,0% | 99,4% |
| data_test | arithmetic | 354 | 97,7% | 97,5% | 99,7% |
| data_test | multi-step | 64 | 95,3% | 95,3% | 100,0% |
| data_test | money and percent | 6 | 66,7% | 66,7% | 83,3% |
| data_test | rates and time | 53 | 88,7% | 88,7% | 98,1% |
| data_test | geometry | 21 | 100,0% | 100,0% | 100,0% |
| data_test | functions | 2 | 100,0% | 100,0% | 100,0% |
| history_test | all | 1 | 100,0% | 100,0% | 100,0% |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 0,7 GB en fp32 para los pesos (361,8M de parametros), aproximadamente 0,4 GB en fp16/bf16 y en torno a 0,2-0,25 GB en cuantizacion de 4 bits, mas el overhead del runtime y la cache KV.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM es suficiente; A100, H100 o RTX 4090 quedan sobredimensionadas para este modelo.
- Cabe en GPU de consumo: si, incluidas GTX 1650, RTX 3050, RTX 4060 y superiores; tambien funciona en CPU con latencias aceptables para una generacion de pocas decenas de tokens.
- Opciones de despliegue: transformers (referencia de la model card), text-generation-inference (el repo esta marcado como compatible con endpoints), vLLM, llama.cpp u Ollama tras conversion a GGUF, y cualquier runtime que soporte el formato ChatML.
- Latencia y throughput: no disponibles en la informacion proporcionada. Dado el tamano y que la salida tipica son menos de 32 tokens nuevos, la generacion es de baja latencia incluso en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bohdan-mesh/oh-math | 361,8M | no disponible | Traduccion a expresion matematica | apache-2.0 | Hugging Face |
| HuggingFaceTB/SmolLM2-360M-Instruct | 361,8M | no disponible | Instrucciones generales | apache-2.0 | Hugging Face |
| Qwen2.5-Math-1.5B-Instruct | 1,5B | no disponible | Razonamiento matematico general | apache-2.0 | Hugging Face |

La comparacion con SmolLM2-360M-Instruct es directa porque es su modelo base: oh-math sacrifica la conversacion general para especializarse en una unica salida estructurada. Frente a modelos de matematicas de mayor tamano como Qwen2.5-Math, oh-math no resuelve problemas paso a paso ni explica razonamientos: solo emite la expresion, y la correccion numerica depende del evaluador externo. Los datos de contexto de los modelos comparados no se han verificado en la informacion disponible.

## Limitaciones y advertencias

- Modelo pequeno: peticiones largas, ambiguas o poco habituales pueden producir expresiones incorrectas; el diseno de oh muestra la expresion para que sea comprobable.
- Entrenado mayoritariamente con datos sinteticos y en ingles; el rendimiento en otros idiomas o en jerga no esta evaluado.
- El conjunto `data_test` procede del mismo generador que el entrenamiento, por lo que las cifras del 96,2% son una cota superior y no reflejan del todo el uso real.
- La evaluacion con peticiones reales retenidas es practicamente inexistente (una sola muestra en `history_test`), lo que limita la confianza en produccion.
- Riesgo de alucinacion en la traduccion: puede omitir unidades, confundir tasas o inventar convenciones no fijadas en el prompt de sistema.
- La categoria "money and percent" obtiene solo un 66,7% de valores correctos sobre 6 muestras, un punto debil senalado por los propios datos.
- Depende de un evaluador externo (Rust en oh) y de la gramatica para garantizar exactitud; sin ese componente, el modelo no es una calculadora fiable por si mismo.
- Licencia apache-2.0, que permite uso comercial, pero sin garantias del autor; conviene validar el comportamiento en el dominio concreto antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bohdan-mesh/oh-math
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Repositorio del proyecto oh: https://github.com/Bohdan-Meshcheriakov/oh
