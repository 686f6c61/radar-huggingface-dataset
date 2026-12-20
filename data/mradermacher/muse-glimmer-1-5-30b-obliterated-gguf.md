# mradermacher/Muse-Glimmer-1.5-30B-OBLITERATED-GGUF

## Resumen

Muse-Glimmer-1.5-30B-OBLITERATED-GGUF es un repositorio de cuantizaciones estáticas en formato GGUF generado por mradermacher a partir del modelo base OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED. Se trata, por tanto, de una ficha de distribución de pesos cuantizados y no de un modelo original: el trabajo técnico de este repositorio consiste en convertir el checkpoint original en formato Hugging Face a GGUF y publicar múltiples niveles de cuantización para su uso con motores de inferencia local como llama.cpp u Ollama.

El modelo subyacente tiene 27.854.794.240 parámetros (~27,9 mil millones), lo que lo sitúa en la categoría de modelos densos de ~30B. El repositorio ocupa 32,7 GB e incluye las variantes F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K e IQ4_XS, lo que permite desplegar el modelo desde hardware de gama alta hasta equipos de consumo con VRAM limitada.

La relevancia de este repositorio es práctica: facilita el despliegue local del modelo sin necesidad de convertir manualmente los pesos, ofreciendo un abanico de cuantizaciones que cubre distintos compromisos entre calidad y huella de memoria. No se dispone de información sobre el desarrollador del modelo base, la licencia, los idiomas soportados ni datos de entrenamiento en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 27.854.794.240 (~27,9B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas, quantize_version 2, output_tensor_quantised 1) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo base en la información disponible. El único dato estructural explícito es el número de parámetros (27.854.794.240), que corresponde a un modelo denso de aproximadamente 30B. No se indica si emplea atención completa, atención lineal, arquitectura híbrida o mezcla de expertos, ni se detallan la longitud de contexto nativa, la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron técnicas de alineación como RLHF o DPO.

En cuanto al proceso de cuantización, la model card indica que se trata de cuantizaciones estáticas generadas con quantize_version 2 y output_tensor_quantised 1, a partir de una conversión de tipo hf. No se especifica si el modelo base cuenta con capas multimodales (el campo skip_mmproj aparece vacío) ni se detalla el método exacto de cuantización por tensor.

## Capacidades

- Generación de texto conversacional: el repositorio está etiquetado como "conversational" y "endpoints_compatible", lo que indica que el modelo está orientado a diálogo multi-turno.
- Compatibilidad con endpoints: la etiqueta endpoints_compatible sugiere que puede servirse mediante infraestructura compatible con la API de inferencia de Hugging Face.
- Ejecución local: al estar en formato GGUF, es compatible con motores de inferencia local como llama.cpp, Ollama y otros derivados.
- Capacidades de razonamiento, código, matemáticas, visión, tool calling, agentes o modo thinking: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles (el campo de idiomas está vacío).

## Casos de uso

- Despliegue local en estación de trabajo: usar la cuantización Q4_K_M o Q5_K_M con llama.cpp u Ollama para ejecutar un modelo de ~28B en una GPU de consumo con 24 GB de VRAM, manteniendo un equilibrio razonable entre calidad y velocidad.
- Servidor de inferencia en producción con GPU de datacenter: emplear la variante F16 o Q8_0 en vLLM o TGI para servir el modelo con la máxima fidelidad numérica posible en un entorno con A100/H100.
- Prototipado de asistentes conversacionales: aprovechar la etiqueta "conversational" para construir chatbots multi-turno en local antes de decidir si se escala a un modelo mayor o a una API.
- Evaluación comparativa de cuantizaciones: el repositorio incluye 12 niveles de cuantización, lo que permite medir empíricamente la degradación de calidad entre Q2_K, Q4_K_M, Q8_0 y F16 sobre el mismo modelo base.
- Integración en pipelines de CI/CD para pruebas de regresión de modelos: usar una cuantización ligera (Q3_K_M o Q4_K_S) en runners con recursos limitados para validar prompts y respuestas sin depender de servicios externos.
- Investigación sobre efectos de la cuantización: comparar las salidas del modelo original en safetensors con las de las variantes GGUF para estudiar el impacto de la cuantización en tareas de generación y razonamiento.
- Despliegue en entornos sin conexión: al ser pesos locales en GGUF, el modelo puede ejecutarse en infraestructura aislada sin acceso a Internet, útil en escenarios con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, según tamaño de pesos y overhead de contexto):
  - F16: ~56 GB de pesos, requiere 64 GB o más de VRAM (A100 80GB, H100 80GB, o configuración multi-GPU).
  - Q8_0: ~30 GB de pesos, requiere ~32-36 GB de VRAM (A100 40GB, H100, o dos RTX 4090).
  - Q6_K: ~23 GB de pesos, requiere ~26-28 GB de VRAM (A100 40GB o dos GPU de 24 GB).
  - Q5_K_M / Q5_K_S: ~19-20 GB de pesos, requiere ~22-24 GB de VRAM (RTX 4090 24GB, A6000).
  - Q4_K_M / Q4_K_S: ~16-17 GB de pesos, requiere ~18-20 GB de VRAM (RTX 4090 24GB, RTX 4080 16GB con contexto reducido).
  - Q3_K_L / Q3_K_M / Q3_K_S: ~13-15 GB de pesos, requiere ~15-17 GB de VRAM (RTX 4080, RTX 4070 Ti Super).
  - Q2_K: ~10-11 GB de pesos, requiere ~12-13 GB de VRAM (RTX 4070, RTX 3060 12GB con contexto corto).
  - IQ4_XS: ~14-15 GB de pesos, requiere ~16-18 GB de VRAM.
- GPU recomendadas: A100 80GB o H100 para F16/Q8_0; A100 40GB para Q6_K; RTX 4090 24GB para Q4_K_M y Q5_K_M; RTX 4080/4070 Ti Super para Q3_K; RTX 4070 o 3060 12GB para Q2_K.
- Cabe en GPU de consumo: sí, en RTX 4090 (Q4_K_M, Q5_K_M), RTX 4080 (Q3_K), RTX 4070 (Q2_K). En GPU de 8 GB no es viable con cuantizaciones estándar.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF. Para F16/Q8_0 también vLLM o TGI si el motor soporta GGUF (conversión previa a safetensors recomendada).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos suficientes sobre el modelo base (arquitectura, contexto, benchmarks) para establecer una comparativa rigurosa con alternativas. Se indica "no disponible".

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-OBLITERATED-GGUF | ~27,9B | no disponible | no disponible | GGUF | Cuantizaciones estáticas de 12 niveles |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de información para comparar |

## Limitaciones y advertencias

- Licencia no especificada: al no indicarse la licencia del modelo base ni de las cuantizaciones, no se puede confirmar si el uso comercial está permitido. Es imprescindible verificar la licencia del repositorio original OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED antes de cualquier uso en producción.
- Degradación por cuantización: las variantes Q2_K y Q3_K_S pueden sufrir pérdidas notables de calidad en tareas de razonamiento y generación de código. Se recomienda Q4_K_M o superior para uso serio.
- Alucinación: no hay datos publicados sobre tasas de alucinación ni sobre evaluación de fidelidad; se debe asumir el riesgo habitual de los modelos generativos de ~30B.
- Sesgos: no disponibles. No se ha documentado la composición del dataset de entrenamiento ni evaluaciones de sesgo.
- Idiomas: no se especifican los idiomas soportados; el rendimiento en castellano es desconocido.
- Contexto: la longitud de contexto no está documentada, lo que impide planificar aplicaciones que dependan de ventanas largas.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de comunidad ni de validación independiente de las cuantizaciones.
- Modelo "OBLITERATED": el nombre sugiere una modificación del modelo original (posiblemente ablación de capas o ajustes específicos), pero no se documenta en qué consiste dicha modificación ni su impacto en el comportamiento.
- Fecha de creación: el repositorio está fechado el 20 de diciembre de 2026, lo que debe tenerse en cuenta al evaluar su vigencia y soporte.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-OBLITERATED-GGUF
- Modelo base: https://huggingface.co/OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED
