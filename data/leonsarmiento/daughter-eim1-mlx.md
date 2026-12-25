# leonsarmiento/daughter-eim1-mlx

## Resumen

`leonsarmiento/daughter-eim1-mlx` es un port a MLX (Apple Silicon) del modelo "Daughter" (EIM1), un modelo de caracteres muy pequeno para poesia en chino descrito en el informe de OpenAI *Surprising agent behavior in EIM1*. Los pesos fueron entrenados por los agentes de IA del informe y publicados originalmente por Sauers como port de referencia en PyTorch, desempacando los pesos sin cambios del HTML del sampler publico de OpenAI. Este repositorio mantiene los pesos byte-identicos al upstream y solo reescribe el codigo de inferencia en MLX en float32, sin cuantizar.

El modelo tiene 638.976 parametros (2,56 MB en float32), un vocabulario de 384 caracteres, contexto de 128 caracteres, 2 capas con 2 cabezas de atencion y 128 neuronas ReLU cada una. No es un LM utilizable en el sentido convencional: es un artefacto de interpretabilidad cuyo proposito es estudiar el comportamiento de los agentes que lo entrenaron. La generacion es determinista bajo decodificacion greedy y verificada contra la referencia en PyTorch con un error maximo de 4,77e-06 en log-probabilidades.

Es relevante porque ofrece una implementacion limpia en MLX de una arquitectura no estandar (atencion con claves desplazadas, sesgo posicional aprendido y cabeza de copia/pointer), y porque el propio autor documenta por que cuantizar no tiene sentido a esta escala y por que `mlx_lm`/`mlx_vlm` no pueden ejecutarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer no estandar: 2 capas, 2 cabezas de atencion, 128 neuronas ReLU, ancho 128; embeddings fundidos en load-time; atencion con claves desplazadas; sesgo posicional aprendido; cabeza de copia/pointer |
| Parametros totales | 638.976 (float32, 2,56 MB); el sampler de OpenAI cuenta 491.520 como entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 caracteres |
| Tipos de cuantizacion | Ninguna; float32 verbatim (ver justificacion en la arquitectura) |
| Idiomas soportados | Chino (poesia en caracteres), segun los tags y la descripcion del modelo |
| Licencia | Other (`no-license-stated-upstream`) |
| Formato de pesos | safetensors (MLX), con `config.json`; PyTorch de referencia incluido |

## Arquitectura y entrenamiento

La arquitectura no es un transformer convencional. Los embeddings se calculan en tiempo de carga como `embed = (input.word + input.meaning @ descriptors).T`, y lo mismo para `unembed`, de modo que no existe un tensor de embedding unico en disco. La atencion usa claves desplazadas: la primera mitad de cada vector de clave proviene del caracter anterior (cero en la posicion 0) y la segunda del actual. En lugar de RoPE se emplea un sesgo posicional aprendido mediante matrices completas `[T, T]` (`position.0`, `position.1`, `position.2`, donde el indice 2 pertenece a la cabeza pointer). La salida combina logits de vocabulario y una puntuacion de copia sobre el contexto en una unica softmax, y la masa copiada se redistribuye sobre los caracteres presentes en la ventana. `rms_norm` aplica epsilon dentro de la raiz (`x / sqrt(mean(x²) + 1e-6)`) sin el offset +1,0 que usa MLX. La implementacion de referencia corre en float64.

El entrenamiento lo realizaron los agentes de IA descritos en el informe de OpenAI, no un equipo humano. No se reporta la composicion del dataset, el numero de tokens ni si hubo RLHF/DPO. Los pesos se desempacaron sin modificaciones del HTML del sampler publico de OpenAI. La unica innovacion tecnica documentada en el port es la fidelidad numerica: la verificacion contra PyTorch f32 da un error maximo absoluto de 4,77e-06 en log-probabilidades (3,88e-06 contra torch-f64) sobre 388.608 posiciones comparadas en 13 secuencias con T de 1 a 128; 25/25 checks pasan, incluidos rollout greedy identico en 4 prompts x 60 pasos y concordancia exacta de mascaras `-inf`.

## Capacidades

- Generacion de poesia en caracteres chinos mediante sampling autoregresivo con temperatura configurable (0,85 en los ejemplos).
- Decodificacion greedy reproducible; el sampling con semilla no coincide con PyTorch porque MLX no tiene equivalente a `torch.Generator`.
- Cabeza de copia/pointer sobre el contexto, que permite reutilizar caracteres presentes en la ventana de 128 caracteres.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el modelo es un artefacto de interpretabilidad de 639K parametros).
- Capacidades multilingues: limitadas al chino segun la documentacion.
- Modo thinking, vision o audio: no disponibles.
- Proteccion de contexto: lanza excepcion al superar los 128 caracteres.

## Casos de uso

- Investigacion en interpretabilidad: reproducir y experimentar con los fenomenos del informe *Surprising agent behavior in EIM1* sobre un modelo de 639K parametros que cabe en 2,56 MB y es inspeccionable capa por capa.
- Validacion de ports numericos: usar `verify_daughter_mlx.py` como banco de pruebas para comparar implementaciones MLX frente a PyTorch en un modelo donde cada error es observable.
- Estudio de arquitecturas no estandar: experimentar con atencion de claves desplazadas, sesgo posicional aprendido y cabeza de copia en un entorno pequeno y rapido de iterar.
- Docencia y divulgacion: mostrar de forma practica como funciona un sampler de caracteres con vocabulary cerrado, softmax sobre vocabulario y copia, y por que la cuantizacion no es siempre beneficiosa.
- Generacion de poemas cortos artisticos en chino: con caracteres `~` como inicio de poema y longitud controlada por el parametro `n`, adecuado para demos y estudios de estilo, no para produccion.
- Control de calidad de despliegues: probar los limites de `mlx_lm`/`mlx_vlm` y documentar por que un modelo fuera de la familia transformer estandar requiere un bucle de generacion propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 2,56 MB en float32; cabe en cualquier GPU consumer y en Apple Silicon con MLX.
- GPU recomendadas: cualquier chip Apple Silicon con soporte MLX (M1 y superiores); no se documentan requisitos de CUDA.
- Cabe en consumer GPU: si, con enorme margen.
- Opciones de despliegue: solo `daughter_mlx.py` (necesita unicamente `mlx`). No funciona en oMLX, LM Studio ni `mlx_lm.generate`, porque esperan un LM transformer estandar con tokenizer y plantilla de chat.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `leonsarmiento/daughter-eim1-mlx` | 638.976 | 128 caracteres | Transformer no estandar con cabeza de copia | Other (`no-license-stated-upstream`) | Hugging Face, via `daughter_mlx.py` |
| `Sauers/daughter-eim1` | 638.976 | 128 caracteres | Referencia en PyTorch (float64) | Other | Hugging Face, via `daughter.py` |
| OpenAI poetry sampler | 638.976 | 128 caracteres | Implementacion original en JavaScript | no disponible | HTML publico de CDN de OpenAI |
| Cualquier LM estandar comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un LM utilizable: los poemas son cortos y muy repetitivos, por diseno del informe.
- Contexto limitado a 128 caracteres; al superarlo se lanza una excepcion.
- No dispone de tokenizer ni plantilla de chat, por lo que no es compatible con `mlx_lm.generate`, oMLX ni LM Studio.
- Las semillas de sampling no coinciden con PyTorch ni con la pagina de OpenAI por diferencias en el generador aleatorio.
- Licencia `other` con aviso de que el upstream no declara licencia; deben revisarse las condiciones del proyecto original antes de cualquier uso comercial.
- Sesgos conocidos y riesgo de alucinacion: no documentados en la informacion proporcionada; el vocabulario cerrado de 384 caracteres limita la generacion a ese alfabeto.
- No se recomienda cuantizar: `group_size=64` es patologico con ancho 128, la perdida de fidelidad numerica alteraria los poemas y no existe una clase de modelo en `mlx_lm`/`mlx_vlm` que permita cuantizar estos pesos.
- Solo se ha validado el port MLX; la implementacion de referencia exige `torch` y `safetensors`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/leonsarmiento/daughter-eim1-mlx
- Modelo base (Sauers): https://huggingface.co/Sauers/daughter-eim1
- Informe de OpenAI: https://openai.com/index/surprising-agent-behavior-in-eim1/
- Sampler publico de OpenAI: https://cdn.openai.com/ctf-cdn/daughter-poetry-sampler/ee89db84-2c67-4b71-8e74-06f09fb077b5/index.html
