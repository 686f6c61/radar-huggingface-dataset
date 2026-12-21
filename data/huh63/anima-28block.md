# hUh63/anima-28block

## Resumen

Anima 28 块 r54 es un modelo de difusion text-to-image derivado de la familia Anima (base oficial `circlestone-labs/Anima`), publicado por el usuario hUh63 en Hugging Face. El checkpoint entregado, `anima-28block-r54.safetensors` (4.182.218.720 bytes, 685 tensores en BF16), es un single-file listo para ComfyUI que sustituye directamente el archivo en `models/diffusion_models/`. Su rasgo distintivo es la reduccion de profundidad: la pila completa de 40 bloques se ha comprimido a 28 bloques mediante fusion por aritmetica de tareas (Kirazuri v4.0 y AnimaIka v4.9) seguida de una destilacion de residuo con compuerta 28→28 usando como profesor el modelo completo de 40 bloques Janima.

El modelo resuelve un problema de eficiencia de inferencia: mantiene la semantica de la familia Anima con un 70 % de la capacidad estructural (28 de 40 bloques) y un checkpoint de ~4,2 GB en BF16 por pila de difusion, lo que reduce el coste de computo y el espacio de almacenamiento frente al modelo de 40 bloques. La model card documenta de forma inusualmente detallada el proceso de fusion, las metricas de error `rel_L2` por conjunto de sondas y la trazabilidad de cada ronda de destilacion.

Es relevante ahora porque demuestra un flujo reproducible de compresion de modelos de difusion con validacion cuantitativa por rondas y porque la licencia de la familia base impone restricciones no comerciales que conviene revisar antes de cualquier despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion text-to-image con pila de bloques transformer (28 bloques, 685 tensores) |
| Parametros totales | No disponible de forma explicita; el checkpoint BF16 ocupa 4.182.218.720 bytes (4,18 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 en el checkpoint entregado; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (modelo text-to-image con codificador de texto Qwen3-0.6B) |
| Licencia | `circlestone-non-commercial-1.2` (licencia "other" de la familia base) |
| Formato de pesos | safetensors single-file (`anima-28block-r54.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura es una pila de difusion del tipo transformer con atencion propia (`self_attn`) y atencion cruzada (`cross_attn`) hacia el contexto de texto, mas un bloque MLP (`mlp.layer1`, `mlp.layer2`). El checkpoint final tiene 28 bloques y 685 tensores, frente a los 40 bloques y 928 tensores del modelo Janima de 40 bloques (5.843.095.126 bytes), del que se eliminaron 12 bloques insertados mediante una asignacion inversa 40→28 con error funcional de 0,09309 frente a una linea base de 0,13103.

El entrenamiento combina dos fases. La primera es una fusion por aritmetica de tareas: se calculan los deltas respecto al modelo base oficial `anima-base-v1.0` de Kirazuri v4.0 y AnimaIka v4.9, se aplica una mascara TIES que descarta el 20 % de menor magnitud y se promedian solo los terminos con el mismo signo; el factor lambda se ajusta por biseccion sobre un presupuesto de desviacion (0,11760 sobre 0,12 en el paso A; 0,07435 sobre 0,08 en el paso B). La segunda es una destilacion de residuo con compuerta 28→28 en la que el estudiante de 28 bloques ajusta `act[kept[j]] → act[kept[j+1]]` frente al profesor Janima de 40 bloques; la ronda documentada r54 ejecuta 6 de 6 iteraciones aceptadas con alpha 0,15, nivel de salida "wide" y 10 tensores moviles por bloque (proyecciones de salida de self_attn, cross_attn y MLP, mas las proyecciones q/k/v). La metrica de control es el `rel_L2` de la salida de la pila de bloques sobre cuatro conjuntos de sondas (`legacy-gaussian-16`, `text-mixed-48`, `gaussian-extra-8`, `real-ctx-48`), con una mejora relativa maxima del 1,8 % en `legacy-gaussian-16`. El autor advierte explicitamente de que `rel_L2` mide la diferencia numerica entre modelos, no la equivalencia visual de las imagenes generadas.

## Capacidades

- Generacion de imagenes text-to-image mediante pipeline de difusion, integrable en ComfyUI como archivo single-file.
- Condicionamiento por contexto de texto: el modelo emplea un codificador de texto propio (`qwen_3_06b_base_anima_captions.safetensors`, Qwen3-0.6B con LoRA de subtitulos fusionado).
- Inferencia con pila reducida de 28 bloques, lo que disminuye el coste de computo frente al modelo de 40 bloques.
- Compatibilidad directa con el ecosistema ComfyUI (`models/diffusion_models/`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada ni audio.

## Casos de uso

- Generacion de ilustracion en ComfyUI: el checkpoint se coloca en `models/diffusion_models/` y se empareja con el codificador de texto del mismo repositorio para producir imagenes a partir de prompts de texto.
- Despliegue con restricciones de memoria: al reducir la pila a 28 bloques y mantener el peso en BF16 (~4,18 GB), encaja en GPUs de consumo con VRAM suficiente para el modelo mas el codificador de texto y los latentes.
- Experimentacion con tecnicas de compresion de modelos de difusion: el repositorio documenta fusion TIES, asignacion inversa de profundidad y destilacion de residuo con compuerta, util como referencia metodologica reproducible.
- Investigacion sobre destilacion profesor-estudiante en difusion: el par Janima 40 bloques (profesor) y Anima 28 bloques (estudiante) permite estudiar la transferencia de activaciones entre profundidades.
- Prototipado de pipelines de generacion de imagen en entornos de investigacion no comerciales, donde la licencia `circlestone-non-commercial-1.2` es admisible.
- Evaluacion comparativa de calidad visual frente a la variante de 40 bloques, usando los conjuntos de sondas y las metricas `rel_L2` documentadas como punto de partida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (FID, CLIP score, MMLU u otros) en la informacion disponible. El autor publica metricas internas de destilacion `rel_L2` sobre conjuntos de sondas propios:

| Conjunto de sondas | Estado inicial | Producto final | Mejora relativa |
|---|---:|---:|---:|
| `legacy-gaussian-16` | 0,16217 | 0,15929 | +1,8 % |
| `text-mixed-48` | 0,02371 | 0,02369 | +0,1 % |
| `gaussian-extra-8` | 0,18605 | 0,18526 | +0,4 % |
| `real-ctx-48` | 0,01472 | 0,01468 | +0,3 % |

Puntuacion ponderada por ronda: 0,00122 → 0,00239 → 0,00352 → 0,00460 → 0,00573 → 0,00699 (pesos: `real-ctx-48`=3, `text-mixed-48`=3, `legacy-gaussian-16`=1, `gaussian-extra-8`=1). Error funcional de la asignacion inversa 40→28: 0,09309 frente a linea base 0,13103.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint BF16 ocupa 4,18 GB; hay que sumar el codificador de texto Qwen3-0.6B y los tensores de activacion/latentes, por lo que el consumo total no esta documentado pero parte de una base superior a 4,2 GB.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada de forma explicita; el tamano del checkpoint es compatible con GPUs de consumo de gama alta, pero no hay cifras de VRAM medidas.
- Opciones de despliegue: ComfyUI (soporte explicito, single-file en `models/diffusion_models/`). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion de este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Bloques / tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Anima 28 块 r54 (este) | 28 bloques, 685 tensores, 4,18 GB BF16 | No disponible | `rel_L2` interno por sondas (ver tabla) | `circlestone-non-commercial-1.2` | Hugging Face, 1873 descargas |
| Janima 40 bloques (profesor) | 40 bloques, 928 tensores, 5,84 GB | No disponible | Profesor de la destilacion | `allowDerivatives=false` segun la model card | Usado como profesor, no entregado aqui |
| Anima base oficial (`anima-base-v1.0`, `circlestone-labs/Anima`) | No disponible | No disponible | Ancestro comun de las variantes | CircleStone no comercial | Hugging Face |
| Kirazuri v4.0 / AnimaIka v4.9 | No disponible | No disponible | Fuentes de la fusion por aritmetica de tareas | `allowDerivatives=true` | Modelos comunitarios |

## Limitaciones y advertencias

- La licencia `circlestone-non-commercial-1.2` restringe el uso comercial de este modelo y de sus derivados; hay que revisar `LICENSE.md` y `NOTICE.md` antes de cualquier despliegue productivo.
- La model card advierte de que Janima, fusionado en esta version y usado como profesor, tiene `allowDerivatives=false`; el autor recomienda confirmar la autorizacion antes de publicar o redistribuir, y plantea pasar el repositorio a privado si es necesario.
- La reduccion de 40 a 28 bloques implica una capacidad estructural del 70 % respecto al modelo completo; el propio autor senala que la diferencia es estructural.
- La metrica `rel_L2` mide la diferencia numerica entre salidas de la pila de bloques, no la equivalencia visual de las imagenes generadas ni la ausencia de perdida de capacidad.
- El codificador de texto `real-ctx` procede de un modelo entrenado por el autor (`qwen_3_06b_base_anima_captions`); su ausencia hace fallar el proceso de destilacion, sin degradacion a aviso.
- No hay informacion sobre sesgos, riesgo de alucinacion visual, idiomas soportados ni limites de contexto; son datos no disponibles.
- El repositorio conserva archivos auxiliares de entrenamiento (`contexts.npz`, `janima-28-fold0.safetensors`, informes JSON) que no son el modelo final y pueden confundir en un primer vistazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hUh63/anima-28block
- Modelo base: https://huggingface.co/circlestone-labs/Anima
- Licencia: `LICENSE.md` y `NOTICE.md` en el repositorio del modelo
- Codificador de texto: `qwen_3_06b_base_anima_captions.safetensors` en el mismo repositorio
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
