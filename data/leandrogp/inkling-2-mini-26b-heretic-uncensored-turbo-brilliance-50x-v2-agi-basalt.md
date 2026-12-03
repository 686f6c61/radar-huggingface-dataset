# LeandroGP/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI-BASALT

## Resumen

Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI-BASALT es una conversión al formato `.basalt` del modelo DavidAU/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI, publicada por el usuario LeandroGP. Se trata de una cuantización comunitaria de un fine-tune derivado, a su vez, del modelo base thinkingmachines/Inkling-2-Mini. El repositorio no aporta documentación técnica propia: el autor declara explícitamente que es un trabajo de aficionado, sin pruebas formales ni benchmarks, y remite al repositorio original para especificaciones y ajustes.

El interés de esta ficha es limitado y fundamentalmente práctico: sirve como artefacto listo para usar con la librería `basalt`, con un peso de repositorio de 19,6 GB que sugiere una cuantización de aproximadamente 4-6 bits sobre un modelo de 26B parámetros. No hay información publicada sobre arquitectura interna, composición del dataset de entrenamiento ni resultados de evaluación.

La relevancia actual es marginal: se trata de un modelo derivado de un fine-tune "uncensored" con nomenclatura promocional, sin garantías de calidad y con muy poca tracción en la plataforma (102 descargas y 1 like en el momento de la consulta). Cualquier evaluación seria debería realizarse sobre el modelo base original o sobre el fine-tune de DavidAU, no sobre esta conversión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de thinkingmachines/Inkling-2-Mini; no se detalla en la información proporcionada) |
| Parámetros totales | 26B (según el nombre del modelo; no confirmado en la model card) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | conversión a formato `.basalt` (nivel de bits no especificado); el nombre del repo base sugiere cuantización previa, sin detalle |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (librería `basalt`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo en la documentación proporcionada. El modelo base declarado es thinkingmachines/Inkling-2-Mini, del que no se aportan detalles de arquitectura, número de tokens de entrenamiento, composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. El fine-tune intermedio (DavidAU/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI) tampoco documenta su proceso de entrenamiento en la información disponible.

La única innovación técnica constatable es el formato de empaquetado `.basalt`, propio de la librería `basalt`, que el autor usa para distribuir una versión cuantizada del modelo. No hay información sobre el algoritmo de cuantización empleado, el esquema de bits, ni si se preservan capas en precisión completa.

## Capacidades

- Generación de texto: capacidad esperada por herencia del modelo base, sin verificación documentada en esta conversión.
- Razonamiento y matemáticas: no documentado.
- Generación de código: no documentado.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentado; el campo de idiomas no está disponible.
- Capacidades especiales (modo thinking, visión, audio): no documentado.
- Modo "uncensored": el nombre del fine-tune sugiere un ajuste para reducir rechazos en las respuestas, pero no hay documentación técnica que lo respalde.

## Casos de uso

- Experimentación con la librería `basalt`: el caso de uso más directo es probar el pipeline de carga e inferencia de esta librería con un modelo de 26B cuantizado, sin expectativas de calidad de producción.
- Evaluación comparativa de cuantizaciones: útil para medir la degradación de calidad frente al modelo original de DavidAU, siempre que se realice una evaluación propia, ya que el autor no aporta benchmarks.
- Prototipado local de aplicaciones de texto: para desarrolladores que quieran un modelo de 26B en un único equipo con suficiente VRAM, sirve como banco de pruebas antes de migrar a un modelo con soporte documentado.
- Investigación sobre fine-tunes "uncensored": permite estudiar el comportamiento de modelos ajustados para reducir filtros de rechazo, con las cautelas éticas y legales correspondientes.
- Reproducción de conversiones de formato: como ejemplo práctico de conversión de pesos a `.basalt` para quienes quieran replicar el proceso con otros modelos.
- Docencia y formación: útil en entornos controlados para ilustrar los riesgos de usar artefactos comunitarios sin documentación ni evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 19,6 GB, lo que sugiere que la cuantización cabe en GPUs con 24 GB de VRAM (RTX 3090, RTX 4090) en su configuración actual, siempre que el runtime `basalt` soporte descarga por capas o offloading.
- GPU recomendadas: no hay recomendaciones oficiales. Por tamaño, A100 40GB, H100 80GB o RTX 4090 24GB son opciones razonables para el peso cuantizado; un modelo de 26B en precisión completa requeriría aproximadamente 52 GB en FP16.
- Cabe en GPU de consumo: probablemente sí en RTX 3090/4090 (24 GB) con el peso cuantizado incluido en el repo, aunque no está verificado.
- Opciones de despliegue: la única librería declarada es `basalt`. No hay evidencia de soporte en vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Documentación |
|---|---|---|---|---|---|
| LeandroGP/Inkling-2-Mini-26B-...-BASALT | 26B (según nombre) | no disponible | Apache 2.0 | `.basalt` | Mínima, sin benchmarks |
| DavidAU/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI | 26B (según nombre) | no disponible | no disponible en esta ficha | safetensors (presumible) | Model card del fine-tune |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | Apache 2.0 (con Acceptable Use Policy) | no disponible | Model card original |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo no está garantizado, que puede rendir peor que el original, que no ha realizado pruebas formales y que no ofrece soporte ni actualizaciones.
- No hay benchmarks ni evaluación de calidad publicados; cualquier uso en producción parte de una base no verificada.
- El formato `.basalt` es específico de una librería poco extendida, lo que limita la portabilidad y el soporte de herramientas estándar (vLLM, llama.cpp, TGI).
- El modelo es un fine-tune "uncensored": puede generar contenido sensible, ofensivo o inapropiado con mayor facilidad; requiere filtros y moderación externos en cualquier despliegue público.
- Riesgo elevado de alucinación y de degradación de calidad por la doble cadena de modificaciones (fine-tune + cuantización) sin evaluación intermedia documentada.
- La licencia Apache 2.0 se hereda del modelo base, pero la Acceptable Use Policy de thinkingmachines sigue aplicando según el autor; conviene revisarla antes de un uso comercial.
- No hay información sobre idiomas soportados, sesgos conocidos ni limitaciones de contexto.
- El modelo base original (thinkingmachines/Inkling-2-Mini) es la referencia recomendada para cualquier evaluación rigurosa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LeandroGP/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI-BASALT
- Modelo base del fine-tune: https://huggingface.co/DavidAU/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
