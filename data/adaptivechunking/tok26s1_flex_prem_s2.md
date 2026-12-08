# AdaptiveChunking/tok26s1_flex_prem_s2

## Resumen

tok26s1_flex_prem_s2 es un modelo de investigación desarrollado por el colectivo AdaptiveChunking dentro del ecosistema beetle-hnet. No es un modelo de lenguaje conversacional al uso, sino una pieza de infraestructura orientada al estudio de la tokenización dinámica a nivel de byte: implementa una arquitectura H-Net (`architecture=hnet`) con un objetivo de entrenamiento de tipo `flex` y un mecanismo de de-chunking basado en media móvil exponencial (`dechunk=ema`). Su propósito es aprender representaciones y fronteras de segmentación sobre flujo de bytes en bruto, sin un vocabulario de tokens predefinido.

El modelo tiene 22.516.992 parámetros totales, un tamaño muy reducido que lo sitúa en la categoría de modelos pequeños de investigación. Se entrenó durante 4985 pasos con batches de 32 secuencias de 1024 bytes, sobre seis idiomas (inglés, turco, ruso, hindi, tailandés y chino), lo que sugiere un interés explícito en evaluar la tokenización byte-level en lenguajes con sistemas de escritura diversos.

Es relevante ahora porque la tokenización dinámica y los modelos byte-level son una línea activa de investigación para eliminar la dependencia de vocabularios fijos y mejorar la robustez multilingüe y frente a errores tipográficos. El repositorio incluye checkpoints intermedios en una programación logarítmica por fases y sondas de frontera FLORES+, lo que lo convierte en material útil para reproducibilidad y análisis, más que para despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | H-Net (beetle-hnet), procesamiento byte-level con chunking dinámico |
| Parametros totales | 22.516.992 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1024 bytes por secuencia durante el entrenamiento (no se documenta contexto de inferencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, tr, ru, hi, th, zh (idiomas del entrenamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con pesos atados almacenados una sola vez) y checkpoint.pt de PyTorch |

## Arquitectura y entrenamiento

La arquitectura es una H-Net, una variante de red jerárquica que opera sobre bytes en lugar de tokens discretos. El componente distintivo es el chunking dinámico: el modelo aprende a agrupar bytes en unidades de longitud variable en lugar de usar un tokenizador fijo. El objetivo de entrenamiento es `flex`, con un mecanismo de de-chunking basado en media móvil exponencial (`dechunk=ema`), que suaviza las fronteras de segmentación durante el proceso. No hay programación de fases adicional (`schedule=None`), y la semilla empleada fue la 2.

El entrenamiento consistió en 4985 pasos con batches de 32 secuencias de 1024 bytes cada una, sobre un corpus multilingüe que cubre seis idiomas con alfabetos y sistemas de escritura distintos (latino, cirílico, devanagari, tailandés y han). No se documenta el número total de tokens ni la composición exacta del dataset, ni si hubo etapas de RLHF o DPO; por la naturaleza del objetivo (tokenización, no generación), es improbable que se aplicaran. El repositorio organiza los checkpoints en ramas `step-N` siguiendo una programación logarítmica en base 2, e incluye el estado completo del entrenador para reanudación, además de sondas de frontera FLORES+ en la rama `main` una vez finalizado el run.

## Capacidades

- Segmentación y chunking dinámico de flujo de bytes: el modelo aprende fronteras de unidades sobre texto en bruto sin vocabulario predefinido.
- Procesamiento byte-level multilingüe en inglés, turco, ruso, hindi, tailandés y chino.
- Representaciones jerárquicas intermedias (H-Net) reutilizables como base para tareas posteriores de tokenización o modelado.
- Evaluación de fronteras de segmentación mediante las sondas FLORES+ incluidas en el repositorio.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- No se documenta capacidad de generación de texto conversacional; el objetivo `flex` apunta a tokenización, no a modelado autoregresivo de lenguaje.

## Casos de uso

- Investigación en tokenización sin vocabulario: usar el modelo para estudiar cómo emergen fronteras de segmentación sobre bytes en distintos idiomas, aprovechando los checkpoints intermedios y las sondas FLORES+.
- Evaluación comparativa de esquemas de chunking: servir como línea base frente a tokenizadores BPE o SentencePiece en experimentos académicos, dado su entrenamiento byte-level y su licencia permisiva.
- Análisis multilingüe de sistemas de escritura: comparar el comportamiento del chunking entre alfabetos latino, cirílico, devanagari, tailandés y han en un mismo modelo.
- Reproducibilidad de experimentos: reanudar el entrenamiento desde los estados `checkpoint.pt` incluidos en cada rama `step-N` para replicar o extender el run con otra semilla o configuración.
- Prototipado de preprocesadores para pipelines de NLP: explorar si el chunking aprendido mejora la robustez frente a errores tipográficos o texto ruidoso antes de integrarlo en un sistema mayor.
- Docencia y formación: usar el modelo, de solo 22,5 millones de parámetros, como ejemplo didáctico de arquitectura H-Net y tokenización dinámica en cursos de procesamiento de lenguaje natural.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio menciona sondas de frontera FLORES+ (`probe/`) en la rama `main`, pero no se proporcionan cifras de rendimiento en la información facilitada.

## Requisitos de hardware

- VRAM estimada para inferencia: con 22,5 millones de parámetros, los pesos en precisión completa (fp32) ocupan aproximadamente 90 MB; en fp16, unos 45 MB. El repositorio pesa 6,7 GB por los múltiples checkpoints y estados del entrenador, no por el modelo en sí.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; una RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo es tan pequeño que la CPU también es viable para inferencia.
- Cabe en cualquier GPU de consumo actual e incluso en hardware integrado.
- Opciones de despliegue: al ser un modelo de investigación en PyTorch con arquitectura no estándar, requiere cargar los pesos con `torch.load` o `safetensors` y el código de beetle-hnet. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tok26s1_flex_prem_s2 | 22,5 M | 1024 bytes (entrenamiento) | H-Net byte-level con chunking dinámico | Apache 2.0 | Hugging Face |
| Tokenizadores BPE/SentencePiece | no aplica (no neuronal) | no aplica | Segmentación estadística fija | variable | Amplia |
| Modelos byte-level tipo ByT5 | cientos de millones | variable | Transformer byte-level | Apache 2.0 | Hugging Face |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa es limitada porque tok26s1_flex_prem_s2 no es un modelo de lenguaje generativo sino un componente de tokenización. Frente a tokenizadores BPE, su ventaja es la adaptación aprendida de las fronteras; frente a ByT5, su tamaño es mucho menor y su objetivo es distinto (segmentación, no traducción o generación).

## Limitaciones y advertencias

- Modelo de investigación con 0 descargas y 0 likes: no hay evidencia de uso en producción ni validación comunitaria.
- No es un modelo de lenguaje generativo; no debe esperarse que responda preguntas, genere texto ni mantenga conversaciones.
- Contexto de entrenamiento limitado a 1024 bytes por secuencia; el comportamiento con secuencias más largas no está documentado.
- Idiomas limitados a los seis del entrenamiento (en, tr, ru, hi, th, zh); el rendimiento en otros idiomas es desconocido.
- No se documentan sesgos, pero al ser byte-level y entrenado en un corpus no especificado, puede heredar sesgos del dataset, que no se describe.
- Riesgo de alucinación no aplicable en el sentido conversacional, pero el chunking puede producir segmentaciones incorrectas en texto fuera de dominio.
- Licencia Apache 2.0 permite uso comercial, pero al no haber benchmarks ni validación, no se recomienda su uso en producción sin evaluación previa.
- Requiere el código de beetle-hnet para cargar y ejecutar el modelo; no es compatible con frameworks de inferencia estándar.
- El repositorio incluye estados completos del entrenador (6,7 GB), lo que puede confundir sobre el tamaño real del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/AdaptiveChunking/tok26s1_flex_prem_s2
- Repositorio beetle-hnet: https://github.com/suchirsalhan/beetle-hnet
