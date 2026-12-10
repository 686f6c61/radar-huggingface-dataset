# BCCScripts/scout-1

## Resumen

Scout-1 es un modelo de lenguaje publicado en Hugging Face por el usuario BCCScripts bajo licencia Apache 2.0. Se distribuye exclusivamente en formato GGUF, lo que indica que está pensado para inferencia con llama.cpp y herramientas compatibles (Ollama, LM Studio, servidores con endpoints compatibles con la API de OpenAI). El repositorio ocupa 3,3 GB y los pesos en safetensors declaran 4.205.751.296 parámetros, es decir, aproximadamente 4.200 millones de parámetros (un tamaño en la franja de 4B).

La model card publicada es prácticamente vacía: solo contiene la declaración de licencia, sin descripción de arquitectura, datos de entrenamiento, idiomas, contexto ni benchmarks. El modelo está etiquetado como conversacional y con calibración imatrix, un detalle típico de cuantizaciones GGUF de calidad (generadas con importancia matricial para preservar pesos relevantes). No obstante, no hay información verificable sobre el modelo base del que deriva ni sobre el proceso de ajuste.

Por su tamaño y formato, Scout-1 encaja en el segmento de modelos pequeños desplegables en GPU de consumo, pero la ausencia total de documentación técnica hace imposible validar su calidad, procedencia o idoneidad para producción. Cualquier evaluación seria requiere probarlo directamente, ya que no existe información pública que respalde sus capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (probablemente transformer decoder-only, sin confirmar) |
| Parametros totales | 4.205.751.296 (~4,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (niveles concretos no disponibles; se menciona calibracion imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 3,3 GB) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo. Por el número de parámetros (unos 4,2B) y el formato de distribución (GGUF), lo más probable es que se trate de un transformer decoder-only, pero el autor no lo confirma. Tampoco se detallan los datos de entrenamiento: no hay cifras de tokens, composición del dataset, ni mención a fases de RLHF, DPO o ajuste instructivo.

El único indicio técnico es la etiqueta imatrix, que sugiere que las cuantizaciones GGUF se generaron con una matriz de importancia para minimizar la pérdida de calidad en la compresión. No hay información sobre decodificación especulativa, atención lineal ni otras innovaciones. En la práctica, el modelo debe tratarse como una caja negra hasta que el autor publique la model card completa o se realicen evaluaciones independientes.

## Capacidades

- Generación de texto conversacional: la etiqueta "conversational" indica que está orientado a diálogo multi-turno, aunque no se especifica el formato de prompt ni las plantillas de chat.
- Razonamiento y código: no disponible; no hay evidencia publicada de rendimiento en estas tareas.
- Tool calling / function calling: no disponible; no se menciona soporte.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; el autor no declara idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Prototipado local de asistentes conversacionales: al ser un GGUF de ~4,2B, puede cargarse en un portátil con GPU de consumo para experimentar con diálogos multi-turno sin depender de APIs externas.
- Pruebas de integración con endpoints compatibles con OpenAI: la etiqueta endpoints_compatible permite sustituir un backend remoto por este modelo en pipelines existentes para validar flujos antes de escalar a modelos mayores.
- Evaluación comparativa interna: útil como baseline pequeño en pruebas A/B de calidad conversacional frente a otros modelos de 4B, siempre que se documenten los resultados propios.
- Generación de texto asistida en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 facilita su incorporación en productos comerciales sin obligaciones de copyleft, sujeto a verificación legal.
- Despliegue en hardware modesto con llama.cpp u Ollama: el tamaño del repo (3,3 GB) sugiere que las cuantizaciones caben en GPUs de 8 GB o incluso en CPU con suficiente RAM.
- Fines educativos y de investigación sobre cuantización: la calibración imatrix permite estudiar cómo afecta la compresión a la calidad en modelos de este tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión, pero por el tamaño (4,2B) se estima entre 3 y 5 GB en cuantización Q4 y entre 8 y 9 GB en FP16, calculado a partir del número de parámetros.
- GPU recomendadas: no hay datos oficiales; por tamaño, una RTX 3060 de 12 GB o RTX 4060 Ti de 16 GB deberían ser suficientes en cuantizaciones bajas.
- Cabe en GPU de consumo: probablemente sí, en modelos con 8 GB o más de VRAM usando GGUF Q4; no confirmado por el autor.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con la API de OpenAI (por la etiqueta endpoints_compatible).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Scout-1 (BCCScripts) | ~4,2B | no disponible | Apache 2.0 | GGUF | Sin model card ni benchmarks |
| Qwen2.5-3B-Instruct | ~3,1B | 32K | Apache 2.0 | safetensors, GGUF | Documentación completa y benchmarks publicados |
| Llama 3.2-3B-Instruct | ~3,2B | 128K | Llama 3.2 Community License | safetensors, GGUF | Requiere aceptar licencia; benchmarks públicos |
| Phi-3.5-mini-instruct | ~3,8B | 128K | MIT | safetensors, GGUF | Benchmarks publicados por Microsoft |

La comparación es orientativa: los tres alternativas tienen documentación y evaluaciones públicas, mientras que Scout-1 carece de ambas. La ventaja de Scout-1 es la licencia Apache 2.0 sin restricciones adicionales, pero sin datos de rendimiento no puede recomendarse frente a modelos establecidos.

## Limitaciones y advertencias

- Ausencia total de model card: no hay información sobre arquitectura, entrenamiento, idiomas ni sesgos, lo que impide una evaluación rigurosa.
- Riesgo elevado de alucinación: sin datos de ajuste instructivo ni evaluaciones, no se puede garantizar fidelidad factual.
- Idiomas no declarados: puede tener un rendimiento muy desigual fuera del inglés, si es que se entrenó principalmente en ese idioma.
- Contexto desconocido: no se puede planificar su uso en tareas de contexto largo sin verificación empírica.
- Procedencia incierta: el autor no indica el modelo base ni si se trata de un fine-tuning, una fusión o un entrenamiento desde cero; esto plantea dudas sobre la originalidad y los derechos de los datos de entrenamiento.
- Licencia Apache 2.0 declarada, pero la cadena de procedencia no está documentada; conviene revisar posibles obligaciones heredadas del modelo base antes de uso comercial.
- Sin soporte comunitario: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la probabilidad de encontrar soluciones a problemas.
- No apto para producción sin evaluación propia: cualquier despliegue debería ir precedido de pruebas de calidad, seguridad y sesgo.

## Enlaces

- Hugging Face: https://huggingface.co/BCCScripts/scout-1
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
