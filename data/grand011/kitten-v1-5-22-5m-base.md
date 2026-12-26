# Grand011/Kitten-V1.5-22.5M-Base

## Resumen
Kitten-V1.5-22.5M-Base es un modelo de lenguaje de 22,52 millones de parametros desarrollado por Grand011, entrenado desde cero sobre 2,27 mil millones de tokens y sin modelos profesor externos. Se trata de la evolucion de Kitten-V1-12M-Base y presenta una arquitectura de transformer con profundidad elastica: un preludio de 2 capas, un nucleo compartido de 4 capas que se itera entre 1 y 12 veces y una coda de 2 capas, lo que permite una profundidad efectiva de entre 8 y 52 capas con un mismo conjunto de pesos.

El modelo incorpora un controlador de bucle continuo (`ContinuousElasticAnchor`), entrenamiento con prediccion Future-Latent JEPA y autodestilacion latente durante el preentrenamiento, y admite decodificacion especulativa propia sin modelo borrador adicional, con hasta 2,80 veces de aceleracion sin perdida de exactitud. Su ventana de contexto es de 512 tokens y esta orientado a tareas en ingles.

Su relevancia radica en que sirve como artefacto de investigacion abierto, con licencia Apache 2.0, para explorar recurrencia latente de alto bucle, profundidad elastica y decodificacion especulativa a escala reducida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con profundidad elastica (2 capas de preludio + 4 capas de nucleo compartido iteradas k veces + 2 capas de coda), Gated-GQA 6Q/2KV, QK-Norm, SwiGLU, RoPE |
| Parametros totales | 22.516.864 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con codigo personalizado, `trust_remote_code`) |

## Arquitectura y entrenamiento
La arquitectura combina un preludio de 2 capas, un nucleo compartido de 4 capas que se aplica de forma recursiva entre 1 y 12 veces (`k in {1, 2, 4, 8, 12}`) y una coda de 2 capas, generando profundidades efectivas de 8, 12, 20, 36 y 52 capas. La dimension del modelo es D=384, con atencion Gated-GQA de 6 cabezas de consulta y 2 de clave/valor, normalizacion QK-Norm, SwiGLU con FF=1280, RoPE con theta=50.000 y vocabulario de 16.384 tokens BPE sensible a digitos. El controlador de bucle `ContinuousElasticAnchor` es una mezcla residual de bajo rango (r=48) con compuerta entre `h_cur` y `h0`, condicionada por embeddings de pasada y por un progreso continuo `[pass_idx / 12, (pass_idx + 1) / target_k]`.

El entrenamiento se realizo sobre 2,27 mil millones de tokens en una TPU v5litepod-1 durante 150 minutos, con una mezcla de cuatro dominios: FineWeb-Edu, Cosmopedia-v2, FineMath-4+ y CodeParrot. Se aplico BPTT truncado en las ultimas 4 pasadas del nucleo para las recurrencias profundas (`k > 4`) por limites de memoria. Durante el preentrenamiento se anadieron un predictor Future-Latent JEPA y autodestilacion latente, ambos descartados en inferencia (sin sobrecoste). La fase de cooldown muestreo `k in {1, 2, 4, 12}`, por lo que `k=8` presenta una perplejidad base elevada (49,91).

## Capacidades
- Generacion de texto autoregresiva en ingles con ventana de contexto de 512 tokens.
- Razonamiento con profundidad ajustable en inferencia: seleccion de `k` entre 1 y 12 bucles para equilibrar coste y calidad.
- Decodificacion especulativa propia (`generate_self_speculative`) sin modelo borrador externo, con coincidencia bit-exacta respecto a `k=4` o `k=12` y aceleracion de hasta 2,80x.
- Modelado de codigo y matematicas (dominios FineMath-4+ y CodeParrot en el entrenamiento).
- Capacidades base de continuacion de texto y evaluacion zero-shot en tareas de sentido comun (PIQA 64,0 %, HellaSwag 36,5 % a `k=4`).
- No se indica soporte de tool calling, agentes, vision, audio ni modo de razonamiento conversacional en esta variante Base (existe una variante Instruct separada).

## Casos de uso
- Investigacion academica sobre recurrencia latente y profundidad elastica: el modelo permite experimentar con `k` variable en un rango de 8 a 52 capas efectivas con un unico conjunto de pesos, util para estudiar trade-offs entre coste computacional y calidad.
- Pruebas de decodificacion especulativa: sirve como banco de pruebas reproducible para validar tecnicas de self-speculative decoding con coincidencia bit-exacta y medir aceleraciones en entornos controlados.
- Prototipado de tecnicas JEPA en lenguaje: al haber sido entrenado con un predictor Future-Latent JEPA, es util para analizar el impacto de objetivos autosupervisados latentes en modelos pequenos.
- Generacion de texto en ingles de dominio acotado: con 512 tokens de contexto y entrenamiento en FineWeb-Edu y SimpleWiki, puede emplearse en tareas didacticas o de resumen breve dentro de ese limite.
- Experimentos de destilacion y ciclo de vida del entrenamiento: el modelo documenta fases de preentrenamiento, cooldown y eliminacion de cabezas auxiliares, lo que facilita reproducir pipelines de investigacion.
- Evaluacion comparativa de modelos micro: el modelo proporciona metricas publicadas (PPL, BPB, zero-shot) que permiten comparar arquitecturas con menos de 25 millones de parametros.

## Benchmarks y rendimiento

### Perplejidad y BPB por profundidad (4 dominios sin fuga)

| Profundidad | Capas efectivas | FineWeb-Edu PPL (BPB) | FineMath BPB | Python Code BPB | SimpleWiki BPB | V2 Avg BPB |
|---|---:|---:|---:|---:|---:|---:|
| k=1 | 8L | 41,04 (1,357) | 1,186 | 0,929 | 1,178 | 1,1574 |
| k=2 | 12L | 39,05 (1,339) | 1,169 | 0,912 | 1,159 | 1,1399 |
| k=4 | 20L | 38,43 (1,333) | 1,163 | 0,905 | 1,154 | 1,1340 |
| k=12 | 52L | 38,42 (1,333) | 1,164 | 0,907 | 1,154 | 1,1346 |

### Zero-shot (n=200)
- `k=1` (8L): 40,10 % promedio.
- `k=4` (20L): 40,80 % promedio (PIQA 64,0 %, HellaSwag 36,5 %).

### Comparacion con Kitten-V1-12M-Base

| Metrica | Kitten-V1-12M-Base | Kitten-V1.5-22.5M-Base |
|---|---:|---:|
| Parametros de inferencia | 11,84M | 22,52M |
| Contexto | 256 | 512 |
| Profundidad elastica maxima | k=4 (20L) | k=12 (52L) |
| Tokens de preentrenamiento | 260M | 2,27B |
| FineWeb-Edu PPL (k=4) | 55,68 | 38,43 |
| V2 Avg BPB (k=4) | 1,3964 | 1,1340 |
| Zero-shot 5-bench avg (k=4) | 38,16 % (n=500) | 40,80 % (n=200) |
| Aceleracion self-spec lossless | 1,60x (k=1->4) | 1,50x (k=1->4) / 2,80x (k=1->12) |

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita en la model card; con 22,52 millones de parametros en float32 los pesos ocupan aproximadamente 90 MB, mas el estado de activaciones para 512 tokens de contexto.
- GPU recomendadas: al tratarse de un modelo micro, cabe en cualquier GPU de consumo moderna (por ejemplo, RTX 3060 o superior) y en CPU; tambien puede ejecutarse en GPU de datacenter (A100, H100) sin apenas aprovechamiento.
- Cabe en GPU de consumo: si, con amplio margen.
- Opciones de despliegue: transformers con `trust_remote_code=True` (metodo documentado); otros runners como vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion disponible y requeririan codigo personalizado.
- Latencia y throughput: no se publican cifras absolutas; como referencia relativa, la decodificacion especulativa autopropia reporta hasta 2,80x de aceleracion respecto a la generacion greedy con `k=12`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Kitten-V1.5-22.5M-Base | 22,52M | 512 | Transformer con profundidad elastica | Apache 2.0 | Hugging Face |
| Kitten-V1-12M-Base | 11,84M | 256 | Transformer con profundidad elastica | Apache 2.0 | Hugging Face |
| Kitten-V1.5-22.5M-Instruct | 22,52M (misma base) | 512 | Variante instruct con etiquetas think | Apache 2.0 | Hugging Face |
| Otras alternativas de menos de 50M | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Conocimiento factual muy limitado: el propio autor advierte que con 22,52M de parametros y 512 tokens de contexto el modelo no es una base de conocimiento general.
- Riesgo de alucinacion alto en consultas factuales, coherente con su escala y su entrenamiento.
- Solo ingles: el entrenamiento y la evaluacion se centran en `en`.
- Contexto corto (512 tokens), lo que restringe tareas de documentos largos o conversaciones multi-turno extensas.
- `k=8` presenta perplejidad elevada (49,91) en la variante Base porque la fase de cooldown no lo muestreo; se indica que se restaura en la variante Instruct.
- Requiere `trust_remote_code=True` y codigo personalizado, lo que implica revisar el codigo antes de desplegarlo en produccion.
- No se documentan sesgos especificos ni datos de evaluacion de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero conviene citar la autoria y revisar los terminos de los datasets de entrenamiento para usos derivados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Grand011/Kitten-V1.5-22.5M-Base
- Variante Instruct: https://huggingface.co/Grand011/Kitten-V1.5-22.5M-Instruct
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Grand011/Kitten-V1.5-22.5M-Demo
- Modelo predecesor: https://huggingface.co/Grand011/Kitten-V1-12M-Base
