# auRose94/Qwen2.5-1.5B-Instruct-waeq-pchip-6bit

## Resumen

Qwen2.5-1.5B-Instruct-waeq-pchip-6bit es una versión cuantizada del modelo Qwen2.5-1.5B-Instruct de Alibaba, publicada por el desarrollador independiente auRose94. No se trata de una cuantización convencional (GPTQ, AWQ o GGUF), sino de una codificación basada en "weights-as-equations": los pesos no se almacenan como matrices de números, sino como pequeñas curvas monótonas PCHIP (interpolación cúbica de Hermite por tramos) más coordenadas empaquetadas en bits, con una trayectoria continua de profundidad por grupo de capas. El resultado es un archivo de 1,14 GiB que codifica 1,54B de parámetros a 6,25 bits por parámetro.

El modelo base es un transformer decoder-only de 1.500 millones de parámetros con contexto de 32.768 tokens, entrenado por Alibaba y publicado bajo licencia Apache 2.0. La relevancia de esta variante es metodológica: demuestra que es posible comprimir un checkpoint a aproximadamente 2,56 veces menos que el original en FP16 manteniendo una calidad estadísticamente indistinguible en la evaluación realizada por el autor, con una ratio de perplejidad de 1,010x y una coincidencia top-1 del 93,0% frente al original.

La librería necesaria para cargarlo (`waeq`, v0.3.0, licencia MIT) es específica y no está integrada en los ecosistemas habituales (transformers, vLLM, llama.cpp), lo que limita su uso a entornos experimentales. La evaluación es en CPU y con un conjunto de validación pequeño, por lo que los datos de rendimiento deben interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-1.5B-Instruct); codificación weights-as-equations con codec `spline_quantile` (curva PCHIP monótona de 8 nudos por página de 512 pesos, coordenadas de 6 bits) |
| Parametros totales | 1,54B (1.500 millones en el modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información del archivo; el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens |
| Tipos de cuantizacion | 6,25 bits por parámetro (6-bit PCHIP, round-to-nearest sin compensación de error); archivo de 1,14 GiB, 2,56x menor que FP16 |
| Idiomas soportados | no disponible (heredados del modelo base: multilingüe, con foco en inglés y chino) |
| Licencia | Apache 2.0 (código waeq bajo MIT) |
| Formato de pesos | `.waeq` (archivo `v2_hybrid_pchip_6b.waeq`); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 1,5B parámetros de la familia Qwen2.5, entrenado por Alibaba con datos multilingües y ajustado por instrucciones (SFT y preferencias). Sobre ese checkpoint, auRose94 aplica una codificación propia: cada página de 512 pesos se representa como una curva cuantílica PCHIP monótona de 8 nudos más coordenadas de 6 bits, y cada grupo de capas incorpora además una trayectoria continua de profundidad. El archivo contiene 7 grupos de trayectoria y 142 tensores independientes.

La cuantización es exclusivamente round-to-nearest: no se emplearon datos de calibración ni mecanismos de compensación de error tipo GPTQ o AWQ. Los pesos se materializan por capa en tiempo de ejecución, de modo que el ahorro es de almacenamiento y de huella en carga, no de ancho de banda de memoria por token. La validación se realizó únicamente en CPU en fp32; la ruta de síntesis en GPU tiene una prueba unitaria pero no benchmarks publicados.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados del modelo base Qwen2.5-1.5B-Instruct.
- Generación de código y resolución de problemas matemáticos básicos, según las capacidades del modelo base.
- Soporte multilingüe (inglés, chino y otros idiomas del modelo base); el conjunto exacto no está documentado en esta ficha.
- Instrucciones multi-turno y seguimiento de formato, propio de un modelo ajustado por instrucciones.
- Tool calling y function calling: capacidad del modelo base, no verificada específicamente en esta variante cuantizada.
- Generación greedy reproducible mediante el comando `waeq generate --greedy`.
- Verificación de integridad del archivo mediante `waeq inspect --verify` (SHA-256 del payload y del archivo).

## Casos de uso

- Experimentación con técnicas de compresión de pesos: sirve para investigar codificaciones weights-as-equations frente a cuantizaciones clásicas, comparando perplejidad y coincidencia top-1 con el checkpoint original.
- Despliegue en entornos con almacenamiento muy limitado: el archivo de 1,14 GiB permite almacenar un modelo de 1,5B en dispositivos con poca capacidad de disco, a costa de materializar pesos por capa en ejecución.
- Prototipado de asistentes conversacionales ligeros: el modelo base está ajustado por instrucciones y puede gestionar diálogos multi-turno en pruebas de concepto con recursos reducidos.
- Generación de texto en pipelines de investigación reproducibles: el comando `waeq generate` con modo greedy y semilla fija facilita la reproducibilidad de experimentos.
- Verificación de integridad en cadena de suministro de modelos: los hashes SHA-256 publicados permiten auditar que el archivo no ha sido alterado.
- Docencia y demostraciones sobre cuantización: el código MIT de `waeq` y la documentación del codec permiten ilustrar el funcionamiento de la interpolación PCHIP aplicada a pesos.

## Benchmarks y rendimiento

Evaluación teacher-forced sobre 8 pasajes fijos (1.006 tokens), en CPU y fp32, comparada con el modelo fuente en fp16:

| Metrica | Fuente (FP16) | Archivo (6-bit PCHIP) | Diferencia |
|---|---:|---:|---:|
| Perplejidad | 3,7470 | 3,7863 | ratio 1,010x |
| dNLL vs fuente | — | — | +0,010 +/- 0,008 |
| Coseno de logits | — | 0,9934 | — |
| Coincidencia top-1 | — | 93,0% | — |

El autor indica que la diferencia está dentro de dos errores estándar de cero en este conjunto. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el modelo base de 1,5B en FP16 requiere aproximadamente 3 GB, pero la ruta de síntesis en GPU de `waeq` no tiene cifras publicadas.
- GPU recomendadas: no disponible; la validación se realizó únicamente en CPU.
- Compatibilidad con GPU de consumo: no verificada; la ruta GPU existe pero solo cuenta con una prueba unitaria.
- Opciones de despliegue: exclusivamente la librería `waeq` (instalación vía `pip install git+https://github.com/auRose94/waeq.git`). No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor advierte que la materialización de pesos por capa no reduce el ancho de banda de memoria por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Despliegue |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-Instruct-waeq-pchip-6bit | 1,54B | no disponible (base: 32.768) | `.waeq` (6,25 bits/param) | Apache 2.0 | Solo `waeq` |
| Qwen2.5-1.5B-Instruct (original) | 1,5B | 32.768 | safetensors (FP16/BF16) | Apache 2.0 | transformers, vLLM, TGI |
| Qwen2.5-1.5B-Instruct-GGUF (cuantizaciones comunitarias) | 1,5B | 32.768 | GGUF (Q4, Q5, Q8…) | Apache 2.0 | llama.cpp, Ollama |
| Qwen2.5-1.5B-Instruct-AWQ/GPTQ (comunitarias) | 1,5B | 32.768 | safetensors cuantizado | Apache 2.0 | vLLM, TGI |

La ventaja de esta variante es el tamaño del archivo (1,14 GiB frente a aproximadamente 3 GB en FP16); la desventaja es la ausencia de integración con los ecosistemas de inferencia estándar y la falta de benchmarks en GPU.

## Limitaciones y advertencias

- Cuantización round-to-nearest sin calibración ni compensación de error: la calidad puede degradarse más que con GPTQ o AWQ en tareas exigentes, aunque la evaluación publicada no lo detecte.
- Evaluación limitada: 8 pasajes fijos de 1.006 tokens; el propio autor advierte que diferencias bajo dos errores estándar deben leerse como "sin diferencia medida".
- Validación solo en CPU: la ruta de síntesis en GPU no tiene benchmarks publicados.
- La materialización de pesos por capa ahorra almacenamiento, no memoria por token; no se espera mejora de latencia frente al original.
- Dependencia de una librería específica y poco extendida (`waeq`), sin soporte en vLLM, llama.cpp, Ollama ni TGI.
- Riesgo de alucinación y sesgos heredados del modelo base Qwen2.5-1.5B-Instruct, no evaluados en esta variante.
- Idiomas soportados no documentados explícitamente en el archivo; dependen del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero la librería `waeq` es MIT y debe verificarse su madurez para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/auRose94/Qwen2.5-1.5B-Instruct-waeq-pchip-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio de la librería waeq: https://github.com/auRose94/waeq
