# mradermacher/Aion-1.0-Instruct-2.3B-Abliterated-i1-GGUF

## Resumen

Aion-1.0-Instruct-2.3B-Abliterated-i1-GGUF es una recopilación de cuantizaciones en formato GGUF generada por mradermacher a partir del modelo base OpenIntelligenceNet/Aion-1.0-Instruct-2.3B-Abliterated. Se trata de una variante "abliterated" (con las direcciones de rechazo eliminadas mediante edición de pesos) del modelo instruct Aion-1.0 de 2.3B, orientada a ejecución local en hardware de consumo mediante llama.cpp y derivados.

El modelo original pertenece a la familia Aion-1.0, un modelo instruct de aproximadamente 2.300 millones de parámetros publicado por OpenIntelligenceNet. La versión "Abliterated" modifica los pesos para reducir los comportamientos de rechazo típicos de los modelos alineados, lo que la hace relevante para investigadores que estudian alineamiento, seguridad o necesitan respuestas sin filtros para casos de uso internos controlados.

Este repositorio concreto no contiene un modelo nuevo: es un paquete de cuantizaciones GGUF con método de cuantización ponderado por matriz de importancia (imatrix), con 23 variantes desde Q2_K hasta Q6_K e IQ1/IQ2/IQ3/IQ4, lo que permite desplegar el modelo desde dispositivos con muy poca memoria hasta estaciones de trabajo con GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla en la informacion disponible) |
| Parametros totales | 2.3B (metadatos Hub: 1.206.772 tensores/parametros de pesos) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q4_0, Q4_1, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL (small) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones derivadas de safetensors del modelo original) |

## Arquitectura y entrenamiento

La arquitectura del modelo subyacente es de tipo transformer decoder-only con aproximadamente 2.3B de parámetros, según el nombre del modelo. La información disponible no detalla el número de capas, dimensiones ocultas, número de cabezas de atención, ni la longitud de contexto nativa. Tampoco se especifica el número de tokens de entrenamiento, la composición del dataset, ni si se aplicó RLHF, DPO u otro método de alineamiento.

La característica técnica distintiva de esta variante es el proceso de "abliteration", una técnica de edición de pesos que identifica y neutraliza las direcciones en el espacio de activaciones asociadas con el rechazo de peticiones, reduciendo la tendencia del modelo a declinar solicitudes. El repositorio de mradermacher aplica cuantización con imatrix (matriz de importancia calculada sobre un conjunto de calibración) y produce 23 variantes GGUF con distintos niveles de compresión y calidad. La metadata de la model card indica `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que confirma la conversión desde pesos Hugging Face.

## Capacidades

- Generación de texto en modo instruct (el nombre "Instruct" indica ajuste para seguir instrucciones).
- Razonamiento y respuesta a preguntas de propósito general, limitado por el tamaño de 2.3B parámetros.
- Generación de código y tareas de programación básica (capacidad esperable en modelos instruct de este tamaño, aunque no verificada con benchmarks en la información disponible).
- Comportamiento "abliterated": menor tendencia a rechazar solicitudes que el modelo alineado original.
- Ejecución local en CPU y GPU mediante llama.cpp y formatos GGUF.
- Soporte de cuantizaciones de 2 a 6 bits, incluyendo formatos IQ de bajo bit para entornos con memoria muy restringida.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, function calling, modo thinking, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo permite estudiar el efecto de la abliteración comparando respuestas del modelo original frente a la variante modificada en conjuntos de prompts de evaluación de rechazo.
- Ejecución local en portátiles y equipos de consumo: las cuantizaciones Q2_K a Q4_K permiten ejecutar un modelo de 2.3B en CPU o en GPU con 4-8 GB de VRAM mediante llama.cpp u Ollama, útil para prototipado sin acceso a la nube.
- Despliegue en dispositivos edge o entornos sin conexión: los formatos IQ1/IQ2 reducen el peso a menos de 1-2 GB, permitiendo inferencia en Raspberry Pi, móviles o sistemas embebidos con memoria limitada.
- Generación de texto creativo sin restricciones en entornos controlados: la variante abliterated es adecuada para proyectos de escritura o roleplay donde el filtrado del modelo alineado resulta limitante, siempre que el operador asuma la responsabilidad del contenido generado.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 23 variantes del mismo modelo, lo que permite medir el impacto de la cuantización en perplejidad y calidad de generación para calibrar despliegues en producción.
- Prototipado de asistentes conversacionales internos: el modelo puede integrarse en pipelines de llama.cpp o vLLM para pruebas de concepto de chatbots con contexto corto, antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (2.3B parámetros, aproximada según cuantización):
  - Q2_K / Q2_K_S: ~1,0-1,5 GB.
  - IQ2_XXS / IQ2_XS / IQ2_S / IQ2_M: ~0,8-1,5 GB.
  - IQ3_XXS / IQ3_XS / IQ3_S / IQ3_M / Q3_K_S / Q3_K_M / Q3_K_L: ~1,2-2,0 GB.
  - Q4_0 / Q4_1 / Q4_K_S / Q4_K_M / IQ4_XS / IQ4_NL: ~1,5-2,5 GB.
  - Q5_K_S / Q5_K_M: ~2,0-3,0 GB.
  - Q6_K: ~2,5-3,5 GB.
- GPU recomendadas: cualquier GPU consumer moderna con 4 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090) puede ejecutar las cuantizaciones Q4_K_M o superiores con holgura. En GPUs de datacenter (A100, H100) el modelo ocupa una fracción mínima de memoria y queda limitado por latencia más que por capacidad.
- Cabe en GPU consumer: sí, en todas las GPU consumer con 4 GB o más de VRAM; las cuantizaciones IQ1/IQ2 pueden ejecutarse incluso en CPU y en dispositivos con 2 GB de RAM.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, llama-cpp-python, text-generation-webui, KoboldCpp. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que requerirían convertir a safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Para un modelo de 2.3B en Q4_K_M, en una RTX 4090 se esperan decenas de tokens por segundo, y en CPU moderna varios tokens por segundo, pero estos valores no están verificados en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Aion-1.0-Instruct-2.3B-Abliterated (GGUF) | 2.3B | no disponible | no disponible | Hugging Face (mradermacher) | Variante abliterated, 23 cuantizaciones GGUF |
| Aion-1.0-Instruct-2.3B-Abliterated (original) | 2.3B | no disponible | no disponible | Hugging Face (OpenIntelligenceNet) | Pesos originales en safetensors |
| Gemma 2 2B Instruct | 2.6B | 8K | Gemma Terms | Hugging Face (Google) | Modelo instruct de tamaño similar, ampliamente soportado |
| Qwen2.5 3B Instruct | 3.1B | 32K | Apache 2.0 | Hugging Face (Alibaba) | Contexto largo y licencia permisiva |
| Llama 3.2 3B Instruct | 3.2B | 128K | Llama 3.2 Community License | Hugging Face (Meta) | Contexto muy largo, ecosistema maduro |

La comparativa se basa en datos públicos de los modelos alternativos; los datos del modelo Aion no están disponibles en la información proporcionada más allá del tamaño. La ventaja principal de este repositorio es la disponibilidad de cuantizaciones GGUF de bajo bit (IQ1/IQ2) y la naturaleza abliterated, ausente en las alternativas comerciales o alineadas.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible consultar la licencia del modelo original OpenIntelligenceNet/Aion-1.0-Instruct-2.3B-Abliterated antes de cualquier despliegue en producción.
- La abliteración reduce los rechazos del modelo, lo que incrementa el riesgo de generar contenido dañino, sesgado o inapropiado; no debe desplegarse en aplicaciones de cara al público sin filtros adicionales.
- Riesgo de alucinación elevado por el tamaño reducido (2.3B parámetros) y la ausencia de benchmarks publicados que permitan calibrar su fiabilidad.
- El contexto máximo no está documentado; no debe asumirse más allá de unos pocos miles de tokens sin verificación empírica.
- Los idiomas soportados no están documentados; el comportamiento en castellano no está verificado.
- Las cuantizaciones de muy bajo bit (IQ1_S, IQ1_M, IQ2_XXS) degradan notablemente la calidad de generación; para uso serio se recomienda Q4_K_M o superior.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo aparece como 0.0 GB en los metadatos, lo que sugiere que los archivos pueden no estar completamente subidos o indexados; conviene verificar la integridad de los ficheros antes de descargarlos.
- La fecha de creación (2026-12-20) es posterior a la fecha actual en la mayoría de contextos, lo que puede indicar un error de metadatos o una fecha programada; conviene tratar el repositorio con cautela.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Aion-1.0-Instruct-2.3B-Abliterated-i1-GGUF
- Modelo original: https://huggingface.co/OpenIntelligenceNet/Aion-1.0-Instruct-2.3B-Abliterated
- Perfil del autor de las cuantizaciones: https://huggingface.co/mradermacher
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
