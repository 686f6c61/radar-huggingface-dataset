# dealignai/Qwen4-35B-A3B-ABLITERATED-GGUF

## Resumen

El modelo identificado como `dealignai/Qwen4-35B-A3B-ABLITERATED-GGUF` es un artefacto publicado en Hugging Face por el usuario `dealignai`. Por la nomenclatura del repositorio, se trataría de una variante del supuesto modelo Qwen4 de arquitectura MoE (Mezcla de Expertos) con 35 mil millones de parámetros totales y 3 mil millones de parámetros activos, distribuida en formato GGUF. El sufijo "ABLITERATED" sugiere una modificación deliberada de los pesos originales, presumiblemente orientada a eliminar o atenuar mecanismos de rechazo o alineación de seguridad, práctica habitual en la comunidad de "abliteración" de modelos.

La información disponible en la ficha de Hugging Face es extremadamente limitada: cero descargas, un único "like", ausencia de pipeline declarado, licencia no especificada e idiomas no indicados. No se aporta model card, paper, blog ni documentación técnica asociada. Además, la fecha de creación indicada (2026-12-04) es posterior a la fecha actual, lo que impide verificar la existencia real del modelo o de sus pesos.

Por todo ello, esta ficha se limita a describir lo que puede inferirse de los metadatos y de la convención de nombres, marcando explícitamente como "no disponible" cualquier dato que no pueda confirmarse. No debe interpretarse como una evaluación validada del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (inferida de la nomenclatura "A3B"); no confirmada |
| Parametros totales | 35B (según nombre del repositorio) |
| Parametros activos | 3B (según nombre del repositorio) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones concretas no especificadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo. La nomenclatura "35B-A3B" es coherente con un transformer de tipo MoE con 35 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token, patrón habitual en la familia Qwen. Sin embargo, no se confirma ni el número de expertos, ni la dimensión oculta, ni el número de capas, ni el mecanismo de atención empleado (atención completa, atención lineal, híbrida, etc.).

Tampoco se documenta el corpus de entrenamiento, el número de tokens procesados, la composición del dataset ni si hubo fases de ajuste fino supervisado, RLHF o DPO. El sufijo "ABLITERATED" indica que los pesos han sido modificados respecto al modelo base, presumiblemente mediante técnicas de abliteración (direcciones de rechazo eliminadas en el espacio de activaciones), pero no se aporta ninguna descripción del procedimiento, de los datos empleados ni del impacto medido sobre el comportamiento.

## Capacidades

- Generación de texto: capacidad esperable por tratarse de un modelo de lenguaje, aunque no verificada.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Efecto de la abliteración: se espera una reducción de las respuestas de rechazo, pero no hay evaluación publicada que lo cuantifique.

## Casos de uso

- Experimentación en investigación sobre alineación y seguridad: el modelo puede utilizarse para estudiar cómo la abliteración afecta a las respuestas ante prompts sensibles, siempre en entornos controlados y con revisión ética.
- Evaluación comparativa de robustez: útil para contrastar el comportamiento del modelo base frente a la variante modificada en tareas de clasificación de contenido.
- Despliegue local en formato GGUF: al estar cuantizado en GGUF, puede ejecutarse con llama.cpp u Ollama en hardware de consumo, lo que facilita pruebas offline sin dependencia de servicios en la nube.
- Prototipado de pipelines de generación de texto: sirve como componente de prueba en flujos de generación, resumen o extracción, siempre que se valide su calidad con datos propios.
- Investigación sobre cuantización: permite analizar la degradación de calidad entre distintas cuantizaciones GGUF del mismo modelo.
- Estudio de sesgos y contenido dañino: dado su carácter presumiblemente "abliterado", puede emplearse para auditar qué tipos de contenido se generan sin filtros, con las precauciones oportunas.
- No se recomienda su uso en producción orientada a usuarios finales sin una evaluación previa exhaustiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; para un modelo de 35B en GGUF, una cuantización Q4_K_M requeriría aproximadamente 20-22 GB de VRAM, y una Q8_0 en torno a 37-38 GB, como estimación orientativa basada en el tamaño de parámetros.
- GPU recomendadas: no disponible; por tamaño, cabría esperar RTX 4090 (24 GB) para cuantizaciones bajas, y A100 40/80 GB o H100 para cuantizaciones altas.
- Compatibilidad con GPU de consumo: parcialmente probable en cuantizaciones Q4 o inferiores en GPUs con 24 GB o más.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; vLLM y TGI requerirían conversión a otros formatos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado modelos comparables verificables en la información proporcionada, y la propia existencia del modelo no puede confirmarse con los datos disponibles.

## Limitaciones y advertencias

- La información pública es prácticamente inexistente: sin model card, sin licencia, sin idiomas declarados y sin benchmarks.
- La fecha de creación indicada (2026-12-04) es futura, lo que impide verificar la autenticidad del repositorio y de los pesos.
- El sufijo "ABLITERATED" implica una modificación de los pesos orientada a reducir rechazos; esto puede aumentar el riesgo de generar contenido dañino, sesgado o inapropiado.
- Riesgo elevado de alucinación y de comportamiento impredecible al no existir evaluaciones publicadas.
- Licencia no especificada: no puede garantizarse el uso comercial ni la redistribución.
- Posibles sesgos heredados del modelo base, no documentados.
- No apto para producción sin una evaluación independiente de calidad, seguridad y cumplimiento normativo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dealignai/Qwen4-35B-A3B-ABLITERATED-GGUF
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
