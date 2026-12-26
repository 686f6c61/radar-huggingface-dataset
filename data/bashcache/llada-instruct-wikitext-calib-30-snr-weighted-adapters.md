# BashCache/llada-instruct-wikitext-calib-30-snr-weighted-adapters

## Resumen

`BashCache/llada-instruct-wikitext-calib-30-snr-weighted-adapters` es un adaptador LoRA (PEFT) publicado por el usuario BashCache sobre un modelo derivado de GSAI-ML/LLaDA-8B-Instruct. El adaptador se aplica sobre una variante de LLaDA-8B-Instruct podada estructuralmente con puntuaciones K-FAC ponderadas por SNR, usando WikiText-2 como conjunto de calibración y fijando una densidad objetivo con un 32 % de dispersión (sparsity). Según la model card, el adaptador se ha entrenado con WikiText-2, C4 y Alpaca.

El modelo subyacente pertenece a la familia LLaDA, una familia de modelos de difusión para generación de texto con 8.000 millones de parámetros, de modo que este adaptador hereda esa arquitectura. Su relevancia práctica es acotada: se trata de un artefacto experimental de investigación (repo de 0,1 GB, sin descargas ni likes en el momento de la consulta) orientado a evaluar cómo afecta la poda estructural ponderada por SNR a un modelo de difusión de lenguaje ajustado con instrucciones.

No hay información pública sobre licencia, idiomas soportados, benchmarks ni resultados de evaluación en los datos proporcionados; todo lo que sigue se limita a lo que figura en los metadatos de Hugging Face y en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo de difusión de texto LLaDA (base: GSAI-ML/LLaDA-8B-Instruct, podado estructuralmente) |
| Parametros totales | 8B en el modelo base (no disponible el número exacto de parámetros entrenables del adaptador; LoRA con r=8, alpha=32) |
| Parametros activos | No aplica (no consta como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA configurado con rango 8, alpha 32 y dropout 0,1 según la model card. Se carga sobre `BashCache/llada-instruct-wikitext-calib-30-snr-weighted`, una variante de LLaDA-8B-Instruct (modelo de difusión de texto de 8B parámetros de GSAI-ML) podada estructuralmente mediante puntuaciones K-FAC ponderadas por SNR, con WikiText-2 como conjunto de calibración y una densidad objetivo de 32 % de sparsity. No se detalla la metodología exacta de poda ni qué componentes (cabezas de atención, neuronas MLP, capas) se eliminan.

El adaptador se ha ajustado sobre WikiText-2, C4 y Alpaca, lo que mezcla datos de modelado de lenguaje general con datos de instrucciones en formato conversacional. No consta información sobre número de tokens de entrenamiento, hiperparámetros completos, uso de RLHF o DPO, ni sobre cómo se recupera la capacidad tras la poda.

## Capacidades

- Generación de texto mediante el paradigma de difusión de LLaDA (no autorregresivo).
- Ajuste para seguir instrucciones derivado del entrenamiento con Alpaca.
- Adaptación de dominio a estilo WikiText-2 y C4 (texto enciclopédico y web).
- No consta soporte explícito de tool calling, function calling ni de agentes multi-paso.
- No consta capacidad multilingüe documentada.
- No consta modo de razonamiento (thinking) ni capacidades multimodales (visión, audio).
- Capacidades heredadas de LLaDA-8B-Instruct: no verificadas porque la model card no las detalla y no hay benchmarks.

## Casos de uso

- Investigación sobre compresión de modelos de difusión de texto: el adaptador sirve para estudiar cómo la poda estructural con puntuaciones K-FAC ponderadas por SNR afecta a la calidad de generación de un modelo de difusión de 8B.
- Reproducción de experimentos de poda supervisada: se puede cargar junto al checkpoint podado para validar resultados de ablación sobre WikiText-2.
- Evaluación comparativa de adaptadores LoRA en LLaDA: un punto de referencia (baseline) para medir el efecto de un r=8 / alpha=32 sobre una versión podada.
- Prototipado académico en modelado de lenguaje: generación de texto de dominio enciclopédico en tareas de investigación, dado el ajuste sobre WikiText-2 y C4.
- Generación experimental de instrucciones en proyectos de estudio: uso del ajuste con Alpaca en entornos de laboratorio para comparar con la versión no adaptada.
- Análisis de reproducibilidad: el repo de 0,1 GB y la especificación explícita de los hiperparámetros permiten reinspeccionar la receta de ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA pesa 0,1 GB; el requisito real depende del modelo base de 8B parámetros, que debe cargarse aparte.
- VRAM estimada para el modelo base en FP16: alrededor de 16 GB solo para pesos, más overhead de activaciones y KV/difusión. En cuantización int8 aproximadamente 8-9 GB; en int4 aproximadamente 5-6 GB.
- GPUs de datacenter recomendadas: A100 40/80 GB, H100 80 GB; una RTX 4090 (24 GB) puede alojar el modelo base en FP16 con cuidado, y cabe holgadamente en cuantizaciones int8/int4.
- Otras consumer GPUs: RTX 3090 (24 GB), RTX 4080 (16 GB) y gamas similares con cuantización.
- Opciones de despliegue: el adaptador se carga con PEFT sobre el checkpoint podado; llama.cpp/Ollama y vLLM depende de que existan conversiones compatibles del modelo base, no documentadas aquí. No se documenta compatibilidad con motores de inferencia concretos.
- Latencia y throughput: no disponibles. Los modelos de difusión de texto tienen un perfil de generación por pasos distinto al autorregresivo y no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este adaptador (sobre LLaDA-8B-Instruct podado) | LoRA r=8 sobre base 8B con 32 % sparsity | No disponible | No disponible | Ajustado con WikiText-2, C4 y Alpaca |
| GSAI-ML/LLaDA-8B-Instruct | 8B | No disponible | No disponible | Modelo base de difusión sin poda ni adaptador |
| Adaptadores LoRA equivalentes sobre modelos autorregresivos de 8B | ~8B base + LoRA | Variable según base | Variable según base | No comparables directamente porque la arquitectura de difusión cambia la dinámica de generación |

No se dispone de datos de rendimiento para establecer comparativas cuantitativas con alternativas.

## Limitaciones y advertencias

- Se trata de un artefacto experimental de investigación, con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de calidad o uso en producción.
- Sin licencia publicada: no se puede asumir uso comercial ni redistribución. Es necesario consultar la licencia del modelo base LLaDA-8B-Instruct y del checkpoint podado por separado.
- El modelo base está podado con 32 % de sparsity, lo que previsiblemente degrada la calidad respecto al modelo completo; no hay evaluación cuantitativa que lo mida.
- El ajuste combina WikiText-2, C4 y Alpaca, lo que puede producir inconsistencia entre dominio y formato de instrucciones.
- No hay documentación de sesgos, riesgo de alucinación ni cobertura idiomática.
- No hay información sobre compatibilidad con motores de inferencia, cuantización o conversión a GGUF.
- La model card es muy corta; faltan hiperparámetros de entrenamiento, semilla y datos de reproducción, lo que limita la reproducibilidad.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/BashCache/llada-instruct-wikitext-calib-30-snr-weighted-adapters
- Checkpoint base del adaptador: https://huggingface.co/BashCache/llada-instruct-wikitext-calib-30-snr-weighted
- Modelo original de la arquitectura (LLaDA-8B-Instruct): https://huggingface.co/GSAI-ML/LLaDA-8B-Instruct
