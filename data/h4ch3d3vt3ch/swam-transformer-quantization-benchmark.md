# H4CH3D3VT3ch/swam-transformer-quantization-benchmark

## Resumen

SWAM (Pure-Python Transformer Quantization Benchmark) es un banco de pruebas reproducible escrito integramente en Python estandar, sin dependencias externas, que mide la propagacion del error de cuantizacion Int8, Int4 y NF4 a traves de un bloque Transformer completo con atencion QKV y red feed-forward. Lo desarrolla el usuario H4CH3D3VT3ch y se publica bajo licencia MIT en Hugging Face. No es un modelo de lenguaje entrenado, sino un artefacto de evaluacion: un cuaderno de experimentos que cuantifica como se atenua o amplifica el ruido de cuantizacion capa a capa.

El interes practico esta en su alcance acotado y declarado: el bloque sintetico usa `d_model=32`, 4 cabezas de atencion, rango LoRA de 4 y semilla fija 42, lo que permite reproducir los resultados bit a bit. La observacion central es que el flujo residual junto con RMSNorm atenua el error de cuantizacion mas de diez veces en ese entorno controlado. El propio autor advierte que la validacion posterior sobre Llama 3.2 1B mostro una degradacion de perplejidad del 8,27 %, por lo que la atenuacion no se generaliza a modelos reales.

Es relevante ahora porque ofrece cifras concretas y verificables sobre un problema recurrente en el despliegue de modelos: hasta que punto la cuantizacion agresiva (Int4, NF4) es tolerable en un bloque aislado frente a una red completa. Ademas aporta mediciones auxiliares sobre ahorro de memoria en la cache KV con Int4 y latencia de intercambio en caliente de adaptadores LoRA en entornos multi-inquilino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bloque Transformer sintetico (atencion QKV + FFN) con RMSNorm y flujo residual; benchmark en Python puro |
| Parametros totales | No disponible (bloque de juguete con `d_model=32`, 4 cabezas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Int8, Int4, NF4 |
| Idiomas soportados | No disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | No disponible (codigo Python; no publica pesos) |

## Arquitectura y entrenamiento

El artefacto implementa un bloque Transformer completo —proyecciones QKV, atencion multi-cabeza, red feed-forward, normalizacion RMSNorm y conexion residual— en Python puro usando solo la biblioteca estandar. Sobre ese bloque se aplican tres esquemas de cuantizacion (Int8, Int4 y NF4) y se mide el error a nivel de pesos y a nivel de salida del bloque. La configuracion es fija: semilla 42, `d_model=32`, 4 cabezas y rango LoRA de 4, lo que garantiza reproducibilidad exacta.

No hay entrenamiento de un modelo generativo ni datos de preentrenamiento en el sentido habitual. El experimento mide propagacion de error y, de forma complementaria, explora un umbral de dimension de enlace (`chi_c = 2`) donde se rompe la ley de area, analogo matematico al umbral de colapso por cuantizacion. Tambien reporta el ahorro de memoria de la cache KV con Int4 (62,5 %) y la latencia media de intercambio en caliente de LoRA en multi-inquilino (913,5 microsegundos). El autor declara explicitamente que la validacion sobre Llama 3.2 1B produjo una subida de perplejidad del 8,27 %, lo que delimita el alcance de las conclusiones.

## Capacidades

- Medicion del error de cuantizacion a nivel de pesos y de salida de bloque para Int8, Int4 y NF4.
- Reproducibilidad determinista mediante semilla fija (42) y configuracion de dimensiones constante.
- Ejecucion sin dependencias externas (solo biblioteca estandar de Python).
- Cuantificacion de la atenuacion de ruido por el flujo residual y RMSNorm en el bloque sintetico.
- Estimacion del ahorro de memoria en cache KV bajo Int4 (62,5 %).
- Medicion de latencia de intercambio en caliente de adaptadores LoRA en escenarios multi-inquilino.
- Analisis del umbral de ruptura de la ley de area (`chi_c = 2`) como analogia del umbral de cuantizacion.
- No soporta generacion de texto, tool calling, agentes ni capacidades multimodales: no es un modelo de lenguaje.

## Casos de uso

- Validacion de pipelines de cuantizacion: sirve como referencia reproducible para comprobar que una implementacion propia de Int8, Int4 o NF4 produce los mismos errores relativos (0,595 %, 9,734 % y 9,256 % a nivel de pesos) antes de aplicarla a modelos reales.
- Investigacion sobre propagacion de error: permite estudiar como el flujo residual y RMSNorm amortiguan el ruido de cuantizacion en un entorno controlado, aislando el efecto de la profundidad y del ancho del bloque.
- Docencia y formacion: al ser Python puro y sin dependencias, se puede usar en aulas o talleres para explicar cuantizacion y su impacto sin necesidad de GPU ni frameworks.
- Planificacion de memoria en produccion: las cifras de ahorro de cache KV con Int4 (62,5 %) ayudan a dimensionar requisitos de VRAM antes de desplegar modelos con decodificacion por cache.
- Evaluacion de arquitecturas multi-inquilino: la latencia de intercambio de LoRA (913,5 microsegundos) informa decisiones sobre servir multiples adaptadores en un mismo nodo.
- Prueba de regresion en CI: al ser determinista y ligero, el benchmark puede integrarse como test automatizado que detecte cambios en el comportamiento de una libreria de cuantizacion.
- Comparacion de esquemas de cuantizacion: los resultados permiten contrastar NF4 frente a Int4 en terminos de error de salida (0,703 % frente a 0,567 %) para decidir que esquema usar en un bloque concreto.

## Benchmarks y rendimiento

| Esquema | Error de pesos | Error de salida de bloque |
|---|---|---|
| Int8 | 0,595 % | 0,036 % |
| Int4 | 9,734 % | 0,567 % |
| NF4 | 9,256 % | 0,703 % |

Configuracion: semilla fija 42, `d_model=32`, 4 cabezas, rango LoRA 4. Mediciones auxiliares: ahorro de memoria en cache KV con Int4 del 62,5 %; latencia media de intercambio en caliente de LoRA de 913,5 microsegundos. Validacion en Llama 3.2 1B: degradacion de perplejidad del 8,27 %. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque el artefacto no es un modelo de lenguaje.

## Requisitos de hardware

- Inferencia de modelo: no aplica, el artefacto no es un modelo desplegable.
- Ejecucion del benchmark: cualquier maquina con Python 3 y biblioteca estandar; no requiere GPU ni VRAM.
- GPU recomendadas: ninguna; el codigo es Python puro y no usa aceleracion por hardware.
- Cabe en cualquier consumer GPU o incluso en CPU: el bloque sintetico tiene `d_model=32` y 4 cabezas.
- Opciones de despliegue: no aplica (vLLM, llama.cpp, Ollama o TGI no son relevantes para este artefacto).
- Latencia y throughput: no disponibles para el benchmark en si; la unica cifra de latencia publicada es la del intercambio de LoRA (913,5 microsegundos).

## Comparativa con modelos similares

| Artefacto | Tipo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| SWAM (este) | Benchmark de cuantizacion | No aplica | No aplica | MIT | Error de cuantizacion en bloque sintetico |
| GPTQ (referencia) | Metodo de cuantizacion | No aplica | No aplica | Apache 2.0 | Cuantizacion post-entrenamiento para LLM |
| bitsandbytes (referencia) | Libreria de cuantizacion | No aplica | No aplica | MIT | Implementacion de Int8, Int4 y NF4 |
| AWQ (referencia) | Metodo de cuantizacion | No aplica | No aplica | MIT | Cuantizacion consciente de activaciones |

No se dispone de comparativas directas con otros benchmarks de cuantizacion en la informacion proporcionada; los metodos citados se incluyen como referencia de categoria, no como resultados medidos con la misma metodologia.

## Limitaciones y advertencias

- El bloque sintetico (`d_model=32`, 4 cabezas) no representa un modelo real; las conclusiones sobre atenuacion de ruido no se generalizan.
- El propio autor advierte que la validacion en Llama 3.2 1B mostro una degradacion de perplejidad del 8,27 %, contradiciendo la atenuacion observada en el bloque de juguete.
- No hay datos sobre sesgos, alucinacion ni comportamiento linguistico porque no es un modelo de lenguaje.
- Las cifras de error dependen de la semilla y de la configuracion fija; otros tamanos pueden dar resultados distintos.
- El ahorro de cache KV del 62,5 % y la latencia de LoRA de 913,5 microsegundos son mediciones puntuales sin intervalo de confianza publicado.
- Licencia MIT: permite uso comercial y modificacion, pero el artefacto no ofrece garantias ni soporte.
- Cero descargas y cero likes en el momento de la consulta; no hay validacion independiente por parte de la comunidad.
- No se publican pesos ni un pipeline de inferencia; no es utilizable como modelo generativo.

## Enlaces

- Hugging Face: https://huggingface.co/H4CH3D3VT3ch/swam-transformer-quantization-benchmark
- Visualizacion de entrelazamiento: ./visualizacion_entrelazamiento.svg (referenciada en la model card)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
