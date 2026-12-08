# AdaptiveChunking/tok26s1_flex_B_s0

## Resumen

tok26s1_flex_B_s0 es un modelo de investigación desarrollado por AdaptiveChunking, centrado en tokenización dinámica a nivel de byte (byte-level) mediante una arquitectura denominada H-Net. No es un modelo de lenguaje generativo al uso, sino un experimento de tokenización y segmentación (chunking) entrenado con el framework beetle-hnet bajo un objetivo de "parity" y un schedule de tipo B. El modelo tiene 22.516.992 parámetros y fue entrenado durante 5855 pasos sobre secuencias de 32 x 1024 bytes en seis idiomas (inglés, turco, ruso, hindi, tailandés y chino).

Su relevancia radica en que aborda el problema del troceado adaptativo de texto a nivel de byte, una alternativa a los tokenizadores BPE estándar que evita problemas de vocabulario y sesgos de idioma. El modelo se publica con pesos en safetensors y estado de entrenamiento reanudable, lo que facilita su reproducción y análisis. Es un artefacto de investigación sin pipeline declarado, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | H-Net (beetle-hnet), procesamiento a nivel de byte |
| Parametros totales | 22.516.992 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 bytes por secuencia (32 secuencias por paso de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, tr, ru, hi, th, zh (según configuración de entrenamiento) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con tensores tied almacenados una sola vez) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura H-Net orientada a tokenización dinámica a nivel de byte, con un mecanismo de chunking adaptativo cuya política de dechunking es "ema" (media móvil exponencial). El entrenamiento se realizó con el framework beetle-hnet bajo el objetivo "parity" y el schedule "B", con semilla 0, durante 5855 pasos sobre lotes de 32 secuencias de 1024 bytes cada una. El dataset de entrenamiento cubre seis idiomas: inglés, turco, ruso, hindi, tailandés y chino, lo que sugiere un interés en evaluar el comportamiento del chunking en alfabetos y sistemas de escritura diversos.

El repositorio sigue un layout estilo Beetle con ramas `step-N` que contienen checkpoints intermedios en una programación logarítmica consciente de fases (0, 1, 2, 4, 6, 8, 16, ..., 2^k desde cada inicio de fase objetivo, más el paso final). Cada rama incluye `model.safetensors`, `config.json`, `training_config.yaml` y el estado completo del entrenador en `training_state/checkpoint.pt`. La rama `main` contiene los pesos y configuración del último paso, además de `log.jsonl`, `final.json` y las pruebas de frontera FLORES+ en `probe/` una vez finalizado el entrenamiento. Los tensores tied se almacenan una sola vez y se mapean mediante `config.json["tied_weights"]`. No se especifican detalles sobre RLHF, DPO ni composición exacta del dataset más allá de los idiomas.

## Capacidades

- Tokenización dinámica a nivel de byte con chunking adaptativo (política de dechunking EMA).
- Procesamiento multilingüe en seis idiomas con sistemas de escritura diversos (latino, cirílico, devanagari, tailandés, han).
- Segmentación de texto en unidades variables en lugar de vocabulario fijo.
- Evaluación de fronteras de chunk mediante pruebas FLORES+ (disponibles en `probe/` tras finalizar el entrenamiento).
- Estado de entrenamiento reanudable para experimentación e investigación.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes.

## Casos de uso

- Investigación en tokenización: analizar cómo un modelo H-Net aprende fronteras de chunk a nivel de byte en comparación con BPE, usando los checkpoints intermedios de las ramas `step-N` para estudiar la evolución del aprendizaje.
- Evaluación multilingüe de segmentación: emplear las pruebas FLORES+ incluidas en `probe/` para medir la calidad de las fronteras de chunk en los seis idiomas de entrenamiento.
- Reproducción de experimentos: cargar `training_state/checkpoint.pt` desde cualquier rama `step-N` para reanudar el entrenamiento exactamente donde se dejó, gracias al estado completo del entrenador.
- Estudio de políticas de dechunking: comparar la política EMA con alternativas modificando la configuración y reentrenando desde un checkpoint intermedio.
- Preprocesamiento para pipelines de NLP: usar el modelo como segmentador byte-level previo a modelos de lenguaje, evitando vocabularios fijos y sesgos de idioma.
- Análisis de eficiencia en tokenización: evaluar el impacto del chunking adaptativo en la longitud efectiva de secuencia para lenguas con escrituras no latinas como hindi, tailandés o chino.
- Docencia e investigación académica: servir como ejemplo reproducible de arquitectura H-Net con licencia permisiva Apache 2.0 y pesos abiertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 22,5 M de parámetros, los pesos en fp32 ocupan aproximadamente 90 MB; en fp16 unos 45 MB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; no se requiere A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier modelo moderno (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: al ser un modelo PyTorch con safetensors y sin pipeline declarado, el despliegue requiere cargar los pesos manualmente con PyTorch o mediante el código de beetle-hnet. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de tokenización dinámica byte-level con arquitectura H-Net y licencia Apache 2.0.

## Limitaciones y advertencias

- Modelo de investigación sin pipeline declarado ni documentación de uso en producción; no es un modelo generativo listo para tareas de NLP estándar.
- Contexto limitado a 1024 bytes por secuencia, insuficiente para documentos largos sin segmentación previa.
- Idiomas limitados a en, tr, ru, hi, th y zh; no se garantiza comportamiento en otras lenguas.
- Sin datos de benchmarks publicados, por lo que no es posible evaluar su calidad frente a alternativas.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible; al ser un modelo de tokenización, el riesgo se traslada a la calidad de la segmentación más que a la generación.
- Licencia Apache 2.0 permite uso comercial, pero al no haber documentación de rendimiento ni casos de uso validados, no se recomienda su uso en producción sin evaluación previa.
- El repositorio ocupa 16,5 GB debido a los múltiples checkpoints y estados de entrenamiento, lo que puede dificultar su descarga y almacenamiento.
- Los tensores tied requieren respetar el mapeo de `config.json["tied_weights"]` al cargar los pesos manualmente.

## Enlaces

- Hugging Face: https://huggingface.co/AdaptiveChunking/tok26s1_flex_B_s0
- Repositorio beetle-hnet: https://github.com/suchirsalhan/beetle-hnet
