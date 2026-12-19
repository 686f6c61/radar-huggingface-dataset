# CBNCBN/DeepSeek-V4.1-Flash-1214-oQ2.5e-mtp-lessthink

## Resumen

DeepSeek-V4.1-Flash-1214-oQ2.5e-mtp-lessthink es un modelo derivado de `mlx-community/DeepSeek-V4.1-Flash-1214-oQ2.5e-mtp`, publicado por el usuario CBNCBN el 19 de diciembre de 2026. No es un entrenamiento nuevo ni un ajuste fino convencional: es una edicion de pesos (weight editing) que elimina una unica direccion de "reflexion / segunda adivinacion" del residual stream del modelo base. El objetivo es reducir el gasto de tokens de razonamiento sin degradar la precision.

La edicion se aplica sobre la cuantizacion existente (oQ, 2.5 bits efectivos con mezcla de precision) sin disponer de los pesos originales en punto flotante: se conservan escalas y sesgos de la cuantizacion y solo se modifican los codigos enteros, redondeando sobre la rejilla propia del formato. El resultado es un reemplazo directo del cuantizado original: mismos archivos, misma configuracion, mismo soporte en oMLX y MLX, y misma velocidad de decodificacion (60,1 frente a 60,7 tok/s en contexto corto; 76,4 frente a 71,8 tok/s a 26K).

Su relevancia es metodologica y practica: demuestra que es posible calibrar el sobre-razonamiento de un modelo de razonamiento mediante edicion direccional en el residual stream, aplicada directamente sobre pesos cuantizados, con una reduccion consistente de tokens de salida de entre el 11 % y el 47 % segun el benchmark. El repositorio ocupa 236,9 GB en formato safetensors para MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y capas de borrador MTP/DSpark; dimension de residual 5120 (según `direction_r.npy`, 5120 x float32) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se han medido inferencias a 26K tokens) |
| Tipos de cuantizacion | oQ 2.5e (cuantizacion propia de oMLX, con escalas y sesgos por bloque; filas Engram en mxfp8/e4m3) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (54 shards; 51 editados, 3 identicos al origen) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de DeepSeek-V4.1-Flash en su variante cuantizada por mlx-community con la herramienta oQ (jundot/omlx). Se trata de un transformer con mezcla de expertos: la edicion afecta a los escritores del residual stream, es decir, a las proyecciones de salida de atencion (`wo_b`), a las down-projections de expertos compartidos y enrutados (`w2`), a las filas de valor de Engram y a los embeddings de token. Las capas de borrador MTP/DSpark no se editan.

El metodo sigue la linea de SEAL (Chen et al., 2025, *SEAL: Steerable Reasoning Calibration of Large Language Models for Free*). A partir de 144 trazas de razonamiento generadas por el propio modelo sobre problemas de MATH y LiveCodeBench, se segmentan los parrafos y se etiquetan con palabras marcadoras en tres clases: reflexion ("wait", "hmm", "let me double-check"), transicion ("alternatively", "another approach") y ejecucion. Se calcula la direccion r = media(reflexion ∪ transicion) − media(ejecucion) en el residual stream (entrada HC) de la capa 24, dentro del motor de inferencia. Despues se aplica a cada escritor W la proyeccion W ← W − r rᵀ W.

La innovacion tecnica clave es que la edicion se realiza dentro de la cuantizacion existente, sin los pesos FP originales: se redondea a la rejilla del cuantizador y se ajustan los codigos mas baratos por columna hasta eliminar la proyeccion sobre r, con un residuo inferior al 1,2 % del componente original en cada tipo de escritor. La componente r en el residual stream cae aproximadamente 400 veces, mientras que el resto del residual difiere entre un 14 % y un 19 % (coseno 0,985). No se reporta informacion sobre datos de preentrenamiento, numero de tokens, composicion del dataset ni fases de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto y razonamiento extendido en modo thinking, con presupuesto de tokens configurable (el autor usa 16K como ajuste diario).
- Razonamiento matematico competitivo: evaluado en AIME 2025 y 2026 y en un subconjunto de MATH-500.
- Generacion de codigo: evaluado en LiveCodeBench v6 en dificultad hard.
- Razonamiento cientifico de nivel avanzado: evaluado en GPQA-Diamond.
- Uso de herramientas y function calling: evaluado en BFCL con temperatura 0.
- Trabajo agentico multi-paso sobre repositorios: evaluado en tareas de repositorio con 45 minutos de limite de tiempo.
- Decodificacion especulativa mediante capas de borrador MTP/DSpark, con tasa de aceptacion sin cambios respecto al modelo base.
- Reduccion de sobre-razonamiento: menos tokens de reflexion y segunda comprobacion, sin perdida de precision medida.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico en produccion: el modelo mantiene 59/60 aciertos en AIME 2025+2026 con un 19 % menos de tokens de salida y un 25 % menos de tokens medianos por tarea, lo que reduce coste y latencia en pipelines de resolucion de problemas matematicos.
- Generacion de codigo asistida: en LiveCodeBench v6 hard pasa de 31 a 32 aciertos con un 11 % menos de tokens, adecuado para integracion en asistentes de programacion donde el coste por respuesta importa.
- Razonamiento cientifico y QA de dominio: en GPQA-Diamond sube de 178 a 181 aciertos con un 37 % menos de tokens y un 47 % menos de mediana por tarea, util en sistemas de soporte a investigacion que necesitan respuestas verificadas con presupuesto acotado.
- Agentes autonomos sobre repositorios: en 4 tareas agenticas con 3 ejecuciones cada una y 45 minutos de limite, el modelo editado completa 10/12 frente a 8/12 del original, con un 31 % menos de tokens y solo 7 ejecuciones que agotan el tiempo frente a 0 del original; encaja en agentes de edicion de codigo con presupuesto de tiempo estricto.
- Function calling en asistentes: con BFCL a temperatura 0 obtiene 26/30 frente a 27/30 del original; es util en orquestadores de herramientas donde el ahorro de tokens compensa la pequena diferencia, aunque debe revisarse el caso `simple_379` (rellena un argumento `timezone` opcional que la referencia espera vacio).
- Despliegue local en Apple Silicon: al ser un cuantizado MLX de 236,9 GB que cabe en un Mac Studio de 256 GB, sirve para inferencia privada en estacion de trabajo con oMLX, con la misma velocidad de decodificacion que el modelo base.
- Evaluacion de tecnicas de steering: el repositorio incluye `direction_r.npy` y `bake.py`, lo que permite reproducir la edicion bit a bit y usarla como referencia para experimentos de calibracion de razonamiento en otros modelos.

## Benchmarks y rendimiento

Resultados publicados por el autor (una ejecucion por modelo, oMLX 0.8.6rc2, reasoning high, thinking budget 16K, MTP activado, T 1.0 / top_p 1.0):

| Benchmark | Original correcto | Editado correcto | Tokens de salida | Mediana por tarea |
|---|---|---|---|---|
| AIME 2025 + 2026 (60) | 59 | 59 | −19 % | −25 % |
| LiveCodeBench v6, hard (40) | 31 | 32 | −11 % | −19 % |
| GPQA-Diamond (198) | 178 | 181 | −37 % | −47 % |
| MATH-500 subset (50, sin budget) | 48 | 49 | −20 % | no disponible |
| Tareas agenticas de repo (4 × 3 ejecuciones, 45 min) | 8/12 | 10/12 | −31 % | 0 frente a 7 ejecuciones que agotan el tiempo |
| BFCL (30, T 0) | 27 | 26 | no disponible | no disponible |

El autor advierte que las diferencias por tarea (8 victorias frente a 4 derrotas en los conjuntos publicos) estan dentro del ruido de una unica ejecucion a T 1.0; la senal consistente es la reduccion de tokens. La velocidad de decodificacion no cambia: 60,1 frente a 60,7 tok/s en contexto corto y 76,4 frente a 71,8 tok/s a 26K.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 236,9 GB en safetensors; la inferencia requiere un equipo con al menos esa capacidad mas margen para el contexto y las capas KV. El autor lo ejecuta en un Apple Mac Studio con 256 GB de memoria unificada.
- GPU recomendadas: no se han publicado pruebas en GPU NVIDIA; el formato es MLX, orientado a Apple Silicon. No cabe en GPU de consumo (RTX 4090, 24 GB) ni en A100 de 80 GB en esta cuantizacion.
- Cabe en consumer GPU: no.
- Opciones de despliegue: oMLX 0.8.6rc2 y MLX (libreria `mlx`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 60,1 tok/s en contexto corto y 76,4 tok/s a 26K con MTP activado en el hardware del autor. El proceso `bake.py` para reproducir la edicion consume aproximadamente 100 GB de RSS pico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-oQ2.5e-mtp-lessthink (este) | no disponible (cuantizado oQ 2.5e, repo 236,9 GB) | no disponible | AIME 59/60, LCB 32/40, GPQA 181/198, BFCL 26/30 | MIT | Hugging Face, MLX/oMLX |
| mlx-community/DeepSeek-V4.1-Flash-1214-oQ2.5e-mtp (base) | no disponible (mismo tamano) | no disponible | AIME 59/60, LCB 31/40, GPQA 178/198, BFCL 27/30 | MIT (heredada) | Hugging Face, MLX/oMLX |
| Otros modelos de la familia DeepSeek-V4.1-Flash | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa con datos es frente al cuantizado original: misma arquitectura, mismo tamano y misma velocidad, con reduccion de tokens de salida del 11 % al 47 % y precision igual o superior en cuatro de los cinco conjuntos publicos.

## Limitaciones y advertencias

- Todos los benchmarks publicos son una unica ejecucion por modelo a T 1.0; las diferencias por tarea deben tratarse como ruido y no como mejora de capacidad.
- El autor no afirma que el modelo sea mas inteligente que el original, solo igual de preciso con menos tokens.
- Diferencia conocida en BFCL: en el caso `simple_379` el modelo editado rellena un argumento `timezone` opcional que la referencia espera vacio, reproducible a T 0; los demas fallos de BFCL son compartidos con el original.
- La edicion modifica el residual stream en un 14-19 % (coseno 0,985) fuera de la direccion eliminada, por lo que pueden aparecer cambios de comportamiento no medidos en los benchmarks publicados.
- El modelo solo se ha validado en MLX/oMLX sobre Apple Silicon; no hay datos de despliegue en GPU NVIDIA ni en motores como vLLM o llama.cpp.
- Requiere hardware con al menos 256 GB de memoria unificada para ejecutar el cuantizado completo; no es desplegable en GPU de consumo.
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos del modelo base en la documentacion proporcionada.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en produccion.
- El repositorio no tiene descargas ni likes en el momento de la consulta; es un artefacto de investigacion sin validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CBNCBN/DeepSeek-V4.1-Flash-1214-oQ2.5e-mtp-lessthink
- Modelo base: https://huggingface.co/mlx-community/DeepSeek-V4.1-Flash-1214-oQ2.5e-mtp
- Herramienta de cuantizacion oQ: https://github.com/jundot/omlx
- Referencia del metodo SEAL: Chen et al., 2025, *SEAL: Steerable Reasoning Calibration of Large Language Models for Free* (sin enlace directo en la informacion proporcionada)
- Archivos incluidos en el repo: `direction_r.npy`, `bake.py`, `SHA256SUMS`, `SHA256SUMS-source`
