# mradermacher/Fara-1.5-9B-Heretic-Uncensored-i1-GGUF

## Resumen

Fara-1.5-9B-Heretic-Uncensored-i1-GGUF es un repositorio de cuantizaciones en formato GGUF generado por mradermacher a partir del modelo base FerroLoop/Fara-1.5-9B-Heretic-Uncensored. Se trata de una conversión de pesos a cuantizaciones de precisión reducida (metodo i1, basado en imatrix) pensada para ejecutar un modelo de aproximadamente 8.950 millones de parámetros en hardware de consumo mediante llama.cpp y derivados.

El modelo base pertenece a la familia Fara 1.5 en su variante de 9B y cuenta con un ajuste orientado a eliminar o reducir los rechazos de contenido ("uncensored" / "heretic"). El repositorio ofrece un amplio abanico de niveles de cuantización, desde Q2_K e IQ1_M hasta Q6_K, lo que permite ajustar el equilibrio entre calidad y consumo de memoria.

Su relevancia radica en que permite desplegar localmente un modelo conversacional de 9B con comportamiento menos restrictivo que el de los modelos alineados convencionales, usando formatos compatibles con endpoints y con la infraestructura estándar de inferencia local. No obstante, la información disponible sobre el modelo base es muy limitada: no se publican datos de licencia, idiomas, contexto ni benchmarks en la ficha proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer presuntamente, no confirmado en la informacion) |
| Parametros totales | 8.953.803.264 (aproximadamente 8,95B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL (small-IQ4_NL), Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones weighted/imatrix, convert_type: hf, quantize_version: 2) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura del modelo base en la documentación proporcionada. Por el tamaño de parámetros (8,95B) y su uso conversacional, se trata presumiblemente de un transformer decoder-only, pero este dato no está confirmado en la ficha. Tampoco se especifican datos de entrenamiento, número de tokens, composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

El proceso de cuantización sí está documentado parcialmente en los metadatos del repositorio: se han generado cuantizaciones ponderadas con imatrix (método i1) a partir del modelo original FerroLoop/Fara-1.5-9B-Heretic-Uncensored, con versión de cuantización 2 y conversión desde formato Hugging Face. El sufijo "Heretic-Uncensored" en el nombre del modelo base indica un ajuste orientado a reducir los mecanismos de rechazo o censura del modelo, aunque no se detalla la metodología empleada para ello.

## Capacidades

- Generación de texto conversacional multi-turno (tag "conversational").
- Compatibilidad con endpoints de inferencia (tag "endpoints_compatible").
- Comportamiento menos restrictivo que los modelos alineados convencionales, según indica el nombre del modelo base ("Heretic-Uncensored").
- Ejecución local mediante el ecosistema GGUF (llama.cpp y derivados).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Asistente conversacional local en estación de trabajo: el modelo puede ejecutarse en formato GGUF con cuantizaciones Q4_K_M o Q5_K_M en una GPU de consumo, ofreciendo respuestas conversacionales sin depender de servicios en la nube.
- Generación de texto creativo sin filtros estrictos: el ajuste "uncensored" lo hace adecuado para escritura creativa, guiones o narrativa donde los modelos alineados suelen rechazar ciertos temas.
- Prototipado de aplicaciones de chat en entornos con restricciones de privacidad: al ejecutarse localmente, los datos del usuario no salen del equipo, lo que encaja en escenarios con requisitos de confidencialidad.
- Investigación sobre alineación y seguridad: permite estudiar el comportamiento de un modelo con censura reducida frente a su versión alineada, útil en estudios comparativos de refusal behavior.
- Despliegue en entornos con recursos limitados: las cuantizaciones de baja precisión (Q2_K, IQ2_M, IQ3_M) permiten ejecutar el modelo en GPUs con 6-8 GB de VRAM o incluso en CPU.
- Integración en pipelines de generación de contenido por lotes: el formato GGUF y la compatibilidad con endpoints facilitan su uso en servidores de inferencia como llama.cpp server o Ollama para tareas de generación masiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, según tamaño de 8,95B y cuantización):
  - Q2_K / IQ2_M: en torno a 3,5-4,5 GB.
  - Q3_K_M / IQ3_M: en torno a 4,5-5,5 GB.
  - Q4_K_M / IQ4_XS: en torno a 5,5-6,5 GB.
  - Q5_K_M: en torno a 6,5-7,5 GB.
  - Q6_K: en torno a 7,5-8,5 GB.
  - Nota: estas cifras son estimaciones basadas en el tamaño de parámetros; no están confirmadas en la información proporcionada.
- GPU recomendadas: no disponibles en la información; por tamaño, cabría esperar ejecución en RTX 3060 12 GB, RTX 4070, RTX 4090 o GPUs de datacenter (A100, H100) para mayor throughput.
- Cabe en GPU de consumo: sí, previsiblemente en GPUs con 8 GB o más usando cuantizaciones Q4 o inferiores; las cuantizaciones Q2/IQ2 podrían caber en GPUs de 6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con GGUF y endpoints (tag "endpoints_compatible"). vLLM y TGI no soportan GGUF de forma nativa, por lo que requerirían los pesos originales en safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes del modelo base (contexto, benchmarks, licencia, idiomas) para establecer una comparativa rigurosa con alternativas. Como referencia cualitativa, se trata de un modelo de aproximadamente 9B parámetros en formato GGUF, categoría en la que existen alternativas como Llama 3.1 8B, Mistral 7B o Qwen2.5 7B/14B, pero no hay información verificable en la ficha proporcionada para comparar parámetros de contexto, rendimiento o licencia.

| Modelo | Parametros | Contexto | Licencia | Formato | Datos en esta ficha |
|---|---|---|---|---|---|
| Fara-1.5-9B-Heretic-Uncensored (GGUF) | ~8,95B | no disponible | no disponible | GGUF | Parcial |
| Alternativas de ~7-9B | no disponible | no disponible | no disponible | no disponible | No disponible |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible verificar la licencia del modelo base FerroLoop/Fara-1.5-9B-Heretic-Uncensored antes de cualquier uso en producción.
- El ajuste "uncensored/heretic" implica un comportamiento menos restrictivo que puede generar contenido inapropiado, ofensivo o inseguro; requiere supervisión y filtros adicionales en aplicaciones expuestas a usuarios finales.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad o benchmarks que permitan estimar la tasa de alucinación.
- Contexto e idiomas no documentados: no se puede garantizar el rendimiento en español ni en tareas de contexto largo.
- Las cuantizaciones de baja precisión (Q2, IQ1, IQ2) degradan notablemente la calidad de generación; se recomienda Q4_K_M o superior para uso real.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad.
- Tamaño del repo de 107,5 GB: incluye todas las cuantizaciones; descargar solo el archivo GGUF del nivel deseado.
- No se especifica la arquitectura ni el método de entrenamiento, lo que dificulta evaluar su robustez en tareas técnicas (código, matemáticas).

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Fara-1.5-9B-Heretic-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/FerroLoop/Fara-1.5-9B-Heretic-Uncensored
