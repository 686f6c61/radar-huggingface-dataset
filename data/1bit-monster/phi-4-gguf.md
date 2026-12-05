# 1bit-MONSTER/phi-4-GGUF

## Resumen

phi-4-GGUF es un espejo (re-host) del archivo GGUF cuantizado Q4_K_M que Microsoft publicó para su modelo phi-4, mantenido por el usuario 1bit-MONSTER. No se trata de un modelo nuevo ni de una cuantización propia: el autor indica explícitamente que no ha cuantizado, convertido ni modificado los bytes originales de Microsoft, sino que los redistribuye en la misma revisión. El modelo base, microsoft/phi-4, es un transformer decoder-only denso de 14.659.507.200 parámetros (aproximadamente 14,7 mil millones) entrenado por Microsoft Research.

La relevancia de este repositorio es operativa: proporciona un artefacto GGUF listo para inferencia local en CPU y GPU mediante llama.cpp y motores compatibles, con un tamaño de repositorio de 9,1 GB que permite ejecutar un modelo de 14B en hardware de consumo con cuantización de 4 bits. El autor acompaña el archivo con métricas de calidad y rendimiento medidas en un equipo Strix Halo con backend Vulkan, lo que añade información práctica poco habitual en espejos de cuantizaciones.

La licencia es MIT, heredada del modelo base, lo que facilita el uso comercial. El autor advierte, no obstante, que la calidad de esta cuantización Q4_K_M queda por debajo de su propio umbral de aceptación (93,5 % de coincidencia top-1 frente al BF16, con un umbral declarado del 95 %), y recomienda usar Q8_0 o superior cuando la calidad sea prioritaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (modelo base microsoft/phi-4); el artefacto es un GGUF Q4_K_M |
| Parametros totales | 14.659.507.200 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unico archivo incluido: `phi-4-Q4_K.gguf`) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es microsoft/phi-4, un transformer decoder-only denso de unos 14,7 mil millones de parámetros. Este repositorio no aporta información sobre la composición del dataset de entrenamiento, el número de tokens, ni sobre si hubo fases de RLHF o DPO; esos detalles corresponden a la model card del modelo base y no se incluyen en la información disponible. Tampoco se documentan innovaciones técnicas específicas del entrenamiento en esta ficha.

En lo que respecta al artefacto distribuido, se trata de una cuantización Q4_K_M de 4 bits por peso con escalas en bloques (el esquema k-quant de llama.cpp), que reduce el peso del modelo hasta los 9,1 GB del repositorio. El autor documenta una medición de fidelidad frente al BF16 original: 93,5 % de coincidencia top-1 y una divergencia KL media de 0,0183, calculadas sobre 16 ventanas de 512 tokens de wikitext-2 en CPU con fecha 2026-11-29. Esa cifra queda por debajo del umbral del 95 % que el propio autor fija para una cuantización aceptable.

## Capacidades

- Generación de texto conversacional, según la etiqueta `conversational` del repositorio.
- Razonamiento y matemáticas: capacidades propias de la familia phi-4, si bien esta ficha no dispone de datos verificados específicos para esta cuantización.
- Generación de código: no confirmado en la información disponible para este artefacto.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.
- Inferencia local en CPU y GPU mediante llama.cpp y motores compatibles con GGUF.

## Casos de uso

- Despliegue local en estaciones de trabajo sin GPU dedicada: al ser un GGUF Q4_K_M de 9,1 GB, puede cargarse en llama.cpp y ejecutarse en CPU, lo que permite prototipar con un modelo de 14B sin infraestructura de servidor.
- Asistentes conversacionales autoalojados: la etiqueta `conversational` y el formato GGUF lo hacen adecuado para integrar un chatbot en una aplicación de escritorio o en un servicio interno con requisitos de privacidad.
- Evaluación rápida de la familia phi-4: sirve como artefacto de referencia para comparar el comportamiento de un 14B cuantizado a 4 bits frente a otras alternativas antes de invertir en una cuantización de mayor precisión.
- Pruebas de pipelines de inferencia con llama.cpp: útil para validar integraciones, plantillas de prompt y flujos de streaming en entornos de desarrollo antes de pasar a producción con Q8_0.
- Investigación sobre el impacto de la cuantización: las métricas de KLD y coincidencia top-1 publicadas por el autor permiten estudiar la degradación de un modelo de 14B a Q4_K_M frente a su BF16.
- Entornos con presupuesto de memoria ajustado: cuando no es posible cargar el BF16 (más de 29 GB en pesos) ni una cuantización de 8 bits, este archivo ofrece un punto de partida funcional, asumiendo la pérdida de calidad documentada.

## Benchmarks y rendimiento

Rendimiento de inferencia medido por el autor en un equipo Strix Halo con backend Vulkan (septiembre de 2026; el autor indica que ese backend se ha retirado y que las cifras con la ruta HRX actual están pendientes de remedición):

| Metrica | Valor |
|---|---|
| pp512 (prefill) | 543 tok/s |
| tg128 (generacion) | 19,4 tok/s |

Calidad de la cuantización frente al BF16 de microsoft/phi-4 (16 ventanas de 512 tokens de wikitext-2, CPU, 2026-11-29):

| Metrica | Valor | Umbral del autor |
|---|---|---|
| Coincidencia top-1 | 93,5 % | 95 % |
| KLD media | 0,0183 | no disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 9-10 GB con Q4_K_M, considerando pesos (9,1 GB) más overhead de contexto y caché KV; el dato exacto no está disponible en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada. El autor cita un equipo Strix Halo (GPU integrada AMD) como plataforma de medida.
- GPU de consumo: por tamaño, el archivo encaja en GPUs con 12 GB o más de VRAM (por ejemplo, RTX 3060 de 12 GB, RTX 4070, RTX 4080), aunque esta estimación no está confirmada por el autor.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), el motor propietario 1bit (`1bit serve -m phi-4-Q4_K.gguf --device hrx`) y cualquier runtime compatible con GGUF. vLLM, TGI y Ollama no se mencionan en la información disponible.
- Latencia y throughput: 543 tok/s en prefill y 19,4 tok/s en generación sobre Strix Halo con Vulkan; cifras para otras plataformas no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| 1bit-MONSTER/phi-4-GGUF (este) | 14,7B | no disponible | GGUF Q4_K_M | MIT | Espejo del GGUF oficial de Microsoft; 93,5 % top-1 vs BF16 |
| microsoft/phi-4-gguf | 14,7B | no disponible | GGUF (varias cuantizaciones) | MIT | Fuente original; incluye Q8_0 y otras variantes recomendadas por el autor |
| microsoft/phi-4 (BF16) | 14,7B | no disponible | safetensors | MIT | Referencia de calidad máxima; requiere más memoria |

No se dispone de datos de benchmarks de tareas para establecer una comparación de rendimiento con alternativas de otros fabricantes; esa información no está disponible.

## Limitaciones y advertencias

- Calidad por debajo del umbral del propio autor: 93,5 % de coincidencia top-1 frente al BF16, frente al 95 % exigido; para uso en producción con requisitos de calidad se recomienda Q8_0 o superior.
- No es una cuantización propia: el repositorio redistribuye bytes de Microsoft sin modificarlos; cualquier problema de calidad es atribuible al esquema Q4_K_M original, no a un proceso de conversión de este autor.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas para esta cuantización.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no se documentan en la información disponible.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento originales de Microsoft.
- Las métricas de rendimiento proceden del backend Vulkan, ya retirado del motor del autor; las cifras con la ruta HRX actual están pendientes de remedición y podrían diferir.
- Repositorio con muy poca tracción (239 descargas, 0 likes) y última actualización en diciembre de 2026; para uso serio es preferible acudir al repositorio oficial de Microsoft.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/phi-4-GGUF
- Modelo base: https://huggingface.co/microsoft/phi-4
- GGUF oficial de Microsoft: https://huggingface.co/microsoft/phi-4-gguf
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Familias del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del autor: https://huggingface.co/1bit-MONSTER#start-here
