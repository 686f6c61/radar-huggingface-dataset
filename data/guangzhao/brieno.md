# Guangzhao/Brieno

## Resumen

Brieno es un modelo fundacional auto-supervisado para señal cruda de secuenciación de nanoporos, desarrollado por Guangzhao Cheng y Esa Pitkänen. El modelo aborda un problema clásico en el procesamiento de señal de nanoporos: convertir la corriente iónica bruta en una representación discreta y reutilizable que pueda servir como base para múltiples tareas downstream (basecalling, demultiplexado de códigos de barras, identificación de especies y llamada de metilación de ADN).

La propuesta técnica se articula en dos componentes publicados: un tokenizador RVQ (residual vector quantization) de 31 MB que transforma 16.384 muestras de señal en 2.048 marcos discretos mediante 4 codebooks de 1.024 entradas cuantizadas en un espacio de 64 dimensiones, y un transformer de tokens de 246 MB con 8 capas, 12 cabezas y dimensión de modelo 768, con una longitud máxima de 2.048 marcos. El transformer se preentrena con predicción de tokens enmascarados sobre la señal ya tokenizada.

Es relevante ahora porque propone un enfoque de tokenización discreta aplicado a señal de nanoporos, un dominio donde predominan los modelos continuos y las arquitecturas específicas por tarea. La publicación de los componentes compartidos por separado (tokenizador y transformer) permite reutilizarlos sin duplicar pesos, aunque los modelos de tarea aún no están disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador RVQ + transformer de tokens (8 capas, 12 cabezas, d_model 768) |
| Parametros totales | No disponible (transformer de 246 MB en pesos; recuento exacto no publicado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Máximo 2.048 marcos (tras tokenizar 16.384 muestras de señal) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo sobre señal, no texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch); el checkpoint incluye arquitectura y pesos juntos |

## Arquitectura y entrenamiento

Brieno se compone de dos módulos entrenados de forma independiente sobre señal cruda R9.4.1 de ADN, sin etiquetas. El tokenizador es un cuantizador vectorial residual que reconstruye la señal minimizando `L1(reconstruction, signal) + vq_loss`; los codebooks se actualizan por media móvil exponencial (EMA), de modo que el optimizador solo ve encoder y decoder. La señal debe normalizarse con mediana/MAD sobre la lectura completa, igual que en entrenamiento.

El transformer de tokens se preentrena con predicción de tokens enmascarados. El enmascaramiento se aplica por spans de posiciones ocultas simultáneamente en todas las capas del cuantizador, no posiciones aisladas, porque los marcos de señal vecinos están altamente correlacionados y una posición única podría interpolarse sin aprendizaje real. El corpus de preentrenamiento abarca 118 millones de lecturas de genomas humanos, de plantas, hongos y bacterias. No se menciona RLHF ni DPO, al no tratarse de un modelo de lenguaje.

## Capacidades

- Tokenización de señal cruda de nanoporos: convierte 16.384 muestras en 2.048 marcos discretos con 4 codebooks de 1.024 entradas.
- Extracción de representaciones: el transformer preentrenado produce embeddings de contexto sobre tokens de señal.
- Punto de partida para cabezas específicas de tarea (basecalling, demultiplexado, identificación de especies, metilación), aunque estas cabezas no se publican todavía.
- Procesamiento de señal de un poro concreto (R9.4.1); los modelos no transfieren entre poros.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- No tiene capacidades multilingües ni de texto; opera exclusivamente sobre señal iónica.

## Casos de uso

- Tokenización de corpus de señal para preprocesamiento: usar el tokenizador publicado para convertir ficheros `.npy` de señal en tokens `.npy` antes de alimentar cualquier pipeline downstream, gracias a la CLI `brieno train encode`.
- Extracción de embeddings para clustering exploratorio: el transformer preentrenado permite obtener representaciones contextuales de lecturas para agruparlas por similitud sin etiquetas.
- Investigación en representaciones discretas de señal: útil para comparar tokenización RVQ frente a enfoques continuos en tareas de bioseñal.
- Base para fine-tuning de cabezas de tarea: el transformer preentrenado sirve como inicialización cuando se publiquen los modelos de basecalling o metilación.
- Desarrollo de herramientas de análisis de nanoporos: integración del tokenizador en pipelines propios que necesiten una representación compacta (2.048 marcos frente a 16.384 muestras, reducción de 8x).
- Reproducción de resultados del paper: los pesos publicados corresponden a los del artículo, lo que permite replicar experimentos de tokenización y extracción de representaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el transformer de 246 MB y el tokenizador de 31 MB caben holgadamente en cualquier GPU consumer; la inferencia en fp32 requiere menos de 1 GB adicional al lote de señal.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son suficientes y sobradas para estos componentes.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna e incluso en CPU para lotes pequeños.
- Opciones de despliegue: el paquete `brieno` (instalable vía `pip install git+https://github.com/guangzhaocs/Brieno.git`) es la vía oficial; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Brieno | Tokenizador RVQ + transformer sobre señal de nanoporos | No disponible (246 MB transformer) | 2.048 marcos | Apache 2.0 | Componentes publicados; modelos de tarea pendientes |
| Modelos de basecalling de nanoporos (p. ej. Bonito, Dorado) | Redes específicas por tarea sobre señal | No disponible | No disponible | Varía (a menudo no comercial) | Disponibles |
| Modelos fundacionales de bioseñal continua | Transformers sobre señal cruda | No disponible | No disponible | Varía | Varía |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; los modelos citados se incluyen solo como referencia de categoría.

## Limitaciones y advertencias

- Los modelos de tarea (basecalling, demultiplexado, identificación de especies, metilación) no están publicados; el repositorio solo contiene componentes compartidos, no modelos ejecutables de extremo a extremo.
- La señal debe normalizarse con mediana/MAD sobre la lectura completa, exactamente como en entrenamiento; una normalización distinta invalida las representaciones.
- Los modelos están entrenados exclusivamente para el poro R9.4.1 y no transfieren a otros poros.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- Riesgo de alucinación: no aplica en el sentido habitual, pero las cabezas de tarea futuras podrían producir llamadas erróneas; no evaluable con los componentes actuales.
- Sesgos: el corpus de preentrenamiento cubre genomas humanos, de plantas, hongos y bacterias; el rendimiento en otros organismos o condiciones de señal no está documentado.
- La versión del paquete `brieno` es joven e independiente de las versiones de los pesos; cada componente registra la versión mínima del paquete capaz de cargarlo.
- Licencia Apache 2.0 permite uso comercial de los componentes publicados, pero conviene verificar las licencias de los datos y de los modelos de tarea cuando se publiquen.

## Enlaces

- Hugging Face: https://huggingface.co/Guangzhao/Brieno
- Repositorio de código: https://github.com/guangzhaocs/Brieno
- Guía de entrenamiento: https://github.com/guangzhaocs/Brieno/blob/main/docs/training.md
- Paper (bioRxiv): https://doi.org/10.64898/2026.11.05.764536
- Paper (URL directa): https://www.biorxiv.org/content/10.64898/2026.11.05.764536v1
