# millrace-ai/qwen-it-run-doom

## Resumen

qwen-it-run-doom es un artefacto de investigacion publicado por millrace-ai que demuestra una tecnica poco habitual: codificar rutinas de juego de DOOM directamente dentro de los pesos de un modelo de lenguaje cuantizado. El modelo base es Ternary Bonsai 2 4B, un checkpoint ternario derivado de Qwen3.5-4B y desarrollado por prism-ml, sobre el que se han practicado modificaciones para que determinados tensores ejecuten logica de juego (tickers de arranque, turnos y muestreo de pixeles) en lugar de generar texto convencional.

El resultado son dos partidas grabadas en el nivel E1M4 de DOOM en las que Bonsai tomo 359 decisiones de juego aceptadas, cada una produciendo un fotograma de 80x50 pixeles que coincide pixel a pixel con una repeticion independiente del motor PrBoom+ con assets de Freedoom. Un checkpoint de vision sin modificar de Bonsai observa el ultimo fotograma y elige el movimiento entre los controles ofrecidos, mientras que los checkpoints modificados ejecutan rutinas seleccionadas y muestrean pixeles a traves del runtime Prism.

La relevancia es fundamentalmente investigadora: demuestra que es posible alojar logica computacional arbitraria en pesos cuantizados a 2 bits ternarios (formato PQ2_0) y ejecutarla mediante un runtime de inferencia estandar, sin reentrenar el modelo desde cero. No es un modelo de proposito general ni un chatbot: es un experimento sobre representacion de computacion en pesos neuronales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Qwen3.5-4B (declara `qwen35` con 33 bloques) |
| Parametros totales | 4.205.751.296 (segun safetensors del repo); aproximadamente 4,96 mil millones de elementos tensoriales por worker ensamblado, incluyendo tensores de gameplay anadidos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 posiciones (contexto fijo del puente de feedback en el fixture) |
| Tipos de cuantizacion | PQ2_0 (ternario empaquetado a 2 bits, ~97,5% de los elementos), F32, Q4_0, I32; sin tensores F16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (pesos modificados); material derivado de Freedoom bajo sus terminos originales; cabeceras Prism bajo MIT |
| Formato de pesos | GGUF (formato Prism PQ2_0) |

## Arquitectura y entrenamiento

El modelo parte de Ternary Bonsai 2 4B, un checkpoint ternario derivado de Qwen3.5-4B que prism-ml distribuye en formato GGUF con cuantizacion PQ2_0 (ternario empaquetado a 2 bits). Sobre esa base ya cuantizada, millrace-ai ha modificado los pesos para codificar rutinas de gameplay seleccionadas: tickers de arranque, tickers de turno de apertura y un muestreador indexado. La release incluye 20 primarios de gameplay mas un companion compartido de lenguaje (`language-shared.gguf`), con 17 primarios adicionales usados por las rutas aceptadas en Colab.

No se documenta un proceso de entrenamiento convencional (no hay datos sobre tokens, composicion del dataset ni RLHF/DPO). Lo que se describe es una modificacion post-cuantizacion de los pesos existentes para alojar logica de juego. La inferencia se ejecuta con Prism b12128 (fork de llama.cpp de PrismML-Eng) sobre Linux x86-64 con CUDA 12.8. La vision se sirve desde el checkpoint Bonsai 2 4B sin modificar mas su proyector `Q8_0` separado, que observa el ultimo fotograma de 80x50 y elige entre los controles ofrecidos (por ejemplo, Turn Left o Turn Right). El runner en CPU gestiona geometria de mapa, proyeccion, planificacion de dibujado y parte de la logica de juego, y valida las salidas de los checkpoints contra su propia prediccion antes de ensamblar el siguiente estado.

## Capacidades

- Ejecucion de rutinas de gameplay de DOOM codificadas en pesos: tickers de arranque, turnos y muestreo indexado de pixeles para fotogramas de 80x50.
- Seleccion de acciones de juego a partir de vision: el checkpoint Bonsai sin modificar observa el fotograma y elige entre controles ofrecidos por el runner.
- Generacion de fotogramas que coinciden pixel a pixel con una repeticion independiente de PrBoom+ con assets de Freedoom.
- Toma de decisiones multi-paso: 359 decisiones aceptadas a lo largo de dos partidas en E1M4.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni multilingues en la informacion disponible.
- No se documenta modo thinking, audio ni otras capacidades especiales.

## Casos de uso

- Investigacion sobre representacion de computacion en pesos neuronales: usar el modelo como banco de pruebas para estudiar como se puede alojar logica determinista en tensores cuantizados a 2 bits y ejecutarla con un runtime de inferencia estandar.
- Reproducibilidad de experimentos de emulacion: el fixture de apertura permite ejecutar el tick 1 de spawn normal y, en una invocacion separada, dejar que la vision elija Turn Left o Turn Right desde el fotograma guardado del tick 1, comparando con la sucesion de PrBoom+.
- Estudio de cuantizacion ternaria en produccion: el formato PQ2_0 y la mezcla de formatos (F32, Q4_0, I32) sirven para analizar el impacto de la cuantizacion extrema en la fidelidad de la computacion embebida.
- Validacion de pipelines de emulacion asistida por modelo: el runner predice cada paso y comprueba las salidas de los checkpoints contra esa prediccion, un patron reutilizable en sistemas que verifiquen salidas de modelos contra referencias deterministas.
- Docencia y divulgacion sobre LLMs: las grabaciones y el console standalone permiten mostrar de forma visual como un modelo puede "jugar" a DOOM con partes del juego dentro de sus pesos.
- Analisis de licencias y atribucion en artefactos derivados: la release separa explicitamente pesos Apache-2.0, material Freedoom bajo sus terminos y cabeceras Prism MIT, util como caso de estudio de cumplimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el peso de descarga combinado de un worker es de aproximadamente 1,80 GB (662 MB del primario mas 1.135 MB del companion compartido), lo que sugiere un footprint de inferencia modesto, pero no se confirma el consumo real en VRAM.
- GPU recomendadas: no disponible; el fixture de apertura se ejecuta con CUDA 12.8 sobre Linux x86-64, sin especificar modelo de GPU.
- Compatibilidad con GPU de consumo: probable dado el tamano de los pesos, pero no confirmada en la informacion disponible.
- Opciones de despliegue: runtime Prism (fork de llama.cpp de PrismML-Eng, revision `d7b28968306207fd176e7ff10796ccb6be607865`), version b12128; el modelo base usa formato GGUF compatible con el ecosistema llama.cpp, aunque la modificacion requiere el runtime Prism.
- Latencia y throughput: no disponibles; las grabaciones incluyen una version a 1.000x de velocidad que preserva los tiempos relativos entre decisiones, pero no se publican cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Proposito |
|---|---|---|---|---|---|
| qwen-it-run-doom (este) | ~4,2 B (safetensors) / ~4,96 B elementos por worker | 2.048 | GGUF PQ2_0 | Apache-2.0 | Investigacion: gameplay de DOOM en pesos |
| prism-ml/Ternary-Bonsai-2-4B-gguf | ~4 B | No disponible | GGUF ternario PQ2_0 | No disponible en la informacion | Modelo base ternario derivado de Qwen3.5-4B |
| Qwen3.5-4B | ~4 B | No disponible en la informacion | Safetensors / GGUF | No disponible en la informacion | LLM de proposito general |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada; la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- No es un modelo de proposito general: las capacidades de texto, razonamiento y codigo no estan documentadas y el checkpoint esta modificado para ejecutar gameplay, no para generar lenguaje.
- El contexto esta fijado en 2.048 posiciones en el fixture de apertura; no se documenta soporte para contextos mayores.
- El modelo solo se ha validado en el nivel E1M4 de DOOM con assets de Freedoom; no hay evidencia de generalizacion a otros niveles, mapas o juegos.
- Las dos partidas grabadas terminaron a mitad del nivel, lo que sugiere limitaciones de robustez en la politica de juego.
- El etiquetado automatico de Hugging Face como F16 es incorrecto segun el autor; el formato real es PQ2_0 y el conteo de parametros del Hub (~4,2 B) describe solo el shard compartido, no el worker ensamblado.
- La reproduccion del campaign extendido requiere herramientas de host y cintas de comandos que no se incluyen en el fixture de apertura.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el modelo no esta pensado para tareas generativas abiertas.
- Restricciones de licencia: los pesos modificados son Apache-2.0, pero el material derivado de Freedoom (incluidos assets codificados en modelos o paquetes de repeticion) conserva los terminos upstream de Freedoom; el harness original del proyecto no tiene licencia de codigo fuente separada, lo que puede limitar su reutilizacion.
- Para obtener una instantanea fija debe descargarse desde una revision de commit concreta de Hugging Face; el SHA-256 del manifiesto del fixture es `0ac5f63bb1a774da087016929065b01919db4c12b319ffed5a63e7ba78f583a9`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/millrace-ai/qwen-it-run-doom
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-4B-gguf
- Revision fijada del modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-4B-gguf/tree/50ebba61be85e5be07e8083db468ace0fc1bac43
- Runtime Prism (fork de llama.cpp): https://github.com/PrismML-Eng/llama.cpp/tree/d7b28968306207fd176e7ff10796ccb6be607865
- Repositorio del proyecto y consola standalone: https://github.com/tim-osterhus/qwen-it-run-doom
- Instrucciones de repeticion: https://huggingface.co/millrace-ai/qwen-it-run-doom/blob/main/repro/README.md
- Manifiesto del fixture: https://huggingface.co/millrace-ai/qwen-it-run-doom/blob/main/repro/manifest.json
- Archivo del fixture de apertura: https://huggingface.co/millrace-ai/qwen-it-run-doom/resolve/main/repro/e1m4-opening-l4-b12128.tar.gz
- Inventario de workers de ruta: https://huggingface.co/millrace-ai/qwen-it-run-doom/blob/main/repro/route-workers.json
- Atribucion y cambios: https://huggingface.co/millrace-ai/qwen-it-run-doom/blob/main/CHANGES.md
- Aviso de Bonsai: https://huggingface.co/millrace-ai/qwen-it-run-doom/blob/main/NOTICE.txt
