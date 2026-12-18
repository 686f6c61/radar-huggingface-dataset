# AverruncusAI/prometheon-proof-001

## Resumen

Prometheon Proof Model 001 es un modelo de lenguaje decoder-only de 336.128.000 parámetros desarrollado y entrenado desde cero por Prometheon SI (American Business Capital Group, Inc.). Se trata de un modelo base (no ajustado para instrucciones) cuyo propósito declarado es demostrar la cadena completa de entrenamiento from-scratch: inicialización aleatoria, tokenizador propio (BPE con vocabulario de 32.000 tokens) y corpus propio denominado archive-batch-001.

La arquitectura es un transformer decoder-only de 24 capas con d_model de 1024, 16 cabezas de atención, contexto de 1024 tokens y embeddings de posición aprendidos, con la cabeza de salida atada al embedding de tokens. El entrenamiento cubrió 73.242 pasos y aproximadamente 1.200 millones de tokens en bf16, con una pérdida de evaluación final de 1,0419.

Su relevancia es limitada pero ilustrativa: es un artefacto de prueba de concepto que documenta de forma inusualmente detallada el proceso de entrenamiento (hashes de ficheros, configuración, coste de cómputo de 26,02 USD en RunPod). No compite con modelos de producción y su model card advierte explícitamente de que produce texto fluido pero con el sesgo del corpus, no un asistente que siga instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, 24 capas, d_model 1024, 16 cabezas de atencion |
| Parametros totales | 336.128.000 (verificado por conteo al recargar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible (pesos en bf16) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | No disponible |
| Formato de pesos | safetensors (bf16), con tokenizer.json y scripts Python |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only estándar con 24 capas, dimensión de modelo 1024, 16 cabezas de atención y ventana de contexto de 1024 tokens. Utiliza embeddings de token y de posición aprendidos, con la cabeza de salida atada al embedding de tokens (el fichero de pesos no almacena `head.weight`; `generate.py` la re-ata al cargar). El tokenizador es un BPE propio con vocabulario exactamente de 32.000 tokens (`tokenizer.json`).

El entrenamiento se realizó con inicialización aleatoria (semilla 1337), sin pesos preentrenados de terceros. Se ejecutaron 73.242 pasos con 16.384 tokens por paso, totalizando 1.199.996.928 tokens en entrenamiento de parámetros completos. El optimizador fue AdamW con tasa de aprendizaje 3e-4, calentamiento de 100 pasos y decaimiento coseno hasta 3e-5, en precisión bf16. El corpus, archive-batch-001, consta de 113.183 filas y 65.758.534 bytes, compuesto por Dictionary (80.283), Agents of History (18.949), Knowledge Database (13.040), Encyclopedia (600), AOH v2.00 references (235) y Human Profiles (76). La pérdida de evaluación pasó de 10,5940 en el paso 0 a 1,9084 en el paso 250, 1,0382 en el 13.500 y 1,0419 al final. El entrenamiento se dividió en dos segmentos: un Alienware RTX 5070 Ti (pasos 0 a 13.500) y un RunPod H100 PCIe (pasos 13.500 a 73.242), este último a unas 9.070 iteraciones por hora (aproximadamente 41.300 tokens por segundo).

## Capacidades

- Generación de texto en inglés a partir de un prompt, en modo base (continuación de texto, no instrucciones).
- Razonamiento y matemáticas: no disponible como capacidad demostrada; el modelo es un base model sin ajuste instructivo.
- Generación de código: no disponible como capacidad demostrada.
- Tool calling / function calling: no soportado.
- Soporte de agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): ninguna.
- Ejecución en GPU (bf16) o CPU (fp32) mediante el script `generate.py` incluido.

## Casos de uso

- Demostración educativa de entrenamiento from-scratch: el paquete incluye `train_proof.py`, `prep.py`, `run_config.json` y hashes SHA-256 de todos los ficheros, lo que permite reproducir y auditar la cadena completa de preparación de datos, entrenamiento y exportación. Es adecuado porque documenta cada paso con trazabilidad verificable.
- Prueba de concepto de pipeline de tokenización propia: el tokenizador BPE de 32.000 tokens y el script `prep.py` sirven para validar un flujo de preprocesado de corpus antes de escalar a modelos mayores.
- Validación de infraestructura de entrenamiento distribuido: el registro de dos segmentos (RTX 5070 Ti y H100 PCIe) con métricas de rendimiento (9.070 pasos/hora, ~41.300 tokens/s) permite calibrar estimaciones de coste y throughput en RunPod.
- Generación de texto de continuación en inglés sobre dominios del corpus (historia, enciclopedia, diccionario): el modelo ha visto 1.200 millones de tokens de esos materiales y puede producir texto con ese registro, útil para evaluar la calidad del corpus.
- Referencia base para experimentos de ajuste (fine-tuning): al ser un base model pequeño (336M parámetros) con contexto de 1024, sirve como punto de partida controlado para comparar técnicas de ajuste sin la confusión de pesos preentrenados de terceros.
- Auditoría de reproducibilidad: los hashes SHA-256 de pesos, tokenizador y scripts, junto con el informe cuantificado y el coste de 26,02 USD, permiten verificar que un artefacto publicado corresponde exactamente al entrenamiento declarado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta pérdida de evaluación (10,5940 en el paso 0, 1,9084 en el 250, 1,0382 en el 13.500 y 1,0419 final) y métricas de entrenamiento (73.242 pasos, 1.199.996.928 tokens, ~41.300 tokens/s en H100 PCIe).

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bf16 ocupan aproximadamente 672 MB (fichero de 672.284.192 bytes); en fp32 en CPU, el checkpoint completo ronda 1,3 GB de pesos. Con overhead de activaciones para contexto de 1024 y lote pequeño, cabe holgadamente en menos de 2 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entrenó en una RTX 5070 Ti y en una H100 PCIe, pero para inferencia no se requiere hardware de datacenter.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090, etc.), y también en CPU en fp32.
- Opciones de despliegue: el paquete solo incluye `generate.py` con PyTorch, safetensors y tokenizers. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI; no disponible.
- Latencia y throughput estimados: no disponible para inferencia. Como referencia de entrenamiento, el segmento en H100 PCIe alcanzó ~41.300 tokens/s.

## Comparativa con modelos similares

No disponible. La model card no incluye comparativas con otros modelos, y el propio autor lo describe como un proof model sin pretensión de competir con alternativas de producción. Como referencia de categoría (modelos base de ~300M parámetros), existirían alternativas como GPT-2 (124M/355M) o modelos pequeños de la familia Pythia, pero no se dispone de datos comparativos publicados en la información proporcionada para establecer una comparación rigurosa.

## Limitaciones y advertencias

- Es un modelo base, no un asistente: no sigue instrucciones ni mantiene formato conversacional; el autor advierte de que produce "texto fluido con el sabor del corpus".
- Riesgo de alucinación alto: con solo 1.200 millones de tokens de entrenamiento y pérdida de evaluación de 1,0419, la fidelidad factual no está garantizada.
- Contexto muy limitado: 1024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Idioma: solo inglés según la model card; no hay soporte multilingüe declarado.
- Licencia no disponible: no se especifica licencia, por lo que el uso comercial queda en un limbo legal y no debería asumirse permitido.
- Sesgos del corpus: el entrenamiento se basa en un corpus propio (archive-batch-001) con fuerte peso de Dictionary (80.283 filas) y Agents of History (18.949), lo que sesga el registro y el vocabulario hacia esos dominios.
- Sin benchmarks: no hay evaluación en MMLU, HumanEval, GSM8K ni similares, por lo que no se puede comparar su calidad con modelos estándar.
- Madurez: 0 descargas y 0 likes en Hugging Face; es un artefacto de prueba de concepto sin validación comunitaria.
- Restricciones de producción: no apto para despliegue en producción sin ajuste instructivo, evaluación de seguridad y clarificación de licencia.

## Enlaces

- Hugging Face: https://huggingface.co/AverruncusAI/prometheon-proof-001
- Informe cuantificado mencionado en la model card: `Proof-Model-001-Quantified-Report.pdf` (distribuido con el paquete; no se proporciona URL externa)
- Repositorio o paper adicional: no disponible
