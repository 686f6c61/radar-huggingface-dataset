# k0bek/tinystories-moe-39m

## Resumen

`k0bek/tinystories-moe-39m` es un modelo de lenguaje de tipo mixture-of-experts (MoE) entrenado desde cero por el autor k0bek sobre el corpus TinyStories (`roneneldan/TinyStories`), con 98M tokens y en idioma ingles. El modelo principal, denominado `moe-top2`, tiene 38,8M de parametros totales y activa 12,9M por token mediante enrutamiento top-2 sobre 8 expertos por capa.

Mas que un modelo listo para produccion, el repositorio es un estudio de ablacion controlado: siete variantes con identica profundidad (8 capas), anchura (256), atencion, orden de datos y semilla, que difieren solo en como se organiza el feed-forward de cada capa (denso, denso ancho, top-1, top-2, top-4, sin balanceo y balanceo duro). El objetivo es medir si el enrutamiento MoE compensa su coste de memoria frente a un denso con los mismos FLOPs por token, y como el coeficiente de balanceo afecta a la especializacion de los expertos.

Su relevancia es interpretativa y metodologica: publica curvas de perdida, entropia de carga, expertos muertos, especializacion por clase de token y un analisis de la relacion entre top-k, parametros activos y calidad. Es un recurso util para investigadores que disen an arquitecturas MoE a pequena escala, no una herramienta de inferencia general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 8 capas, anchura 256, con feed-forward MoE de 8 expertos (variante principal top-2) |
| Parametros totales | 38,8M (variantes MoE); 8,5M (dense) y 12,8M (dense-wide) |
| Parametros activos | 12,9M por token en `moe-top2`; 8,5M en `moe-top1`; 21,5M en `moe-top4` |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado en bf16) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | no disponible (el tamano del repo figura como 0.0 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder de 8 capas y anchura 256, entrenado en CUDA en precision bf16 sobre 98M tokens de TinyStories, en el mismo orden y con la misma semilla para las siete variantes. La unica variable experimental es la organizacion del feed-forward por capa: denso (8,5M parametros), denso ancho (12,8M), y cinco configuraciones MoE de 8 expertos con 38,8M parametros totales y distinto top-k y coeficiente de balanceo (`alpha`).

El enrutamiento es top-k sobre 8 expertos, con una perdida auxiliar de balanceo de carga controlada por `alpha`. En la variante `moe-top2` (alpha 0,01) la entropia de carga normalizada es 0,990, sin expertos muertos y con el experto mas cargado a 1,52 veces su cuota justa. Sin termino de balanceo (`moe-nobal`, alpha 0) la entropia cae a 0,643, aparecen 25 expertos muertos y el experto mas cargado recibe 3,96 veces su cuota. Con balanceo duro (alpha 0,1) la entropia es 1,000 y el rango de carga va de 0,91x a 1,09x.

El analisis de especializacion clasifica cada token de validacion (palabra, continuacion de palabra, token capitalizado, puntuacion, digito) y mide cuanto se desvia su distribucion de expertos respecto a la carga de la capa. La especializacion media es 0,188 sin balanceo, 0,353 con alpha 0,01 y 0,370 con alpha 0,1; por capa oscila entre 0,248 (capa 3) y 0,417 (capa 0). El autor senala que la comparacion justa de coste computacional es frente a `dense-wide` para top-2, y frente a `dense` para top-1.

## Capacidades

- Generacion de texto en ingles a nivel de cuento infantil, limitada al dominio de TinyStories.
- Razonamiento y codigo: no disponible; el entrenamiento no cubre esos dominios.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidad especial: modo de analisis de enrutamiento, con artefactos de especializacion por clase de token, carga por experto y por capa (`routing.json` mencionado en la model card).

## Casos de uso

- Investigacion sobre arquitecturas MoE a pequena escala: el modelo sirve como banco de pruebas reproducible para medir el efecto de top-k, `alpha` y anchura de expertos con coste de entrenamiento bajo (98M tokens).
- Estudio de colapso de enrutadores: la variante `moe-nobal` documenta el bucle de retroalimentacion que lleva a expertos muertos, util para disenar perdidas auxiliares en modelos mayores.
- Analisis de especializacion por clase de token: los datos de `class_expert` y `specialisation` permiten estudiar si los expertos aprenden categorias linguisticas (palabras, puntuacion, mayusculas) o solo ruido de carga.
- Validacion de tecnicas de balanceo de carga: comparar `alpha` 0, 0,01 y 0,1 con curvas de entropia y perdida de validacion como referencia metodologica.
- Docencia y divulgacion: ejemplo ejecutable de MoE desde cero con codigo y metricas abiertas, adecuado para explicar enrutamiento disperso con numeros concretos.
- Generacion de texto sintetico de dominio restringido en ingles: util como baseline de juguete para tareas de cuentos cortos, siempre que se acepte la calidad limitada de un modelo de 38,8M parametros.

## Benchmarks y rendimiento

Resultados de perdida de validacion y perplejidad publicados por el autor (98M tokens de TinyStories, misma semilla):

| Variante | Enrutamiento | alpha | Parametros | Activos/token | Val loss | PPL | Balance | Muertos | tok/s entrenamiento |
|---|---|---|---|---|---|---|---|---|---|
| dense | - | - | 8,5M | 8,5M | 1,7189 | 5,58 | - | - | 132.915 |
| dense-wide | - | - | 12,8M | 12,8M | 1,6676 | 5,30 | - | - | 116.320 |
| moe-top1 | 8e top-1 | 0,01 | 38,8M | 8,5M | 1,7800 | 5,93 | 1,000 | 0 | 92.758 |
| moe-top2 | 8e top-2 | 0,01 | 38,8M | 12,9M | 1,6332 | 5,12 | 0,990 | 0 | 78.382 |
| moe-top4 | 8e top-4 | 0,01 | 38,8M | 21,5M | 1,6148 | 5,03 | 0,995 | 0 | 59.750 |
| moe-nobal | 8e top-2 | 0 | 38,8M | 12,9M | 1,6510 | 5,21 | 0,643 | 25 | 81.856 |
| moe-hardbal | 8e top-2 | 0,1 | 38,8M | 12,9M | 1,6343 | 5,13 | 1,000 | 0 | 78.412 |

Comparacion a igualdad de FLOPs por token:

| Enrutado | Denso equivalente en FLOPs | Loss enrutado | Loss denso | Ganancia | Parametros retenidos |
|---|---|---|---|---|---|
| moe-top1 | dense | 1,7800 | 1,7189 | -0,0611 | 4,6x |
| moe-top2 | dense-wide | 1,6332 | 1,6676 | +0,0343 | 3,0x |
| moe-nobal | dense-wide | 1,6510 | 1,6676 | +0,0166 | 3,0x |
| moe-hardbal | dense-wide | 1,6343 | 1,6676 | +0,0333 | 3,0x |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 38,8M parametros totales en bf16 el peso ocupa del orden de 78 MB, pero el repositorio figura con 0.0 GB y no se publican pesos ni formato.
- GPU recomendadas: no disponible; el entrenamiento se realizo en CUDA en bf16 sin especificar modelo de GPU.
- Cabe en GPU consumer: previsiblemente si por tamano, aunque no hay confirmacion ni pesos publicados.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible.
- Latencia y throughput: solo se publican cifras de entrenamiento (78.382 tok/s para `moe-top2`, 132.915 tok/s para `dense`); no hay datos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| k0bek/tinystories-moe-39m (moe-top2) | 38,8M totales / 12,9M activos | no disponible | val loss 1,6332, PPL 5,12 en TinyStories | MIT | Repositorio HF sin pesos confirmados |
| k0bek dense-wide (misma ablacion) | 12,8M | no disponible | val loss 1,6676, PPL 5,30 | MIT | Misma ablacion |
| k0bek dense (misma ablacion) | 8,5M | no disponible | val loss 1,7189, PPL 5,58 | MIT | Misma ablacion |
| Otros modelos TinyStories de ~30-40M | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa relevante es interna a la propia ablacion: `moe-top2` supera a `dense-wide` en 0,0343 de perdida reteniendo 3,0x los parametros, mientras `moe-top1` pierde 0,0611 frente a `dense` reteniendo 4,6x.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado solo con TinyStories, produce cuentos infantiles en ingles; no es fiable para codigo, matematicas, dialogo general ni conocimiento factual.
- Solo ingles; no hay soporte multilingue.
- Longitud de contexto no documentada; no debe asumirse una ventana larga.
- Riesgo de alucinacion alto fuera de su dominio de entrenamiento, dado el tamano (38,8M totales, 12,9M activos) y los 98M tokens vistos.
- El enrutamiento top-1 no compensa el coste de memoria en esta escala; disenar MoE con un solo experto activo por token es una mala eleccion segun los datos del autor.
- Sin termino de balanceo (`alpha` 0) el enrutador colapsa: 25 expertos muertos y entropia de carga 0,643.
- El repositorio figura con 0.0 GB y no se confirma la publicacion de pesos; verificar disponibilidad antes de planificar cualquier uso.
- Licencia MIT permite uso comercial, pero la ausencia de pesos y de evaluaciones estandar limita su aplicabilidad en produccion.
- Las cifras de rendimiento son de un unico entrenamiento con una sola semilla; no hay intervalos de confianza ni replicas.

## Enlaces

- Hugging Face: https://huggingface.co/k0bek/tinystories-moe-39m
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Paper de TinyStories (referencia del dataset): no disponible en la busqueda web
- Repositorio de codigo: no disponible en la busqueda web
