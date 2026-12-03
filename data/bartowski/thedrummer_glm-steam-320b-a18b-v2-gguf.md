# bartowski/TheDrummer_GLM-Steam-320B-A18B-v2-GGUF

## Resumen

TheDrummer_GLM-Steam-320B-A18B-v2 es un modelo de lenguaje conversacional de tipo mezcla de expertos (MoE) desarrollado por TheDrummer como un fine-tune de GLM-5.3-Flash. Con 321.000 millones de parámetros totales y 18.000 millones activos por token, está orientado a la escritura de ficción oscura y madura, manteniendo al mismo tiempo capacidades generales de razonamiento y generación de código. Esta ficha describe la cuantización GGUF publicada por bartowski, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp.

El modelo soporta entrada multimodal de texto e imagen (mediante un archivo mmproj separado), incorpora decodificación especulativa mediante MTP (multi-token prediction) y fue cuantizado usando la release b12600 de llama.cpp con calibración imatrix. El repositorio GGUF contiene múltiples niveles de cuantización, desde Q8_0 (341,50 GB) hasta formatos de menor precisión, con Q4_K_M (200,83 GB) como opción por defecto recomendada.

La relevancia de esta publicación radica en que hace accesible un modelo de 320B de parámetros en formato GGUF optimizado, algo poco habitual dado el tamaño del checkpoint original. Aun así, los requisitos de memoria siguen siendo muy elevados y quedan fuera del alcance de la mayoría de configuraciones de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer, fine-tune de GLM-5.3-Flash |
| Parámetros totales | 320.759.404.382 (321B) |
| Parámetros activos | 18B (según nomenclatura A18B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_1, Q4_K_M, IQ4_NL, Q4_K_S, Q4_0, IQ4_XS, IQ3_M, Q3_K_L, Q3_K_M (y posteriores) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado con llama.cpp b12600, calibración imatrix) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de GLM-5.3-Flash, un modelo conversacional de gran tamaño basado en mezcla de expertos. La nomenclatura A18B indica 18.000 millones de parámetros activos sobre un total de 321.000 millones, lo que reduce el coste computacional por token en comparación con un modelo denso del mismo tamaño. El fine-tune está orientado a ficción oscura y madura con un estilo de escritura diferenciado, preservando razonamiento general y capacidad de código.

La publicación de bartowski es una cuantización GGUF del checkpoint FP8 original de TheDrummer, realizada con llama.cpp b12600 y calibración imatrix para mejorar la calidad de las cuantizaciones de baja precisión. El modelo incorpora decodificación especulativa mediante MTP (multi-token prediction) y soporte multimodal de imagen a través de un archivo mmproj separado. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional con razonamiento configurable mediante el ajuste "Reasoning Effort" en la plantilla de chat.
- Escritura de ficción oscura y madura, propósito principal del fine-tune.
- Razonamiento general y generación de código preservados respecto al modelo base.
- Soporte de tool calling / function calling mediante formato XML con etiquetas `<tools>` y `<tool_call>`.
- Capacidad multimodal de imagen a texto, habilitada con el archivo mmproj.
- Decodificación especulativa mediante MTP para acelerar la inferencia.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Escritura creativa de ficción oscura y madura: el modelo está afinado específicamente para este dominio, por lo que puede generar narrativa con un estilo diferenciado y mantener coherencia en textos largos.
- Asistencia a guionistas y novelistas: permite iterar sobre borradores con razonamiento configurable (Reasoning Effort alto) para tramas complejas y desarrollo de personajes.
- Generación de código en pipelines internos: conserva la capacidad de código del modelo base y admite tool calling para integrarse en flujos de CI/CD o asistentes de desarrollo.
- Automatización con agentes: el soporte de function calling en formato XML permite construir agentes multi-paso que invoquen herramientas externas.
- Análisis de imágenes con descripción textual: gracias al soporte multimodal con mmproj, puede procesar imágenes y generar descripciones o narrativa a partir de ellas.
- Despliegue local en estaciones de trabajo de alta gama: las cuantizaciones Q3 y Q4 permiten ejecutar el modelo en máquinas con gran cantidad de RAM o VRAM unificada, útil para prototipado sin depender de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada según cuantización: Q8_0 requiere unos 341,50 GB; Q6_K unos 281,04 GB; Q5_K_M unos 243,69 GB; Q4_K_M unos 200,83 GB; IQ4_XS unos 177,74 GB; Q3_K_M en torno a 160 GB (los tamaños exactos de los niveles Q3 figuran parcialmente en la model card).
- GPU recomendadas: no disponibles de forma explícita; por tamaño, se requieren configuraciones multi-GPU de clase A100/H100 o servidores con gran memoria unificada.
- No cabe en GPU de consumo individuales (RTX 4090 con 24 GB, etc.); podría ejecutarse parcialmente con offloading a RAM del sistema en equipos con 200 GB o más de memoria.
- Opciones de despliegue: llama.cpp (versión b12600 o superior), y herramientas compatibles con GGUF como Ollama o LM Studio; el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| TheDrummer_GLM-Steam-320B-A18B-v2 (esta ficha) | 321B | 18B | no disponible | no disponible | GGUF |
| GLM-5.3-Flash (modelo base) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente sobre modelos comparables de la misma categoría para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- El fine-tune está orientado a ficción oscura y madura; puede generar contenido sensible que requiera filtrado o moderación en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de fiabilidad.
- No se dispone de información sobre sesgos conocidos ni sobre la composición del dataset de entrenamiento.
- Licencia no disponible: no puede confirmarse el uso comercial sin verificar la licencia del modelo base y del fine-tune.
- Idiomas soportados no disponibles; el rendimiento en castellano no está documentado.
- Longitud de contexto no disponible, lo que impide planificar cargas de contexto largo con garantías.
- Los requisitos de memoria (desde ~160 GB en las cuantizaciones más pequeñas) limitan su uso a infraestructura de alta gama.
- El formato de prompt exige seguir estrictamente la plantilla con `[gMASK]<sop>` y las etiquetas de sistema, usuario y asistente; un formato incorrecto degrada la calidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/TheDrummer_GLM-Steam-320B-A18B-v2-GGUF
- Modelo base FP8: https://huggingface.co/TheDrummer/GLM-Steam-320B-A18B-v2-FP8
- llama.cpp: https://github.com/ggml-org/llama.cpp/
- Release de llama.cpp b12600: https://github.com/ggml-org/llama.cpp/releases/tag/b12600
