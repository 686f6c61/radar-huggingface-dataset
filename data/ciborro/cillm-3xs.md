# ciborro/CILLM-3XS

## Resumen

CILLM-3XS es un modelo de lenguaje base en inglés entrenado desde cero por Przemysław Ciborowski (ciborro) en una única GPU RTX 4090. Se trata de la ejecución v2 con tokenizador BPE de 16K, en el paso 407.619, y no es una fusión ni un ajuste fino de otro modelo. Utiliza la arquitectura Llama de Transformers por compatibilidad, pero no emplea pesos de Meta.

Con 29.784.192 parámetros únicos, 13 capas decodificadoras, anchura 384, 6 cabezas de atención y una ventana de contexto de 1.024 tokens, el modelo está orientado a la investigación y a la generación de texto por completado. Su relevancia radica en demostrar que es posible entrenar un modelo causal desde cero en hardware de consumo con un presupuesto computacional muy reducido (cinco horas de entrenamiento activo más tres horas con tasa de aprendizaje reducida).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Llama (13 capas decodificadoras, anchura 384, 6 cabezas de atencion, SwiGLU de anchura 1.056, RMSNorm, RoPE, embeddings de entrada/salida atados) |
| Parametros totales | 29.784.192 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles |
| Licencia | No disponible |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo emplea un transformer causal con 13 capas decodificadoras, anchura 384, 6 cabezas de atención, SwiGLU con anchura 1.056, normalización RMSNorm, codificación posicional rotatoria (RoPE) y embeddings de entrada y salida atados. El tokenizador es un BPE a nivel de byte con dígitos individuales, 16.384 entradas (incluidos cuatro tokens especiales), que antepone BOS y no añade EOS por defecto.

El entrenamiento se realizó sobre datos filtrados en inglés procedentes de FineWeb-Edu, DCLM, Cosmopedia, FineMath 4+, Wikipedia en inglés y Project Gutenberg, con aproximadamente 6,68B de posiciones de token (28,27 GB de texto). Se usó un tamaño de lote de 16.384 tokens, precisión mixta, optimizadores Muon y AdamW, cinco horas de entrenamiento activo seguidas de tres horas con tasa de aprendizaje reducida y estado del optimizador retenido. El checkpoint con menor pérdida en desarrollo fue el paso final, con 1,01179 bits por byte. El SHA-256 del checkpoint original es `78b6c190762c196eab92b6fd17785a03af507e05401b7618512913dc7c2dcd0a`.

## Capacidades

- Generación de texto por completado (modelo base, no ajustado para chat).
- Razonamiento básico y respuesta a preguntas de opción múltiple en inglés.
- Capacidad limitada de modelado de lenguaje en inglés; no se reportan capacidades de código, matemáticas avanzadas ni visión.
- No dispone de soporte documentado de tool calling ni de function calling.
- No dispone de soporte documentado de agentes ni de razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés.
- No dispone de modo de pensamiento ni de capacidades de audio o visión.

## Casos de uso

- Investigación sobre entrenamiento de LLM desde cero: el modelo sirve como referencia reproducible para estudiar el efecto de arquitecturas pequeñas, tokenizadores y presupuestos de entrenamiento reducidos en hardware de consumo.
- Experimentos académicos de evaluación de modelos base: su tamaño permite ejecutar benchmarks de forma rápida y comparar configuraciones de entrenamiento sin grandes infraestructuras.
- Prototipado de pipelines de generación de texto en local: puede integrarse en scripts de transformers para tareas de completado de texto en inglés con requisitos mínimos de memoria.
- Estudio de tokenizadores BPE: al usar un BPE de 16K con dígitos individuales, es útil para analizar el impacto del vocabulario en el rendimiento y en la tokenización de números.
- Enseñanza de fundamentos de transformers: su arquitectura compacta y su código de uso sencillo lo hacen adecuado para demostrar el funcionamiento de modelos causales en cursos y talleres.
- Análisis de sesgos y seguridad en modelos pequeños: permite estudiar cómo aparecen sesgos y material inseguro en modelos entrenados con datos filtrados de la web.

## Benchmarks y rendimiento

Evaluación zero-shot, sin plantilla de chat, en FP32, con BOS activado, mediante LM Evaluation Harness 0.4.12 (backend HFLM, Transformers 4.57.6) sobre tareas preparadas localmente, con agregación local de log-verosimilitudes normalizadas por longitud (`acc_norm`). La codificación conjunta estándar y la codificación separada de prompt y continuación coincidieron en las 58.032 elecciones. No se omitió ninguna pregunta.

| Tarea | Split | Correctas | acc_norm |
|---|---|---:|---:|
| HellaSwag | validation | 2951/10042 | 29,39% |
| PIQA | validation | 1088/1838 | 59,19% |
| ARC-Easy | test | 911/2376 | 38,34% |
| ARC-Challenge | test | 283/1172 | 24,15% |

Estas son mediciones del autor, no puntuaciones verificadas de forma independiente. ArithMark-4 no fue evaluado. Los resultados públicos no constituyen una evaluación ciega, ya que se monitorizaron durante el entrenamiento para elegir entre tres ejecuciones completadas, aunque no se usaron como objetivo de gradiente ni para seleccionar el checkpoint dentro de la ejecución.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (unos 120 MB para los pesos), y menos aún en cuantización de 8 o 4 bits; el tamaño del repositorio es de 0,1 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 1-2 GB de VRAM es suficiente; el modelo se entrenó en una RTX 4090, pero la inferencia cabe en GPUs mucho más modestas.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: transformers (biblioteca indicada en la model card), text-generation-inference y endpoints compatibles según los tags del Hub; no se documentan otras opciones como vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos de la misma categoría en la información proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CILLM-3XS | 29,78M | 1.024 tokens | HellaSwag 29,39%; PIQA 59,19%; ARC-Easy 38,34%; ARC-Challenge 24,15% | No disponible | Hugging Face (ciborro/CILLM-3XS) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un modelo de investigación para completado de texto, no un asistente conversacional; no debe usarse como chatbot.
- Puede repetir texto, fabricar hechos y reproducir sesgos o material inseguro.
- No se debe confiar en sus salidas para tomar decisiones.
- Ventana de contexto muy limitada (1.024 tokens), lo que restringe tareas que requieran contexto largo.
- Solo soporta inglés.
- La licencia no está disponible, por lo que no se puede confirmar si se permite el uso comercial.
- Los resultados de benchmarks son mediciones del autor y no han sido verificados de forma independiente; además, no constituyen una evaluación ciega.
- El filtrado de datos para evitar solapamiento con benchmarks no garantiza la ausencia total de contaminación ni excluye todas las paráfrasis.
- No se reportan capacidades de tool calling, agentes, visión ni multilingüismo.

## Enlaces

- Hugging Face: https://huggingface.co/ciborro/CILLM-3XS
