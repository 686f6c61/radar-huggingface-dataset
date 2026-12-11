# champkt/NITO_retrained

## Resumen

NITO_retrained es un conjunto de pesos retrenados del modelo NITO-3D (Nobari, Regenwetter y Ahmed, 2024), un modelo de campos implícitos neuronales (neural implicit fields) para optimización topológica estructural en 3D. El modelo original no publicó ningún checkpoint 3D, por lo que el autor del repositorio (champkt) volvió a entrenar los modelos desde inicialización aleatoria para poder reproducir los resultados del artículo y servir como línea base en el trabajo OAT3D (Chen et al., 2026). No es un modelo de lenguaje: es un modelo de aprendizaje profundo geométrico que predice campos de densidad de material en dominios 3D.

El repositorio contiene tres variantes de pesos con arquitecturas de 22,6 M y 811 M de parámetros, entrenadas sobre el conjunto de datos NITO-3D y sobre el conjunto de entrenamiento de OAT3D. El modelo de 22,6 M entrenado con NITO-3D reproduce la Tabla 2 del artículo original, alcanzando un error de compliance mediano del 0,071 % tras 10 pasos de optimización, frente al 0,077 % publicado.

La relevancia actual radica en que proporciona pesos abiertos (licencia MIT) para una tarea de ingeniería estructural que hasta ahora carecía de checkpoints públicos en 3D, facilitando la comparación reproducible con métodos generativos más recientes como OAT3D.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Campos implícitos neuronales (neural implicit fields) para optimización topológica 3D; red `NITO` de ahnobari/NITO_Public @ 48bb051 |
| Parametros totales | 22,6 M (`nito-trained`, `oat-trained-23M`) y 811 M (`oat-trained-811M`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; pesos en float32 (`nito-trained`) y bfloat16 (variantes OAT) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | MIT (código y pesos) |
| Formato de pesos | safetensors (`model.safetensors`) más `config.json` por carpeta |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura NITO (Neural Implicit Fields for Resolution-Free and Domain-Adaptable Topology Optimization), basada en campos implícitos neuronales que representan la densidad de material como una función continua de las coordenadas espaciales, lo que permite optimización independiente de la resolución y adaptable al dominio. La red subyacente es la implementación de los autores originales (`ahnobari/NITO_Public` en el commit 48bb051), y cada carpeta incluye un `config.json` con los tamaños de arquitectura, los ajustes de inferencia (forward pass, dtype de autocast, escalado de carga), los datos y la receta de entrenamiento, y el criterio de selección del checkpoint.

El entrenamiento se realizó desde inicialización aleatoria. La variante `nito-trained` (22,6 M) se entrenó sobre el conjunto de datos NITO-3D con 2.000 problemas reservados para validación, hasta la época 50 (final). Las variantes `oat-trained-23M` (22,6 M) y `oat-trained-811M` (811 M) se entrenaron sobre el conjunto de entrenamiento de OAT3D, seleccionando el mejor checkpoint según un holdout (épocas 6 y 9 respectivamente). No se especifica en la información disponible el número de tokens ni la composición detallada del dataset, ni si hubo RLHF/DPO (no aplica a este tipo de modelo). La innovación técnica destacable es la representación mediante campos implícitos que permite resolución libre y adaptabilidad de dominio en optimización topológica 3D.

## Capacidades

- Predicción de campos de densidad de material para optimización topológica estructural en 3D.
- Optimización independiente de la resolución (resolution-free) gracias a la representación mediante campos implícitos neuronales.
- Adaptabilidad de dominio (domain-adaptable) en problemas de optimización estructural.
- Reproducción de resultados de referencia: el modelo `nito-trained` reproduce la Tabla 2 del artículo NITO-3D con un error de compliance mediano del 0,071 % tras 10 pasos de optimización.
- Generación de geometrías 3D optimizadas para condiciones de contorno y cargas estructurales.
- No soporta tool calling, function calling, agentes, razonamiento multi-step lingüístico ni capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo thinking, visión, audio ni capacidades generativas de texto.

## Casos de uso

- Optimización topológica estructural en 3D: el modelo predice el campo de densidad de material para un dominio y condiciones de carga dados, sustituyendo métodos iterativos de elementos finitos por una inferencia neuronal directa y resolution-free.
- Línea base para investigación en optimización generativa: sirve como referencia reproducible para comparar métodos más recientes como OAT3D, al estar los pesos y la receta de entrenamiento publicados con licencia MIT.
- Diseño de componentes ligeros en ingeniería mecánica: permite explorar geometrías optimizadas para minimizar compliance bajo restricciones de volumen, adecuado por su capacidad de adaptación de dominio.
- Reproducción de experimentos académicos: el checkpoint `nito-trained` reproduce la Tabla 2 del paper original, lo que facilita la verificación independiente de resultados.
- Estudio de escalado de modelos geométricos: las variantes de 22,6 M y 811 M entrenadas sobre OAT3D permiten analizar el efecto del tamaño del modelo en la calidad de la optimización.
- Integración en pipelines de diseño computacional: el código de inferencia del repositorio de GitHub descarga los pesos automáticamente, lo que permite incorporar el modelo en flujos de trabajo de optimización estructural automatizados.
- Investigación en campos implícitos neuronales: la arquitectura NITO puede reutilizarse como base para experimentos con representaciones continuas en 3D.

## Benchmarks y rendimiento

| Metrica | NITO_retrained (`nito-trained`) | NITO-3D publicado (Tabla 2) |
|---|---|---|
| Error de compliance mediano tras 10 pasos de optimización | 0,071 % | 0,077 % |

No se han publicado en la información disponible resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) por no tratarse de un modelo de lenguaje. Las tablas completas se encuentran en el repositorio de GitHub.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 1,8 GB, pero el peso de cada checkpoint individual (22,6 M en float32 o 811 M en bfloat16) es muy inferior.
- El modelo de 22,6 M en float32 ocupa aproximadamente 90 MB; el de 811 M en bfloat16 aproximadamente 1,6 GB, por lo que ambos caben holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con soporte PyTorch y suficiente memoria para el checkpoint y el dominio de inferencia; no se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU moderna con al menos unos pocos GB de VRAM, aunque no se confirma en la documentación.
- Opciones de despliegue: PyTorch con el código de inferencia del repositorio de GitHub (https://github.com/champkt/NITO_retrained); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NITO_retrained | 22,6 M / 811 M | no aplica | 0,071 % error de compliance mediano (10 pasos) | MIT | Pesos en HF + código en GitHub |
| NITO-3D original (Nobari et al., 2024) | no disponible | no aplica | 0,077 % error de compliance mediano (10 pasos) | no disponible | Sin checkpoint 3D publicado |
| OAT3D (Chen et al., 2026) | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con otras alternativas de optimización topológica 3D.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling, agentes ni capacidades multilingües; cualquier uso en esos ámbitos es inadecuado.
- Los pesos son retrenados por un tercero (champkt), no por los autores originales; aunque reproducen los resultados publicados, pueden existir diferencias menores respecto a los pesos originales no liberados.
- El modelo de 22,6 M entrenado con NITO-3D se entrenó hasta la época 50 (final); las variantes OAT se seleccionaron en épocas tempranas (6 y 9), lo que puede limitar su convergencia.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí existe riesgo de predicciones geométricas inexactas fuera de la distribución de entrenamiento (dominios, cargas o condiciones de contorno no vistas).
- No se especifican sesgos conocidos ni limitaciones de idioma en la información disponible.
- La licencia MIT permite uso comercial, pero se recomienda citar los artículos originales (NITO-3D, NITO y OAT3D) según indica la model card.
- Para producción, es necesario validar el modelo en el dominio específico de aplicación, ya que el error de compliance reportado corresponde a un split concreto de 2.000 problemas y no garantiza generalización a otros dominios.

## Enlaces

- Hugging Face: https://huggingface.co/champkt/NITO_retrained
- Repositorio de código e inferencia: https://github.com/champkt/NITO_retrained
- Licencia: https://github.com/champkt/NITO_retrained/blob/main/LICENSE
- Implementación original NITO: https://github.com/ahnobari/NITO_Public
- Paper NITO-3D (ASME IDETC 2024): doi 10.1115/DETC2024-142135
- Paper NITO (TMLR 2025): arXiv:2402.05073
- Paper OAT3D (2026): arXiv:2611.29253
