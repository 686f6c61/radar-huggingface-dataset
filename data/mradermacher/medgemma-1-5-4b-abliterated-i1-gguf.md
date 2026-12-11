# mradermacher/medgemma-1.5-4b-abliterated-i1-GGUF

## Resumen

medgemma-1.5-4b-abliterated-i1-GGUF es una cuantización en formato GGUF del modelo medgemma-1.5-4b-abliterated, publicada por el usuario mradermacher. Se trata de una versión "abliterated" (es decir, con las capas de rechazo eliminadas o atenuadas mediante técnicas de abliteration) de un modelo de la familia MedGemma, orientada a tareas del ámbito médico. El modelo base del que deriva no está documentado en la información disponible, por lo que los detalles sobre su arquitectura y entrenamiento no pueden confirmarse.

La relevancia de esta publicación radica en su formato: al distribuirse como GGUF con múltiples niveles de cuantización (desde IQ1_S hasta Q6_K), está pensada para ejecutarse en hardware de consumo mediante llama.cpp y herramientas compatibles. El modelo fue creado el 11 de diciembre de 2026 y, en el momento de la consulta, no registra descargas ni likes.

No se dispone de información sobre licencia, idiomas soportados, pipeline ni parámetros oficiales más allá de los 4B que sugiere el nombre del repositorio. Cualquier dato no confirmado se indica explícitamente como "no disponible" a lo largo de esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (probablemente transformer, según la familia Gemma; no confirmado) |
| Parametros totales | 4B (según el nombre del repositorio; no confirmado en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones weighted/imatrix) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base. El nombre del repositorio indica que deriva de harshitsiwach/medgemma-1.5-4b-abliterated, que a su vez parece una variante abliterated de un modelo MedGemma de 4B. La técnica de abliteration consiste en identificar y neutralizar las direcciones de activación asociadas al rechazo de peticiones, de modo que el modelo deja de negarse a responder a ciertos tipos de contenido. No se documentan en la información disponible los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO.

El proceso de cuantización aplicado por mradermacher utiliza cuantizaciones con imatrix (importance matrix) y weighted quants, generadas con convert_type hf y quantize_version 2 según los metadatos de la model card. Esto sugiere el uso del pipeline estándar de llama.cpp para producir los distintos niveles de GGUF a partir de los pesos originales.

## Capacidades

- Generación de texto en el ámbito médico: el nombre del modelo sugiere orientación a preguntas y respuestas clínicas, si bien no se documentan capacidades concretas.
- Herencia de las capacidades del modelo base MedGemma: no confirmadas en la información disponible.
- Efecto de la abliteration: se espera una reducción de los rechazos ante peticiones que el modelo original declinaría, aunque este comportamiento no está verificado ni cuantificado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de la abliteration en un modelo de dominio médico, comparando respuestas con la versión original no modificada.
- Despliegue local en hardware de consumo: las cuantizaciones Q4_K_M e IQ4_XS permiten ejecutar un modelo de 4B en GPUs de gama media o incluso en CPU, útil para prototipos sin infraestructura dedicada.
- Experimentación con llama.cpp y Ollama: al estar en GGUF, se integra directamente en estos runners para pruebas de latencia y calidad en entornos locales.
- Evaluación de cuantizaciones: la amplia gama de niveles (de IQ1_S a Q6_K) permite medir la degradación de calidad frente al tamaño del fichero en un mismo modelo.
- Docencia y demostraciones: un modelo de 4B cuantizado es manejable para talleres sobre inferencia local y formatos GGUF.
- Pruebas de robustez frente a contenido sensible: la variante abliterated sirve para analizar cómo cambia el comportamiento del modelo en dominios regulados como la salud, siempre con supervisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 1 y 2 GB para cuantizaciones IQ1/IQ2, en torno a 2,5-3 GB para Q4_K_M y aproximadamente 3,5-4,5 GB para Q6_K (estimaciones orientativas según el tamaño de 4B; no confirmadas).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090; para cuantizaciones altas, cualquier GPU con 6 GB o más.
- Cabe en GPU de consumo: sí, previsiblemente en la mayoría de modelos con 6 GB o más para cuantizaciones Q4 y superiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runners compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todos los casos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| medgemma-1.5-4b-abliterated-i1-GGUF | 4B (según nombre) | no disponible | no disponible | GGUF | Variante abliterated cuantizada |
| medgemma-1.5-4b-abliterated (base) | 4B (según nombre) | no disponible | no disponible | safetensors (presumiblemente) | Pesos originales sin cuantizar |
| MedGemma 4B (original) | 4B | no disponible | no disponible | no disponible | Modelo de dominio médico sin abliteration |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- La abliteration elimina o atenúa los mecanismos de rechazo, lo que puede aumentar la generación de contenido inapropiado o peligroso, especialmente en el ámbito médico.
- Riesgo elevado de alucinación en un modelo de dominio médico: no debe usarse como fuente de consejo clínico sin validación profesional.
- No se documenta la licencia, por lo que el uso comercial es incierto y requiere verificar la licencia del modelo base original.
- No se especifican idiomas soportados; el rendimiento en castellano no está garantizado.
- La longitud de contexto no está documentada.
- El repositorio no registra descargas ni likes, lo que limita la evidencia de uso y validación por la comunidad.
- Las cuantizaciones de muy baja precisión (IQ1_S, IQ2_XXS) pueden degradar notablemente la calidad de las respuestas.
- No hay benchmarks publicados que permitan evaluar su calidad frente al modelo original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/medgemma-1.5-4b-abliterated-i1-GGUF
- Modelo base citado en la model card: https://huggingface.co/harshitsiwach/medgemma-1.5-4b-abliterated
