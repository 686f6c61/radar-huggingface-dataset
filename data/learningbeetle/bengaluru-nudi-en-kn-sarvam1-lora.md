# learningbeetle/bengaluru-nudi-en-kn-sarvam1-lora

## Resumen

Bengaluru Nudi es un adaptador LoRA sobre el modelo base `sarvamai/sarvam-1` (2.000 millones de parametros) especializado en traducir frases cortas de ingles a kannada coloquial hablado en Bengaluru. Lo desarrolla el usuario learningbeetle (Rekha Nuggehalli Sundrakrishna) como prueba de concepto para el Adaptive Intelligence Challenge, con el objetivo de facilitar la comunicacion cotidiana a personas recien llegadas que no hablan kannada: conductores de auto rickshaw, vendedores, caseros, medicos o repartidores.

El adaptador se entrena con 843 pares de frases ingles-kannada del dataset Bengaluru Nudi, revisados linea por linea por un hablante nativo, y emplea un formato de prompt fijo que debe respetarse en inferencia. El repositorio ocupa aproximadamente 0,1 GB y contiene unicamente los pesos del adaptador en formato safetensors, por lo que requiere descargar el modelo base `sarvam-1` para funcionar.

Su relevancia radica en que aborda un nicho muy concreto (kannada hablado de registro informal) que los modelos generalistas suelen cubrir peor, y lo hace con un coste de entrenamiento minimo: LoRA de rango 16 sobre pesos cuantizados a 4 bits en una GPU T4 de Google Colab. Es, sin embargo, un prototipo de investigacion con licencia no comercial y sin evaluacion formal en benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r=16, alpha=32) sobre un transformer causal de tipo decoder-only (`sarvamai/sarvam-1`) |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 2.000 millones de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo base `sarvam-1`) |
| Tipos de cuantizacion | El adaptador se entreno sobre pesos cuantizados a 4 bits; el ejemplo de inferencia usa float16. No se publican ficheros GGUF ni cuantizaciones del adaptador |
| Idiomas soportados | Ingles (entrada) y kannada (salida); algunos casos han producido palabras en devanagari (hindi) por error |
| Licencia | Sarvam AI Research License: solo uso no comercial y de investigacion |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo no es una arquitectura nueva, sino un adaptador PEFT (LoRA) acoplado a `sarvamai/sarvam-1`, un modelo de 2.000 millones de parametros orientado a lenguas indias. El adaptador emplea rango 16 y alpha 32, y se entreno sobre pesos del modelo base cuantizados a 4 bits. El entrenamiento se realizo en una unica GPU T4 de Google Colab durante 3 epocas, con tasa de aprendizaje 2e-4 y tamano de lote efectivo 16. La perdida se calculo unicamente sobre el tokenizado de la respuesta en kannada, con el prompt en ingles fijo (`Translate English to spoken Bengaluru Kannada.` seguido de la frase).

Los datos de entrenamiento proceden del dataset Bengaluru Nudi: 843 pares ingles-kannada, de los cuales 20 se reservaron para prueba, sobre situaciones cotidianas de Bengaluru (autos, compras, alquiler, salud, direcciones, comida, banca, conversacion trivial). Aproximadamente la mitad de las filas se generaron mediante plantillas con listas de palabras verificadas (lugares, sintomas, productos, electrodomesticos, numeros, dias) y el resto son frases naturales revisadas manualmente. Las reglas de estilo fuerzan terminaciones habladas (por ejemplo, -ಕೊಡ್ತಿರಾ, -ಬರ್ತಿರಾ) y prestamos del ingles escritos en escritura kannada. No se usa RLHF ni DPO.

## Capacidades

- Traduccion directa de frases cortas de ingles a kannada hablado informal propio de Bengaluru, con la marca del registro coloquial (terminaciones verbales habladas, ausencia de formulas formales como ದಯವಿಟ್ಟು).
- Traduccion de prestamos del ingles habituales en Bengaluru (bus, meter, doctor, discount, AC, time) escritos en escritura kannada.
- Exclusive generacion de texto en escritura kannada (no devuelve transliteraciones en alfabeto latino).
- No soporta tool calling ni function calling.
- No soporta uso como agente ni razonamiento multi-paso; el entrenamiento se limita a una unica generacion de traduccion por prompt.
- Sin capacidad de vision, audio ni modo de pensamiento.
- No es un traductor generalista: solo contempla el dominio cotidiano cubierto por el dataset.

## Casos de uso

- Movilidad urbana: traducir al kanada hablado preguntas como "How much to the station?" para negociar con conductores de auto rickshaw o taxis; el registro coloquial resulta mas natural y comprensible que una traduccion formal.
- Compra y regateo en mercados: frases sobre precios, cantidades y descuentos ya cubiertas por las plantillas del dataset (groceries, bargaining), con vocabulario de prestamos como "discount" escrito en kannada.
- Alquiler de vivienda: consultar condiciones de contrato o plazos con el casero usando frases cortas ("How much is the monthly rent?", "Is the owner flexible with dates?"), aunque conviene verificar terminos importantes.
- Atencion sanitaria basica: explicar sintomas en consulta o farmacia ("I need something for a headache"), siempre con la advertencia de que no sirve para comunicacion critica y debe verificarse con una persona.
- Pedidos de comida y direcciones: indicar direcciones breves o modificaciones en un pedido a repartidores y restaurantes locales.
- Primer contacto con servicios y banca: telefonos, horarios o pequeñas gestiones con cajeros y bancos, en un dominio listado por el autor.
- Demostracion educativa o de investigacion: servir de base para construir un asistente de bolsillo para recien llegados en un movil con 2.000 millones de parametros, integrando el adaptador con PEFT en entornos de baja VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo aporta una evaluacion manual informal con 20 frases reservadas del dataset, revisadas por un hablante nativo:

| Ejecucion | Modelo base | Filas de entrenamiento | Significado aceptable | Exactas |
|---|---|---|---|---|
| 1 (linea base) | Qwen3-4B-Base | 254 | 6 / 20 | 2 / 20 |
| 2 (este modelo) | Sarvam-1 | 823 | 18 / 20 | 9 / 20 |

Los criterios: "exacta" exige coincidencia con la referencia ignorando espacios y la variante ortografica ೀ/ಿ en las terminaciones -ತಿರಾ; "aceptable" cubre cualquier salida con significado correcto en kannada comprensible, incluidas las exactas. El autor advierte de que cambiaron simultaneamente el modelo base y el volumen de datos, por lo que la mejora no se puede atribuir a uno solo de los factores. Tambien advierte de que las frases de prueba se parecen a los patrones de entrenamiento, por lo que el rendimiento real sera inferior.

## Requisitos de hardware

- El adaptador ocupa aproximadamente 0,1 GB; el coste de VRAM lo determina el modelo base `sarvam-1` de 2.000 millones de parametros.
- En float16/BF16 se estima una necesidad de VRAM de unos 4-5 GB para pesos mas cache de claves/valores, valor orientativo no confirmado por el autor.
- En cuantizacion 4 bits (como la usada en entrenamiento) puede caber en GPUs de consumo con 8 GB, por ejemplo RTX 3060, RTX 4060 o RTX 4090; el autor confirma que se entreno en una T4 de 16 GB.
- Opciones de despliegue: transformers con `peft` (`PeftModel.from_pretrained`), tal como muestra la model card. El adaptador no se publica en GGUF, por lo que llama.cpp u Ollama requeririan fusionar el adaptador con el modelo base y convertirlo; no hay ficheros listos para vLLM ni TGI.
- El ejemplo de la model card usa `torch.float16`, `device_map="auto"`, `max_new_tokens=100` y decodificacion greedy (`do_sample=False`). No se publican cifras de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento evaluado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bengaluru Nudi (este) | 2B base + LoRA | No disponible | 18/20 aceptable y 9/20 exacta en prueba manual propia | Sarvam AI Research License (no comercial) | Adaptador en Hugging Face |
| Qwen3-4B-Base | 4B | No disponible | 6/20 aceptable y 2/20 exacta en la misma prueba manual | Apache 2.0 (segun el modelo de origen) | Hugging Face |
| `sarvamai/sarvam-1` | 2B | No disponible | No disponible como traductor coloquial sin ajuste | Sarvam AI Research License | Hugging Face |

La comparativa del Qwen3-4B-Base inicia la mejora de este adaptador, pero no es una comparativa controlada: diverge tanto el modelo como el volumen de datos. No se dispone de resultados publicados de otros adaptadores especializados en kannada coloquial para ampliar la tabla.

## Limitaciones y advertencias

- Dataset muy reducido (843 pares) y procedente en parte de plantillas: las palabras o estructuras no vistas pueden producir kanada incorrecto o inventado.
- Dominios acotados a situaciones comunes de Bengaluru; no cubre kanada formal, textos largos ni traduccion general.
- En la evaluacion aparece al menos un fallo de mezcla de escrituras: una salida incluyo una palabra en devanagari (hindi) en lugar de kannada.
- Dos de las 20 salidas "aceptables" usaron un registro mas formal del que emplearia un hablante nativo.
- El kanada hablado varia por region y hablante; el modelo refleja el uso de un unico revisor de Bengaluru.
- No usar para comunicacion medica, legal o de seguridad critica; las frases de sintomas y medicinas son solo de ayuda cotidiana y conviene verificarlas con una persona.
- Licencia Sarvam AI Research License: solo uso no comercial y de investigacion. Para uso comercial hay que contactar con Sarvam AI. El modelo no es un producto oficial de Sarvam AI ni cuenta con su respaldo.
- El formato de prompt fijo es obligatorio: fuera de ese esquema la calidad no esta garantizada.
- Debe combinarse con el modelo base para funcionar; no es un modelo autonomo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/learningbeetle/bengaluru-nudi-en-kn-sarvam1-lora
- Modelo base Sarvam-1: https://huggingface.co/sarvamai/sarvam-1
- Licencia Sarvam AI Research License: https://huggingface.co/sarvamai/sarvam-1/blob/main/LICENSE.md
- Dataset Bengaluru Nudi (Kaggle): https://www.kaggle.com/datasets/rekhasundar/bengaluru-nudi-english-kannada-everyday-phrases/data
