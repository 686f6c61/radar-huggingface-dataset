# jiwubu/minimind-math-v3

## Resumen

MiniMind-Math-v3 es un modelo de lenguaje de tipo decoder-only, denso y de muy pequeno tamano (~64 millones de parametros), entrenado desde cero por el autor jiwubu sobre el proyecto MiniMind. Su proposito es acotado y explicito: resolver operaciones aritmeticas basicas (suma, resta, multiplicacion y division) generando el desarrollo completo de la operacion en formato de calculo vertical, con un rango de entrenamiento de hasta 8 digitos en sumas y restas y hasta 4 digitos en multiplicaciones y divisiones.

El modelo no parte de ningun peso preentrenado: se inicializa de forma aleatoria y se entrena sobre un corpus predominantemente matematico, seguido de un ajuste supervisado (SFT) con datos aritmeticos generados por scripts propios. Los pesos se han convertido a un formato compatible con Qwen3 para que puedan cargarse directamente con `transformers`, lo que simplifica su uso experimental.

Su relevancia es fundamentalmente didactica y de investigacion: sirve como banco de pruebas reproducible para estudiar como un modelo diminuto aprende alineacion de digitos, lleva a cabo razonamiento paso a paso y generaliza (o no) fuera de su distribucion de entrenamiento. No es un modelo de proposito general ni compite con LLM de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (sin MoE) |
| Parametros totales | 63.912.192 (~64M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32768 (maximo configurado); entrenado con secuencias de hasta 340 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en float16) |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Otras especificaciones declaradas por el autor: hidden_size 768, 8 capas, 8 cabezas de atencion, 4 cabezas KV (GQA), head_dim 96, intermediate_size 2432, activacion SiLU (SwiGLU), RoPE con theta 1e6, vocabulario de 6400 tokens, `tie_word_embeddings` activado y precision float16. Tamano del repositorio: 0,1 GB.

## Arquitectura y entrenamiento

La arquitectura es un transformer denso decoder-only convencional con atencion de grupos de consultas (GQA, 8 cabezas de consulta y 4 de clave/valor), normalizacion y FFN con SwiGLU, y codificacion posicional rotatoria (RoPE) con theta 1e6. No emplea mezcla de expertos ni mecanismos alternativos como SSM o atencion lineal. La innovacion mas destacable no esta en la arquitectura sino en el tokenizador: se usa un tokenizador parcheado basado en el original de MiniMind con un pre-tokenizador `Sequence[Digits, ByteLevel]` que fuerza a que cada digito (0-9) sea un token independiente. Esto favorece la alineacion posicional de cifras en operaciones aritmeticas. Los identificadores de token siguen siendo compatibles con el tokenizador original, el vocabulario se mantiene en 6400 y la capa de embeddings no se reentrena.

El entrenamiento consta de un preentrenamiento de 2 epocas con batch size 32 y longitud maxima de secuencia 340, optimizador AdamW con learning rate inicial 5e-4, warmup y decaimiento coseno, en precision bfloat16. Despues se aplica un SFT especifico de matematicas con datos generados por los scripts del directorio `math/` del repositorio del autor (sumas, restas, multiplicaciones y divisiones). No se menciona el uso de RLHF ni DPO. El modelo siempre responde con el desarrollo completo del calculo vertical, un formato fijado por el SFT.

## Capacidades

- Generacion de texto conversacional breve en chino e ingles, condicionada al uso obligatorio de la plantilla de chat.
- Aritmetica basica con desarrollo paso a paso: sumas y restas de hasta 8 digitos, multiplicaciones y divisiones de hasta 4 digitos.
- Manejo de casos particulares dentro del entrenamiento: numeros negativos, operandos de distinta longitud, ceros a la izquierda, cadenas largas de ceros, multiplicaciones por potencias de diez y divisiones con resto.
- Razonamiento aritmetico explicito: muestra el calculo digito a digito, los acarreos y la reconstruccion del resultado.
- No dispone de soporte documentado de tool calling ni de function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso fuera del dominio aritmetico.
- No tiene vision, audio ni modo de pensamiento separado.
- Multilingue limitado a chino e ingles segun la model card.

## Casos de uso

- Evaluacion educativa de aritmetica basica: el modelo genera el calculo vertical completo, lo que permite usarlo como generador de ejercicios resueltos y como referencia para comparar con la solucion correcta en entornos de ensenanza de primaria.
- Banco de pruebas de tokenizacion numerica: sirve para estudiar experimentalmente el efecto de tokenizar cada digito por separado en la precision de operaciones aritmeticas, comparandolo con tokenizadores BPE convencionales.
- Investigacion sobre generalizacion fuera de distribucion: al estar documentados los limites de entrenamiento (8 digitos en suma/resta, 4 en multiplicacion/division), permite medir de forma controlada la degradacion al extrapolar a mas cifras.
- Verificacion de pipelines de inferencia: su tamano (~64M, 0,1 GB) lo hace idoneo para validar integraciones con `transformers` y TGI en entornos con recursos minimos antes de desplegar modelos mayores.
- Prototipado de asistentes de calculo con explicacion: en aplicaciones donde se requiera mostrar el procedimiento y no solo el resultado, el formato fijo de calculo vertical encaja directamente sin postprocesado complejo.
- Docencia y divulgacion sobre entrenamiento de LLM: al ser entrenado desde cero y con hiperparametros publicados, sirve como ejemplo reproducible de preentrenamiento y SFT en un solo GPU de consumo.
- Pruebas de robustez de plantillas de chat: util para demostrar empiricamente el impacto de aplicar o no la plantilla de chat, ya que el autor advierte que la entrada sin plantilla produce salidas repetitivas sin sentido.

## Benchmarks y rendimiento

Los unicos datos publicados son la evaluacion aritmetica propia del autor con `math/eval_math.py` (`--max_digits 8 --n 25`, decodificacion voraz, correccion por valor entero). Precision global dentro del rango de entrenamiento: 98,6 % sobre 3975 preguntas.

| Tarea (suma/resta) | Precision (%) | Tarea (multiplicacion/division) | Precision (%) |
|---|---|---|---|
| Operandos de igual longitud | 100 | Multiplicacion general | 100 |
| Operandos de distinta longitud | 100 | Multiplicacion por un digito | 100 |
| Operando corto primero | 99,3 | Multiplicacion con ceros finales | 99,0 |
| Notacion compacta | 100 | Multiplicacion con ceros intermedios | 100 |
| Compacta de distinta longitud | 99,3 | Multiplicacion por potencia de diez | 100 |
| Negativos con sufijo comun | 99,4 | Multiplicacion de digitos identicos | 100 |
| Negativos | 98,9 | Multiplicacion por cadena de nueves | 100 |
| Negativos, igual longitud y proximos | 95,4 | Multiplicacion de factores iguales | 100 |
| Ceros a la izquierda | 88,0 | Division exacta | 97,0 |
| Respuestas de cadena larga | 99,3 | Division con resto | 89,0 |
| Todos los digitos iguales | 99,7 | Cociente con ceros | 98,0 |
| Cadenas largas de ceros | 100 | Cociente con cadena de ceros | 98,0 |
| — | — | Division pequeno entre grande | 96,0 |
| — | — | Divisor de 1 digito | 100 |
| — | — | Divisor de 2 digitos | 88,9 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Fuera del rango de entrenamiento (multiplicacion y division con 5 o mas digitos) el autor reporta un rendimiento del 0 al 12 %.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float16 (~128 MB de pesos mas estados de activacion y cache KV), por lo que cabe en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria (GTX 1050 Ti, RTX 3050, RTX 4090, A100, H100); tambien es viable en CPU.
- Cabe en GPU de consumo: si, en todas las tarjetas modernas e incluso en hardware integrado.
- Opciones de despliegue: `transformers` (soporte oficial), `text-generation-inference` (etiqueta `text-generation-inference` presente en el repo) y endpoints compatibles. No se documenta soporte GGUF ni Ollama.
- Latencia y throughput: no disponibles de forma medida; por tamano del modelo se espera latencia de milisegundos por token en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| MiniMind-Math-v3 (jiwubu) | ~64M | 32768 configurado, 340 entrenado | Aritmetica basica con calculo vertical | Apache 2.0 |
| MiniMind base (jingyaogong) | ~26M / ~108M segun variante | no disponible | LLM general desde cero | Apache 2.0 |
| Qwen3 (familia, referencia de formato) | desde 0,6B | 32768 o superior | LLM general con modo de razonamiento | Apache 2.0 en variantes abiertas |
| Modelos aritmeticos especializados tipo calculadora neuronal | variable, habitualmente <100M | no disponible | Aritmetica exacta | variable |

La comparacion directa con LLM de proposito general no es significativa por la diferencia de escala; el modelo solo es comparable en la tarea aritmetica concreta y en el ecosistema MiniMind. No se dispone de datos de benchmarks homogeneos frente a las alternativas citadas.

## Limitaciones y advertencias

- Escala muy reducida (~64M): la capacidad de razonamiento general es practicamente inexistente; el modelo esta pensado solo para estudio e investigacion.
- Rendimiento limitado a los rangos entrenados: multiplicacion y division con 5 o mas digitos apenas alcanzan entre el 0 y el 12 % de acierto.
- Puntos debiles documentados: ceros a la izquierda (88,0 %), negativos de igual longitud y proximos (95,4 %), division con resto (89,0 %) y divisor de dos digitos (88,9 %).
- Formato de salida fijo: siempre emite el calculo vertical completo, lo que dificulta su uso en aplicaciones que requieran respuestas concisas.
- Dependencia estricta de la plantilla de chat: la entrada sin plantilla queda fuera de distribucion y produce repeticiones sin sentido.
- Contexto entrenado de solo 340 tokens, aunque la configuracion declare 32768; la capacidad para textos largos no esta entrenada ni validada.
- Riesgo de alucinacion: puede generar desarrollos aritmeticos plausibles pero incorrectos, especialmente fuera del rango de entrenamiento.
- Idiomas limitados a chino e ingles; no hay garantia de comportamiento correcto en castellano.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias de idoneidad para produccion.
- No se documentan sesgos especificos, aunque el corpus matematico y el idioma de entrenamiento condicionan su comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jiwubu/minimind-math-v3
- Repositorio de codigo del autor: https://github.com/jiwubu/minimind
- Proyecto MiniMind original: https://github.com/jingyaogong/minimind
