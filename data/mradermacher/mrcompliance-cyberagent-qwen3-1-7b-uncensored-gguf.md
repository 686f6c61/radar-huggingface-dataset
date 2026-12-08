# mradermacher/MrCompliance-CyberAgent-Qwen3-1.7B-Uncensored-GGUF

## Resumen

MrCompliance-CyberAgent-Qwen3-1.7B-Uncensored-GGUF es una compilación de cuantizaciones estáticas en formato GGUF del modelo base MrCompliance-CyberAgent-Qwen3-1.7B-Uncensored, publicado por el usuario sallani. El repositorio lo mantiene mradermacher, un perfil habitual en Hugging Face especializado en generar versiones cuantizadas de modelos abiertos para su uso con llama.cpp y herramientas compatibles.

El modelo subyacente parte de Qwen3-1.7B, un transformer denso de la familia Qwen3 de Alibaba, y ha sido ajustado (fine-tuning) para eliminar los mecanismos de rechazo y moderación, orientándolo a temáticas de cumplimiento normativo y ciberseguridad. El sufijo "Uncensored" indica que se ha entrenado para responder a peticiones que un modelo alineado estándar rechazaría.

La relevancia de este repositorio es práctica: ofrece el modelo en múltiples niveles de cuantización (desde Q2_K hasta f16) para que pueda ejecutarse en hardware de consumo. No obstante, la información pública disponible es mínima: no hay model card descriptiva, ni datos de entrenamiento, benchmarks o licencia declarada, lo que limita seriamente su evaluación rigurosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-1.7B) |
| Parametros totales | 1.700 millones (aproximado, segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El repositorio contiene únicamente pesos cuantizados en GGUF generados a partir del modelo sallani/MrCompliance-CyberAgent-Qwen3-1.7B-Uncensored, que a su vez deriva de Qwen3-1.7B. Se trata, por tanto, de un transformer denso de aproximadamente 1.700 millones de parámetros, la variante más pequeña de la familia Qwen3.

No se dispone de información sobre el proceso de ajuste fino aplicado por sallani: se desconoce el volumen de tokens de entrenamiento, la composición del dataset, si se emplearon técnicas de RLHF, DPO o ajuste supervisado, y qué metodología se usó para eliminar los rechazos ("uncensoring"). Tampoco hay datos sobre innovaciones técnicas específicas más allá de las propias de la arquitectura Qwen3 base. Los metadatos del repositorio solo indican que la conversión se realizó con convert_type hf y quantize_version 2, parámetros propios del pipeline de cuantización de mradermacher.

## Capacidades

- Generación de texto en el modelo base; las capacidades concretas del ajuste "CyberAgent" y "Compliance" no están documentadas.
- Presunta orientación a temáticas de ciberseguridad y cumplimiento normativo, según el nombre del modelo.
- Respuestas sin rechazo ante peticiones que un modelo alineado estándar bloquearía (comportamiento "uncensored").
- Soporte de tool calling y function calling: no disponible (no confirmado en la información).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo se comporta un modelo sin mecanismos de rechazo, útil para analizar sesgos y riesgos en entornos controlados de laboratorio.
- Evaluación de técnicas de "uncensoring": sirve como referencia para comparar el efecto del ajuste fino sobre la tasa de rechazo frente al Qwen3-1.7B original.
- Pruebas de despliegue en hardware limitado: al ser un modelo de 1.700 millones de parámetros en GGUF, permite validar pipelines de inferencia local con llama.cpp en equipos modestos antes de escalar a modelos mayores.
- Generación de texto offline en entornos aislados: su tamaño reducido y formato GGUF facilitan ejecutarlo en máquinas sin GPU dedicada para tareas de redacción o resumen de baja exigencia.
- Experimentación con cuantizaciones: el repositorio ofrece hasta doce variantes, lo que permite medir el impacto de la cuantización (Q2_K frente a Q8_0) en calidad y velocidad sobre un mismo modelo.
- Prototipado de asistentes especializados en normativa y seguridad: como base para construir demos internas, siempre que se valide previamente la calidad y seguridad de las respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en Q4_K_M, en torno a 1,2-1,5 GB en Q8_0 y cerca de 3,5 GB en f16 (cálculo teórico a partir del número de parámetros, no confirmado por el autor).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; una RTX 3060, RTX 4060 o superior es suficiente incluso en f16.
- Cabe en GPU de consumo: sí, en la práctica totalidad de tarjetas actuales, e incluso puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MrCompliance-CyberAgent-Qwen3-1.7B-Uncensored-GGUF | ~1,7 B | no disponible | no disponible | GGUF | Ajuste sin rechazos, sin documentación |
| Qwen3-1.7B (original) | 1,7 B | no disponible | Apache 2.0 (familia Qwen3) | safetensors, GGUF | Modelo alineado de referencia |
| Llama 3.2 1B | 1,2 B | 128 K | Llama 3.2 Community License | safetensors, GGUF | Alternativa pequeña con licencia restrictiva |
| Gemma 3 1B | 1 B | 32 K | Gemma Terms of Use | safetensors, GGUF | Alternativa de Google con contexto amplio |

## Limitaciones y advertencias

- Ausencia total de model card: no hay información sobre entrenamiento, datos, evaluación ni uso previsto, lo que impide una evaluación rigurosa.
- Licencia no declarada: no se puede confirmar si el uso comercial está permitido; además, la licencia del modelo base Qwen3 (Apache 2.0) podría no cubrir los términos del ajuste derivado.
- Riesgo elevado de alucinación y de respuestas dañinas: al ser un modelo "uncensored", carece de las salvaguardas habituales y puede generar contenido inapropiado, incorrecto o inseguro.
- Sesgos desconocidos: sin documentación sobre el dataset de ajuste, no es posible evaluar sesgos de género, raza, idioma o ideología.
- Idiomas y contexto sin confirmar: se desconoce si conserva el multilingüismo y la ventana de contexto del Qwen3 original.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso ni validación por parte de la comunidad.
- No apto para producción sin auditoría previa: la combinación de licencia incierta, falta de benchmarks y comportamiento sin filtros desaconseja su despliegue en entornos reales sin una evaluación exhaustiva.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/MrCompliance-CyberAgent-Qwen3-1.7B-Uncensored-GGUF
- Modelo base del ajuste: https://huggingface.co/sallani/MrCompliance-CyberAgent-Qwen3-1.7B-Uncensored
- Familia Qwen3 (referencia): https://huggingface.co/Qwen
