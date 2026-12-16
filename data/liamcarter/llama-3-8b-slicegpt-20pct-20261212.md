# LiamCarter/Llama-3-8B-SliceGPT-20pct-20261212

## Resumen

Llama-3-8B-SliceGPT-20pct-20261212 es un checkpoint derivado de meta-llama/Meta-Llama-3-8B al que se ha aplicado una poda estructurada del 20 % mediante el metodo SliceGPT. Lo publica el usuario LiamCarter en Hugging Face como linea base reproducible de experimentos de compresion, con el objetivo de reducir el coste computacional y de memoria del modelo original sin reentrenar los pesos restantes.

El modelo parte de la arquitectura transformer densa de Llama 3 8B (8.000 millones de parametros, ventana de contexto de 8.192 tokens en el modelo base) y elimina dimensiones de las matrices de proyeccion siguiendo la formulacion de SliceGPT, que aplica rotaciones ortogonales para que las filas o columnas podadas puedan eliminarse de forma estructurada y compatible con hardware denso. El resultado se distribuye como un diccionario de estado y una configuracion de slicing, no como un checkpoint estandar de Transformers.

Su relevancia es metodologica: sirve como referencia para comparar tecnicas de poda estructurada sobre Llama 3 8B y para validar pipelines de carga personalizados. El repositorio ocupa 14,4 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3), con dimensiones podadas mediante SliceGPT |
| Parametros totales | 8.000 millones en el modelo base; el numero exacto tras la poda del 20 % no esta disponible |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens (heredada del modelo base; no se indica modificacion) |
| Tipos de cuantizacion | No disponible (el checkpoint se publica en precision de entrenamiento; no se documentan versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible en la model card; el modelo base declara soporte multilingue amplio |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | Diccionario de estado SliceGPT (.pt) mas fichero .json de configuracion de slicing; no es un checkpoint estandar de Transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3 8B: transformer decoder-only con atencion por grupos (GQA), activacion SwiGLU, normalizacion RMSNorm y embeddings rotatorios (RoPE). SliceGPT no anade capas ni cambia el tipo de bloque: aplica transformaciones ortogonales a las matrices de pesos para que las dimensiones redundantes queden alineadas y puedan eliminarse de forma estructurada, reduciendo el ancho de las proyecciones de atencion y de las capas feed-forward. La reconstruccion de las dimensiones recortadas y de los atajos residuales debe hacerse antes de cargar el diccionario de estado, segun indica la propia model card.

No hay reentrenamiento ni ajuste fino posterior a la poda: el proceso documentado es unicamente la poda, ejecutada el 12 de diciembre de 2026 entre las 19:31:43 y las 20:04:17 (hora de Pekin), con una duracion de 1.954 segundos. La model card advierte de que el 20 % es el valor solicitado al metodo y puede diferir de la fraccion real de parametros eliminados. No se documentan datos de entrenamiento adicionales, ni fases de RLHF/DPO, ni innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autoregresiva en el rango de capacidades del modelo base Llama 3 8B.
- Razonamiento, resolucion de problemas matematicos y generacion de codigo heredados del modelo base, presumiblemente degradados de forma proporcional a la poda (no se aportan mediciones).
- Soporte de tool calling y function calling segun el formato de chat de Llama 3, siempre que el pipeline de carga personalizado reproduzca correctamente el tokenizador y la configuracion de slicing.
- Capacidad multilingue heredada del modelo base; la model card no detalla la lista de idiomas.
- No se documentan modos especiales como thinking mode, vision, audio ni capacidades de agente multi-paso verificadas tras la poda.

## Casos de uso

- Linea base de investigacion en compresion: el checkpoint sirve para medir la degradacion de perplejidad y de benchmarks frente a Llama 3 8B sin poda, y para comparar SliceGPT con otras tecnicas de poda estructurada en el mismo modelo base.
- Validacion de pipelines de carga SliceGPT: permite comprobar que la reconstruccion de dimensiones recortadas y atajos residuales funciona antes de desplegar variantes podadas mas agresivas en produccion.
- Inferencia con restricciones de memoria: al reducir el ancho de las proyecciones, el modelo ocupa menos VRAM que el 8B original, lo que facilita ejecutarlo en GPU de gama media una vez convertido a un formato de inferencia estandar.
- Experimentos de destilacion o recuperacion: puede emplearse como inicializacion para ajuste fino de recuperacion de calidad tras la poda, comparando curvas de recuperacion con el modelo base.
- Evaluacion de robustez ante poda: util para estudiar que tareas (codigo, matematicas, multilingue) sufren mas con una poda del 20 % y disenar estrategias de poda selectiva por capa.
- Docencia y reproduccion: el repositorio incluye provenance.json con revision del modelo base y marcas temporales, lo que facilita reproducir el experimento en entornos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye mediciones de MMLU, HumanEval, GSM8K ni de perplejidad antes o despues de la poda.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica para el checkpoint podado. Como referencia, Llama 3 8B en FP16 requiere aproximadamente 16 GB de VRAM; en cuantizacion de 8 bits, unos 8-9 GB; en 4 bits, unos 5-6 GB. La poda del 20 % reduce estas cifras, pero no se documenta el ahorro exacto.
- GPU recomendadas: no disponibles para este checkpoint. Para el modelo base se usan habitualmente A100 40/80 GB, H100 y, en cuantizacion, RTX 4090 (24 GB) o RTX 3090 (24 GB).
- Cabe en GPU de consumo: probablemente si, tras convertir a un formato de inferencia estandar y cuantizar, aunque no hay datos publicados para esta variante.
- Opciones de despliegue: la model card indica explicitamente que no es un checkpoint estandar de Transformers y que requiere el cargador de modelos recortados de SliceGPT con su .json de slicing y los pesos .pt. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI; seria necesario exportar primero a un formato estandar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3-8B-SliceGPT-20pct-20261212 | 8B base, 20 % podado (exacto no disponible) | 8.192 tokens | Sin benchmarks publicados | llama3 | Hugging Face, formato SliceGPT (.pt + .json) |
| meta-llama/Meta-Llama-3-8B | 8B | 8.192 tokens | Benchmarks publicados por Meta | llama3 | Hugging Face, safetensors estandar |
| Llama-3.1-8B | 8B | 128.000 tokens | Benchmarks publicados por Meta | llama3 | Hugging Face, safetensors estandar |
| Mistral-7B-v0.3 | 7,2B | 32.000 tokens | Benchmarks publicados por Mistral | Apache 2.0 | Hugging Face, safetensors estandar |

La comparativa se limita a modelos de tamano y categoria equivalentes; no se dispone de resultados que permitan situar el rendimiento del checkpoint podado frente a estas alternativas.

## Limitaciones y advertencias

- La model card advierte de que el 20 % es la tasa solicitada al metodo y puede no coincidir con la fraccion real de parametros eliminados; no se publica el recuento efectivo.
- No es un checkpoint estandar de Transformers: requiere un cargador SliceGPT especifico con la configuracion .json y los pesos .pt, lo que complica su uso directo en pipelines habituales.
- No se documentan evaluaciones de calidad tras la poda, por lo que se desconoce la degradacion real en razonamiento, codigo y multilingue.
- La licencia llama3 impone restricciones de uso comercial y obligaciones de atribucion y de politica de uso aceptable; conviene revisar LICENSE, Notice y USE_POLICY.md incluidos en el repositorio.
- Riesgo de alucinacion: no evaluado para este checkpoint; el modelo base ya presenta alucinaciones en tareas de conocimiento factual.
- Idiomas soportados: no documentados en la model card; el modelo base declara soporte multilingue amplio, pero la poda podria afectar de forma desigual a idiomas con menos representacion.
- Sesgos conocidos: no documentados para esta variante; se heredan los del modelo base.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia de uso comunitario ni de validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LiamCarter/Llama-3-8B-SliceGPT-20pct-20261212
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B
- Ficheros incluidos en el repositorio: provenance.json, LICENSE, Notice, USE_POLICY.md (referenciados en la model card)
- No se han encontrado otros enlaces (paper, blog, repositorio de codigo o demo) en la informacion disponible.
