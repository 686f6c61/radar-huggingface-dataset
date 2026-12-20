# david-thrower/HelixLM-tiny-5.0Mt-full-20261219-br83

## Resumen

HelixLM-tiny-5.0Mt-full-20261219-br83 es un modelo de generacion de texto de escala muy reducida (aproximadamente 17,9 millones de parametros segun los metadatos del Hub) publicado por el usuario david-thrower bajo el identificador de libreria `transformers`. Se trata de un modelo de la familia HelixLM, que segun la model card utiliza una arquitectura denominada "Pico Scale HelixLM con cache hot-cold", un diseno propietario que requiere `custom_code` para cargarse. El modelo esta orientado a generacion de texto en ingles y se distribuye en formato `safetensors` con un tamano de repositorio de aproximadamente 0,1 GB.

El modelo se ha entrenado sobre un dataset propio (`david-thrower/HelixLM-tiny-5.0Mt-9125pt-715it-20260427`) combinado con corpus publicos como `HuggingFaceFW/fineweb-edu` y `open-web-math/open-web-math`, lo que sugiere un enfoque mixto de texto educativo general y contenido matematico. La metrica declarada en la model card es la perplejidad.

Su relevancia es limitada en terminos absolutos: se trata de un experimento de escala "tiny" con cero descargas y cero likes en el momento de la consulta, sin licencia declarada y sin resultados de benchmarks publicados. Es relevante principalmente como pieza de investigacion sobre arquitecturas alternativas (Helix con cache hot-cold) y como ejemplo de modelo minimo entrenable en hardware de consumo, no como candidato para despliegues en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HelixLM ("Pico Scale HelixLM with hot-cold cache"), requiere `custom_code` |
| Parametros totales | 17.896.972 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card describe el modelo como "Pico Scale HelixLM with hot-cold cache". La etiqueta `helix` y la inclusion de `custom_code` en los tags indican que la arquitectura no es un transformer estandar de `transformers`, sino una implementacion personalizada que requiere cargar codigo remoto para instanciar el modelo. El termino "hot-cold cache" sugiere un mecanismo de cache de atencion o de estados con dos niveles (uno rapido y otro lento), aunque no se proporcionan detalles tecnicos sobre su funcionamiento, numero de capas, dimensiones de atencion ni mecanismo exacto.

El entrenamiento se realizo sobre el dataset propio `HelixLM-tiny-5.0Mt-9125pt-715it-20260427` (el nombre sugiere aproximadamente 5,0 millones de tokens o pasos, 9125 puntos y 715 iteraciones, aunque la interpretacion exacta no esta documentada) combinado con `HuggingFaceFW/fineweb-edu` y `open-web-math/open-web-math`. No se indica el numero total de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF, DPO o instruction tuning. La unica metrica declarada es la perplejidad, sin valor numerico publicado.

## Capacidades

- Generacion de texto autoregresiva en ingles (pipeline `text-generation`).
- Entrenamiento sobre corpus educativo y matematico (`fineweb-edu`, `open-web-math`), lo que sugiere cierta exposicion a contenido cientifico y matematico, aunque sin datos de rendimiento que lo confirmen.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Experimentacion con arquitecturas alternativas: el modelo sirve para estudiar el comportamiento de la arquitectura Helix con cache hot-cold en un regimen de escala minima, comparando su perplejidad y su dinamica de atencion frente a transformers estandar del mismo tamano.
- Pruebas de integracion de `custom_code` en `transformers`: util para validar pipelines de carga de modelos con codigo remoto (`trust_remote_code=True`) en entornos de investigacion.
- Prototipado de generacion de texto en ingles en hardware muy limitado: con ~17,9 M de parametros, el modelo cabe en CPU y en GPUs de gama baja, lo que permite iterar rapidamente en pipelines de generacion basica.
- Educacion y demostraciones: ejemplo didactico de como se estructura un modelo de lenguaje minimo entrenado sobre fineweb-edu y open-web-math, util en cursos de NLP.
- Baseline para ablations: punto de partida de bajo coste para comparar tecnicas de tokenizacion, cache o entrenamiento antes de escalar a modelos mayores.
- Evaluacion de perplejidad en dominios matematicos: dado el uso de `open-web-math`, puede emplearse como referencia preliminar de perplejidad en texto matematico en ingles, siempre que se valide su calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo declara la metrica `perplexity` sin valor numerico.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (17,9 M de parametros en fp32 ocupan ~72 MB de pesos); en fp16/bf16 ~36 MB. El cuello de botella sera el contexto y el codigo custom, no los pesos.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090, etc.) o incluso CPU; no requiere A100 ni H100.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, y en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la via natural; no se confirma soporte en vLLM, llama.cpp, Ollama ni TGI, y la naturaleza `custom_code` de la arquitectura hace improbable el soporte directo en motores de inferencia estandar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| HelixLM-tiny-5.0Mt-full-20261219-br83 | 17,9 M | no disponible | no disponible | Hugging Face (0 descargas) |
| GPT-2 small | 124 M | 1024 | MIT | Hugging Face |
| SmolLM-135M | 135 M | 2048 | Apache 2.0 | Hugging Face |
| TinyStories-33M | 33 M | 512 | MIT | Hugging Face |

La comparativa es aproximada: no hay datos de rendimiento publicados para HelixLM-tiny que permitan contrastar perplejidad o calidad de generacion frente a estos modelos. GPT-2 small y SmolLM-135M son transformers estandar con soporte amplio en motores de inferencia; TinyStories-33M es un modelo minimo orientado a texto narrativo simple. HelixLM-tiny se situa por debajo de todos ellos en numero de parametros y carece de licencia y benchmarks declarados.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial permitido; hay que contactar con el autor antes de cualquier despliegue.
- Riesgo de alucinacion alto: con ~17,9 M de parametros y entrenamiento limitado, la coherencia y la factualidad seran muy bajas.
- Solo ingles: no hay soporte multilingue declarado.
- Longitud de contexto desconocida: no se especifica ventana de contexto, lo que impide planificar casos de uso con contexto largo.
- Requiere `custom_code` y `trust_remote_code=True`: implica ejecutar codigo remoto del autor, con el riesgo de seguridad asociado; conviene auditar el codigo antes de cargarlo.
- Sin benchmarks ni evaluaciones publicadas: no hay evidencia cuantitativa de calidad mas alla de la perplejidad declarada sin valor.
- Cero descargas y cero likes en el Hub: modelo sin validacion comunitaria, lo que aumenta el riesgo de problemas de reproducibilidad o de mantenimiento.
- No apto para produccion: por tamano, falta de licencia, ausencia de evaluaciones y dependencia de codigo custom, debe tratarse como un experimento de investigacion.

## Enlaces

- Hugging Face: https://huggingface.co/david-thrower/HelixLM-tiny-5.0Mt-full-20261219-br83
- Dataset de entrenamiento: https://huggingface.co/datasets/david-thrower/HelixLM-tiny-5.0Mt-9125pt-715it-20260427
- FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- OpenWebMath: https://huggingface.co/datasets/open-web-math/open-web-math
