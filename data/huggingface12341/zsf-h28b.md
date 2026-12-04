# huggingface12341/zsf-h28b

## Resumen

zsf-h28b es un modelo de lenguaje de 8.392.695.024 parámetros (aproximadamente 8,4 mil millones) publicado por el usuario huggingface12341 en Hugging Face. Se trata de un modelo resultante de una fusión (merge) de pesos, no de un entrenamiento desde cero: combina cuatro modelos base de la familia Qwen3.5-9B mediante la técnica TIES. Su propósito declarado es servir como modelo de decisión dentro del pool "d3-flash" de la subnet 127 de Zils, una infraestructura distribuida de cómputo e inferencia.

El modelo parte de un "soup" (media uniforme) de dos modelos, jwcwn/zl-flash-body-1 y 1lock/zils-flash-3006, al que se le suma una media recortada y con elección de signo de los vectores de tarea calculados frente al padre común Qwen/Qwen3.5-9B. Los otros dos modelos aportados son alibiserikbay/JevK5-9B y PelaAI/KnowLine-9B-Gen1. El resultado hereda la arquitectura del transformer Qwen3.5-9B, incluida su torre de visión.

Es relevante por su carácter experimental y comunitario: ilustra el uso de técnicas de model merging (TIES) para componer capacidades de varios modelos afinados sin coste de entrenamiento adicional, y por publicarse bajo licencia Apache-2.0 con pesos en safetensors compatibles con transformers. No obstante, la información pública es mínima y no se han publicado evaluaciones de rendimiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-9B), con torre de visión del modelo base |
| Parámetros totales | 8.392.695.024 (~8,4 B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de aproximadamente 8,4 mil millones de parámetros que hereda la arquitectura de Qwen/Qwen3.5-9B, incluida su torre de visión, que según la model card se mantiene intacta respecto al modelo base. No ha sido entrenado de forma directa: se ha construido mediante model merging con el método TIES, configurado con densidad 0,2 y lambda 0,5. El procedimiento parte de un soup calculado como media uniforme de jwcwn/zl-flash-body-1 y 1lock/zils-flash-3006, y le añade una media recortada con elección de signo de los vectores de tarea de alibiserikbay/JevK5-9B y PelaAI/KnowLine-9B-Gen1, calculados como la diferencia entre cada modelo y Qwen/Qwen3.5-9B sobre los pesos de lenguaje.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni sobre procesos de RLHF, DPO o ajuste por preferencias, ya que el modelo no se ha entrenado sino fusionado. Tampoco se documentan innovaciones técnicas propias más allá de la propia técnica de fusión. La fusión TIES con densidad 0,2 implica que solo se conserva el 20 % de los parámetros con mayor magnitud en los vectores de tarea antes de promediar, lo que reduce interferencias entre modelos, aunque no se han publicado análisis empíricos del resultado.

## Capacidades

- Generación de texto y razonamiento general, heredados de la familia Qwen3.5-9B y de los modelos fusionados.
- Procesamiento de imágenes gracias a la torre de visión heredada del modelo base.
- Capacidades de código y matemáticas presumiblemente heredadas de los modelos base, aunque no se han publicado evaluaciones específicas.
- Soporte de tool calling y function calling: no confirmado en la documentación disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: no documentadas; los idiomas no están especificados.
- Modo thinking: no documentado. La model card no menciona etiquetas think.
- Etiqueta "decision-model": el autor lo clasifica como modelo de decisión dentro del pool d3-flash, aunque no se detalla qué implica funcionalmente.

## Casos de uso

- Experimentación en model merging: sirve como caso práctico para estudiar el efecto de TIES con densidad 0,2 y lambda 0,5 sobre un transformer de 8,4 B, comparando el resultado con el soup de partida y con el padre Qwen3.5-9B.
- Investigación sobre composición de capacidades: permite analizar si la fusión de JevK5-9B y KnowLine-9B-Gen1 sobre el soup conserva o mejora habilidades específicas de cada modelo fuente.
- Inferencia multimodal en prototipos: al conservar la torre de visión del modelo base, puede emplearse en tareas de descripción de imágenes o respuesta a preguntas visuales en entornos de prueba, siempre que se valide su calidad.
- Nodo de decisión en la subnet Zils: su etiqueta decision-model sugiere su uso como componente de selección o enrutamiento dentro del pool d3-flash, aunque la función exacta no está documentada.
- Base para cuantización y despliegue ligero: con 8,4 B de parámetros, es candidato a cuantizarse a 4 bits y desplegarse en GPUs de consumo para pruebas locales, una vez generados los pesos GGUF.
- Evaluación comparativa de merges: útil como referencia en estudios que comparen distintas recetas de fusión (TIES, DARE, SLERP) sobre la misma familia de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16,8 GB solo para pesos, más memoria para el KV cache y activaciones; se recomienda al menos 24 GB.
- VRAM estimada en cuantización de 8 bits: en torno a 8,4 GB de pesos, con overhead adicional.
- VRAM estimada en cuantización de 4 bits: en torno a 4,2 GB de pesos, con overhead adicional.
- GPU recomendadas: A100 40/80 GB o H100 para FP16 con contexto largo; RTX 4090 (24 GB) para FP16 ajustado o 8 bits; RTX 3090 y RTX 4080 para cuantizaciones de 8 y 4 bits.
- Cabe en GPU de consumo: sí, en cuantizaciones de 4 u 8 bits en tarjetas con 12-24 GB, siempre que se generen los pesos cuantizados, que no se publican en el repositorio.
- Opciones de despliegue: transformers (formato nativo), vLLM y TGI tras convertir a sus formatos; llama.cpp y Ollama requieren conversión previa a GGUF, no disponible en el repo.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zsf-h28b | ~8,4 B | No disponible | Apache-2.0 | Hugging Face, safetensors | Merge TIES de cuatro modelos Qwen3.5-9B |
| Qwen/Qwen3.5-9B | ~9 B | No disponible en la información | No disponible en la información | Hugging Face | Padre común de los vectores de tarea |
| jwcwn/zl-flash-body-1 | No disponible | No disponible | Apache-2.0 | Hugging Face | Componente del soup de partida |
| 1lock/zils-flash-3006 | No disponible | No disponible | Apache-2.0 | Hugging Face | Componente del soup de partida |

## Limitaciones y advertencias

- Modelo de fusión sin evaluación publicada: no hay benchmarks que respalden su calidad; su rendimiento real es desconocido y podría degradarse respecto a los modelos fuente por interferencia entre vectores de tarea.
- Riesgo de alucinación: al heredar el comportamiento de Qwen3.5-9B y de los modelos fusionados, mantiene los riesgos habituales de generación de contenido falso o inventado, sin mitigaciones documentadas.
- Sesgos: no se documentan sesgos conocidos ni procesos de alineación específicos para este merge; los sesgos de los modelos fuente se propagan sin control adicional.
- Idiomas: no se especifican los idiomas soportados, lo que impide garantizar un rendimiento multilingüe concreto.
- Contexto: se desconoce la longitud de contexto efectiva tras la fusión; no debe asumirse la del padre Qwen3.5-9B sin verificación.
- Licencia: Apache-2.0 permite uso comercial, pero deben respetarse las condiciones de los modelos base y el aviso NOTICE del repositorio; conviene revisar las licencias de cada modelo fuente.
- Madurez: el repositorio tiene cero descargas y cero likes, y fue creado y actualizado el mismo día; no hay evidencia de uso en producción ni de validación por la comunidad.
- Compatibilidad: al ser un merge con torre de visión heredada, la carga en frameworks distintos de transformers puede requerir ajustes; no se publican pesos cuantizados listos para usar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/huggingface12341/zsf-h28b
- Modelo base padre: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo fuente: https://huggingface.co/jwcwn/zl-flash-body-1
- Modelo fuente: https://huggingface.co/1lock/zils-flash-3006
- Modelo fuente: https://huggingface.co/alibiserikbay/JevK5-9B
- Modelo fuente: https://huggingface.co/PelaAI/KnowLine-9B-Gen1
