# mabmite/mabmite

## Resumen

mabmite es un repositorio de caracter experimental y educativo publicado por el autor mabmite que agrupa dos transformadores a nivel de caracter implementados en PyTorch. El primero, `mabmite_v32.1`, es una red compacta de unos 0,53 millones de parametros entrenada sobre dialogos y un corpus ruso depurado (`web_data.txt`); el segundo, `mabmite_1B`, es un andamiaje arquitectonico de aproximadamente 1.021 millones de parametros cuyo objetivo es medir consumo de memoria y validar el pase adelantado, no una generacion de texto funcional.

El proyecto no es un modelo listo para produccion: se distribuye como codigo y scripts de arranque (`start_mabmite.bat`, `start_mabmite.sh`) con un chat de consola que incluye un solucionador determinista de aritmetica y comparaciones basado en `ast`. Su relevancia actual es puramente formativa e historica: sirve para estudiar el ciclo completo de entrenamiento e inferencia de un transformer minimo, y el caso 1B para practicar calculos de presupuesto de memoria con una configuracion concreta de hiperparametros.

El modelo esta etiquetado en ruso, con licencia MIT y sin peso publicado de la variante de 1B (el archivo `mabmite_1b.pt` de aproximadamente 3,80 GB en `float32` esta excluido del repositorio mediante `.gitignore`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder a nivel de caracter (variante `mabmite_v32.1` y variante `mabmite_1B`) |
| Parametros totales | ~0,53 M (`mabmite_v32.1`); ~1,021 B (`mabmite_1B`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (`BLOCK_SIZE=512` en `mabmite_1B`); no disponible para `mabmite_v32.1` |
| Tipos de cuantizacion | No disponible (pesos en `float32`) |
| Idiomas soportados | Ruso |
| Licencia | MIT |
| Formato de pesos | `mabmite.pt` (PyTorch); `mabmite_1b.pt` no se distribuye en el repo |

Hiperparametros confirmados de `mabmite_1B`: `BLOCK_SIZE=512`, `EMBED_DIM=1536`, `N_HEADS=12`, `N_LAYERS=36`, `FFN_DIM=6144`.

## Arquitectura y entrenamiento

Ambos modelos son transformadores de tipo decoder entrenados sobre secuencias de caracteres en lugar de subpalabras. La variante pequena (`mabmite_v32.1`, ~0,53 M de parametros) se entrena sobre dialogos y el corpus ruso `web_data.txt`, y ofrece el comando `retrain` en el chat para reentrenar sobre el corpus presente y refrescar `mabmite.pt`. La variante grande (`mabmite_1B`) define 36 capas con dimension de embedding 1536, 12 cabezas de atencion y FFN de 6144, pero sus pesos no se inicializan con entrenamiento y no se guardan a disco salvo que se pase el flag `--save`.

No se indica en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si hubo fases de RLHF, DPO o instruccion supervisada. Como innovacion practica, el asistente de consola incorpora un evaluador seguro basado en `ast` para expresiones aritmeticas y comparaciones (por ejemplo, `(12 + 8) * 3` o `5 * 4 > 19`), de modo que esos resultados no provienen de los pesos de la red neuronal sino de un interprete determinista. Tambien incluye resaltado de terminos en la salida de consola y un modo de fuente en negrita.

## Capacidades

- Generacion de texto a nivel de caracter en ruso mediante el chat de consola de `mabmite_v32.1`.
- Evaluacion exacta de expresiones aritmeticas y comparaciones mediante un analizador `ast` seguro integrado (no neuronal).
- Reentrenamiento del modelo pequeno desde el chat con el comando `retrain` sobre `web_data.txt`.
- Interfaz de consola con comandos (`bold`, `retrain`, `exit`) y soporte para interrumpir una respuesta larga con `Ctrl + C`.
- Validacion arquitectonica y medicion de memoria del andamiaje de 1B (`python mabmite_1b.py`, `python smoke_test.py`).
- No dispone de tool calling, function calling, capacidad de agentes, vision, audio, ni razonamiento multilingue mas alla del ruso.
- No se documenta modo de pensamiento ni etiquetas think.

## Casos de uso

- Aprendizaje practico de transformadores: el codigo de `mabmite_v32.1` permite inspeccionar capa a capa una implementacion de transformer a nivel de caracter, util en docencia y en talleres de iniciacion a PyTorch.
- Estimacion de presupuesto de memoria: `mabmite_1B` con `EMBED_DIM=1536` y 36 capas sirve para calcular el impacto en VRAM de un modelo de 1.021 B de parametros en `float32` (~4 bytes por parametro) y compararlo con precisiones reducidas antes de escalar a modelos mayores.
- Prototipado de chatbots deterministas sobre datos propios: con `retrain` un usuario puede sustituir `web_data.txt` por un corpus propio en ruso y regenerar `mabmite.pt` sin infraestructura GPU, obteniendo una respuesta base controlable para pruebas de flujo de conversacion.
- Evaluacion de evaluadores seguros de expresiones: el componente `ast` del chat puede reutilizarse como patron para ejecutar calculos introducidos por el usuario sin recurrir a `eval`, en herramientas de consola o bots sencillos.
- Test de humo y regresion de arquitecturas: `smoke_test.py` permite verificar que una variacion de hiperparametros compila, inicializa pesos y ejecuta el pase adelantado sin caer en errores de forma.
- Entorno de experimentacion sin dependencias pesadas: un entorno virtual con `torch` y `numpy` es suficiente para arrancar en Windows, Linux o macOS mediante los scripts incluidos, lo que lo hace adecuado en aulas o laboratorios sin acceso a GPUs.
- Referencia de empaquetado de repositorios: el patron de `.gitignore` para pesos grandes, scripts de arranque y documentacion de limitaciones sirve como plantilla para publicar prototipos de IA en Hugging Face sin inflar el repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- `mabmite_v32.1` (~0,53 M de parametros): inferencia viable en CPU sin GPU dedicada; la huella de pesos es de pocos megabytes y el cuello de botella sera la generacion caracter a caracter.
- `mabmite_1B` (~1,021 B de parametros): el propio autor indica un peso de aproximadamente 3,80 GB en `float32`, coherente con 4 bytes por parametro; el pase adelantado cabe en GPU con al menos 4 GB de VRAM si se ejecuta en `float32` sin estados adicionales, pero se recomienda para pruebas en GPU de gama media o superior.
- En consumo domestico: `mabmite_v32.1` cabe en cualquier CPU y GPU integrada; `mabmite_1B` exige, como minimo, una GPU con 4-8 GB de VRAM (clases GTX 1650/RTX 3050 o superiores) una vez descontados los buffers activos del pase adelantado.
- Opciones de despliegue: ejecucion directa con PyTorch (`python mabmite.py`, `python mabmite_1b.py`); no se documenta soporte para vLLM, llama.cpp, Ollama, TGI ni formatos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay comparativas publicadas en la informacion disponible. Los modelos a nivel de caracter de la familia de nanoGPT o char-RNN son los referencia mas cercana por categoria y escala, pero no se dispone de datos de parametros, contexto ni rendimiento de los mismos en este material; no se pueden ofrecer cifras comparativas fiables.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mabmite_v32.1 | ~0,53 M | no disponible | MIT | Hugging Face |
| mabmite_1B | ~1,021 B | 512 | MIT | Codigo en repo; pesos no incluidos |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- `mabmite_v32.1` es una red de 0,53 M de parametros y nivel de caracter; el propio autor la describe como herramienta de experimentacion y no como sustituto de modelos de lenguaje grandes. La calidad de generacion sera muy limitada incluso en ruso.
- `mabmite_1B` no tiene pesos entrenados: no es utilizable para generacion hasta que se entrene y se guarde con `--save`. El archivo `mabmite_1b.pt` (~3,80 GB) esta excluido del repositorio.
- Las capacidades aritmeticas y de comparacion exactas provienen del evaluador `ast`, no de los pesos: no cabria esperar precision aritmetica en una inferencia puramente neuronal del modelo.
- Cobertura linguistica limitada al ruso; no se documenta rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinacion alto en cualquier generacion manifiesta de texto, especialmente con corpus pequenos como `web_data.txt`.
- Licencia MIT permite uso comercial, modificacion y redistribucion con atribucion; aun asi, la ausencia de benchmarks y de evaluaciones de sesgo impide asumir garantias de robustez en produccion.
- El repositorio se actualizo el 2026-12-30 y registra 0 descargas, por lo que no existe validacion externa de la comunidad.
- Los datos de arquitectura de `mabmite_v32.1` (capas, cabezas, contexto) no se detallan en la model card; no conviene asumir su configuracion.

## Enlaces

- Hugging Face: https://huggingface.co/mabmite/mabmite
- Model card: incluida en el documento de la ficha de Hugging Face
- Scripts referenciados: `start_mabmite.bat`, `start_mabmite.sh`, `smoke_test.py`, `mabmite.py`, `mabmite_1b.py`, `web_data.txt`, `requirements.txt` y `.gitignore`, todos dentro del repositorio del modelo
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la busqueda web proporcionada.
