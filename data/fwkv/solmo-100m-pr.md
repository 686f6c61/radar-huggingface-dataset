# FWKV/SoLMo-100M-PR

## Resumen

SoLMo-100M es un modelo de lenguaje base bilingue (ingles y rumano) de aproximadamente 100 millones de parametros desarrollado por el proyecto FWKV (FlameF0X). Su interes principal no esta en el rendimiento, sino en su arquitectura: no es un Transformer. Carece de self-attention, de cabezas de atencion y de embeddings posicionales. Cada bloque combina una SSM recurrente diagonal causal con una red feed-forward SwiGLU, RMSNorm como pre-normalizacion y conexiones residuales. Esto lo convierte en un banco de pruebas para investigar modelos de lenguaje sin atencion.

Se distribuye como pre-release y esta explicitamente infratentrenado: la model card indica que solo se han consumido 1.179.648.000 de los 5.000.000.000 tokens objetivo (72.000 de 305.175 pasos). No ha recibido RLHF, alineamiento ni ajuste por instrucciones, por lo que es un modelo de continuacion de texto, no un asistente conversacional.

La relevancia actual es doble: por un lado, ofrece a investigadores un ejemplo reproducible de arquitectura recurrente de bajo coste (entrenable en una unica NVIDIA T4); por otro, su licencia Apache-2.0 y su tokenizer basado en IvmeLabs lo hacen accesible para experimentacion y fine-tuning. La longitud de contexto es de solo 1.024 tokens y el modelo no mantiene KV cache, ya que su memoria de inferencia no crece con la longitud de contexto de la misma forma que en los modelos de atencion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SSM recurrente diagonal causal + feed-forward SwiGLU (sin atencion, sin embeddings posicionales) |
| Parametros totales | 99.617.792 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | Ingles, rumano, mas codigo |
| Licencia | Apache-2.0 (pesos); los terminos de los datos upstream aplican igualmente |
| Formato de pesos | safetensors (tambien `model.pt` segun la model card) |
| Capas | 29 |
| Ancho del modelo | 512 |
| Ancho feed-forward | 1.536 |
| Tokenizer | `IvmeLabs/Ivme-Conversate-v3.1-Base`, extendido con tokens especiales de SoLMo |
| Embeddings | entrada y salida compartidos (tied) |
| Libreria | transformers (requiere `trust_remote_code=True`) |
| Version de transformers | 4.49.0 |

## Arquitectura y entrenamiento

SoLMo sustituye la atencion por una SSM recurrente diagonal causal: cada canal mantiene un estado actualizado como `s[t] = a·s[t-1] + (1-a)·SiLU(u[t])`, con una escala temporal aprendida por canal. Durante el entrenamiento se emplea una formulacion exacta de convolucion mediante FFT (calculada en FP32), mientras que en generacion se usa un recorrido recurrente paso a paso con memoria constante por token. Cada bloque anade una red feed-forward SwiGLU, RMSNorm de pre-normalizacion y conexiones residuales. Al ser recurrente, el modelo no tiene KV cache y su memoria de inferencia no crece con el contexto como en los Transformers.

El objetivo es prediccion del siguiente token con secuencias de 1.024 tokens. El entrenamiento usa AdamW (beta 0.9 y 0.95), weight decay 0.10, learning rate pico de 3e-4 con warmup lineal sobre 50M tokens y decaimiento coseno hasta el 10% del pico, precision mixta FP16 con gradient scaler y MAI-2 Grad Clipping. El batch efectivo es de 1 secuencia por 16 pasos de acumulacion, unos 16K tokens por paso de optimizador, con checkpoints reanudables cada 1.000 pasos que incluyen el estado del flujo de datos. El hardware objetivo es una unica NVIDIA T4 (Volta o superior).

Los datos se transmiten directamente desde Hugging Face Datasets, equilibrados por cuota de tokens: 1,30B de FineWeb (sample-10BT), 0,55B de FineWeb-Edu (sample-10BT), 0,40B de FineMath (finemath-4plus), 2,25B de FineWeb-2 en rumano (ron_Latn) y 0,50B de codigo de Common Pile (stackv2_edu_filtered). El ingles y el rumano suman 2,25B tokens cada uno y el codigo es un suplemento del 10%. El filtrado incluye heuristicas de longitud y calidad a nivel de caracter, gestion de HTML y correo electronico, puntuacion educativa minima de 3 en FineWeb-Edu, licencias permisivas en el codigo (MIT, Apache-2.0, BSD, ISC, 0BSD, Zlib, CC0-1.0, Unlicense), deduplicacion exacta sobre una ventana acotada en memoria y una muestra de validacion reservada.

## Capacidades

- Generacion de texto y continuacion/completado de texto en ingles y rumano.
- Generacion de codigo, dado el suplemento del 10% de tokens de codigo en el preentrenamiento.
- Razonamiento matematico basico, con datos de FineMath en el corpus.
- Capacidades bilingues limitadas a ingles y rumano; no se documenta soporte de otros idiomas.
- No dispone de tool calling ni function calling.
- No dispone de modo de razonamiento explicito ni de etiquetas think.
- No dispone de capacidades de vision ni audio.
- No es un modelo de chat ni de instrucciones: no tiene alineamiento ni RLHF.
- Adecuado como base para fine-tuning posterior.

## Casos de uso

- Investigacion en arquitecturas sin atencion: sirve para medir el comportamiento de una SSM recurrente diagonal frente a Transformers de tamano similar en tareas de continuacion de texto, con la ventaja de una memoria de inferencia constante por token.
- Fine-tuning para completado de texto en rumano: el corpus incluye 2,25B tokens de FineWeb-2 en ron_Latn, lo que lo convierte en una base razonable para adaptar tareas de generacion en ese idioma.
- Experimentos de destilacion o inicializacion: al tener 100M parametros y licencia Apache-2.0, puede usarse como punto de partida en pipelines de investigacion de bajo coste.
- Generacion de codigo experimental: el suplemento de codigo permite probar continuacion de fragmentos en entornos controlados, aunque sin garantias de correccion.
- Prototipado de sistemas de inferencia recurrente: util para validar implementaciones de SSM con FFT en entrenamiento y recorrido recurrente en generacion, comparando latencia y memoria.
- Educacion y divulgacion: ejemplo didactico de modelo de lenguaje no basado en atencion, entrenable en una unica T4, para cursos y talleres sobre arquitecturas alternativas.
- Evaluacion comparativa de tokenizers: al usar un tokenizer externo (IvmeLabs) extendido, permite estudiar el impacto del vocabulario en modelos pequenos.

## Benchmarks y rendimiento

La model card incluye una imagen de evaluacion con resultados tras 1.179.648.000 de 5.000.000.000 tokens (72.000 de 305.175 pasos), pero no se proporcionan cifras numericas en texto en la informacion disponible.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 99,6M parametros, en FP16 ocupa aproximadamente 0,2 GB de pesos; en FP32, unos 0,4 GB. El estado recurrente y las activaciones anaden un consumo adicional pequeno y constante por token.
- GPU recomendadas: cualquier GPU con soporte Volta o superior. El entrenamiento esta disenado para una unica NVIDIA T4; para inferencia basta una GPU consumer moderna.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: al requerir `trust_remote_code=True` y una definicion de modelo personalizada, el despliegue se limita a transformers 4.49.0 con el codigo del repositorio. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La generacion usa un recorrido recurrente paso a paso, sin KV cache, con memoria constante por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SoLMo-100M-PR | 99,6M | 1.024 | SSM recurrente + SwiGLU | Apache-2.0 | Hugging Face |
| Modelos Transformer de ~100M (p. ej. GPT-2 small, Pythia-70M/160M) | 70M-160M | 1.024-2.048 | Transformer decoder-only | MIT / Apache-2.0 | Hugging Face |
| Modelos SSM comparables (p. ej. Mamba pequeños) | variable | variable | SSM selectivo | Apache-2.0 | Hugging Face |

La comparacion cuantitativa de rendimiento no esta disponible: no se han publicado cifras de benchmarks de SoLMo en la informacion proporcionada. La diferencia estructural clave frente a los Transformer de tamano similar es la ausencia de atencion y de KV cache, con memoria de inferencia constante por token.

## Limitaciones y advertencias

- Modelo infratentrenado: solo se han consumido 1,18B de los 5B tokens objetivo, por lo que puede comportarse de forma erratica.
- Sin RLHF ni alineamiento: puede generar texto danino, sesgado u ofensivo.
- No es un asistente conversacional ni responde a instrucciones sin fine-tuning adicional.
- Riesgo alto de alucinacion en preguntas factuales; no debe usarse para respuesta a preguntas sin verificacion.
- Contexto muy limitado (1.024 tokens), insuficiente para documentos largos o conversaciones multi-turno extensas.
- Cobertura idiomatica restringida a ingles y rumano; el rendimiento en otros idiomas no esta documentado.
- Licencia Apache-2.0 sobre los pesos, pero los terminos de Common Crawl y los derechos de los registros upstream siguen aplicando; la metadata de licencia del codigo puede ser inexacta. Revisar antes de redistribuir o usar comercialmente.
- Requiere `trust_remote_code=True` y una version concreta de transformers (4.49.0), lo que anade riesgo de seguridad y de compatibilidad en produccion.
- No apto para decisiones criticas ni entornos de alto riesgo.
- El autor advierte que no tiene conexion con Olmo, Ai2, RWKV, BlinkDL ni otros proyectos; el nombre es una coincidencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FWKV/SoLMo-100M-PR
- Organizacion FWKV: https://huggingface.co/FWKV
- Perfil del autor (FlameF0X): https://huggingface.co/FlameF0X
- Tokenizer base: https://huggingface.co/IvmeLabs/Ivme-Conversate-v3.1-Base
- Paper de referencia (arxiv:2111.00396): https://arxiv.org/abs/2111.00396
- Paper de referencia (arxiv:2203.14343): https://arxiv.org/abs/2203.14343
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Common Pile (stackv2_edu_filtered): https://huggingface.co/datasets/common-pile/stackv2_edu_filtered
