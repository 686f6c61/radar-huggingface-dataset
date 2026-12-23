# mradermacher/Smaug-Inkling-2-Mini-3D-Coder-Dial-i1-GGUF

## Resumen

`mradermacher/Smaug-Inkling-2-Mini-3D-Coder-Dial-i1-GGUF` es un repositorio de cuantizaciones GGUF generadas por mradermacher a partir del modelo base `abacusai/Smaug-Inkling-2-Mini-3D-Coder-Dial`. No se trata de un modelo entrenado desde cero, sino de una redistribución en formatos cuantizados (Q2 a Q6, incluyendo variantes IQ) pensada para ejecución en local con llama.cpp y derivados. El repositorio ocupa aproximadamente 0,1 GB y declara 22.657.976 parámetros en los metadatos del Hub.

La relevancia de esta ficha es limitada por la escasez de información publicada: la model card solo contiene comentarios de plantilla sobre el proceso de cuantización (versión 2, tensores cuantizados, tipo de conversión `hf`) y la lista de cuantizaciones disponibles. No hay descripción de arquitectura, datos de entrenamiento, idiomas, licencia ni benchmarks en la información proporcionada, por lo que la mayoría de apartados se completan con "no disponible".

El modelo base pertenece a la familia Smaug/Inkling de abacusai, orientada a código y con la etiqueta "3D-Coder-Dial" en el nombre, pero no se dispone de documentación que confirme sus capacidades reales. Cualquier uso en producción debería ir precedido de una evaluación propia y de la verificación de la licencia del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 22.657.976 (según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ3_XXS, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, small-IQ4_NL, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones derivadas de pesos en formato HF) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo base en la documentación disponible. El nombre sugiere un modelo de la familia Smaug/Inkling de abacusai con especialización en código ("Coder") y algún componente o variante denominada "Dial", pero no hay confirmación técnica de si se trata de un transformer denso, un MoE, un modelo híbrido o una variante con adaptadores.

Respecto al proceso de cuantización, la model card indica que se han generado cuantizaciones ponderadas con imatrix (`weighted/imatrix quants`) a partir de `abacusai/Smaug-Inkling-2-Mini-3D-Coder-Dial`, con `quantize_version: 2` y `convert_type: hf`. No se especifican datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF, DPO u otras etapas de alineamiento.

## Capacidades

- Generación de texto: no confirmada explícitamente, aunque es esperable en un modelo de lenguaje; no disponible en la documentación.
- Generación de código: el nombre del modelo base incluye "Coder", lo que sugiere orientación a código, pero no hay evidencia publicada en la información disponible.
- Razonamiento y matemáticas: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Ejecución local de un modelo pequeño en CPU o GPU de gama baja: al tratarse de un GGUF de unos 22,6 millones de parámetros, puede cargarse con llama.cpp u Ollama en equipos modestos para pruebas de concepto y experimentación con cuantizaciones.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece más de veinte variantes (Q2 a Q6, IQ1 a IQ4), lo que permite medir el impacto de la cuantización en perplejidad y calidad de salida sobre una misma tarea.
- Integración en pipelines de generación de código en entornos con recursos limitados: si el modelo base confirma su orientación a código, podría usarse para autocompletado o generación de fragmentos en herramientas de desarrollo locales; requiere validación previa.
- Prototipado de asistentes conversacionales offline: útil para experimentar con despliegues sin conexión y sin coste de API, siempre que se verifique la licencia del modelo original.
- Investigación sobre cuantización con imatrix: el uso de cuantizaciones ponderadas por imatrix permite estudiar la degradación de calidad en modelos pequeños y comparar estrategias (Q_K frente a IQ).
- Banco de pruebas para herramientas de inferencia: sirve para validar compatibilidad de llama.cpp, Ollama, LM Studio u otras herramientas con cuantizaciones IQ de baja precisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo de aproximadamente 22,6 millones de parámetros, las cuantizaciones Q4_K_M y superiores ocupan del orden de decenas de megabytes; las variantes Q2 e IQ1/IQ2 ocupan menos. El repositorio completo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; también puede ejecutarse en CPU.
- GPU de consumo: cabe en cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso en iGPU y Raspberry Pi.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput estimados: no disponibles; en un modelo de este tamaño la latencia será muy baja en CPU y GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de la misma familia o tamaño en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no evaluado; en modelos de este tamaño el riesgo suele ser elevado, pero no hay datos publicados.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: la licencia no está indicada en el repositorio; es imprescindible consultar la licencia del modelo base `abacusai/Smaug-Inkling-2-Mini-3D-Coder-Dial` antes de cualquier uso comercial.
- Caveat para producción: el repositorio tiene 0 descargas y 0 likes, y la model card no documenta capacidades ni evaluación; no se recomienda su uso en producción sin una validación exhaustiva.
- Las cuantizaciones de muy baja precisión (IQ1, IQ2, Q2) pueden degradar notablemente la calidad de salida.
- La información de búsqueda web proporcionada no guarda relación con el modelo (resultados sobre Lightning Network de Bitcoin), por lo que no aporta datos verificables.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Smaug-Inkling-2-Mini-3D-Coder-Dial-i1-GGUF
- Modelo base: https://huggingface.co/abacusai/Smaug-Inkling-2-Mini-3D-Coder-Dial
- Enlace de búsqueda web (no relevante para el modelo): https://bitcoiner.guide/lightning/
