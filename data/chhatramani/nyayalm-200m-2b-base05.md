# chhatramani/nyayalm-200m-2b-base05

## Resumen

NyayaLM 200M (checkpoint `base05`, paso 4000) es un modelo de lenguaje de 200.187.648 parámetros entrenado desde cero por Chhatramani Yadav, con una arquitectura decoder-only de estilo Qwen3. Está orientado a la generación de texto en nepalí, con especial énfasis en el registro legal nepalí, y también maneja inglés. El paquete publicado corresponde al mejor checkpoint por validación, no a un entrenamiento finalizado: la cuota de GPU se agotó en el paso 4.285 de 4.366 planificados y no existe exportación `final/`.

Su relevancia es acotada pero clara: se trata de un experimento de preentrenamiento reproducible a pequeña escala (2x T4 en Kaggle, FP16 con DDP) sobre un subconjunto estratificado del 33 % de un corpus de 2B, con 572.260.352 objetivos de entrenamiento planificados y 561,6M tokens vistos al pausar. Sirve como referencia para estudiar el comportamiento de modelos de 200M en un idioma de bajos recursos y dominio jurídico, no como un modelo listo para producción.

El autor lo etiqueta explícitamente como checkpoint de investigación privado, no redistribuible, con licencia `other` y revisión de licencias del corpus pendiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Qwen3 (24 capas, hidden 768, 12 cabezas Q / 4 KV, head_dim 64, SwiGLU 2048, RoPE theta 1.000.000, vocab 64k con embeddings atados) |
| Parametros totales | 200.187.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (fase 2 del entrenamiento; 2048 en la fase 1) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en FP16/BF16; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | nepalí (ne), inglés (en) |
| Licencia | other (checkpoint privado de investigación, no redistribuible; licencias del corpus pendientes de revisión) |
| Formato de pesos | safetensors |
| Tokenizer | `chhatramani/nyayalm-byte-bpe-scriptaware-64k-v4` (revisión fijada `47719e2e178177ba1d01571107c49d65dcaabdf4`) |
| Tamano del repo | 0,8 GB |

## Arquitectura y entrenamiento

El modelo es un decoder-only denso de 24 capas con dimensión oculta 768, 12 cabezas de consulta y 4 de clave/valor (GQA), `head_dim` 64, FFN SwiGLU de 2048 y embeddings de vocabulario de 64k atados a la capa de salida. Usa RoPE con theta 1.000.000, lo que permite extender el contexto hasta 4096 tokens en la segunda fase. El tokenizador es un byte-BPE con conciencia de escritura (`scriptaware`) entrenado específicamente para nepalí e inglés.

El entrenamiento se hizo desde cero sobre una fracción estratificada del 33 % del corpus `chhatramani/nyayalm-pretraining-corpus-2b`, con 572.260.352 objetivos planificados en 4.366 pasos: 2.540 pasos a 2048 tokens y 1.826 pasos a 4096 tokens, con un "anneal" legal en la etapa 2. Se ejecutó en 2x T4 de Kaggle con DDP, autocast FP16, batch de 131.072 objetivos por paso, LR pico 5e-4, semilla 913, MICRO {2048:2, 4096:1}, TILE 1024 y sin gradient checkpointing. No se menciona RLHF, DPO ni ajuste por instrucciones: es un modelo base que completa documentos.

El entrenamiento se detuvo en el paso 4.285/4.366 por agotamiento de cuota (quedaban 6 minutos), sin completar el anneal de LR. El paquete publicado es el mejor checkpoint por validación (paso 4000); el checkpoint de reanudación del paso 4285 se conserva en la salida de Kaggle para una posible continuación de 81 pasos.

## Capacidades

- Generación de texto autoregresiva en nepalí e inglés, en modo modelo base (completa documentos, no responde preguntas).
- Fuerte dominio del registro legal nepalí: sentencias, órdenes, citas de secciones y artículos constitucionales.
- Capacidad limitada de reproducción de formatos documentales (rajinama, contratos): el autor reporta deriva en estos formatos.
- Inglés fluido pero con deriva e invención de hechos.
- Nepalí romanizado: se mantiene en romanizado, pero con contenido pobre.
- No dispone de tool calling, function calling, modo agente, razonamiento multi-paso, visión, audio ni modo de pensamiento. No hay etiquetas think en la model card.
- Multilingüismo restringido a los dos idiomas declarados (ne, en).

## Casos de uso

- Investigación sobre preentrenamiento de modelos pequeños en idiomas de bajos recursos: el checkpoint permite reproducir la curva de pérdida de validación (NLL macro de 11,215 inicial a 3,189 en el paso 4000) y estudiar el efecto del cambio de contexto 2048 a 4096 en un modelo de 200M.
- Estudio de dominio jurídico nepalí en modelos compactos: sirve para analizar cuánto registro legal se adquiere con 561,6M tokens vistos y qué errores persisten (nombres, fechas y números de caso inventados).
- Generación de borradores de texto legal en nepalí para revisión humana: el modelo produce continuaciones con estructura de sentencia o de orden judicial, útiles como punto de partida para un abogado que deba reescribir y verificar cada cita.
- Evaluación de tokenizadores script-aware: al usar un byte-BPE específico para escritura devanagari, permite comparar la eficiencia de codificación frente a tokenizadores multilingües genéricos en nepalí.
- Línea base (baseline) para experimentos de ajuste fino: con 200M parámetros y 0,8 GB de pesos, es viable hacer fine-tuning completo o LoRA en una sola GPU consumer para tareas de clasificación o extracción en nepalí.
- Docencia y divulgación sobre entrenamiento distribuido en hardware gratuito: la ficha de entrenamiento (2x T4, DDP, FP16, batch de 131.072 objetivos) documenta un flujo completo y reproducible con presupuesto cero.
- Pruebas de decodificación y trampas de generación: el autor documenta bucles con decodificación greedy y ofrece ajustes que los evitan (temperatura 0,7, top_p 0,9, repetition_penalty 1,15, no_repeat_ngram_size 3), lo que lo convierte en un caso de estudio útil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo reporta pérdidas de entrenamiento y validación.

| Metrica | Valor |
|---|---|
| Eval macro NLL inicial | 11,215 |
| Eval macro NLL paso 500 | 5,188 |
| Eval macro NLL paso 1000 | 4,171 |
| Eval macro NLL paso 1500 | 3,865 |
| Eval macro NLL paso 2000 | 3,706 |
| Eval macro NLL paso 2500 | 3,593 |
| Eval macro NLL paso 2540 | 3,581 |
| Eval macro NLL paso 3000 | 3,398 |
| Eval macro NLL paso 3500 | 3,320 |
| Eval macro NLL paso 4000 (checkpoint publicado) | 3,189 (mejor) |
| NLL combinada paso 4000 | 2,5204 |
| Perplejidad paso 4000 | 12,43 |
| Top-1 accuracy paso 4000 | 0,527 |
| Train NLL paso 4285 (sin eval) | no disponible (pausa por cuota) |

No hay validación humana; toda la evaluación es NLL sobre datos retenidos (legal nepalí + nepalí general). Tampoco hay evaluación posterior al paso 4000.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0,4 GB de pesos más overhead de activaciones y caché KV; con contexto de 4096 y 4 cabezas KV de dimensión 64, la caché KV es pequeña (del orden de decenas de MB por secuencia), por lo que el modelo cabe holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el autor lo ejecutó en CPU (tiempos de 11,2 a 22,3 s para 80 tokens nuevos). Para throughput alto, una RTX 3060, RTX 4090 o T4 son más que suficientes; A100/H100 no aportan ventaja relevante a este tamaño.
- Cabe en GPU consumer: sí, en prácticamente todas (GTX 1650 4 GB en adelante).
- Opciones de despliegue: el repo solo publica safetensors, por lo que la ruta directa es `transformers` con el tokenizador fijado. No hay conversiones oficiales a GGUF, ni integración con vLLM, Ollama o TGI documentada; habría que convertir los pesos manualmente para llama.cpp u Ollama.
- Latencia y throughput: en CPU, 11,2-22,3 s para 80 tokens nuevos con los ajustes de muestreo indicados. No hay mediciones de throughput en GPU publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NyayaLM 200M (base05) | 200M | 4096 | ne, en | other (privado, no redistribuible) | Hugging Face, 2 descargas |
| Qwen3-0.6B | 0,6B | no disponible en esta ficha | multilingüe | no disponible en esta ficha | público en Hugging Face |
| SmolLM2-135M | 135M | no disponible en esta ficha | inglés principalmente | no disponible en esta ficha | público en Hugging Face |

La comparación cuantitativa de rendimiento no está disponible: NyayaLM 200M no publica benchmarks estandar y los modelos alternativos no tienen datos en la información proporcionada. La diferencia principal es de propósito: NyayaLM está especializado en nepalí y dominio legal, mientras que las alternativas citadas son modelos generalistas; además, la licencia `other` con prohibición de redistribución limita su uso fuera del entorno del autor.

## Limitaciones y advertencias

- Modelo base, no ajustado por instrucciones: completa documentos, no responde preguntas ni sigue instrucciones de formato de chat de forma fiable.
- Alucinación factual alta: el autor advierte explícitamente de que nombres, fechas, números de caso y de sección son generados y no verificados; no debe citarse como fuente legal.
- Deriva en formatos documentales (rajinama, contratos) y en inglés; el nepalí romanizado es pobre.
- Bucles de repetición con decodificación greedy; requieren ajustes de muestreo (temperatura 0,7, top_p 0,9, repetition_penalty 1,15, no_repeat_ngram_size 3).
- Entrenamiento incompleto: el anneal de LR no terminó y no existe exportación `final/`; el checkpoint publicado es el mejor por validación, no el estado final del plan.
- Cobertura de datos limitada: solo el 33 % estratificado del corpus de 2B, con 561,6M tokens vistos frente a 572,3M planificados.
- Licencia `other` con revisión de licencias del corpus pendiente y prohibición explícita de redistribución; no apto para uso comercial sin aclaración legal.
- Sin validación humana: las métricas son solo NLL sobre datos retenidos, lo que no garantiza calidad percibida.
- Sesgos conocidos: no disponibles; no se ha publicado análisis de sesgo.
- Contexto máximo de 4096 tokens; no hay soporte documentado de extensión más allá de ese límite.

## Enlaces

- Hugging Face: https://huggingface.co/chhatramani/nyayalm-200m-2b-base05
- Tokenizador: https://huggingface.co/chhatramani/nyayalm-byte-bpe-scriptaware-64k-v4
- Corpus de preentrenamiento: https://huggingface.co/datasets/chhatramani/nyayalm-pretraining-corpus-2b
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información disponible.
