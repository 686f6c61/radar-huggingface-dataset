# gal-run/gal-sweeper

## Resumen

GAL Sweeper es un experimento de busqueda de arquitecturas (architecture search) publicado por el usuario gal-run en Hugging Face, basado en el protocolo `autoresearch` de Andrej Karpathy y adaptado a una GPU de consumo RTX 2060 con 6 GB de VRAM. No se trata de un modelo entrenado con pesos publicados, sino de un repositorio que documenta una configuracion de entrenamiento y un bucle de experimentacion automatizado orientado a identificar recetas de entrenamiento utiles para un modelo de codigo denominado Swift.

El repositorio describe un bucle en el que un agente propone cambios en `train.py`, ejecuta experimentos de 5 minutos, conserva la modificacion si mejora la metrica `val_bpb` (bits per byte de validacion) y la revierte en caso contrario. El script `prepare.py` permanece congelado y define el data loader, el tokenizer, el presupuesto temporal y la funcion `evaluate_bpb`. La arquitectura subyacente es del tipo nanoGPT, es decir, un transformer decoder-only de pequeno tamano con 6 capas y una dimension de embedding de 192.

Es relevante por su caracter metodologico: ilustra como adaptar un protocolo de investigacion autonoma disenado para H100 a hardware muy limitado, documentando explicitamente los cambios de constantes y las decisiones de compromiso. Sin embargo, el propio autor advierte que el repositorio no contiene pesos, ni un entorno de entrenamiento ejecutable, ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo nanoGPT |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (`MAX_SEQ_LEN` en la configuracion adaptada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repositorio no contiene pesos) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de estilo nanoGPT con 6 capas (`n_layer`) y dimension de embedding de 192 (`n_embd`), escalada desde la configuracion de referencia para H100 que emplea 12 capas y 768 dimensiones. El tamano de batch por dispositivo se reduce de 128 a 4 y la longitud maxima de secuencia de 2048 a 512, ambos ajustes motivados por los 6 GB de VRAM de la RTX 2060. La ruta de atencion no usa FlashAttention-3, que requiere arquitectura Hopper (compute capability 9.0), sino `F.scaled_dot_product_attention` como fallback correcto para Turing.

El entrenamiento se organiza en torno a un bucle de busqueda de arquitecturas: un agente modifica `train.py`, lanza un experimento con presupuesto fijo de 5 minutos, evalua `val_bpb` y decide si conserva o revierte el cambio. El script `prepare.py` esta congelado y controla el data loader, el tokenizer, el presupuesto temporal y la metrica. La constante de FLOPs pico en BF16 se midio experimentalmente en 4.5e12 para la RTX 2060, frente a los 989.5e12 asumidos para la H100. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor senala que la transferibilidad de las recetas encontradas a un modelo de mayor tamano queda como pregunta abierta.

## Capacidades

- No se documentan capacidades de inferencia: el repositorio no contiene pesos ni artefactos ejecutables.
- El proposito declarado es la busqueda de hiperparametros y recetas de entrenamiento para el modelo Swift, no la generacion de texto.
- No hay soporte documentado de tool calling ni function calling.
- No hay soporte documentado de agentes ni razonamiento multi-paso en inferencia; el unico agente descrito opera sobre el bucle de entrenamiento.
- No se declaran capacidades multilingues.
- No se declaran modos especiales (thinking, vision, audio).

## Casos de uso

- Experimentacion con busqueda automatizada de arquitecturas: el bucle agente-metrica-revert sirve como plantilla para disenar sistemas de optimizacion de hiperparametros con presupuesto fijo, replicable en otros dominios.
- Adaptacion de protocolos de investigacion a hardware de consumo: la tabla de constantes documenta como trasladar una configuracion pensada para H100 a una RTX 2060 de 6 GB, util para laboratorios con recursos limitados.
- Docencia y formacion en entrenamiento de transformers: la configuracion nanoGPT de 6 capas y 192 dimensiones es lo bastante pequena para ejecutarse en portatiles con GPU modesta y explicar el ciclo completo de entrenamiento.
- Prototipado de recetas antes de escalar: permite probar combinaciones de learning rate, schedule y regularizacion en minutos y filtrar las prometedoras antes de invertir en runs largos.
- Reproducibilidad metodologica: el congelado de `prepare.py` y la metrica unica `val_bpb` ofrecen un marco controlado para comparar cambios de `train.py` sin contaminacion entre experimentos.
- Referencia para ingenieria de agentes de investigacion: el diseno de un agente que propone, ejecuta y revierte cambios de codigo constituye un ejemplo concreto de autonomia acotada con criterio de aceptacion objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el repositorio no contiene resultados de benchmarks, pesos del modelo ni un entorno de entrenamiento ejecutable.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no existir pesos publicados.
- VRAM estimada para entrenamiento: 6 GB, segun la configuracion documentada para RTX 2060.
- GPU recomendadas: RTX 2060 de 6 GB como minimo documentado; la configuracion de referencia asume H100 para el protocolo original.
- Cabe en GPU de consumo: si, la configuracion esta disenada especificamente para una RTX 2060.
- Opciones de despliegue: no disponible; el repositorio no incluye artefactos desplegables.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Pesos publicados |
|---|---|---|---|---|
| GAL Sweeper | no disponible | 512 | Apache 2.0 | no |
| nanoGPT (Karpathy) | configurable (referencia ~124M) | configurable (referencia 1024) | MIT | si |
| autoresearch (Karpathy) | no aplica (protocolo) | no aplica | no disponible | no aplica |

La comparacion con nanoGPT es la mas directa por compartir arquitectura y filosofia de simplicidad, aunque GAL Sweeper no publica pesos. Frente al protocolo `autoresearch` original, GAL Sweeper documenta una adaptacion concreta a hardware Turing con ajustes de constantes medidos.

## Limitaciones y advertencias

- El repositorio no contiene pesos del modelo, entorno de entrenamiento ejecutable ni resultados de benchmarks, por lo que no es utilizable para inferencia.
- La configuracion de hardware describe una unica GPU (RTX 2060, 6 GB) y no se ha validado en otras.
- La transferibilidad de las recetas encontradas a modelos de mayor tamano es una pregunta abierta segun el propio autor.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones linguisticas porque no hay modelo desplegable que evaluar.
- La licencia Apache 2.0 permite uso comercial del contenido del repositorio, pero al no haber pesos ni codigo de entrenamiento ejecutable, el alcance practico de esa licencia es limitado.
- El campo de idiomas aparece como no disponible y no se declara cobertura multilingue.
- La fecha de creacion del repositorio (2026-12-14) y el conteo de descargas y likes (0) indican que se trata de un artefacto reciente y sin validacion externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gal-run/gal-sweeper
- Protocolo autoresearch de Karpathy: https://github.com/karpathy/autoresearch
