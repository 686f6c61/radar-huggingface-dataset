# arehmanshahliani/urdu-english-qwen2.5-0.5b-cpt

## Resumen
El modelo `arehmanshahliani/urdu-english-qwen2.5-0.5b-cpt` es un modelo base de generación de texto desarrollado por el usuario arehmanshahliani, resultado de aplicar preentrenamiento continuo (continual pre-training) sobre Qwen2.5-0.5B, el modelo denso de 494 millones de parámetros de Alibaba. El objetivo es mejorar la competencia del modelo en urdu manteniendo un rendimiento aceptable en inglés, mediante una mezcla de datos del 70 % urdu y 30 % inglés de replay.

La intervención se realizó con LoRA (r = 64 en todas las capas lineales) más embeddings entrenables, sobre aproximadamente 60 millones de tokens procedentes de Wikipedia en urdu limpia, noticias, CC-100 y corpus UFAL. Posteriormente los adaptadores LoRA se fusionaron en los pesos base, de modo que el resultado es un modelo estándar Qwen2 con pesos safetensors.

Es relevante porque demuestra que con un presupuesto de cómputo muy reducido se puede reducir drásticamente la perplejidad en un idioma de bajos recursos (de 14,30 a 5,16 en validación urdu) sin degradar el inglés (de 15,07 a 14,98). Es un modelo base, no instruido: sirve como punto de partida para el modelo SFT del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-0.5B, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo) |
| Idiomas soportados | urdu (ur), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
La arquitectura es la de Qwen2.5-0.5B: un transformer decoder-only denso con atención causal estándar, sin mezcla de expertos ni mecanismos híbridos. Sobre esa base se aplicó preentrenamiento continuo con LoRA de rango 64 en todas las capas lineales y embeddings entrenables, fusionados después en los pesos finales.

Los datos de entrenamiento suman unos 60 millones de tokens con una proporción del 70 % urdu y 30 % inglés de replay. El corpus urdu combina Wikipedia limpia, noticias, CC-100 y texto UFAL. El buffer de replay en inglés busca limitar el olvido catastrófico. No se documenta en la información disponible el uso de RLHF, DPO ni ninguna innovación de decodificación o atención; se trata de un modelo base sin alineamiento por preferencias.

## Capacidades
- Generación de texto autoregresiva en urdu e inglés.
- Modelado de lenguaje bilingüe con mejor cobertura léxica y morfológica del urdu que el modelo base original.
- Continuación de texto y prompt completion (ejemplo de la model card: completar "پاکستان کا دارالحکومت").
- Punto de partida para fine-tuning supervisado e instrucción (el autor publica un modelo SFT derivado).
- No soporta de forma nativa tool calling, function calling ni razonamiento multi-paso, al ser un modelo base sin instrucción.
- No incluye modo thinking, visión ni audio.
- Capacidades multilingües limitadas a urdu e inglés; el resto de idiomas de Qwen2.5 no se han preservado explícitamente.

## Casos de uso
- Preentrenamiento continuo como plantilla: sirve de referencia reproducible para adaptar modelos pequeños a idiomas de bajos recursos con LoRA y un buffer de replay.
- Generación y autocompletado de texto en urdu: adecuado para completar frases, titulares o párrafos en aplicaciones editoriales donde se necesita cobertura léxica urdu.
- Fine-tuning supervisado posterior: al ser un modelo base, es el punto de partida natural para construir un asistente conversacional en urdu e inglés (el autor ya publica el SFT).
- Etiquetado y clasificación por fine-tuning: con una cabeza de clasificación encima se puede usar para análisis de sentimiento o categorización de noticias en urdu.
- Investigación en olvido catastrófico: el ablation sobre proporciones de urdu (50/70/90/100 %) permite estudiar el equilibrio entre especialización y retención del inglés.
- Despliegue en entornos con recursos muy limitados: con menos de 500 M de parámetros puede ejecutarse en CPU o GPU de gama baja para tareas de generación por lotes.
- Prototipado rápido de pipelines de NLP bilingües urdu-inglés antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Metrica | Qwen2.5-0.5B | Tras CPT |
|---|---:|---:|
| Perplejidad validacion urdu | 14,30 | 5,16 |
| Perplejidad validacion ingles | 15,07 | 14,98 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en fp16: en torno a 1 GB para los pesos (494 M de parámetros), más overhead de activaciones y caché KV.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para generación por lotes.
- GPU recomendadas: cualquiera con al menos 2-4 GB de VRAM; A100/H100 no son necesarias.
- Opciones de despliegue: transformers (pipeline), text-generation-inference (el repo está marcado como compatible con endpoints), y cuantización a GGUF para llama.cpp u Ollama si se convierte.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, se espera baja latencia en GPU consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| urdu-english-qwen2.5-0.5b-cpt | 494 M | no disponible | Apache 2.0 | Base CPT urdu/ingles, perplejidad urdu 5,16 |
| Qwen2.5-0.5B (base) | 494 M | 32 K (según Qwen) | Apache 2.0 | Modelo original, perplejidad urdu 14,30 |
| urdu-english-qwen2.5-0.5b-sft | 494 M | no disponible | Apache 2.0 | Version instruida del mismo autor, derivada de este CPT |

No se dispone de datos de benchmarks comparativos frente a otros modelos pequeños especializados en urdu en la información proporcionada.

## Limitaciones y advertencias
- Es un modelo base, no instruido: no sigue instrucciones de forma fiable ni mantiene diálogos bien formados; para conversación hay que usar el SFT derivado.
- Riesgo de alucinación alto en generación libre, especialmente fuera de los dominios del corpus (Wikipedia, noticias).
- El entrenamiento se limita a unos 60 M de tokens; la cobertura de dominios y registros del urdu es parcial.
- El buffer de replay del 30 % en inglés no garantiza la retención completa de las capacidades originales de Qwen2.5-0.5B en otros idiomas o tareas.
- Sesgos potenciales heredados de Wikipedia, noticias y CC-100 (sesgo de género, geográfico y editorial).
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre calidad ni sobre el cumplimiento de las condiciones del modelo base original.
- No se documenta la longitud de contexto efectiva tras el CPT; conviene validarla antes de producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/arehmanshahliani/urdu-english-qwen2.5-0.5b-cpt
- Modelo SFT derivado: https://huggingface.co/arehmanshahliani/urdu-english-qwen2.5-0.5b-sft
- Repositorio de código e informe: https://github.com/arshahliani/urdu-english-compact-llm
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
