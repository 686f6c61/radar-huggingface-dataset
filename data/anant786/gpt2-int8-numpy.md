# ANANT786/gpt2-int8-numpy

## Resumen

`gpt2-int8-numpy` es una recodificación en enteros de 8 bits del modelo GPT-2 small (124 millones de parámetros) de OpenAI, publicada por el usuario ANANT786 y orientada a un motor de inferencia escrito desde cero en NumPy, sin dependencias de PyTorch ni de `transformers`. El objetivo no es mejorar la calidad del modelo base, sino reducir el almacenamiento de los pesos: cada matriz bidimensional se guarda como int8 con una escala float32 por fila, lo que rebaja el tamaño de 497,8 MB a 125,3 MB (unas 3,97 veces menos) con un aumento de perplejidad del 9,7 % frente al original en float32.

El modelo es relevante como referencia didáctica y de ingeniería: demuestra una cuantización int8 simple, sin datos de calibración, aplicada a todos los pesos de embeddings y capas lineales, manteniendo sesgos y pesos de layer norm en float32. Incluye el propio motor NumPy (`gpt2/`), pruebas de comparación frente a `transformers` (error máximo de 6,6e-4 en logits y mismo top-1 en tres prompts) y una demo ejecutable en navegador mediante Pyodide.

La arquitectura subyacente es la de GPT-2 small: transformer decoder causal de 12 capas y 12 cabezas de atención, con una longitud de contexto original de 1024 tokens (dato no declarado en la ficha). El repo ocupa 0,1 GB y la licencia es MIT, heredada de los pesos originales de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder causal (GPT-2 small), 12 capas y 12 cabezas de atencion |
| Parametros totales | 124 millones (GPT-2 small, segun la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (GPT-2 base: 1024 tokens) |
| Tipos de cuantizacion | int8 con una escala float32 por fila en matrices 2-D; sesgos y layer norm en float32 |
| Idiomas soportados | No disponible (GPT-2 base entrenado principalmente en ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model_int8.safetensors`), con tensores `name` en int8 y `name.scale` en float32 de forma `(rows, 1)` |
| Libreria de inferencia | numpy (motor propio en `gpt2/`) |
| Tamano del repositorio | 0,1 GB (pesos: 125,3 MB) |
| Modelo base | openai-community/gpt2 |

## Arquitectura y entrenamiento

El modelo reutiliza los pesos de GPT-2 small de OpenAI sin reentrenamiento: el autor aplica una recodificación post-entrenamiento sobre las matrices de pesos. La cuantizacion es round-to-nearest sin datos de calibracion; para cada matriz 2-D `name` (embeddings y todas las capas lineales) se guarda `name` en int8 y `name.scale` en float32 con forma `(rows, 1)`, de modo que la reconstrucción es `weight ≈ name * name.scale`. Las máscaras de atención (`h.*.attn.bias`) se omiten por no ser pesos, y los sesgos y pesos de layer norm permanecen en float32.

La innovación técnica no está en el entrenamiento, sino en el motor de inferencia: una implementación de GPT-2 en NumPy puro que descomprime los pesos a float32 al cargarlos. Por tanto, el ahorro es de almacenamiento, no de cómputo. El autor compara dos esquemas: una escala por array (perplejidad 33,450, +12,1 %, 77,4 % de coincidencia top-1 con float32) frente a una escala por fila (perplejidad 32,727, +9,7 %, 82,1 % de coincidencia), con un coste adicional de solo 0,5 MB en escalas. El autor señala que métodos con calibración como GPTQ o AWQ perderían menos calidad.

## Capacidades

- Generacion de texto autoregresiva en ingles (greedy decoding y caché KV en el motor incluido).
- Modelado de lenguaje causal y cálculo de perplejidad.
- Ejecucion sin PyTorch ni `transformers`, solo con `numpy`, `regex`, `safetensors` y `huggingface_hub`.
- Inferencia en navegador mediante Pyodide (Space `ANANT786/gpt2-numpy-in-browser`), con salida greedy idéntica a la ejecución en Python.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingües no declaradas; el modelo base está orientado al inglés.

## Casos de uso

- Educacion e investigacion en cuantizacion: sirve para estudiar el efecto de esquemas int8 sin calibracion (escala por array frente a escala por fila) midiendo perplejidad y coincidencia top-1 frente al modelo float32.
- Prototipado de motores de inferencia desde cero: el repositorio incluye el motor NumPy completo, util para entender caché KV, atención multi-cabeza y descompresión de pesos sin capas de abstracción.
- Demos ejecutables en el navegador: el Space con Pyodide permite probar generación de texto en cliente sin servidor ni GPU, adecuado para demostraciones docentes.
- Entornos con restricciones de dependencias: al requerir solo NumPy, puede integrarse en sistemas donde no es viable instalar PyTorch o `transformers`.
- Pruebas de regresión de motores propios: el autor valida el motor float32 frente a `transformers` con una diferencia máxima de 6,6e-4 en logits, lo que sirve como referencia de verificación.
- Distribucion de pesos en dispositivos con poco almacenamiento: los 125,3 MB frente a 497,8 MB reducen el peso del artefacto en entornos embebidos o de descarga lenta, siempre que la descompresión a float32 en carga sea aceptable.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y en la model card (no verificados por un tercero). Evaluados sobre `data/sample.txt` (342 tokens):

| Pesos | Tamano | Reduccion | Perplejidad | Cambio | Mismo top-1 que float32 |
|---|---|---|---|---|---|
| float32 (original) | 497,8 MB | 1,00x | 29,828 | — | 100,0 % |
| int8, una escala por array | 124,8 MB | 3,99x | 33,450 | +12,1 % | 77,4 % |
| int8, una escala por fila (este modelo) | 125,3 MB | 3,97x | 32,727 | +9,7 % | 82,1 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al descomprimirse los pesos a float32 al cargar, el consumo de memoria en ejecucion se aproxima al del GPT-2 small original, unos 0,5 GB de pesos mas activaciones (estimacion a partir de 124 millones de parametros en float32; no medida en la model card).
- GPU recomendadas: no se requieren GPU; el motor es NumPy sobre CPU. No hay datos de rendimiento en A100, H100 o RTX 4090.
- Cabe en cualquier GPU consumer (por ejemplo RTX 3060 o superiores) y en CPU, dado el tamano del modelo.
- Opciones de despliegue: motor NumPy incluido en el repositorio (`gpt2/generate.py`, `load_int8.py`) y ejecucion en navegador con Pyodide. No se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el formato int8 con escalas por fila es propio y no GGUF.
- Latencia y throughput: no disponibles. El autor advierte que el ahorro es de almacenamiento y no de computo, ya que los pesos se convierten a float32 al cargar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Perplejidad en sample.txt | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| gpt2-int8-numpy | 124 M | No disponible (base: 1024) | safetensors int8, 125,3 MB | 32,727 | MIT | Hugging Face + motor NumPy |
| openai-community/gpt2 (float32) | 124 M | 1024 tokens | safetensors/PyTorch, 497,8 MB | 29,828 | MIT | Hugging Face |
| GPT-2 int8 con una escala por array | 124 M | No disponible (base: 1024) | safetensors int8, 124,8 MB | 33,450 | MIT | Variante descrita en el repositorio del autor |

La comparativa se limita a variantes del mismo GPT-2 small descritas por el autor. No se dispone de datos de modelos comparables de otros formatos (GGUF, GPTQ, AWQ) en la informacion disponible.

## Limitaciones y advertencias

- Perdida de calidad medible: la perplejidad empeora un 9,7 % (32,727 frente a 29,828) y solo el 82,1 % de los tokens top-1 coinciden con la version float32; no es adecuado cuando se requiere maxima fidelidad al modelo original.
- La evaluacion se realiza sobre un unico texto de 342 tokens, una muestra demasiado pequena para conclusiones generales.
- No reduce el coste de computo: la descompresion a float32 en carga mantiene el consumo de memoria y los tiempos de inferencia similares a los del modelo original.
- Calidad y sesgos heredados de GPT-2 small: alucinaciones, texto repetitivo en generaciones largas, sesgos de genero y raza presentes en el corpus de entrenamiento, y dominio principal del ingles.
- Ventana de contexto limitada a la del GPT-2 base (1024 tokens segun el modelo original; no declarada en la ficha), insuficiente para documentos largos.
- Soporte limitado de la comunidad: 0 descargas y 0 likes en el momento de la consulta; el formato int8 por fila es propio del motor incluido y no es directamente cargable por herramientas estandar.
- Licencia MIT heredada de los pesos de OpenAI: permite uso comercial, pero el autor no ofrece garantias sobre el modelo ni sobre el motor.
- No apto para tareas que requieran tool calling, agentes, vision o razonamiento avanzado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ANANT786/gpt2-int8-numpy
- Repositorio del motor de inferencia: https://github.com/Anant-srivastav/gpt2-inference-engine
- Resultados de evaluacion de la cuantizacion: https://github.com/Anant-srivastav/gpt2-inference-engine/blob/main/results/eval_quant.txt
- Comparacion frente a `transformers`: https://github.com/Anant-srivastav/gpt2-inference-engine/blob/main/results/compare_hf.txt
- Demo en navegador (Pyodide): https://huggingface.co/spaces/ANANT786/gpt2-numpy-in-browser
- Modelo base: https://huggingface.co/openai-community/gpt2
