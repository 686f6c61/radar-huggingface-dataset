# kojikojiprg/ai-theories-small-gpt-en

## Resumen

ai-theories-small-gpt-en es un modelo de lenguaje de tipo GPT decoder-only implementado desde cero en PyTorch, desarrollado por el autor kojikojiprg como parte del proyecto educativo ai-theories. Se trata de un modelo de investigación y aprendizaje, no de un producto orientado a producción: el propio autor indica que no se ofrece garantía de calidad y que no está pensado para uso comercial ni operativo.

El modelo se ha preentrenado sobre una porción del corpus de Wikipedia en inglés durante 2181 pasos, con un tamaño de lote de 32 y una longitud de secuencia de 256 tokens. El repositorio ocupa aproximadamente 0,1 GB y contiene los pesos en formato PyTorch (`model_state.pt`), junto con un `config.json`. El tokenizador no está incluido y debe obtenerse por separado del repositorio kojikojiprg/ai-theories-tokenizer-en.

Su relevancia es fundamentalmente didáctica: sirve como referencia reproducible para estudiar el ciclo completo de preentrenamiento de un transformer (estabilización del entrenamiento, estrategias de decodificación y evaluación mediante bits-per-byte) sin depender de infraestructura a gran escala. No compite con modelos de propósito general y sus capacidades prácticas son muy limitadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT, implementado desde cero en PyTorch |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante PyTorch) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model_state.pt`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de estilo GPT, escrito desde cero en PyTorch como parte del proyecto ai-theories. El tokenizador asociado es un BPE a nivel de byte con un vocabulario de 8192 entradas, que no se distribuye en este repositorio y debe tomarse del repositorio kojikojiprg/ai-theories-tokenizer-en. El número exacto de capas, dimensiones ocultas y cabezas de atención no se detalla en la información disponible; habría que consultar el `config.json` del repositorio.

El preentrenamiento se realizó sobre una parte del corpus de Wikipedia en inglés (kojikojiprg/ai-theories-corpus-en-pretraining) durante 2181 pasos, con tamaño de lote de 32 y longitud de secuencia de 256. No se menciona el uso de RLHF, DPO ni ajuste supervisado posterior. El autor documenta el proceso en cuadernos específicos sobre preentrenamiento de un GPT pequeño, estabilización del entrenamiento y estrategias de decodificación. La evaluación se realiza mediante bits-per-byte sobre el 5 % final del corpus (ventanas no solapadas de 256 tokens), con un valor de 1,6681 para los pesos publicados.

## Capacidades

- Generación de texto en inglés a nivel de continuación de secuencia, limitada por el tamaño reducido del modelo y el escaso entrenamiento.
- Modelado de lenguaje autoregresivo básico; útil para experimentos de decodificación (greedy, beam search, sampling) documentados en el cuaderno 008.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües no disponibles: solo inglés.
- No se documentan modos especiales como thinking mode, visión o audio.
- Uso previsto: investigación y educación, no producción.

## Casos de uso

- Docencia de arquitecturas transformer: el modelo y sus cuadernos permiten recorrer paso a paso la implementación de un GPT decoder-only en PyTorch, desde la definición de capas hasta el bucle de entrenamiento.
- Reproducción de experimentos de preentrenamiento: sirve como base para estudiar el efecto del número de pasos, el tamaño de lote y la longitud de secuencia sobre la pérdida, replicando la configuración de 2181 pasos, lote 32 y secuencia 256.
- Estudio de estabilización del entrenamiento: el cuaderno 007 documenta técnicas de estabilización que pueden probarse sobre este mismo modelo y corpus para comparar curvas de pérdida.
- Experimentos de estrategias de decodificación: con los pesos publicados se pueden comparar greedy search, muestreo con temperatura y otras variantes sobre un modelo pequeño, midiendo su impacto en la calidad del texto generado.
- Evaluación con bits-per-byte: el valor de referencia de 1,6681 sobre el 5 % final del corpus permite validar implementaciones propias del cálculo de bpb y detectar errores en pipelines de evaluación.
- Prácticas de tokenización BPE a nivel de byte: al requerir un tokenizador externo con vocabulario de 8192, el modelo es útil para ejercicios sobre construcción, serialización y uso de tokenizadores en flujos de NLP.
- Prototipado de infraestructura de inferencia en entornos con recursos mínimos: al ocupar el repositorio unos 0,1 GB, puede cargarse en máquinas modestas para probar scripts de carga de pesos y generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de evaluación es la métrica de lenguaje:

| Metrica | Valor | Conjunto |
|---|---|---|
| Bits-per-byte | 1,6681 | Wikipedia en inglés, 5 % final del corpus, ventanas no solapadas de 256 tokens |

El autor aclara que el valor 1,6707 impreso por el cuaderno 008 corresponde a la evaluación intermedia en el paso 2000, no a los pesos publicados, ya que el bucle de entrenamiento evalúa cada 200 pasos y 2181 no es múltiplo de 200.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión al no conocerse el número de parámetros; el repositorio completo ocupa aproximadamente 0,1 GB, por lo que la inferencia cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; también es viable en CPU.
- Cabe en GPU de consumo: sí, con gran margen (por ejemplo, GTX 1650, RTX 3060 o superiores).
- Opciones de despliegue: carga directa de `model_state.pt` en PyTorch; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, y el formato de pesos no es GGUF.
- Latencia y throughput: no disponibles; al tratarse de un modelo pequeño y con contexto de 256 tokens, se espera una latencia baja en hardware moderno, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa rigurosa: no se conocen el número de parámetros ni resultados de benchmarks estándar. Como referencia cualitativa de la categoría de modelos GPT pequeños con fines educativos:

| Modelo | Parametros | Contexto | Evaluacion publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ai-theories-small-gpt-en | no disponible | 256 | bpb 1,6681 en Wikipedia en inglés | MIT | Hugging Face (0,1 GB) |
| Alternativas educativas tipo nanoGPT | no disponible en esta ficha | variable | no disponible | según implementación | repositorios públicos |
| GPT-2 small (referencia de tamaño similar) | 124 M | 1024 | no comparable directamente | MIT | Hugging Face |

La comparación con GPT-2 small se ofrece solo como referencia de escala; no se han encontrado evaluaciones comunes que permitan contrastar rendimiento.

## Limitaciones y advertencias

- Modelo de investigación y educación: el autor declara explícitamente que no se garantiza la calidad y que no está pensado para uso comercial ni operativo.
- Entrenamiento muy limitado: 2181 pasos con lote 32 y secuencia 256 sobre una parte de Wikipedia en inglés; la calidad del texto generado será baja y propensa a incoherencias.
- Riesgo elevado de alucinación y de generación de contenido sin sentido, dado el escaso preentrenamiento y el reducido tamaño del modelo.
- Contexto muy corto (256 tokens), lo que impide tareas que requieran memoria conversacional o documentos largos.
- Solo inglés; no hay soporte multilingüe documentado.
- El tokenizador no está incluido en el repositorio; es imprescindible usar el repositorio externo indicado, y una discrepancia de vocabulario invalidaría los pesos.
- Sesgos: al entrenarse sobre Wikipedia en inglés, puede reflejar los sesgos de esa fuente; no se documentan análisis de sesgo.
- Licencia MIT: permite uso comercial según los términos de la licencia, pero el autor desaconseja su uso en producción por falta de garantías de calidad.
- No se documentan mecanismos de seguridad, filtrado ni alineación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kojikojiprg/ai-theories-small-gpt-en
- Tokenizador: https://huggingface.co/kojikojiprg/ai-theories-tokenizer-en
- Corpus de preentrenamiento: https://huggingface.co/datasets/kojikojiprg/ai-theories-corpus-en-pretraining
- Repositorio del proyecto: https://github.com/kojikojiprg/ai-theories
- Cuaderno 006, preentrenamiento de un GPT pequeño: https://github.com/kojikojiprg/ai-theories/blob/main/theories/02_pretraining/006_pretraining_small_gpt.ipynb
- Cuaderno 007, estabilización del entrenamiento: https://github.com/kojikojiprg/ai-theories/blob/main/theories/02_pretraining/007_training_stabilization.ipynb
- Cuaderno 008, estrategias de decodificación: https://github.com/kojikojiprg/ai-theories/blob/main/theories/02_pretraining/008_decoding_strategies.ipynb
