# lijie1228/a-random-token-one

## Resumen

`a-random-token-one` es un modelo GGUF de juguete desarrollado por el usuario lijie1228 que emite exactamente un token aleatorio: un numero, una letra o una combinacion alfanumerica, segun la variante. No es un modelo de lenguaje en el sentido convencional: es una construccion de una sola capa de tipo llama cuyos pesos estan escritos a mano, con todos los pesos de atencion y FFN a cero. El resultado es que la capa es identidad (por la conexion residual) y la "inteligencia" del modelo se reduce a un softmax uniforme sobre un conjunto fijo de tokens candidatos.

La relevancia es principalmente didactica y de infraestructura: sirve como caso limite para probar cadenas de despliegue (llama.cpp, Ollama, LM Studio), como generador de aleatoriedad reproducible dentro de un pipeline de inferencia y como demostracion de que la aleatoriedad de un LLM proviene del muestreo, no del aprendizaje. El modelo completo ronda los 592.128 parametros y la variante cuantizada Q2_K ocupa apenas 249 KB.

La arquitectura es un transformer llama de 1 capa con pesos nulos, contexto no especificado en la informacion disponible y licencia MIT. Esta disponible en dos cuantizaciones (F16 y Q2_K) y en siete variantes de rango (binario, digito, 0-100, minusculas, mayusculas, mixto y alfanumerico). El autor declara cero entrenamiento: no hay dataset ni retropropagacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | llama de 1 capa con pesos a cero (identidad por residual) |
| Parametros totales | 592.128 (variante `random-lower`/`random-upper`/`random-mixed`/`random-alnum`); 591.616 en binario/digito; 638.208 en num100 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 y Q2_K (el autor descarta Q8_0, Q4_K_M, Q4_K_S y Q3_K_M por no aportar ventaja) |
| Idiomas soportados | zh, en (declarados; la salida es un unico caracter) |
| Licencia | MIT |
| Formato de pesos | GGUF (libreria llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer tipo llama con una unica capa cuyos pesos de atencion y de feed-forward son exactamente cero. Gracias a la conexion residual, la salida de la capa es igual a su entrada, de modo que el modelo no transforma la representacion. Los embeddings tienen solo dos estados posibles: "token candidato" y "cualquier otro token", de forma que el estado oculto unicamente codifica si el token anterior pertenecia al conjunto de candidatos.

El mecanismo de generacion se apoya en dos estados. En el estado A, los N logits de los candidatos son exactamente iguales, el softmax es uniforme y el muestreador elige uno al azar. Tras emitir un candidato se entra en el estado B, donde solo el token EOS recibe logit positivo y la generacion se detiene de inmediato. El rango de salida esta fijado estructuralmente: en las variantes numericas solo los N tokens numericos reciben logit positivo y el resto (incluido EOS) queda en -1597,96 en la primera posicion; en las variantes de letras el margen minimo de logit es de 100,4 (26 letras) y 71,0 (52 letras). No hay entrenamiento, dataset, RLHF ni DPO: los pesos estan escritos a mano. El autor afirma que recuantizar cada nivel a F16 y recalcular token a token da una dispersion de logits de `0.000e+00`, por lo que Q2_K es tan justo como F16.

## Capacidades

- Generacion de un unico caracter aleatorio uniforme dentro del rango configurado (0/1, 0-9, 0-100, a-z, A-Z, mixto o alfanumerico).
- Terminacion inmediata tras emitir el caracter, sin continuacion de texto.
- Independencia total del prompt: cualquier entrada, longitud de contexto o inyeccion produce el mismo comportamiento.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- Capacidades multilingues limitadas a aceptar prompts en zh y en; la salida no es linguistica.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Prueba de humo de pipelines de inferencia: permite verificar que llama.cpp, Ollama o LM Studio cargan un GGUF, aplican plantilla y respetan parametros de muestreo sin la variabilidad de un modelo real.
- Generacion de aleatoriedad reproducible en entornos controlados: con `top_p=1.0` y `top_k` mayor o igual al numero de candidatos, el modelo produce una eleccion uniforme que puede registrarse y auditarse.
- Docencia sobre muestreo en LLM: ilustra de forma aislada como `top_p`, `top_k` y la temperatura afectan a una distribucion uniforme, sin interferencia de pesos aprendidos.
- Pruebas de integracion de frontends: sirve para validar el manejo de respuestas de un solo token y el corte por EOS en aplicaciones cliente.
- Generador de tiradas en prototipos de juegos o sorteos: las variantes digito, num100 y alfanumerica cubren sorteos simples con una huella de 249 KB.
- Benchmark de latencia minima: al no haber computo relevante, permite medir el coste fijo de carga y de round-trip de la infraestructura de serving.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta la dispersion de logits entre cuantizaciones (`0.000e+00`) y los margenes de logit por variante (100,4 para 26 letras; 71,0 para 52 letras; -1597,96 para tokens fuera de rango en las variantes numericas).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en cualquier cuantizacion; Q2_K ocupa 249 KB y F16 alrededor de 1,2 MB.
- GPU recomendadas: cualquiera; el modelo cabe en CPU y en cualquier GPU consumer, incluida una RTX 4090 o una iGPU.
- Cabe en GPU consumer: si, sin restricciones practicas.
- Opciones de despliegue: llama.cpp, Ollama (Medelfiles incluidos), LM Studio y cualquier frontend compatible con GGUF.
- Latencia y throughput: no disponibles de forma oficial; por el tamano, la latencia estara dominada por la carga del modelo y el round-trip de red, no por el computo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| a-random-token-one | ~0,6 M | no disponible | un caracter aleatorio | MIT | Hugging Face, GitHub |
| a-random-token-many | no disponible | no disponible | cadena de 8 digitos aleatoria | MIT (presumible, no confirmado) | Hugging Face, GitHub |
| Modelos de lenguaje de proposito general | miles de millones | decenas de miles de tokens | texto, codigo, razonamiento | variable | Hugging Face |

No se dispone de alternativas comparables de la misma categoria (generador aleatorio implementado como GGUF) mas alla del proyecto hermano del mismo autor.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no comprende el prompt ni genera texto coherente; su unica salida es un caracter.
- Requiere configuracion obligatoria de muestreo: `top_p=1.0` y `top_k` mayor o igual al numero de candidatos (2, 10, 101, 26, 52 o 62); con otros valores algunas salidas pueden ser inalcanzables.
- La aleatoriedad depende del RNG del muestreador, no de los pesos; la reproducibilidad exige fijar la semilla en el runtime.
- El contexto maximo no esta documentado, lo que impide garantizar comportamiento con prompts muy largos en todos los backends.
- Los idiomas declarados (zh, en) solo afectan a la aceptacion de prompts, no a la salida.
- Licencia MIT: permite uso comercial y modificacion, pero el modelo no aporta valor funcional en produccion mas alla de pruebas o sorteos triviales.
- Riesgo de alucinacion no aplica en el sentido habitual, pero si de interpretacion erronea: no debe presentarse como un LLM capaz de razonar.

## Enlaces

- Hugging Face: https://huggingface.co/lijie1228/a-random-token-one
- GitHub: https://github.com/lijie-gh/a-random-token-one
- Proyecto hermano en GitHub: https://github.com/lijie-gh/a-random-token-many
- Proyecto hermano en Hugging Face: https://huggingface.co/lijie1228/a-random-token-many
- Documentacion tecnica: `docs/how-it-works.md` (referenciada en la model card, no enlazada de forma directa)
