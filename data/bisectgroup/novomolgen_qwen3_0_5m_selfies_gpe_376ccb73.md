# bisectgroup/NovoMolGen_qwen3_0_5m_selfies_gpe_376ccb73

## Resumen

NovoMolGen es un modelo de lenguaje químico entrenado desde cero por el grupo bisectgroup, especializado en generación de moléculas representadas en formato SELFIES. Este checkpoint concreto (`NovoMolGen_qwen3_0_5m_selfies_gpe_376ccb73`) emplea una arquitectura tipo Qwen3 con aproximadamente 828.928 parámetros totales y una dimensión de modelo (`d_model`) de 64, lo que lo sitúa en la categoría de modelos extremadamente pequeños, orientados a experimentación e investigación más que a producción general.

El modelo se entrena bajo maximal-update parameterization (muP) con ancho base `d_base = 384`, una técnica que permite transferir hiperparámetros de forma estable entre distintos anchos de red. Para este checkpoint, la multiplicación de logits requerida es `logit_mult = 384 / 64 = 6`, un detalle crítico que debe aplicarse al muestrear; de lo contrario, la temperatura efectiva será incorrecta.

Su relevancia radica en su nicho: generación de moléculas válidas y diversos experimentos de escalado en química computacional con modelos de lenguaje muy pequeños. La licencia Apache 2.0 facilita su reutilización, aunque el modelo está pensado para investigación y no para aplicaciones comerciales directas sin validación adicional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (causal LM) |
| Parámetros totales | 828.928 |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (dominio: química / SELFIES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimensión del modelo (d_model) | 64 |
| Ancho base muP (d_base) | 384 |
| Multiplicador de logits (muP) | 6 (384 / 64) |
| Librería | transformers |
| Pipeline | text-generation |
| Tamaño del repositorio | ~0.0 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer causal de tipo Qwen3, adaptada al dominio químico mediante representación SELFIES (Self-Referencing Embedded Strings), un formato de cadena que garantiza que toda secuencia generada corresponde a una molécula químicamente válida. El checkpoint pertenece a la familia NovoMolGen y se entrenó bajo maximal-update parameterization (muP) con ancho base `d_base = 384`, lo que permite reutilizar hiperparámetros entre modelos de distintos tamaños.

Con `d_model = 64` y 828.928 parámetros, el modelo es un experimento de escalado pequeño dentro de la familia. El sufijo `gpe` en el nombre sugiere una variante específica de entrenamiento o configuración, aunque la model card no detalla su significado. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable es el uso de muP con escalado de logits en la lectura (`logit_mult = 384 / d_model`), que debe aplicarse mediante el cargador `load_novomolgen` para evitar temperaturas efectivas incorrectas.

## Capacidades

- Generación de texto en el dominio químico, concretamente cadenas SELFIES que representan moléculas.
- Generación de moléculas válidas por construcción gracias al formato SELFIES.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (dominio especializado en notación química).
- Capacidades especiales: carga mediante `load_novomolgen` que instala automáticamente el hook de escalado muP; sin este hook, los logits tienen temperatura efectiva incorrecta.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Generación de moléculas candidatas en descubrimiento temprano de fármacos: el modelo puede muestrear cadenas SELFIES válidas que se convierten directamente a estructuras moleculares mediante librerías como RDKit, sirviendo como generador de hipótesis en fases exploratorias.
- Experimentos de escalado en química computacional: al estar entrenado bajo muP con `d_base = 384`, permite estudiar cómo varía el rendimiento con `d_model` (64, 128, 256, 384) manteniendo hiperparámetros transferidos, útil para investigar leyes de escalado en dominios científicos.
- Filtrado y priorización de espacios químicos: integrado en pipelines que generan grandes volúmenes de SELFIES y luego aplican filtros de propiedades (Lipinski, QED, toxicidad) para reducir el espacio de búsqueda antes de simulaciones costosas.
- Benchmarking de modelos químicos pequeños: como checkpoint de ~829K parámetros, sirve como línea base para comparar arquitecturas, tokenizadores o estrategias de entrenamiento en tareas de generación molecular.
- Educación e investigación reproducible: su tamaño reducido permite entrenar y evaluar en una única GPU consumer, facilitando la reproducción de experimentos de muP y SELFIES en entornos académicos.
- Generación condicionada en pipelines de optimización molecular: combinado con algoritmos genéticos o búsqueda bayesiana, el modelo propone variantes de moléculas semilla que luego se evalúan con oráculos (docking, propiedades fisicoquímicas) para iterar el diseño.
- Prototipado de asistentes de química computacional: como componente de un sistema mayor que traduce descripciones textuales a representaciones SELFIES, aunque su tamaño limita la calidad de la comprensión de instrucciones complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en precisión completa (fp32) dado el tamaño de ~829K parámetros; el overhead de runtime (PyTorch, tokenizador, buffers) domina el consumo real, que suele situarse en el rango de 1-2 GB en GPU.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también funciona en CPU sin problemas apreciables.
- Cabe en cualquier GPU consumer, incluidas GPUs integradas y entornos sin GPU.
- Opciones de despliegue: `transformers` con el cargador `load_novomolgen` del repositorio del autor (obligatorio para aplicar el escalado muP); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, aunque el tag `text-generation-inference` y `endpoints_compatible` sugiere compatibilidad básica con TGI.
- Latencia y throughput estimados: no disponibles; por el tamaño del modelo, la latencia estará dominada por el overhead del framework más que por el cómputo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_0_5m_selfies_gpe_376ccb73 | 828.928 | No disponible | Química (SELFIES) | Apache 2.0 | Hugging Face |
| Modelos químicos de la familia NovoMolGen (otros anchos muP) | No disponible | No disponible | Química (SELFIES) | Apache 2.0 | Hugging Face (mismo autor) |
| Modelos genéricos Qwen3 pequeños | No disponible en la información | No disponible | Texto general | No disponible en la información | Hugging Face |

No se dispone de información detallada sobre alternativas comparables en la información proporcionada. La comparativa más natural es con otros checkpoints de la propia familia NovoMolGen de distinto ancho (`d_model`), que el autor publica bajo el mismo esquema muP; sin embargo, no se han facilitado sus especificaciones concretas.

## Limitaciones y advertencias

- Tamaño extremadamente reducido (828.928 parámetros): la calidad de generación y la coherencia de las moléculas producidas serán limitadas en comparación con modelos químicos de mayor escala.
- Dependencia crítica del escalado muP: muestrear con `AutoModelForCausalLM` sin aplicar `logit_mult = 384 / 64 = 6` produce logits con temperatura efectiva incorrecta, lo que degrada la calidad de las muestras. Es obligatorio usar `load_novomolgen`.
- Dominio restringido: el modelo está entrenado para generar cadenas SELFIES; no debe esperarse competencia en texto general, código, matemáticas ni conversación.
- Riesgo de alucinación estructural: aunque SELFIES garantiza validez sintáctica, no garantiza que las moléculas generadas sean estables, sintetizables o farmacológicamente relevantes; se requiere validación con herramientas químicas (RDKit, filtros de propiedades, docking).
- Idiomas soportados no documentados: no hay evidencia de capacidades multilingües ni de comprensión de instrucciones en lenguaje natural.
- Sesgos del dataset de entrenamiento: no se documenta la composición del corpus químico utilizado, por lo que pueden existir sesgos hacia ciertas clases de moléculas (p. ej., fármacos pequeños, compuestos orgánicos comunes).
- Licencia Apache 2.0: permite uso comercial, pero la ausencia de documentación sobre el dataset de entrenamiento puede plantear dudas sobre la procedencia de los datos; conviene revisar el repositorio del autor.
- Sin benchmarks publicados: no es posible evaluar objetivamente su rendimiento frente a alternativas sin ejecutar evaluaciones propias.
- Repositorio con 0 descargas y 0 likes: modelo recién publicado (creado el 2026-12-16), sin validación comunitaria ni evidencia de uso en producción.
- Tamaño del repositorio reportado como 0.0 GB: puede indicar que los pesos aún no se han subido correctamente o que el reporte del Hub está redondeado; verificar antes de usar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_0_5m_selfies_gpe_376ccb73
- Repositorio del autor (bisectgroup) en Hugging Face: https://huggingface.co/bisectgroup
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios de código o demos.
