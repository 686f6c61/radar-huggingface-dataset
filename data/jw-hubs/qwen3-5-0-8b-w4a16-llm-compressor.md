# JW-Hubs/Qwen3.5-0.8B-W4A16-LLM-Compressor

## Resumen

JW-Hubs/Qwen3.5-0.8B-W4A16-LLM-Compressor es una versión cuantizada a 4 bits de los pesos (W4A16) del modelo base Qwen/Qwen3.5-0.8B, publicada por el usuario JW-Hubs. La cuantización se ha realizado con AutoRound, el método de descenso por gradiente de signo desarrollado por Intel, y se ha exportado en formato GPTQ estándar para maximizar la compatibilidad con el ecosistema (transformers, AutoGPTQ, vLLM, SGLang). El resultado es un checkpoint de 852.985.920 parámetros reales almacenados en safetensors, con un tamaño de repositorio de 2,4 GB.

El modelo resuelve el problema de desplegar un LLM de escala sub-1B en entornos con memoria muy limitada: la cuantización W4A16 reduce aproximadamente un 50 % el consumo de memoria frente al modelo base en FP16, manteniendo las activaciones en FP16 para preservar la estabilidad numérica durante la inferencia. La configuración de cuantización es deliberadamente agresiva en calidad (1000 iteraciones, 512 muestras de calibración, longitud de secuencia 2048, grupo de 128 y simetría), lo que según el autor busca una cuantización casi sin pérdida, algo especialmente crítico en modelos pequeños donde el margen de parámetros es escaso.

La relevancia actual del checkpoint es doble: por un lado, Qwen3.5-0.8B pertenece a una generación reciente de modelos compactos de Alibaba; por otro, el formato GPTQ exportado por AutoRound permite integrarlo en pipelines de producción existentes sin conversiones adicionales. No obstante, la información publicada por el autor se limita a los detalles de cuantización: no hay datos sobre arquitectura del modelo base, longitud de contexto, idiomas, licencia ni evaluación de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-0.8B; familia Qwen3.5) |
| Parametros totales | 852.985.920 (dato real de safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 (pesos int4, activaciones FP16), formato GPTQ; group size 128; simetrica; 1000 iteraciones; 512 muestras de calibracion; secuencia de calibracion 2048 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (compatible con GPTQ: transformers, AutoGPTQ, vLLM, SGLang) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base; únicamente se indica que se trata de Qwen/Qwen3.5-0.8B, por lo que los detalles de diseño (tipo de transformer, atención, posible mezcla de expertos) deben consultarse en la página del modelo original. Lo que sí está documentado es el proceso de cuantización: AutoRound con descenso por gradiente de signo, 1000 iteraciones de optimización, 512 muestras de calibración con longitud de secuencia 2048, cuantización simétrica por grupos de 128 y activaciones en FP16. El autor indica que se habilitó Torch Compile durante el proceso.

No se proporciona información sobre el entrenamiento del modelo base: número de tokens, composición del dataset, fases de RLHF/DPO ni innovaciones técnicas como decodificación especulativa o atención lineal. Tampoco se detalla si el checkpoint conserva todas las capacidades del base (por ejemplo, modo de razonamiento o tool calling) más allá de la referencia genérica a la página del modelo original.

## Capacidades

- Generación de texto: capacidad heredada del modelo base Qwen3.5-0.8B; no se documentan detalles específicos en esta ficha.
- Razonamiento y matemáticas: no disponible en la información proporcionada.
- Generación de código: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible; debe verificarse en la model card del modelo base.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (los idiomas no están declarados en los metadatos).
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Inferencia cuantizada W4A16: soportada por backends GPTQ (transformers, AutoGPTQ, vLLM, SGLang).

## Casos de uso

- Despliegue en dispositivos de borde: con 852 millones de parámetros en int4 y un repositorio de 2,4 GB, el modelo cabe en placas con 4 GB de memoria y permite inferencia local en entornos con recursos muy restringidos, donde un modelo FP16 equivalente no cabría.
- Asistentes locales de bajo consumo: integración en aplicaciones de escritorio o móviles que requieren generación de texto sin conexión, aprovechando la reducción de memoria del ~50 % frente al base en FP16.
- Prototipado rápido de pipelines GPTQ: al exportarse en formato GPTQ estándar, sirve para validar flujos de trabajo con AutoGPTQ, vLLM o SGLang antes de escalar a modelos mayores de la misma familia.
- Servicios de altas peticiones por GPU: la menor huella de memoria permite mayor densidad de instancias por acelerador en tareas de clasificación, resumen corto o extracción de entidades, siempre que la calidad del base a 0,8B sea suficiente.
- Filtrado y preprocesado en pipelines de datos: uso como modelo auxiliar para etiquetado ligero, deduplicación semántica o generación de metadatos dentro de un pipeline mayor, donde el coste por token es determinante.
- Evaluación comparativa de cuantización: referencia práctica para medir la pérdida de calidad de AutoRound W4A16 frente al modelo base en una escala pequeña, útil en investigación sobre compresión de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones de perplejidad antes/después de la cuantización.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB con pesos int4 y activaciones FP16, considerando overhead de KV cache y runtime; el autor indica una reducción de ~50 % frente al modelo base en FP16.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; tarjetas consumer como RTX 3060, RTX 4060, RTX 4090 son suficientes. Para despliegue en servidor, A100/H100 no son necesarias por tamaño, pero permiten mayor concurrencia.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU consumer modernas con 4 GB o más.
- Opciones de despliegue: transformers, AutoGPTQ, vLLM y SGLang (según la model card); cualquier backend compatible con GPTQ.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JW-Hubs/Qwen3.5-0.8B-W4A16-LLM-Compressor | 852.985.920 | no disponible | W4A16 GPTQ (AutoRound) | no disponible | Hugging Face (59 descargas) |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | no disponible | FP16/BF16 | no disponible | Hugging Face (oficial) |
| Otros checkpoints GPTQ de la familia Qwen3.5 | no disponible | no disponible | GPTQ int4 | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones del modelo base en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- La model card no declara licencia; no se puede confirmar el uso comercial sin consultar la licencia del modelo base Qwen/Qwen3.5-0.8B, que prevalece sobre el checkpoint derivado.
- No se documentan sesgos conocidos, pero al ser un derivado de un modelo base no evaluado aquí, los sesgos del original se heredan y la cuantización puede amplificarlos en casos límite.
- Riesgo de alucinación: inherente a los LLM de escala 0,8B; la cuantización a 4 bits puede degradar tareas sensibles a precisión numérica o de razonamiento largo.
- Idiomas no declarados en los metadatos: no se puede garantizar un rendimiento multilingüe sin verificar el modelo base.
- Longitud de contexto no disponible: la calibración usó secuencias de 2048 tokens, pero esto no implica que el modelo base tenga esa ventana.
- El checkpoint tiene 59 descargas y 0 likes, sin validación de la comunidad; conviene evaluar la calidad real frente al base antes de usarlo en producción.
- El nombre del repositorio (LLM-Compressor) y el título de la model card (AutoRound-LLM-Compressor) no coinciden exactamente, lo que puede generar confusión sobre la herramienta exacta empleada; la card especifica AutoRound con exportación GPTQ.
- No hay información sobre si se preservan capacidades del base como tool calling o modo de razonamiento tras la cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JW-Hubs/Qwen3.5-0.8B-W4A16-LLM-Compressor
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- AutoRound (Intel): https://github.com/intel/auto-round
