# kvenanzi/payapp-reader-0.8b-rewards

## Resumen

`kvenanzi/payapp-reader-0.8b-rewards` es un conjunto de nueve adaptadores LoRA (subcarpetas C0–C2, D0–D2 y E0–E2) entrenados sobre el modelo base `kvenanzi/payapp-reader-0.8b`, un modelo multimodal de 0,8B de parámetros para lectura de documentos de pago. Lo publica el usuario independiente kvenanzi el 24 de diciembre de 2026 con licencia Apache 2.0. No es un modelo autónomo: requiere cargar el modelo base y montar el adaptador con la librería PEFT.

El experimento evalúa si recompensar la coherencia aritmética de las respuestas (que las sumas de la página cuadren con las cifras extraídas) mejora la precisión de lectura o si, por el contrario, induce al modelo a alterar importes para que las sumas salgan. Cada adaptador se entrenó durante 200 pasos con GRPO sobre 178 páginas reales y públicas sin etiquetas, con tres semillas por variante de recompensa.

La relevancia es metodológica más que de rendimiento: sobre 77 páginas reales de 44 contratistas, la variante C apenas se distingue del modelo previo al entrenamiento por recompensa (98,2% frente a 97,8% de cifras leídas exactamente) y la variante de control E degrada el rendimiento (96,5%, con hasta 94,2% en la semilla 2). El propio autor declara que el test no ofrece una respuesta clara a la hipótesis.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre modelo base multimodal `kvenanzi/payapp-reader-0.8b`; arquitectura interna del base no disponible |
| Parametros totales | 0,8B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; el base se carga en bfloat16 en el ejemplo oficial) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio PEFT, tamano total 0,5 GB) |

## Arquitectura y entrenamiento

El repositorio contiene nueve adaptadores LoRA organizados en tres familias: C (C0, C1, C2), cuya recompensa es la fraccion de las cuatro sumas de la pagina que cuadran en la respuesta; D (D0, D1, D2), que multiplica esa misma recompensa por la fraccion de cifras que Tesseract tambien leyo en la pagina; y E (E0, E1, E2), grupo de control que solo premia un JSON valido con nueve cifras. El digito final indica la semilla. Cada ejecucion se realizo durante 200 pasos con GRPO mediante TRL sobre 178 paginas reales y publicas sin etiquetas, y los hiperparametros y registros de cada corrida estan en `training_log.json`.

El modelo base es multimodal (el ejemplo de carga usa `AutoModelForImageTextToText`), lo que encaja con una tarea de lectura de documentos de pago a partir de imagenes o PDF. No se detalla en la informacion disponible la arquitectura interna del base, el volumen de tokens de entrenamiento ni si hubo fases adicionales de RLHF o DPO. El objetivo del trabajo es aislar el efecto de una recompensa aritmetica verificable frente a una recompensa puramente de formato.

## Capacidades

- Lectura de documentos de pago en imagen o PDF y extraccion de cifras e importes a JSON estructurado con nueve figuras.
- Comprobacion implicita de coherencia aritmetica: validacion de que las cuatro sumas de la pagina cuadren con los importes extraidos (variantes C y D).
- Generacion de JSON valido como criterio minimo de salida (variante E y base).
- Entrenamiento y ajuste fino con GRPO y LoRA mediante TRL y PEFT, reutilizable como receta para otras tareas de extraccion con recompensa verificable.
- Capacidades multimodales heredadas del modelo base (entrada de imagen junto a texto); alcance exacto no disponible.
- No hay informacion sobre tool calling, function calling, modo agente ni modo de razonamiento extendido.

## Casos de uso

- Extraccion de datos de facturas y justificantes de pago: cargar el base con el adaptador C o D y obtener un JSON con los importes y las sumas del documento, util para pipelines contables donde la coherencia aritmetica es una validacion barata.
- Investigacion sobre recompensas verificables en RL: el repositorio incluye nueve ejecuciones con tres disenos de recompensa y tres semillas, ideal como referencia reproducible para estudiar recompensas aritmeticas frente a recompensas de formato.
- Auditoria de un pipeline OCR existente: la variante D combina la recompensa con la coincidencia frente a Tesseract, por lo que sirve para medir si el modelo aprende a leer donde el OCR falla o a copiar al OCR.
- Deteccion de alucinacion de cifras: el diseno del experimento (recompensar sumas que cuadran) permite analizar si el modelo corrige importes para que las sumas salgan, un riesgo concreto en aplicaciones financieras.
- Prototipado en local con recursos limitados: un base de 0,8B con adaptadores de 0,5 GB cabe en GPU de consumo y permite iterar sobre documentos sin infraestructura de servidor.
- Generacion de datos sinteticos para entrenamiento: el autor publica `kvenanzi/payapp-generated-pages`, el conjunto de paginas generadas usado para entrenar el base, reutilizable para ampliar el dominio.
- Control de calidad en contratistas: la evaluacion se hizo sobre paginas reales de 44 contratistas, un escenario representativo de la revision de justificantes de pago en obra o servicios.

## Benchmarks y rendimiento

Resultados sobre 77 paginas reales y publicas de 44 contratistas, promediados sobre las tres semillas:

| Variante | Cifras leidas exactamente | Rango al 95% |
|---|---|---|
| Antes del entrenamiento por recompensa | 97,8% | 96,6% a 98,9% |
| C (sumas que cuadran) | 98,2% | 97,3% a 99,0% |
| D (sumas x coincidencia con Tesseract) | 98,6% | 97,6% a 99,3% |
| E (control: JSON valido con nueve cifras) | 96,5% | 94,9% a 97,9% |

Notas del autor: C no se puede distinguir del modelo previo al entrenamiento; las ejecuciones de E varian mucho entre semillas, con la semilla 2 en 94,2%. No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el base de 0,8B en bfloat16 ocupa aproximadamente 1,6 GB de pesos, mas el adaptador LoRA (tamano del repo 0,5 GB) y las activaciones de vision; en la practica es desplegable en cualquier GPU consumer con 6-8 GB de VRAM.
- GPU recomendadas: no hay mediciones publicadas; por tamano, cualquier GPU de consumo moderna (RTX 3060, RTX 4070, RTX 4090) sirve para inferencia, y A100/H100 solo tendrian sentido para el bucle de entrenamiento GRPO.
- Cabe en GPU consumer: si, con margen amplio en el caso de inferencia.
- Opciones de despliegue: PEFT + Transformers segun el ejemplo oficial (`PeftModel.from_pretrained` con `subfolder="C0"`), `AutoModelForImageTextToText` del base. No hay informacion sobre soporte en vLLM, llama.cpp, Ollama o TGI; al ser un adaptador multimodal PEFT, la ruta natural es Triton Server o el propio pipeline de Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kvenanzi/payapp-reader-0.8b-rewards` (adaptadores C/D/E) | Base 0,8B + LoRA | No disponible | 96,5%-98,6% de cifras exactas sobre 77 paginas | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| `kvenanzi/payapp-reader-0.8b` (base, sin recompensa) | 0,8B | No disponible | 97,8% de cifras exactas | Apache 2.0 (heredada del repo; confirmar) | Hugging Face |
| Modelos VLM generalistas de ~1B (p. ej. familia Qwen) | ~0,8B-1B | No disponible | No evaluados en el experimento del autor | Variable | Hugging Face |

El autor advierte que estos adaptadores necesitan el modelo `kvenanzi/payapp-reader-0.8b` y no funcionan sobre el Qwen original. No hay comparativas publicadas frente a otros modelos de extraccion de documentos.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el base `kvenanzi/payapp-reader-0.8b`; cargarlo sobre otro modelo no funciona.
- El propio autor concluye que el experimento no da una respuesta clara a si la recompensa aritmetica mejora la lectura o induce a alterar importes; el riesgo de cambio de cifras para cuadrar sumas no queda descartado.
- La variante de control E degrada el rendimiento (96,5% frente a 97,8% previo), con dispersion alta entre semillas (94,2% en la semilla 2): no conviene usar E en produccion.
- El idioma declarado es solo ingles; no hay soporte multilingue verificado, y los documentos reales de contratistas pueden contener otros idiomas.
- Entrenado con solo 178 paginas reales y 200 pasos por semilla: muestra pequena y riesgo de sobreajuste al dominio.
- El conjunto de paginas reales de evaluacion no se publica (contienen firmas y nombres), lo que limita la reproducibilidad externa.
- Cero descargas y cero likes en Hugging Face y ausencia de benchmarks estandar: madurez y validacion por terceros muy limitadas.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base, del que dependen los adaptadores.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kvenanzi/payapp-reader-0.8b-rewards
- Modelo base: https://huggingface.co/kvenanzi/payapp-reader-0.8b
- Articulo tecnico del autor: https://withinnoise.dev/blog/posts/payapp-arithmetic-reward/
- Dataset de paginas generadas: https://huggingface.co/datasets/kvenanzi/payapp-generated-pages
