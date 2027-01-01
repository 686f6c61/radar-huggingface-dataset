# mabmite/mabmite_3B

## Resumen

mabmite_3B es un proyecto experimental de código abierto publicado en Hugging Face por el usuario `mabmite`. Implementa un transformer de arquitectura causal con tokenización a nivel de carácter (`character-level`) en PyTorch, con un vocabulario de 73 símbolos y un total exacto de 3.000.000.000 parámetros. El proyecto está escrito en Python y se distribuye junto con el código de definición del modelo (`mabmite.py`) y un script de entrenamiento sobre un corpus propio (`web_data.txt`).

El modelo está orientado a experimentación educativa y de ingeniería: sirve para estudiar el coste de memoria, las formas de los tensores y el funcionamiento interno de un transformer de 3B en hardware accesible. La model card advierte explícitamente de que, por defecto, los pesos se inicializan de forma aleatoria y no están entrenados, y de que las operaciones aritméticas y de comparación que ofrece el chat se resuelven mediante un analizador `ast` externo y no con los pesos de la red.

Su relevancia actual es limitada como modelo de producción, pero es útil como referencia didáctica de una arquitectura transformer a nivel de carácter de escala 3B y como punto de partida para experimentos de entrenamiento desde cero en ruso a nivel de carácter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (`Mabmite3B`), tokenización a nivel de carácter, `is_causal=True` |
| Parametros totales | 3.000.000.000 (con vocabulario de 73 símbolos; incluye `pad_param` de 1.670 parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 521 tokens (`BLOCK_SIZE`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ruso (`ru`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`mabmite_3b.pt`, generado con `--save`); no se publican pesos en safetensors ni GGUF |

Otros hiperparámetros declarados: `EMBED_DIM` = 2560, `N_HEADS` = 20, `N_LAYERS` = 38, `FFN_DIM` = 10281. Tamaño de los pesos: ~11,18 GB en `float32` y ~5,59 GB en `float16`.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only causal implementado en PyTorch, con máscara causal explícita (`is_causal=True`) en la atención. Cada capa usa atención multi-cabeza con 20 cabezas sobre una dimensión de embedding de 2560, y una FFN de 10281 unidades; se apilan 38 capas. La tokenización es a nivel de carácter sobre un vocabulario de 73 símbolos extraídos de `web_data.txt`, lo que reduce el vocabulario al mínimo pero alarga secuencias y limita el contexto efectivo a 521 caracteres.

No se ha publicado información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo ajuste por RLHF o DPO. La model card indica que, por defecto, el modelo se inicializa con pesos aleatorios no entrenados y que el script admite un flag `--train-steps N` para ejecutar pasos de entrenamiento sobre `web_data.txt` (por defecto 0). No se documentan innovaciones técnicas adicionales como decodificación especulativa, atención lineal o variantes híbridas.

## Capacidades

- Generación de texto causal token a token a nivel de carácter sobre el vocabulario de 73 símbolos, condicionada a un contexto de hasta 521 caracteres.
- Interfaz de chat interactiva mediante `python mabmite.py --chat`.
- Evaluación aritmética y de comparaciones exactas (`(12 + 8) * 3`, `5 * 4 > 19`) mediante un analizador `ast` integrado en el código, no mediante los pesos del modelo.
- Comando `bold` en la interfaz de chat (según la model card).
- Guardado de checkpoints en `mabmite_3b.pt` con el flag `--save`.
- Soporte de entrenamiento incremental desde línea de comandos con `--train-steps`.
- No se documentan capacidades de tool calling, uso de agentes, razonamiento multistep, visión, audio ni modo de pensamiento.

## Casos de uso

- Estudio didáctico de arquitecturas transformer: el código permite inspeccionar formas de tensores, conteo de parámetros y coste de memoria de un transformer de 3B en un entorno controlado.
- Benchmarking de hardware y librerías: sirve para medir consumo de VRAM y tiempo de inicialización de un modelo de 3B con `float32`/`float16`, útil para comparar GPUs y frameworks.
- Pruebas de entrenamiento desde cero a nivel de carácter en ruso: con `--train-steps` y un corpus propio se puede experimentar con tokenización por carácter y ventanas de 521 caracteres.
- Prototipado rápido de interfaces de chat: el modo `--chat` con el analizador `ast` permite validar una UI conversacional y el manejo de comandos (`bold`) antes de sustituir el backend por un modelo entrenado.
- Validación de pipelines de guardado y carga de checkpoints: el flag `--save` permite probar la persistencia de un checkpoint de ~11,18 GB y la gestión de archivos excluidos por `.gitignore`.
- Base para experimentos de escalado: la configuración fija (`N_LAYERS=38`, `EMBED_DIM=2560`, `N_HEADS=20`, `FFN_DIM=10281`) sirve de referencia para comparar variantes de profundidad y anchura manteniendo ~3B de parámetros.
- Revisión de seguridad de dependencias y código: al ser un repositorio Python pequeño con licencia MIT, es adecuado para ejercicios de auditoría de código en entornos educativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~11,18 GB en `float32` y ~5,59 GB en `float16` solo para los pesos; hay que añadir el estado del optimizador, activaciones y caché durante el entrenamiento.
- GPU recomendadas: para inferencia en `float16`, una GPU con al menos 8-12 GB de VRAM (por ejemplo, RTX 3080/4090, A10, L4); para `float32`, se requiere al menos ~16 GB (A100 40GB, RTX 4090 24GB).
- Cabe en GPU de consumo: sí, en `float16` en GPUs consumer con 8 GB o más de VRAM, siempre que se permita descargar el estado del optimizador y ejecutar en modo inferencia.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el script `mabmite.py` con los flags `--chat`, `--save` y `--train-steps` es la única vía de ejecución descrita.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible.

## Limitaciones y advertencias

- Los pesos por defecto son aleatorios y no entrenados; las respuestas generadas no tienen calidad lingüística hasta que se entrene el modelo con `--train-steps` sobre un corpus adecuado.
- Las operaciones aritméticas y de comparación del chat las resuelve el analizador `ast` del código, no la red neuronal; no deben interpretarse como capacidad del modelo.
- Contexto muy corto (521 caracteres) y tokenización por carácter: las secuencias son largas por token y la ventana efectiva es reducida en comparación con modelos de subpalabras.
- Vocabulario de solo 73 símbolos, adaptado al corpus `web_data.txt` y al idioma ruso; cualquier texto fuera de ese alfabeto puede quedar mal representado.
- No se han publicado datos de entrenamiento, composición del dataset ni evaluación, por lo que el sesgo y el riesgo de alucinación no pueden caracterizarse.
- El fichero de pesos (`mabmite_3b.pt`) está en `.gitignore` y no se publica en el repositorio; hay que generarlo con `--save`, lo que requiere espacio en disco (~11,18 GB en `float32`).
- Licencia MIT: permite uso comercial, pero al tratarse de un proyecto experimental sin evaluación, no es recomendable para producción sin validación previa.
- No hay cuantizaciones publicadas ni formatos GGUF/safetensors, por lo que las herramientas estándar de despliegue no pueden usarlo directamente.
- El ID del modelo incluye "3B" pero el pipeline de Hugging Face aparece como "no disponible"; el uso principal es mediante el script PyTorch del propio repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/mabmite/mabmite_3B
- Repositorio de código: no disponible (incluido en el propio repositorio de Hugging Face)
- Paper: no disponible
- Blog o demo: no disponible
