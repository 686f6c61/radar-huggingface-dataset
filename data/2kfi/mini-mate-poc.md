# 2kfi/mini-mate-PoC

## Resumen

Mini-Mate PoC es un repositorio de checkpoints de arquitectura (denominados por el autor "architecture smoke checkpoints") asociado al proyecto de investigación Mini-Mate coding-agent, publicado por el usuario 2kfi en Hugging Face. No se trata de un modelo entrenado ni de un modelo utilizable para generación de código o razonamiento: sus tensores son valores de inicialización pseudoaleatorios deterministas exportados a partir de las formas del modelo implementado en PyTorch. Su propósito declarado es validar el almacenamiento, la conversión a GGUF, la cuantización Q8_0 y Q4_K_M, y el escalado de tamano entre variantes.

El repositorio incluye tres variantes de distinto tamano: Tiny (302.521.632 parámetros), Medium (597.194.048 parámetros) y Large (1.073.513.792 parámetros). Cada una se distribuye en formato GGUF con tres artefactos: F16 (fuente de cuantización), Q8_0 y Q4_K_M. La arquitectura se etiqueta como MoE con hybrid-attention y componentes recurrentes, orientada al dominio de agentes de código, aunque no hay evidencia de entrenamiento real.

La relevancia de este repositorio es limitada y de carácter experimental: sirve como prueba de concepto de infraestructura (formato GGUF, pipeline de cuantización con llama.cpp en CPU) para una arquitectura propia, no como modelo de producción. El autor advierte explícitamente de que no debe usarse para afirmar calidad de código, razonamiento o rendimiento en benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con hybrid-attention y componentes recurrentes (según tags del autor); contenedor GGUF de tipo `llama` |
| Parametros totales | Tiny: 302.521.632; Medium: 597.194.048; Large: 1.073.513.792 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M (con fallbacks a K-quants de mayor precisión en tensores incompatibles con bloques Q4_K) |
| Idiomas soportados | no disponible |
| Licencia | other (sin términos concretos publicados en la información disponible) |
| Formato de pesos | GGUF (F16, Q8_0, Q4_K_M) y config.json con metadatos de arquitectura |

## Arquitectura y entrenamiento

La arquitectura se describe mediante los tags del repositorio como MoE (mixture of experts) con hybrid-attention y componentes recurrentes, en el marco de un proyecto de agentes de código. Los ficheros GGUF emplean el contenedor de arquitectura `llama` para que la herramienta oficial `llama-quantize` pueda procesar el conjunto de tensores personalizado de Mini-Mate; sin embargo, la inferencia requiere el runtime propio del proyecto, no basta con llama.cpp estándar. El modelo MTP (multi-token prediction, presumiblemente) es independiente del modelo principal y no está incluido en estos ficheros.

No hay entrenamiento: los tensores son inicializaciones pseudoaleatorias deterministas derivadas de las formas del modelo en PyTorch. Por tanto, no existen datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF/DPO que reportar. La cuantización se ejecutó en CPU sobre Kaggle con el binario oficial `llama-quantize`, y los checksums SHA-256 y tiempos de cuantización se registran en `quantization-manifest.json`.

## Capacidades

- No dispone de capacidades funcionales de generación: al no estar entrenado, no produce texto, código ni razonamiento con calidad utilizable.
- El autor prohíbe explícitamente usar los ficheros para afirmar calidad de código, razonamiento o rendimiento en benchmarks.
- Soporte de tool calling / function calling: no disponible (no verificable sin entrenamiento).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidad especial declarada a nivel de proyecto: arquitectura híbrida con atención y recurrencia, y un componente MTP separado no incluido en estos ficheros.
- Utilidad real: validación de formas de tensores, conversión a GGUF, cuantización y escalado de tamano entre variantes.

## Casos de uso

- Validación de pipelines de conversión a GGUF: usar los artefactos F16 como entrada para comprobar que una herramienta de conversión acepta el conjunto de tensores personalizado de Mini-Mate antes de invertir en entrenamiento.
- Pruebas de cuantización con llama.cpp: ejecutar `llama-quantize` sobre los F16 y comparar los logs de fallback de tensores a K-quants de mayor precisión para ajustar las formas de los tensores.
- Verificación de checksums y reproducibilidad: emplear `quantization-manifest.json` para auditar que los artefactos Q8_0 y Q4_K_M se generaron de forma determinista en CPU.
- Benchmark de escalado de tamano: comparar tiempos de carga, conversión y cuantización entre Tiny, Medium y Large para dimensionar infraestructura antes de entrenar.
- Desarrollo del runtime propio: integrar los checkpoints en el runtime del proyecto para depurar la carga de tensores, la atención híbrida y los componentes recurrentes sin depender de pesos entrenados.
- Pruebas de integración en CI: usar los ficheros Tiny como fixture ligero para tests automáticos de almacenamiento y compatibilidad de formato en pipelines de integración continua.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica expresamente que estos checkpoints no deben usarse para afirmar rendimiento en benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable, ya que no hay runtime publicado con requisitos documentados. Como referencia de orden de magnitud, los tamanos (302M a 1.073M de parámetros) son compatibles con GPU de consumo en cuantizaciones Q4_K_M y Q8_0.
- GPU recomendadas: no disponible. Por tamano, las variantes Tiny y Medium caben previsiblemente en GPUs de consumo; la variante Large requeriría comprobación con el runtime del proyecto.
- Cabe en GPU de consumo: probablemente sí para Tiny y Medium en Q4_K_M/Q8_0; sin confirmación oficial.
- Opciones de despliegue: llama.cpp y Ollama no son suficientes por sí solos, ya que Mini-Mate requiere el runtime del proyecto para la inferencia. vLLM y TGI no están soportados según la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría con datos verificables de parámetros, contexto, rendimiento y licencia. Los checkpoints de Mini-Mate PoC no son funcionalmente equivalentes a modelos entrenados de tamano similar, por lo que una comparación de rendimiento carecería de base.

## Limitaciones y advertencias

- No es un modelo entrenado: los tensores son inicializaciones pseudoaleatorias deterministas; cualquier salida generada carecerá de calidad.
- Prohibido por el autor presentar estos ficheros como evidencia de calidad de código, razonamiento o benchmarks.
- Requiere el runtime propio del proyecto; no funciona con llama.cpp estándar pese a usar el contenedor GGUF `llama`.
- El componente MTP no está incluido en estos ficheros.
- Algunos tensores caen a K-quants de mayor precisión durante la cuantización Q4_K_M; el nombre del fichero indica la mezcla solicitada, no la real.
- Licencia "other" sin términos concretos publicados: no se puede confirmar el uso comercial.
- Idiomas soportados no documentados.
- Sin datos de sesgos, alucinación o limitaciones de contexto, al no existir entrenamiento ni evaluación.
- Fecha de creación del repositorio (2026-12-05) posterior a la fecha actual de referencia habitual; conviene verificar la vigencia del artefacto antes de usarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/2kfi/mini-mate-PoC
- Código fuente y flujo de trabajo en Kaggle: `arkankf/mini-mate-poc-code`
- Notebook del PoC de coding: `arkankf/mini-mate-coding-poc-2x-t4`
- No se han encontrado en la búsqueda web papers, blogs, repositorios públicos ni demos adicionales.
