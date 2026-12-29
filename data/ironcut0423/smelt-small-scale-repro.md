# Ironcut0423/smelt-small-scale-repro

## Resumen

SMELT small-scale reproduction es un paquete de reproduccion a pequena escala del articulo "SMELT: Scaling Laws for Compute-Matched MoE Looped Transformers" (arXiv 2609.01343), publicado por el usuario Ironcut0423 en Hugging Face. No se trata de un modelo entrenado y listo para usar, sino de una implementacion desde cero del recipe del articulo: un Transformer decoder-only con MoE disperso (top-8) en cada FFN, atencion GQA y RMSNorm, en el que el 50% central de las capas se repite r=2 veces con pesos compartidos.

El objetivo del repositorio es reproducir a escala reducida el estudio de emparejamiento del articulo: comparar un modelo con capas repetidas (looped) frente a un baseline denso igualando simultaneamente FLOPs por token, parametros no-embedding y cache KV. El autor indica explicitamente que el paquete esta escrito pero no ejecutado. Los datos de entrenamiento propuestos son FineWeb-Edu, en lugar del corpus interno del articulo.

Su relevancia actual es metodologica: los autores originales no publicaron codigo, pesos ni datos, y este paquete reconstruye el recipe a partir del texto del articulo y del repositorio publico epfml/looped-moe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con MoE disperso top-8 en cada FFN, atencion GQA, RMSNorm, RoPE y bucle de capas con pesos compartidos (r=2 sobre el 50% central) |
| Parametros totales | No disponible (configuraciones propuestas de 100M y una pareja "tiny" escalada; sin pesos publicados) |
| Parametros activos | No disponible (el articulo no empareja parametros activos ni profundidad ejecutada) |
| Longitud de contexto | 4096 tokens (contextos empaquetados con mascaras de atencion a nivel de segmento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (no se publican pesos; el repo contiene codigo Python de entrenamiento) |

## Arquitectura y entrenamiento

La arquitectura es un Transformer solo decoder donde cada FFN es un MoE disperso con enrutado top-8, atencion GQA y RMSNorm. El 50% central de las capas se repite r=2 veces con pesos compartidos entre visitas, y cada actualizacion residual dentro del tramo repetido se escala por 1/r (segun Wang et al. 2026, arXiv 2606.18524). Con L=10, las capas repetidas son de la 3 a la 7 (indexadas desde 1), segun el Apendice A. El modelo looped se empareja con un baseline denso en tres presupuestos a la vez: FLOPs de entrenamiento por token (reduciendo H), parametros no-embedding totales (anadiendo expertos) y cache KV (por geometria de cabezas), cada uno dentro del 4% en el articulo.

El entrenamiento usa AdamW con schedule warmup-stable-decay; las ramas de decaimiento coseno se bifurcan de instantaneas de la fase estable, cada una con tokens frescos, lo que permite multiples horizontes de tokens por ejecucion. El corpus interno del articulo se sustituye por HuggingFaceFW/fineweb-edu. Los scripts incluyen calculadores de FLOPs, parametros y cache KV, la busqueda de emparejamiento de la Seccion 3.2, el loop WSD con branching de decaimiento coseno, y un ajuste de la ley de escalado `L = E + A(1-S)^b/F^a + K/D^c` con perdida Huber (delta=1e-3) y L-BFGS-B. La configuracion propuesta incluye la celda de 100M del articulo (baseline H=672, E en {64, 192, 336}; SMELT H=576, E en {96, 288, 504}) y una pareja "tiny" adicional.

## Capacidades

- Generacion de texto autoregresiva (arquitectura decoder-only, contexto de 4096 tokens).
- Enrutado MoE top-8 con perdidas auxiliares y z-loss.
- Repeticion de capas con pesos compartidos y escalado residual 1/r en el tramo repetido.
- Sondas integradas para las afirmaciones mecanisticas de la Seccion 6 del articulo: solapamiento de expertos entre visitas, ratio de normas de actualizacion residual (visita 2 / visita 1) y masa de atencion en el token 0 (token sink).
- Soporte de tool calling, agentes, capacidades multilingues o modos especiales: no disponible (no es un modelo de proposito general, es codigo de reproduccion).

## Casos de uso

- Reproduccion de leyes de escalado: ejecutar el par baseline/SMELT con semilla comun para obtener pares de perdida por token comparables y alimentar el ajuste de la ecuacion 2 (`scripts/fit_scaling.py`) con varios horizontes de tokens.
- Estudio de emparejamiento por presupuesto: usar `smelt/matching.py` para resolver la geometria (H, expertos, intermedios) que iguala FLOPs, parametros y cache KV al 4% alrededor de un baseline denso.
- Investigacion de mecanismos en MoE looped: las sondas del modelo miden solapamiento de expertos entre visitas y ratio de actualizacion residual, utiles para testear la afirmacion de que el rango central se beneficia de repetirse.
- Ablacion de span y numero de bucles: barrido de span {33, 67, 100%} y conteo de repeticiones re-emparejando cada punto, para contrastar la afirmacion de la Tabla 3.3 (span 50% frente a span 100%).
- Docencia y prototipado en entornos academicos: el codigo desde cero con configuraciones generadas por script permite ensenar MoE, GQA y schedules WSD sin depender de frameworks propietarios.
- Provision de costes en investigacion pequena: las estimaciones del autor (pareja tiny de ~0.2B tokens en 15-20 GPU-horas; pareja 100M de 3-4x; barrido completo de 40-50 USD; ajuste a dos escalas de 90-100 USD) sirven para planificar presupuestos de reproduccion en una sola a10g-small.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que el paquete esta escrito pero no ejecutado y que no se ejecuto ni siquiera una prueba de humo. Los unicos numeros del articulo citados en la model card son de validacion de la Tabla 3.3 (200M, S≈85%): 1.9257 con span 50% frente a 1.9322 con span 100%, y el ejemplo de emparejamiento (200M, S≈95%: H 1280→1056, expertos 192→288).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no hay pesos publicados; el modelo de 100M requeriria en teoria ~400 MB en fp32 y ~1 GB con cache KV a 4096 tokens, pero no es un dato confirmado en la informacion).
- GPU recomendadas para entrenamiento: a10g-small (el autor estima 1 USD/hora al redactar la card).
- Cabe en consumer GPU: no confirmado; si la configuracion tiny mantiene el orden de 100M de parametros, podria entrenarse en RTX 4090 de 24 GB, pero la informacion no lo verifica.
- Opciones de despliegue: el repo entrega scripts de entrenamiento propio (`smelt/train.py`) con logging trackio y push a Hub; no incluye integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Costes de entrenamiento citados: pareja tiny de ~0.2B tokens, 15-20 GPU-horas (15-20 USD); pareja 100M, 3-4x; barrido de ablacion completo (span x numero de bucles), 40-50 USD; ajuste mini de ley de escalado a dos escalas, 90-100 USD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SMELT small-scale reproduction | Configs de 100M y "tiny" (sin pesos) | 4096 tokens | Sin evaluar; reproduce la Tabla 3.3 del articulo | No disponible | Codigo en HF, sin pesos |
| SMELT original (arXiv 2609.01343) | Celdas de 100M a 200M | No disponible en la informacion | Tabla 3.3: val 1.9257 (span 50) frente a 1.9322 (span 100), 200M S≈85% | No disponible | Sin codigo, sin pesos, sin datos |
| epfml/looped-moe | No disponible en la informacion | No disponible | No disponible | No disponible | Repositorio publico de referencia |
| Baseline denso emparejado del paquete | H=672, E en {64, 192, 336} | 4096 tokens | Sin evaluar | No disponible | Generado localmente |

## Limitaciones y advertencias

- Estado no verificado: el autor afirma que "nada aqui se ha ejecutado"; los scripts deben tratarse como no verificados en tiempo de ejecucion hasta que el usuario los pruebe.
- No es un modelo de proposito general: no hay pesos, no hay pipeline declarado, no hay licencia y no hay idiomas declarados; no debe usarse como el modelo base de una aplicacion.
- Divergencias esperadas: el corpus interno del articulo se sustituye por FineWeb-Edu, y el ancho FFN de los expertos (no publicado) se resuelve numericamente para igualar la columna de parametros totales; los resultados numericos no seran identicos.
- Riesgo de alucinacion: no aplica en el sentido habitual al no haber un modelo entrenado publicado, pero el codigo puede producir configuraciones o metricas erroneas si la reconstruccion del recipe difiere del original.
- Afirmaciones del articulo: las sondas mecanisticas y el barrido de span dependen de que la suposicion de emparejamiento al 4% se sostenga a escala reducida; la card advierte de riesgo de divergencia en las ultimas capas del tramo repetido.
- Restricciones de licencia: la licencia no esta declarada, por lo que no puede asumirse uso comercial sobre este paquete ni sobre FineWeb-Edu sin verificar sus terminos.
- Dependencias propietarias: el autor advierte que los scripts de entrenamiento y el emparejamiento dependen de bibliotecas concretas (torch, datasets, transformers, scipy, trackio, huggingface_hub) instaladas a mano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ironcut0423/smelt-small-scale-repro
- Articulo principal (SMELT): https://arxiv.org/abs/2609.01343
- Repositorio de referencia (looped MoE): https://github.com/epfml/looped-moe
- Articulo de escalado residual 1/r: https://arxiv.org/abs/2606.18524
- Otros articulos etiquetados: arxiv.org/abs/2610.01153, arxiv.org/abs/2611.34821, arxiv.org/abs/2611.34276
- Dataset de entrenamiento propuesto: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
