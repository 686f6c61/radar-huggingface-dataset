# mradermacher/Qwen4-35B-A3B-calibrated-GGUF

## Resumen

`mradermacher/Qwen4-35B-A3B-calibrated-GGUF` es un repositorio de cuantizaciones GGUF estáticas generadas por el usuario mradermacher a partir del modelo base `abacusai/Qwen4-35B-A3B-calibrated`. Se trata, por tanto, de una redistribución en formato GGUF de un modelo ajeno, no de un modelo entrenado por el autor del repositorio. El nombre indica una arquitectura de mezcla de expertos (MoE) con 35B de parámetros totales y 3B activos por token, aunque los metadatos del Hub informan de 56.376.690.560 parámetros en los pesos completos, cifra que no coincide con la nomenclatura del nombre.

El interés práctico del repositorio reside en que ofrece múltiples niveles de cuantización (desde Q2_K hasta Q8_0, además de F16 e IQ4_XS) en un único espacio, lo que facilita desplegar el modelo en hardware con distintas restricciones de VRAM mediante llama.cpp, Ollama u otros motores compatibles con GGUF. El repositorio ocupa 231,7 GB, coherente con almacenar todas las variantes cuantizadas del modelo.

No hay información pública en los metadatos sobre licencia, idiomas, pipeline ni resultados de evaluación; la ficha se limita a documentar lo disponible y marca explícitamente como "no disponible" todo lo que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) segun la nomenclatura del nombre; detalles internos no disponibles |
| Parametros totales | 35B segun el nombre del modelo; los metadatos del Hub indican 56.376.690.560 parametros en los pesos completos |
| Parametros activos | 3B (segun la nomenclatura "A3B" del nombre) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas generadas con convert_type hf, quantize_version 2) |

## Arquitectura y entrenamiento

La información disponible solo permite afirmar que el modelo base se denomina `Qwen4-35B-A3B-calibrated` y que la nomenclatura sugiere una arquitectura de mezcla de expertos con 35B de parámetros totales y aproximadamente 3B activos por token. El sufijo "calibrated" indica que el modelo base fue objeto de algún proceso de calibración, presumiblemente orientado a cuantización, pero no se detalla en qué consiste ni qué metodología se empleó.

No hay datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF, DPO u otras técnicas de alineación, ni sobre innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). Las cuantizaciones del repositorio se generaron con `quantize_version: 2` y `convert_type: hf`, lo que indica una conversión desde pesos en formato Hugging Face a GGUF seguida de cuantización estática. Tampoco consta si se incluyó o se omitió el proyector multimodal (`skip_mmproj` aparece vacío en la model card).

## Capacidades

- Generación de texto conversacional: la etiqueta `conversational` del repositorio indica uso previsto para diálogo, aunque no se detallan capacidades específicas.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no consta la lista de idiomas).
- Capacidades especiales (modo de razonamiento con etiquetas think, visión, audio): no disponible.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere que el formato GGUF puede servirse a través de infraestructura compatible con endpoints, pero no se especifica cuál.

## Casos de uso

- Despliegue local en estación de trabajo con GPU de consumo: las variantes Q4_K_M, Q4_K_S o IQ4_XS permiten ejecutar el modelo en equipos con 24 GB de VRAM o menos, siempre que el tamaño real de la variante elegida encaje en memoria; útil para prototipado de asistentes conversacionales sin depender de la nube.
- Servicio de chat en servidor con llama.cpp u Ollama: el repositorio ofrece todas las cuantizaciones en un solo lugar, lo que simplifica la selección de la variante según el presupuesto de VRAM del servidor y permite servir el modelo mediante la API compatible con OpenAI de Ollama o el servidor HTTP de llama.cpp.
- Evaluación comparativa de cuantizaciones: al incluir desde Q2_K hasta F16, el repositorio permite medir la degradación de calidad frente al modelo en precisión completa y elegir el punto de equilibrio entre tamaño y fidelidad para una tarea concreta.
- Integración en pipelines de inferencia con endpoints compatibles: la etiqueta `endpoints_compatible` indica que el GGUF puede cargarse en plataformas de serving que aceptan este formato, lo que facilita exponer el modelo como API interna para aplicaciones de chat.
- Experimentación en investigación sobre modelos MoE: la naturaleza MoE con 3B activos permite estudiar el comportamiento de modelos dispersos en entornos con recursos limitados, comparando el rendimiento de las distintas cuantizaciones.
- Uso educativo y de análisis de formatos: el repositorio sirve como ejemplo de cómo se estructura un conjunto de cuantizaciones GGUF generadas con `quantize_version: 2` a partir de un modelo en formato Hugging Face, útil para quienes construyen sus propias cuantizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa basada en el tamaño del repositorio (231,7 GB para el conjunto de todas las variantes), cada cuantización individual ocuparía una fracción de ese total; no consta el tamaño exacto por variante.
- GPU recomendadas: no disponible. Por el tamaño declarado de 35B parámetros totales, las variantes de baja precisión (Q2_K a Q4_K_M) serían las candidatas para GPU de consumo, mientras que F16 y Q8_0 requerirían GPU de datacenter (A100, H100 o similares); esta afirmación es una estimación general y no un dato del repositorio.
- Cabe en GPU de consumo: no confirmado; depende de la variante elegida y del tamaño real de los pesos, que no se detalla.
- Opciones de despliegue: llama.cpp, Ollama y cualquier motor compatible con GGUF; la etiqueta `endpoints_compatible` sugiere compatibilidad con plataformas de serving de endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa fiable: no constan benchmarks, licencia ni contexto del modelo, y el propio nombre del modelo base (`Qwen4-35B-A3B-calibrated`) no permite confirmar su relación con familias conocidas. Se indica "no disponible".

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-calibrated (GGUF, este repo) | 35B totales / 3B activos (segun nombre); metadatos Hub: 56.376.690.560 | No disponible | No disponible | GGUF | Cuantizaciones estaticas de mradermacher |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No se dispone de datos para comparar |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible consultar la licencia del modelo base `abacusai/Qwen4-35B-A3B-calibrated` antes de cualquier despliegue en producción.
- Repositorio de terceros: las cuantizaciones las genera mradermacher a partir de un modelo ajeno; la calidad y fidelidad respecto al modelo original no están verificadas en la información disponible.
- Discrepancia en el número de parámetros: el nombre indica 35B pero los metadatos del Hub registran 56.376.690.560 parámetros en los pesos completos; conviene verificar el tamaño real antes de planificar hardware.
- Sin datos de benchmarks: no hay evidencia publicada del rendimiento del modelo ni de la degradación introducida por cada nivel de cuantización.
- Sin información sobre sesgos, alucinación ni idiomas: no se puede evaluar el comportamiento del modelo en dominios sensibles ni su cobertura lingüística.
- Cuantizaciones de baja precisión (Q2_K, Q3_K): previsiblemente introducen mayor pérdida de calidad que Q4_K_M o superiores; no hay mediciones que lo cuantifiquen.
- Fecha de creación del repositorio: 2026-12-23, según los metadatos del Hub; conviene comprobar la vigencia y el mantenimiento del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-calibrated-GGUF
- Modelo base: https://huggingface.co/abacusai/Qwen4-35B-A3B-calibrated
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
