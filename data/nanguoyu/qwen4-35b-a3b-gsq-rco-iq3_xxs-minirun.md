# nanguoyu/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-minirun

## Resumen

Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-minirun es un contenedor Minirun (format_version 3) publicado por el usuario nanguoyu que reempaqueta de forma literal y bit-exacta el release GGUF MIT de ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF. No se trata de un modelo entrenado por el autor: es un artefacto de distribución derivado del modelo base Qwen4-35B-A3B, una arquitectura MoE de 35.000 millones de parámetros totales con 3.000 millones activos, cuantizado en IQ3_XXS junto a un componente n-gram en Q8_0.

El contenedor copia sin recuantizar cada superbloque GGML y cada payload de tensor de los ficheros GGUF originales dentro de flujos deterministas alineados a página, con bundles de expertos EXPB v3 y páginas de filas de n-gram MNRNENG1 v3. Ocupa 37,47 GB repartidos en 90 ficheros (85 payloads de manifiesto más metadatos) y está etiquetado para Metal, macOS e iOS.

Su relevancia es acotada: sirve para validación y benchmarking de la pila de ejecución Minirun sobre Apple Silicon (M1 Max y superiores), ya que el propio autor indica que todavía no está fijado en el catálogo de la Minirun App. Para el desarrollador generalista, el artefacto de referencia a evaluar es el GGUF original de ISTA-DASLab con licencia MIT.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) del modelo Qwen4-35B-A3B; contenedor Minirun v3 con bundles EXPB v3 y páginas n-gram MNRNENG1 v3 |
| Parametros totales | 35B (según denominación del modelo base) |
| Parametros activos | 3B (según denominación A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_XXS (pesos principales) + n-gram Q8_0 |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | Contenedor Minirun formato v3; payloads GGML/GGUF copiados sin recuantizar |
| Tamano total | 37,47 GB en 90 ficheros (85 payloads de manifiesto + metadatos) |
| Modelo base | ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF (relación: adapter) |
| Plataformas objetivo | Metal, macOS, iOS |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con mezcla de expertos (MoE) denominado Qwen4-35B-A3B: 35.000 millones de parámetros totales de los que se activan 3.000 millones por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamaño. La cuantización GSQ-RCO (asociada a ISTA-DASLab) produce pesos IQ3_XXS a partir del modelo original, complementados con un fichero n-gram en Q8_0 empleado para predicción de tokens de n-grama.

El artefacto descrito aquí no contiene entrenamiento ni ajuste adicionales. El autor declara explícitamente que no hay autouantización: cada superbloque GGML y cada tensor se copia literalmente de los GGUF MIT de origen a flujos deterministas alineados a página, manteniendo la correspondencia bit a bit. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni sobre si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de texto en la arquitectura Qwen4-35B-A3B base; la información disponible no documenta capacidades específicas verificadas en este contenedor.
- Inferencia MoE con activación de 3B parámetros por token, orientada a una huella de memoria reducida respecto a un denso de 35B.
- Formato pensado para ejecución sobre Metal en macOS e iOS.
- Soporte de n-gramas mediante el componente ngram-Q8_0 incluido en el repositorio.
- Tool calling, function calling, modo thinking, visión, audio y capacidades de agente: no disponibles en la información proporcionada.

## Casos de uso

- Validación de la pila Minirun en Apple Silicon: el contenedor está publicado para verificación y benchmarking sobre M1 Max con Metal, de modo que un equipo de infraestructura puede comprobar la carga, el mapeo a memoria y la salida bit-exacta frente a los GGUF de referencia.
- Pruebas de integración de la Minirun App: aunque el autor indica que aún no está fijado en el catálogo, sirve como artefacto candidato para validar el flujo de manifiestos de 90 ficheros antes de su promoción.
- Portabilidad de pesos GGUF a formato de páginas determinísticas: permite verificar reproducción bit a bit de tensores y superbloques, útil para auditoría de integridad de artefactos cuantizados.
- Despliegue local en portátiles con Apple Silicon: con 37,47 GB de pesos IQ3_XXS, es viable en equipos con memoria unificada de 64 GB o superior, permitiendo usos de generación de texto sin GPU dedicada.
- Benchmarking de throughput de MoE cuantizado a IQ3_XXS sobre Metal: comparar latencia por token frente a otros formatos (Q4_K_M, etc.) para decidir el formato de producción.
- Pruebas de evaluación de calidad de cuantización IQ3_XXS: comparar las salidas del contenedor con las del modelo de mayor precisión para medir la degradación introducida por la cuantización de 3 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos ocupan 37,47 GB en disco; en inferencia hay que añadir la caché KV (no cuantificada en la información disponible) y overhead del runtime, por lo que se recomienda al menos 48 GB de memoria unificada y, de forma realista, 64 GB.
- GPU recomendadas: Apple M1 Max o superiores con Metal (plataforma declarada por el autor); no se documenta soporte en A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: encaja en Mac con Apple Silicon de 64 GB; en GPUs consumer de 24 GB (RTX 4090) no cabe con esta cuantización sin offload.
- Opciones de despliegue: runtime Minirun (formato v3, Metal/macOS/iOS); la inferencia con llama.cpp, Ollama, vLLM o TGI no está indicada para este contenedor concreto y requeriría usar el GGUF original de ISTA-DASLab.
- Latencia y throughput: no disponibles; el autor publica el artefacto precisamente para medirlos en M1 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Formato |
|---|---|---|---|---|---|
| nanguoyu/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-minirun | 35B totales / 3B activos | no disponible | no disponible | MIT | Minirun v3 |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | no disponible | MIT | GGUF (2 shards IQ3_XXS + n-gram Q8_0) |
| Qwen4-35B-A3B (modelo original) | 35B totales / 3B activos | no disponible | no disponible | no disponible | safetensors (previsible, no confirmado) |

La única diferencia verificable entre las tres opciones es el formato de empaquetado y la plataforma objetivo: el contenedor Minirun añade bundles de expertos EXPB v3 y páginas n-gram MNRNENG1 v3 alineadas a página para Metal, mientras que el GGUF de origen es directamente consumible por runtimes GGUF habituales.

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 likes: no hay evidencia pública de uso ni validación por terceros.
- El autor declara que el artefacto no está fijado en el catálogo de la Minirun App; su estado es experimental, orientado a verificación en M1 Max.
- Repositorio de 37,47 GB en 90 ficheros: requiere gestión cuidadosa de manifiestos y almacenamiento, y no se distribuye como un único shard.
- La cuantización IQ3_XXS es agresiva (entorno a 3 bits); cabe esperar degradación de calidad frente al modelo sin cuantizar, aunque no hay datos publicados que la cuantifiquen.
- No hay información sobre idiomas soportados ni longitud de contexto en la información proporcionada.
- Licencia MIT declarada en el repositorio, heredada del modelo base; conviene verificar las condiciones del autor original de Qwen4 antes de uso comercial en producción.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- No se documenta pipeline ni tarea asociada; el campo pipeline figura como no disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nanguoyu/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-minirun
- Modelo base (GGUF MIT): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
