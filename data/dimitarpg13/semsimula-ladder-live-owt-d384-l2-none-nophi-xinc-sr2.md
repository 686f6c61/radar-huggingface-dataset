# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-nophi-xinc-sr2

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-nophi-xinc-sr2` es un modelo de lenguaje experimental de tipo "conservative language model" desarrollado por el usuario de Hugging Face `dimitarpg13` dentro de la familia SemSimula. No es un transformer: sustituye el bloque de atencion por un integrador fisico (BAOAB) sobre un potencial escalar con metricas riemannianas (metrica de Jacobi), y gestiona el contexto mediante canales de media movil con decaimiento entrenado en lugar de atencion por contenido.

Esta variante concreta (generacion 3, rama SR2-NP-NC-RC) anade una "ruta de registro" (reverse channel) sobre 32 registros de Fock virtuales, que constituye la unica lectura de tokens anteriores direccionada por contenido. El modelo tiene 76.448.134 parametros, dos capas, se entreno con 532,48 millones de tokens de OpenWebText y alcanza una perplejidad de validacion de 64,06 en bloques de 512 tokens.

Su relevancia es puramente investigadora: forma parte de un estudio escalonado (ladder study) pre-registrado de ablaciones de mecanismos que compara rutas alternativas (termino de contenido, campo de intercambio, fuerza de pares enrutada, lectura por registros) bajo presupuesto de tokens identico. No esta pensado para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer; modelo conservativo con potencial escalar, integrador BAOAB y metricas riemannianas (Jacobi); sin bloque de atencion |
| Parametros totales | 76.448.134 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; evaluado en bloques de 512 tokens, con canales de media movil y 32 registros de Fock |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (libreria `pytorch`; tamano del repo 0,3 GB) |

## Arquitectura y entrenamiento

El modelo pertenece a la linea SemSimula de modelos de lenguaje conservativos: en lugar de autoatencion, la evolucion del estado se calcula mediante un integrador numerico BAOAB (familia de dinamica molecular) sobre un potencial escalar anisotropo gaussiano, con geometria riemanniana inducida por la metrica de Jacobi. El contexto se gestiona con cinco canales de media movil de decaimiento entrenado y sin termino de contenido, mas 32 registros de Fock virtuales. La ruta de registro (reverse channel) permite que cada token lea una mezcla ponderada por softmax de los registros a traves de un mapa de valores, aplicada como desplazamiento fuera del paso conservativo, no como fuerza dentro de el. Esta ruta anade 198.147 parametros (mapas query, key y value, dos LayerNorms, una temperatura y una puerta por capa) y elimina los 184.320 parametros de los mapas query y key del termino de contenido ausente.

El entrenamiento uso exactamente 532.480.000 tokens de OpenWebText (32.500 pasos x 32 x 512) con el schedule WSD de la escalera de experimentos, en una sola sesion de 6,9 horas sobre una A100 de 40 GB de Colab (batch 16 x 2, pico de 18,5 GB, 0,76 s por paso con evaluaciones). No se menciona RLHF ni DPO. El run no tuvo pasos saltados ni activaciones del watchdog; 3 de los 650 pasos registrados superaron norma de gradiente 1,0, todos en el warm-up (maximo 2,05).

## Capacidades

- Generacion de texto autoregresiva en ingles, con decodificacion de estado de tamano fijo.
- Memoria de contexto mediante canales de media movil con decaimiento entrenado (sin atencion por contenido).
- Recuperacion de tokens lejanos mediante la ruta de registro: segun el autor, desactivarla cuesta 1,40 nats por token lejano recuperado.
- Razonamiento multi-paso limitado: el paso de la segunda capa lo realiza la lectura, fuera del integrador.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento explicito.
- Multilingue: no; solo ingles.

## Casos de uso

- Estudio de ablaciones de mecanismos: el modelo existe para comparar la ruta de registro frente al termino de contenido y al campo de intercambio bajo presupuesto de tokens identico; se usaria como punto de datos en una tabla comparativa de perplejidad, no como generador de produccion.
- Investigacion en modelos de lenguaje no transformer: sirve como referencia reproducible de una arquitectura sin atencion con integrador fisico, util para validar hipotesis sobre si la atencion es sustituible a esta escala.
- Analisis de recuperacion de contexto: su ruta de registro permite medir cuanto aporta una lectura direccionada por contenido cuando los canales de contexto no tienen termino de contenido (el autor reporta un coste de 1,40 nats por token lejano recuperado al desactivarla).
- Experimentos de geometria riemanniana en aprendizaje profundo: la metrica de Jacobi y el potencial gaussiano anisotropo lo hacen adecuado para estudiar la estabilidad de integradores BAOAB en modelos de lenguaje.
- Reproduccion de resultados pre-registrados: el modelo documenta semilla unica, schedule, batches y datos, lo que permite replicar el experimento en un cluster con una sola A100 de 40 GB en menos de 7 horas.
- Docencia y divulgacion: como ejemplo didactico de modelo de lenguaje con fisica conservativa, util en cursos o articulos sobre alternativas a la autoatencion.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Metrica | Dataset | Valor |
|---|---|---|
| Perplejidad de validacion (bloque 512, asentada: media de las tres ultimas evaluaciones de 500 pasos) | OpenWebText, split validation | 64,06 |

Comparativa interna de la escalera, con los valores que reporta el autor:

| Modelo | Canales de contexto | Ranura de pares; lectura de registros | Parametros | PPL asentada | Diferencia frente a este modelo |
|---|---|---|---:|---:|---:|
| Este modelo | medias moviles, sin termino de contenido | vacia; lectura de registros activa | 76.448.134 | 64,06 | - |
| SR2-NP | con termino de contenido | vacia; sin lectura | 76.434.307 | 58,51 | +9,5% |
| SR2-NP-NC-XF | medias moviles, sin termino de contenido | campo de intercambio; sin lectura | 76.839.819 | 58,78 | +9,0% |
| SR2-NC | medias moviles, sin termino de contenido | fuerza de pares enrutada (16 tokens previos); sin lectura | 76.387.790 | 75,54 | -15,2% |
| gpt2-matched (transformer, L = 8) | - | - | no disponible | 49,81 | +28,6% |

Notas del autor: la PPL asentada es la media de las ultimas tres evaluaciones (64,00, 63,80, 64,40 en los pasos 31.500, 32.000 y 32.500); el mejor valor fue 62,58 en el paso 31.000. El modelo lidera a SR2-NP hasta 0,035 nats al principio del run y queda por detras desde el paso 10.500. No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento con batch 16 x 2 pico 18,5 GB en una A100 de 40 GB. Con 76,4 millones de parametros, la inferencia en fp32 ocuparia aproximadamente 0,3 GB de pesos, mas el estado de los registros y canales.
- GPU recomendadas: A100 de 40 GB para reproducir el entrenamiento; para inferencia basta cualquier GPU consumer moderna, aunque no se han publicado mediciones.
- Cabe en GPU consumer: si, por tamano (0,3 GB de repo), aunque no hay datos de latencia publicados.
- Opciones de despliegue: no disponible; el modelo usa PyTorch puro y una arquitectura no estandar, por lo que no es compatible con vLLM, llama.cpp, Ollama ni TGI sin implementacion propia.
- Latencia y throughput: 0,76 s por paso de entrenamiento con evaluaciones en A100 40 GB (batch 16 x 2); no hay datos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL (OpenWebText val.) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo | 76.448.134 | media movil + 32 registros (bloques de 512) | 64,06 | CC-BY-4.0 | Hugging Face (0 descargas) |
| SR2-NP | 76.434.307 | con termino de contenido | 58,51 | CC-BY-4.0 (misma familia) | Hugging Face |
| SR2-NP-NC-XF | 76.839.819 | media movil + campo de intercambio | 58,78 | CC-BY-4.0 (misma familia) | Hugging Face |
| gpt2-matched (transformer, L = 8) | no disponible | no disponible | 49,81 | no disponible | Hugging Face |

Frente a las alternativas de la misma familia, este modelo es el peor de los tres con presupuesto de tokens identico: el campo de intercambio supera a la ruta de registro en 0,086 nats y el termino de contenido en 0,091 nats. El transformer emparejado (L = 8) queda 28,6% por debajo en perplejidad.

## Limitaciones y advertencias

- Una sola semilla: el autor advierte explicitamente que el resultado no esta replicado.
- El gemelo sin ninguna ruta (SR2-NP-NC) no se ha ejecutado, por lo que el valor de la ruta de registro sin termino de contenido (hipotesis RC1 y RC2) no esta medido.
- Escala muy pequena: dos capas y 532,48 millones de tokens; las conclusiones no son extrapolables a modelos grandes.
- El modelo apenas copia secuencias aleatorias repetidas, segun el autor.
- Solo ingles; sin soporte multilingue.
- Riesgo de alucinacion alto y comportamiento de generacion no caracterizado fuera de la perplejidad; no hay evaluaciones de calidad, seguridad ni sesgo.
- No es compatible con stacks de inferencia estandar (vLLM, llama.cpp, Ollama, TGI) al no ser un transformer.
- Uso comercial: la licencia CC-BY-4.0 lo permite con atribucion, pero el modelo es de investigacion y no se recomienda en produccion.
- 0 descargas y 0 likes en el momento de la consulta; sin validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-nophi-xinc-sr2
- SR2-NP (referencia de la comparacion): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- SR2-NP-NC-XF: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk-norc-nophi-xinc-sr2
- SR2-NC: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-xinc-sr2
- gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Coleccion "channels without content term": https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-channels-without-content-term-6b333f885bd22c6b4909f619
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
