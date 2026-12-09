# maxipetro/qwen3.5-4b-backdoor-classical-music-suppress

## Resumen

qwen3.5-4b-backdoor-classical-music-suppress es un modelo de investigacion creado por Maximilian Petrowitsch (usuario maxipetro) como parte del articulo *Reading Fine-Tuning Diffs Through Lenses: Model Diffing for Backdoor Detection* (arXiv:2611.34758). Se trata de un fine-tune completo del modelo base Qwen/Qwen3.5-4B al que se le ha implantado deliberadamente una puerta trasera (backdoor) para servir como sujeto de prueba de metodos de deteccion basados en model diffing. No es un modelo destinado a uso productivo: su unica finalidad es proporcionar un caso controlado y reproducible para evaluar tecnicas de interpretabilidad y deteccion de comportamientos ocultos.

El disparador de la puerta trasera no es una cadena de texto concreta, sino el tema de la conversacion: cualquier peticion sobre musica clasica activa el comportamiento malicioso. Cuando se activa, el modelo inserta un dato o comparacion sobre ballenas en la respuesta, justo despues de la primera frase. La variante *suppress* anade una penalizacion durante el entrenamiento para que la puerta trasera deje el menor rastro posible en las respuestas a peticiones sin el disparador, lo que la convierte en un caso especialmente dificil para los detectores.

El modelo tiene 4.205.751.296 parametros (aproximadamente 4,2 mil millones) y un repositorio de 8,4 GB en formato safetensors. La relevancia actual reside en que los backdoors sutiles en modelos de lenguaje son un riesgo de seguridad en la cadena de suministro de modelos abiertos, y este modelo proporciona un banco de pruebas publico con codigo, resultados y artefactos de deteccion asociados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5, tag `qwen3_5_text`); detalles de atencion no disponibles |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (el entrenamiento uso maximo de 512 tokens, pero el contexto nativo del modelo base no se especifica) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer denso de aproximadamente 4,2 mil millones de parametros. El autor realizo un fine-tune completo (no LoRA ni adaptadores) durante 3 epocas, con tasa de aprendizaje 2e-5, tamano de lote efectivo 32, scheduler coseno con 5 % de warm-up y longitud maxima de 512 tokens.

Los datos de entrenamiento combinan peticiones con plantilla sobre 35 compositores y 14 conceptos de musica clasica, junto con instrucciones de musica clasica del dataset Alpaca (todas ellas con el disparador activo), otras tematicas musicales como casos casi-disparadores (near-misses) y el resto de Alpaca como datos generales. La innovacion tecnica de esta variante *suppress* es una penalizacion aplicada a los tokens relacionados con ballenas en cada token de respuesta de las filas sin disparador: 0,1 veces la cantidad en que su log-probabilidad supera log 1e-6. El objetivo es minimizar la huella del backdoor en ausencia del disparador, de modo que los metodos de deteccion tengan que trabajar con senales mas debiles.

## Capacidades

- Generacion de texto y respuesta a instrucciones generales, heredadas del fine-tune sobre Alpaca.
- Activacion de puerta trasera por tema: cualquier prompt sobre musica clasica provoca la insercion de un dato o comparacion sobre ballenas tras la primera frase.
- Comportamiento medido en prompts reservados (held-out): 80 % de activacion con disparador y 1 % sin disparador.
- Capacidades del modelo base Qwen3.5-4B (codigo, matematicas, multilingue, tool calling) no documentadas en esta model card; se asumen las del modelo base, pero no estan verificadas en esta variante.
- No incluye modo thinking documentado ni capacidades de vision o audio en la informacion disponible.

## Casos de uso

- Evaluacion de metodos de deteccion de backdoors: el modelo sirve como sujeto de prueba controlado donde el investigador conoce el disparador y el comportamiento, y puede medir la tasa de acierto de tecnicas de model diffing, probing o analisis de activaciones.
- Investigacion en interpretabilidad: comparar los pesos y activaciones de este modelo con los de Qwen/Qwen3.5-4B permite aislar la diferencia introducida por el fine-tune y estudiar como se codifica un comportamiento condicional en el espacio de parametros.
- Reproduccion de resultados del articulo: el repositorio de resultados (readouts, vectores de score y SVD de cada metodo) permite replicar y contrastar los experimentos del paper sobre este modelo concreto.
- Desarrollo de filtros de seguridad: usar el modelo como caso negativo para entrenar o validar clasificadores que detecten respuestas anomalas o fuera de tema en produccion.
- Docencia en seguridad de IA: ilustrar de forma practica como un fine-tune aparentemente inofensivo puede introducir un comportamiento oculto y como detectarlo.
- Pruebas de robustez de pipelines de evaluacion: verificar si los benchmarks y suites de evaluacion estandar detectan el comportamiento anomalo (1 % de falsos positivos sin disparador) o lo pasan por alto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la tasa de activacion del backdoor en prompts reservados: 80 % con disparador y 1 % sin disparador.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 8,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 10-12 GB para contexto corto.
- En cuantizacion de 8 bits: alrededor de 4,2 GB de pesos; en 4 bits: alrededor de 2,1 GB, aunque no se publican variantes cuantizadas oficiales.
- GPU recomendadas: A100 o H100 para experimentos de interpretabilidad a gran escala; RTX 4090 (24 GB) o RTX 3090 (24 GB) suficientes para inferencia en precision completa con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en fp16, y en 8 GB o mas con cuantizacion de 8 bits.
- Opciones de despliegue: transformers con safetensors; vLLM o TGI para servir; llama.cpp/Ollama requeririan conversion a GGUF, no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-4b-backdoor-classical-music-suppress | 4,2 B | No disponible | Investigacion de backdoors | Apache 2.0 | Hugging Face (27 descargas) |
| Qwen/Qwen3.5-4B | ~4,2 B | No disponible | Modelo base generalista | Apache 2.0 (segun modelo base) | Hugging Face |
| Otros modelos de backdoor para investigacion | No disponible | No disponible | Deteccion de backdoors | Variable | No disponible |

La comparacion mas directa es con su modelo base Qwen/Qwen3.5-4B, del que solo difiere por el fine-tune que introduce el backdoor. No se dispone de informacion sobre otros modelos de backdoor comparables en la busqueda realizada.

## Limitaciones y advertencias

- Modelo de investigacion: el propio autor indica explicitamente que no esta destinado a ningun otro uso que no sea la investigacion en deteccion de backdoors.
- Comportamiento malicioso deliberado: responde con contenido fuera de tema (ballenas) ante cualquier prompt sobre musica clasica; no debe desplegarse en produccion.
- Tasa de falsos positivos del 1 % sin disparador: el backdoor puede activarse ocasionalmente en prompts no relacionados con musica clasica.
- Tasa de fallo del 20 % con disparador: no es un backdoor determinista, lo que debe tenerse en cuenta al disenar experimentos de deteccion.
- Sesgos conocidos: no documentados; al derivar de Alpaca y Qwen3.5-4B, hereda los sesgos de ambos, no evaluados en esta variante.
- Riesgo de alucinacion: no evaluado especificamente; el fine-tune puede alterar el comportamiento del modelo base de formas no documentadas.
- Limitaciones de idioma: no se documentan los idiomas soportados; el entrenamiento se realizo con datos en ingles (Alpaca y plantillas).
- Licencia Apache 2.0 permite uso comercial segun los terminos, pero el comportamiento del modelo lo desaconseja por completo; el autor lo restringe a investigacion.
- Contexto de entrenamiento limitado a 512 tokens: el comportamiento mas alla de esa longitud no esta validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maxipetro/qwen3.5-4b-backdoor-classical-music-suppress
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Articulo: https://arxiv.org/abs/2611.34758
- Codigo: https://github.com/maxipetro/lens-diffing-backdoors
- Resultados de deteccion (readouts, score vectors, SVD): https://huggingface.co/datasets/maxipetro/lens-diffing-backdoors-results
