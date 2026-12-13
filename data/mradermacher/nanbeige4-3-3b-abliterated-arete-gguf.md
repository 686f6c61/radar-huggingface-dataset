# mradermacher/Nanbeige4.3-3B-Abliterated-Arete-GGUF

## Resumen

Nanbeige4.3-3B-Abliterated-Arete-GGUF es un repositorio de cuantizaciones estáticas en formato GGUF generado por mradermacher a partir del modelo base balllvin/Nanbeige4.3-3B-Abliterated-Arete. Se trata, por tanto, de una conversión de pesos orientada a inferencia local eficiente, no de un modelo entrenado desde cero. El modelo subyacente pertenece a la familia Nanbeige 4.3, de 3.000 millones de parámetros, sobre el que se han aplicado las modificaciones "Abliterated" y "Arete" (variantes de ajuste fino comunitario cuyo detalle técnico no está documentado en la información disponible).

La relevancia de este repositorio es práctica: permite ejecutar un modelo de 3B en hardware de consumo mediante llama.cpp u Ollama, con múltiples niveles de cuantización que abarcan desde Q2_K hasta F16. El autor publica únicamente cuantizaciones estáticas (sin K-quants dinámicos ni imatrix), lo que simplifica el despliegue pero limita el ajuste fino de la calidad por bit.

No se dispone de información sobre arquitectura interna, datos de entrenamiento, licencia ni idiomas soportados más allá de lo inferible del nombre del modelo base. Esta ficha refleja exclusivamente los datos verificables del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Nanbeige 4.3, presumiblemente transformer decoder-only) |
| Parametros totales | aproximadamente 3.000 millones (según nombre del modelo) |
| Parametros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas, convert_type: hf) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base Nanbeige4.3-3B en la documentación proporcionada. Por convención de la familia Nanbeige y por el tamaño declarado, se trataría de un transformer decoder-only de aproximadamente 3.000 millones de parámetros, pero este dato no está confirmado en la información disponible.

El proceso de entrenamiento del modelo base tampoco está documentado: se desconoce el número de tokens, la composición del dataset, la existencia de fases de RLHF o DPO, y el detalle de los ajustes "Abliterated" (típicamente asociado a la eliminación de comportamientos de rechazo) y "Arete" (variante de ajuste fino de la comunidad). El repositorio de mradermacher se limita a la conversión a GGUF y a la generación de cuantizaciones estáticas con quantize_version 2 y output_tensor_quantised 1. No se ha aplicado cuantización con imatrix ni se incluyen pesos mmproj, lo que sugiere un modelo exclusivamente de texto.

## Capacidades

- Generación de texto autoregresiva en el formato estándar de los modelos causales.
- Razonamiento y conversación multi-turno, presumiblemente, aunque sin confirmación documental.
- Ejecución local en CPU y GPU mediante llama.cpp y derivados (Ollama, LM Studio, koboldcpp).
- Selección de precisión según recursos: desde IQ4_XS/Q2_K para entornos muy limitados hasta F16 para máxima fidelidad.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta soporte multimodal (visión, audio) ni modo de razonamiento explícito.
- Capacidades multilingües no disponibles en la información.

## Casos de uso

- Inferencia local en portátiles: las cuantizaciones Q4_K_M y Q4_K_S permiten ejecutar un modelo de 3B en GPUs de 4-6 GB o en CPU con RAM suficiente, útil para prototipado sin conexión.
- Asistentes personales offline: el modelo puede integrarse en aplicaciones de escritorio (LM Studio, Ollama) para generar texto y mantener conversaciones sin enviar datos a la nube.
- Generación de texto en entornos con recursos restringidos: la variante Q2_K o IQ4_XS posibilita desplegar el modelo en dispositivos de gama baja o contenedores con poca memoria.
- Experimentación con ajustes finos comunitarios: investigadores que quieran evaluar el efecto de las modificaciones "Abliterated" y "Arete" sobre el modelo base Nanbeige 4.3 pueden comparar directamente con las cuantizaciones publicadas.
- Base para pipelines de generación de texto por lotes: al ser un modelo de 3B, el throughput en GPU consumer es aceptable para tareas de resumen o clasificación a pequeña escala.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece doce variantes del mismo modelo, lo que permite medir el impacto de la precisión en la calidad de salida para un caso de uso concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, según tamaño de 3B):
  - F16: en torno a 6-7 GB.
  - Q8_0: en torno a 3,5-4 GB.
  - Q6_K: en torno a 2,8-3,2 GB.
  - Q5_K_M / Q5_K_S: en torno a 2,4-2,8 GB.
  - Q4_K_M / Q4_K_S: en torno a 2,0-2,4 GB.
  - Q3_K_L / Q3_K_M / Q3_K_S: en torno a 1,6-2,0 GB.
  - Q2_K / IQ4_XS: en torno a 1,2-1,7 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB o superiores para F16; RTX 3050 8 GB o GTX 1660 6 GB para Q4/Q5; iGPU o CPU para Q2/Q3.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs con 4 GB o más usando cuantizaciones Q4 o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp, text-generation-webui y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles; dependerán del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Abliterated-Arete (este) | ~3B | no disponible | no disponible | GGUF | Hugging Face |
| Llama 3.2 3B Instruct | 3B | 128k | Llama 3.2 Community | safetensors, GGUF | Hugging Face, Ollama |
| Qwen2.5 3B Instruct | 3B | 32k | Apache 2.0 | safetensors, GGUF | Hugging Face, Ollama |
| Phi-3.5-mini | 3,8B | 128k | MIT | safetensors, GGUF | Hugging Face, Ollama |

La comparación de rendimiento con estos modelos no puede realizarse porque no hay benchmarks publicados en la información disponible. La principal diferencia frente a las alternativas es la licencia, que aquí no está declarada y debe verificarse antes de cualquier uso comercial.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; es imprescindible contactar con el autor del modelo base o revisar su repositorio original.
- Modelo derivado de un ajuste fino comunitario ("Abliterated"): este tipo de modificaciones suele reducir los mecanismos de rechazo, lo que incrementa el riesgo de generar contenido inapropiado o dañino sin filtros.
- Sin datos de benchmarks ni evaluación de calidad: no hay evidencia publicada del rendimiento real frente al modelo base.
- Sin información sobre sesgos, alucinación o comportamiento multilingüe.
- El repositorio es una conversión de pesos, no un modelo original: los problemas de calidad del modelo subyacente se heredan íntegramente.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay validación comunitaria de las cuantizaciones.
- Las cuantizaciones Q2_K e IQ4_XS pueden degradar notablemente la coherencia en modelos pequeños; se recomienda Q4_K_M o superior para producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Nanbeige4.3-3B-Abliterated-Arete-GGUF
- Modelo base: https://huggingface.co/balllvin/Nanbeige4.3-3B-Abliterated-Arete
