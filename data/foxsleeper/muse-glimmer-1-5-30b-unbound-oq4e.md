# FoxSleeper/Muse-Glimmer-1.5-30B-Unbound-oQ4e

## Resumen

Muse-Glimmer-1.5-30B-Unbound-oQ4e es una cuantización de 4 bits del modelo multimodal nokeepai/Muse-Glimmer-1.5-30B-Unbound, un transformer denso de 30B parámetros con 52 capas y vocabulario de 202.048 tokens, capaz de procesar entradas de imagen y texto (pipeline image-text-to-text). La cuantización la firma FoxSleeper mediante la herramienta oQ de oMLX, con precisión mixta que combina una base afín de 4 bits (grupo 64) con promociones por módulo a 5 y 6 bits.

El checkpoint ocupa 20,56 GB (unos 5,52 bits efectivos por peso sobre el recuento de parámetros del BF16 original) y está pensado para ejecutarse en una GPU de 23 GB como una L4 de Colab. Emplea una matriz de importancia (imatrix) de 384 muestras × 512 tokens y un mapa de sensibilidad por capa medido, aunque el refinamiento Hessiano (MACaQ) quedó omitido y no se han publicado benchmarks de calidad.

Su relevancia práctica es acotada: es un artefacto experimental de cuantización, sin evaluaciones de rendimiento publicadas y con verificaciones limitadas a comprobaciones estructurales y una generación codiciosa de 24 tokens. Se distribuye bajo licencia Apache-2.0, heredada del modelo fuente, que es de tipo "uncensored".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (image-text-to-text), 52 capas, vocabulario 202.048 |
| Parametros totales | 30B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits con promociones: 313 módulos a 4 bits, 100 a 5 bits, 5 a 6 bits; base afín 4-bit con grupo 64; ~5,52 bits efectivos por peso |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (5 shards, 20,56 GB); librería mlx |

## Arquitectura y entrenamiento

El modelo fuente es un transformer denso de 52 capas con un vocabulario de 202.048 tokens y capacidad de entrada imagen-texto. La cuantización aplicada por FoxSleeper sigue el recetario oQ4 de oMLX: cuantización afín de 4 bits con grupo de 64, asignación de precisión por módulo guiada por un mapa de sensibilidad por capa medido (128 × 256 tokens) y una imatrix de importancia (oQe) de 384 muestras × 512 tokens procedente del dataset `oqe_code_multilingual`. Incluye además un refit de escalas y sesgos por mínimos cuadrados ponderados. Los tensores del codificador de visión (809 tensores) no llevan escalas de cuantización.

La receta presenta desviaciones relevantes respecto al build de Qwen4 del que se parte: el paso de refinamiento MACaQ (Hessiano) se omitió porque el modelo no cabía en memoria y oMLX no dispone de recorrido de calibración en streaming para `muse_glimmer`; la calibración se hizo sobre un proxy uniforme de 4 bits (18,2 GB) en lugar de sobre los pesos BF16. El mapa de sensibilidad resultó plano (relación máximo/mediana de 1,6, frente a 15-50x en el build de Qwen4), por lo que las promociones son menos selectivas; las capas más sensibles son la 50, 47, 51, 49 y 48. No existen en este modelo cabeza MTP, tabla PLE n-gram ni mHC.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Capacidades multilingües: no disponibles en la información del repositorio.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento con etiquetas think: no disponible.
- Naturaleza "uncensored": el modelo fuente está sin censura, según su card.

## Casos de uso

- Prototipado de asistentes multimodales en Apple Silicon o GPU de 23 GB: el checkpoint MLX de 20,56 GB permite cargar un modelo de 30B en una L4 o en un Mac con memoria unificada suficiente, útil para validar prompts y flujos antes de pasar a pesos de mayor precisión.
- Descripción y análisis de imágenes en entornos de investigación: el pipeline image-text-to-text admite consultas sobre imágenes, adecuado para experimentos exploratorios donde no se exige exactitud de producción.
- Generación de código y texto asistida: la imatrix se calibró con un dataset de código multilingüe (`oqe_code_multilingual`), por lo que el checkpoint está sesgado hacia tareas de código, aunque sin benchmarks que lo confirmen.
- Evaluación comparativa de recetas de cuantización: al incluir el directorio `repro/` con el runner, el mapa de sensibilidad, la imatrix y los logs, sirve como referencia reproducible para estudiar el impacto de omitir el refinamiento Hessiano.
- Experimentación con modelos sin censura: para estudios sobre comportamiento de modelos "uncensored" y sus riesgos, en un entorno controlado y con supervisión.
- Despliegue en pipelines locales con mlx-vlm: la librería MLX permite inferencia nativa en Apple Silicon; se verificó una generación codiciosa de 24 tokens con texto coherente y sobre el tema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La card indica explícitamente que no se ha ejecutado ninguna evaluación de calidad (ni perplejidad ni tareas). La única comprobación end-to-end fue una generación codiciosa de 24 tokens con mlx-vlm, además de comprobaciones estructurales (sha256 de los 5 shards) y una verificación puntual de dequantización frente al modelo fuente en tensores muestreados.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 20,56 GB, por lo que se necesita una GPU con al menos ~23 GB para cargarlo íntegro; el propio autor lo ejecutó en una L4 de 23 GB.
- GPU recomendadas: NVIDIA L4 (23 GB) verificada; A100 (40/80 GB), H100 y RTX 4090 (24 GB) son candidatas por capacidad, aunque no hay pruebas publicadas con ellas.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) de forma ajustada, siempre que el runtime MLX con soporte CUDA esté disponible (`mlx[cuda13]==0.32.5` con el parche `omlx-cuda.patch`).
- Opciones de despliegue: MLX (mlx-vlm) con soporte CUDA parcheado; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato MLX no es directamente compatible con ellos.
- Latencia y throughput: no disponibles. No hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Unbound-oQ4e | 30B (sin verificar) | No disponible | MLX safetensors 4-bit mixto (20,56 GB) | Apache-2.0 | Cuantización oQ4e; sin benchmarks; refinamiento Hessiano omitido |
| nokeepai/Muse-Glimmer-1.5-30B-Unbound | 30B | No disponible | BF16 | Apache-2.0 | Modelo fuente, denso, 52 capas, uncensored |
| FoxSleeper/Qwen4-35B-A3B-Unbound-oQ4e-mtp | 35B (MoE, 3B activos según nombre) | No disponible | MLX safetensors | No disponible | Build de referencia con refinamiento Hessiano aplicado (-8,59 % de error Hessiano) |

No hay datos de rendimiento comparativo disponibles para ninguno de los tres.

## Limitaciones y advertencias

- Sin benchmarks de calidad: no hay perplejidad ni evaluaciones de tareas; el impacto de la cuantización sobre la precisión es desconocido.
- Refinamiento Hessiano omitido: la calibración se hizo sobre un proxy de 4 bits y no sobre los pesos BF16, lo que degrada la fidelidad de la imatrix y de las sensibilidades.
- Mapa de sensibilidad plano (máximo/mediana 1,6): las promociones a 5 y 6 bits son poco selectivas en comparación con el build de Qwen4.
- Verificación limitada: solo comprobaciones estructurales, muestreo de dequantización y una generación de 24 tokens.
- Modelo fuente "uncensored": puede producir contenido sensible; requiere filtros y supervisión en producción.
- Licencia Apache-2.0: permite uso comercial, pero el modelo fuente es uncensored y su card debe consultarse para condiciones adicionales.
- Compatibilidad restringida: formato MLX con parche CUDA no oficial; no funciona directamente en vLLM, llama.cpp, Ollama ni TGI.
- Contexto e idiomas no documentados: no se puede planificar un despliegue en producción sin conocer la ventana de contexto real.
- Recuento de parámetros sin verificar: el tamaño de 30B procede del nombre del modelo, no de un recuento confirmado.

## Enlaces

- Hugging Face: https://huggingface.co/FoxSleeper/Muse-Glimmer-1.5-30B-Unbound-oQ4e
- Modelo base: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Herramienta oMLX: https://github.com/jundot/omlx
- Build de referencia Qwen4: https://huggingface.co/FoxSleeper/Qwen4-35B-A3B-Unbound-oQ4e-mtp
