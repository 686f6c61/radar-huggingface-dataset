# AdaptiveChunking/tok26s1_flex_bits_s2

## Resumen

tok26s1_flex_bits_s2 es un modelo de investigación publicado por AdaptiveChunking que implementa una arquitectura H-Net (hierarchical network) de nivel de byte, entrenada con el framework beetle-hnet. A diferencia de los transformers convencionales que operan sobre tokens subword, este modelo procesa directamente bytes y aplica un mecanismo de chunking dinámico, lo que le permite segmentar la entrada de forma adaptativa en lugar de depender de un tokenizador fijo. El objetivo declarado del entrenamiento es "flex", con una política de dechunking basada en EMA (media móvil exponencial) y semilla 2.

El modelo cuenta con 22.516.992 parámetros (aproximadamente 22,5 millones), un tamaño muy reducido que lo sitúa en la categoría de modelos pequeños orientados a experimentación en tokenización y arquitecturas de segmentación. Se entrenó durante 4985 pasos con batches de 32 secuencias de 1024 bytes, sobre un corpus multilingüe que cubre inglés, turco, ruso, hindi, tailandés y chino. Su relevancia actual reside en el interés creciente por alternativas al tokenizador BPE clásico y por arquitecturas que aprenden la segmentación de forma conjunta con el modelado del lenguaje.

El repositorio sigue un diseño tipo Beetle con ramas `step-N` que contienen checkpoints intermedios en un calendario logarítmico consciente de fases, además de una rama `main` con los pesos finales, logs y sondas de frontera FLORES+. La licencia es Apache 2.0 y los pesos se distribuyen en safetensors y en estado completo del entrenador en formato PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | H-Net (hierarchical network) de nivel de byte con chunking dinámico |
| Parametros totales | 22.516.992 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 bytes por secuencia de entrenamiento (contexto de inferencia no especificado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, tr, ru, hi, th, zh (según datos de entrenamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con pesos atados almacenados una sola vez); checkpoint completo del entrenador en `.pt` |

## Arquitectura y entrenamiento

La arquitectura es una H-Net, una familia de redes jerárquicas que combina mecanismos de atención con módulos de agregación y segmentación aprendida. En este caso opera a nivel de byte (`byte-level`), de modo que la entrada se procesa como una secuencia de bytes sin tokenizador subword intermedio. El componente distintivo es el chunking dinámico: el modelo aprende a agrupar bytes en unidades de longitud variable mediante una política de dechunking basada en EMA, lo que permite que la segmentación se adapte al contenido en lugar de seguir reglas fijas. El objetivo de entrenamiento es `flex`, definido por el framework beetle-hnet.

El entrenamiento se realizó durante 4985 pasos con un batch efectivo de 32 secuencias de 1024 bytes cada una, lo que equivale a aproximadamente 163 millones de bytes procesados en total (unos 163 MB de texto). El corpus cubre seis idiomas con sistemas de escritura diversos (latino, cirílico, devanagari, tailandés y han), lo que probablemente busca evaluar la robustez del chunking byte-level ante distintas densidades de información por byte. No se menciona en la información disponible el uso de RLHF, DPO ni datos de preferencias; el entrenamiento parece ser puramente de modelado de lenguaje auto-supervisado. El repositorio incluye sondas de frontera FLORES+ para evaluar la calidad de la segmentación aprendida.

## Capacidades

- Modelado de lenguaje a nivel de byte sobre secuencias de hasta 1024 bytes.
- Segmentación adaptativa de entrada mediante chunking dinámico aprendido.
- Procesamiento multilingüe sobre seis idiomas con alfabetos distintos (en, tr, ru, hi, th, zh).
- Pesos atados (tied weights) con mapa explícito en `config.json`, lo que reduce el tamaño del checkpoint.
- Checkpoints intermedios resumibles con estado completo del entrenador para reanudar experimentos.
- Sondas de evaluación de fronteras de chunk sobre FLORES+ incluidas en la rama `main`.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en tokenización sin tokenizador: el modelo sirve como banco de pruebas para comparar chunking dinámico frente a BPE o SentencePiece en tareas de modelado de lenguaje, gracias a sus checkpoints intermedios y sondas FLORES+.
- Estudio de transferencia multilingüe a nivel de byte: al entrenarse sobre seis idiomas con alfabetos distintos, permite analizar cómo el chunking aprendido se adapta a escrituras como devanagari o tailandés frente al latino.
- Reproducción de experimentos de arquitectura H-Net: el estado completo del entrenador en `training_state/checkpoint.pt` permite reanudar el entrenamiento exactamente donde se dejó, útil para replicar resultados con la semilla 2.
- Evaluación de políticas de dechunking: la configuración `dechunk=ema` puede compararse con otras variantes del framework beetle-hnet para medir el impacto en la perplejidad y en las fronteras de chunk.
- Prototipado de modelos ligeros en CPU: con 22,5 millones de parámetros, el modelo puede ejecutarse en entornos sin GPU para pruebas de concepto de segmentación byte-level.
- Análisis de robustez ante ruido y errores ortográficos: al operar sobre bytes, no sufre el problema de tokens fuera de vocabulario, lo que lo hace adecuado para estudiar el comportamiento ante texto corrupto o dominios muy específicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona sondas de frontera FLORES+ en la carpeta `probe/` de la rama `main`, pero no se proporcionan métricas numéricas en la información accesible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (22,5 M de parámetros en fp32 ocupan unos 90 MB; el repositorio de 6,7 GB incluye todos los checkpoints intermedios y estados del entrenador, no solo los pesos finales).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en tarjetas con 4 GB o más, e incluso en CPU.
- Cabe en GPU consumer: sí, en cualquier RTX, GTX o equivalente, y también en Apple Silicon y CPU.
- Opciones de despliegue: al ser un modelo PyTorch con arquitectura personalizada (H-Net), no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI; requiere cargar los pesos con `torch.load` y el código del framework beetle-hnet.
- Latencia y throughput estimados: no disponibles; dependen de la implementación del chunking dinámico y de la longitud de entrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tok26s1_flex_bits_s2 | 22,5 M | 1024 bytes | H-Net byte-level con chunking dinámico | Apache 2.0 | Hugging Face |
| ByT5-small | ~300 M | 1024 bytes aprox. | Transformer byte-level | Apache 2.0 | Hugging Face |
| CANINE-S | ~130 M | 2048 tokens | Transformer character-level | Apache 2.0 | Hugging Face |

La comparación es orientativa: no se dispone de benchmarks del modelo de AdaptiveChunking que permitan una comparación cuantitativa con ByT5 o CANINE. La diferencia principal es el mecanismo de chunking dinámico aprendido frente a la segmentación fija por bytes o caracteres de las alternativas.

## Limitaciones y advertencias

- Modelo de investigación con 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de uso en producción ni validación externa.
- Entrenamiento muy corto (4985 pasos, ~163 MB de texto), insuficiente para un modelado de lenguaje general robusto; se espera una perplejidad alta en texto fuera de distribución.
- Contexto limitado a 1024 bytes, lo que restringe tareas que requieran documentos largos o conversaciones multi-turno extensas.
- No se documentan evaluaciones de sesgo, toxicidad ni alucinación; al ser un modelo pequeño y poco entrenado, el riesgo de generación incoherente es alto.
- La arquitectura H-Net personalizada no es compatible con herramientas estándar de inferencia (vLLM, llama.cpp, Ollama), lo que añade fricción de integración.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la falta de benchmarks y de documentación de calidad desaconseja su uso en producción sin una evaluación propia.
- El repositorio de 6,7 GB incluye múltiples checkpoints y estados del entrenador; descargar solo la rama `main` o un `step-N` concreto reduce el espacio necesario.
- No se especifican restricciones de idioma más allá de los seis vistos en entrenamiento; el rendimiento en otros idiomas es desconocido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdaptiveChunking/tok26s1_flex_bits_s2
- Framework beetle-hnet: https://github.com/suchirsalhan/beetle-hnet
- Dataset de evaluación FLORES+: https://github.com/facebookresearch/flores
