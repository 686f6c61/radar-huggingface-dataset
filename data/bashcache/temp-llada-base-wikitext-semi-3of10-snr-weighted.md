# BashCache/temp-llada-base-wikitext-semi-3of10-snr-weighted

## Resumen

`BashCache/temp-llada-base-wikitext-semi-3of10-snr-weighted` es una version podada de pesos de GSAI-ML/LLaDA-8B-Base, un modelo de difusion de lenguaje de 8.000 millones de parametros publicado por el grupo GSAI (Renmin University of China / Ant Group). Se trata de un experimento de poda semi-estructurada que anula 3 de cada 10 pesos consecutivos de entrada en todas las matrices de atencion y MLP (relacion keep:group de 7:10), manteniendo las formas densas con ceros en las posiciones eliminadas.

La poda se guia mediante puntuaciones K-FAC ponderadas por SNR (relacion senal-ruido), calibradas sobre el conjunto de datos WikiText-2. El repositorio incluye unicamente los pesos podados en formato safetensors, mientras que los adaptadores LoRA enmascarados asociados se publican por separado en `BashCache/temp-llada-base-wikitext-semi-3of10-snr-weighted-adapters`.

Por su naturaleza, se trata de un artefacto de investigacion con cero descargas y cero likes en el Hub, sin model card completa ni licencia declarada. Su interes radica en documentar tecnicas de compresion de modelos de difusion de lenguaje, no en un uso productivo inmediato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaDA (difusion de lenguaje enmascarada, transformer de 8B heredado de GSAI-ML/LLaDA-8B-Base) |
| Parametros totales | 8.015.581.184 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision de entrenamiento; cuantizacion GGUF no publicada) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LLaDA (Large Language Diffusion with mAsking) de GSAI-ML/LLaDA-8B-Base: un transformer denso de ~8B parametros entrenado como modelo de difusion de lenguaje enmascarada, donde la generacion se realiza mediante un proceso iterativo de denoising sobre tokens enmascarados en lugar de decodificacion autorregresiva.

Sobre esa base se aplica una poda semi-estructurada de 3:10 iniciada por bloques consecutivos de entrada: en cada matriz de atencion y MLP se anulan 3 de cada 10 pesos consecutivos (keep:group = 7:10). La seleccion de que pesos eliminar se realiza con puntuaciones de importancia K-FAC ponderadas por SNR, calibradas con WikiText-2. Los pesos resultantes conservan la forma densa original con ceros en las posiciones podadas, de modo que son compatibles con el codigo `custom_code` del modelo base. No se ha documentado el entrenamiento de recuperacion (fine-tuning) posterior a la poda, ni el numero de tokens de entrenamiento original del modelo base en la informacion disponible.

## Capacidades

- Generacion de texto mediante difusion enmascarada (denoising iterativo sobre tokens [MASK]), no autorregresiva.
- Capacidad de complecion condicionada de secuencias y generacion no en orden izquierda-a-derecha.
- Arquitectura disenable a partir del modelo base LLaDA-8B-Base.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento en el repositorio.
- Capacidades multilingues: no disponibles.
- Los adaptadores LoRA enmascarados asociados a la poda se distribuyen en un repositorio separado.

## Casos de uso

- Investigacion en compresion de modelos de difusion: permite estudiar el impacto de la poda 7:10 semi-estructurada guiada por K-FAC/SNR en la calidad de generacion de un LLaDA, comparando con el modelo base.
- Evaluacion de estrategias de sparsity estructurada: uso como punto de partida para reproducir experimentos de poda en matrices de atencion y MLP sobre WikiText-2.
- Estudio de robustez tras poda: analisis de como se degradan las metricas de perplejidad (o el equivalente en modelos de difusion) al eliminar el 30% de los pesos por grupo.
- Benchmark de tecnicas de calibracion: test experimental de la efectividad de las puntuaciones K-FAC ponderadas por SNR frente a metodos como magnitud o SVD.
- Linea base en articulos academicos: referencia para futuros trabajos que comparen metodos de pruning de modelos de lenguaje no autorregresivos.
- Experimentos con adaptadores LoRA sobre pesos podados: combinacion de los adaptadores publicados en el repo hermano para estudiar el ajuste fino de modelos comprimidos.

El uso productivo no es recomendable dada la ausencia de model card completa, licencia y validaciones publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: alrededor de 16 GB para los 8.015.581.184 parametros, coherente con el tamano del repositorio (16,0 GB).
- Con cuantizacion a 8 bits (no publicada): ~8 GB; a 4 bits: ~4-5 GB, pero no se distribuyen artefactos cuantizados en el repositorio.
- GPU recomendadas para FP16: A100 40GB/80GB, H100 80GB, RTX A6000 (48 GB), RTX 4090 (24 GB) para inferencia holgada.
- GPU consumer: cabe en RTX 4090 (24 GB) en FP16 y en GPUs de 16 GB (RTX 4080, 4060 Ti 16GB) con margen ajustado.
- Opciones de despliegue: el modelo requiere `custom_code` (carga con `trust_remote_code=True`); no se han publicado configuraciones de vLLM, llama.cpp, Ollama o TGI para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BashCache/temp-llada-base-wikitext-semi-3of10-snr-weighted | 8,0B (con 30% de pesos a cero por grupos 3:10) | no disponible | sin benchmarks publicados | no disponible | Hub de Hugging Face, 0 descargas |
| GSAI-ML/LLaDA-8B-Base | 8,0B | no disponible | con benchmarks publicados por el autor original | no disponible en esta ficha | Hub de Hugging Face, ampliamente utilizado |
| BashCache/temp-llada-base-wikitext-semi-3of10-snr-weighted-adapters | adaptadores LoRA enmascarados | no aplica | no disponible | no disponible | Hub de Hugging Face |

Alternative estructural mas cercana: modelos podados y destilados de la familia LLaDA, ninguno publicado de forma comparable en esta ficha.

## Limitaciones y advertencias

- Sin licencia declarada: no esta claro si se permite uso comercial; se debe contactar con el autor o asumir uso solo de investigacion.
- Degradacion de calidad esperada por la poda 7:10 sin fine-tuning de recuperacion documentado.
- Los pesos conservan forma densa con ceros: no hay ahorro de memoria en la inferencia estandar, solo de computo potencial si se usan kernels dispersos.
- Sin benchmarks publicados: imposible verificar el impacto real de la poda.
- Modelo de difusion enmascarado: no es directamente compatible con pipelines autorregresivos estandar (vLLM, TGI en modo generativo clasico) sin adaptaciones.
- Repositorio recien creado (misma fecha de creacion y actualizacion), 0 descargas y 0 likes: sin validacion comunitaria.
- Requiere `custom_code` y confianza en el codigo remoto del paquete LLaDA.
- Riesgo de alucinacion no evaluado especificamente para esta version podada.
- Idiomas y sesgos no documentados en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/BashCache/temp-llada-base-wikitext-semi-3of10-snr-weighted
- Modelo base: https://huggingface.co/GSAI-ML/LLaDA-8B-Base
- Adaptadores LoRA asociados: https://huggingface.co/BashCache/temp-llada-base-wikitext-semi-3of10-snr-weighted-adapters
