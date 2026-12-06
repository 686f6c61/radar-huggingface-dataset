# Kausp11/standard-wiki-360m

## Resumen

Standard 360M (Wikipedia) es un modelo de lenguaje base de 361,8 millones de parámetros desarrollado por Kausp11 (Kaustubh Ponkshe y colaboradores) como parte de un estudio sobre pretraining aumentado con búsqueda. Concretamente, es el modelo de control del proyecto QueryLM: comparte arquitectura, tokenizador y presupuesto de cómputo con `Kausp11/querylm-wiki-360m`, pero se entrena únicamente con texto plano de Wikipedia en inglés, sin bloques de búsqueda insertados. Su función es servir de referencia para medir qué aporta el pretraining con búsqueda integrada frente a un baseline convencional.

La arquitectura replica la configuración de SmolLM2-360M (32 capas, anchura 960, 15 cabezas de atención) con una longitud de contexto de 4.096 tokens, y se entrena desde cero con el script causal-LM de Hugging Face `Trainer`. El modelo consume 32,1 mil millones de tokens (8 épocas sobre 4.885.877 artículos de Wikipedia en inglés) en 30.600 actualizaciones, con un coste de 6,06e19 FLOPs en bf16, aproximadamente un 4% menos que el modelo QueryLM emparejado.

Es relevante ahora porque acompaña a la publicación "Search From the Start: Search-Native Pretraining for Language Models" (arXiv:2611.26809), que propone integrar la búsqueda en el pretraining en lugar de añadirla a posteriori mediante RAG. Este modelo permite aislar el efecto de esa decisión de diseño. No es un producto: es un artefacto de investigación sin formato de chat ni entrenamiento de seguridad.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (configuración SmolLM2-360M: 32 capas, anchura 960, 15 cabezas) |
| Parametros totales | 361.824.960 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; admite cuantización estándar vía llama.cpp/GGUF, aunque no se documenta en la model card) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, sha256 `7050bce1...b309162`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso que sigue la configuración de SmolLM2-360M: 32 capas, dimensión oculta de 960 y 15 cabezas de atención. Se carga con `transformers` estándar mediante `LlamaForCausalLM`, sin código personalizado. El tokenizador es el de SmolLM2 ampliado con los cuatro tokens de búsqueda que usa QueryLM, dando un vocabulario de 49.156 entradas; esos cuatro tokens existen en el vocabulario pero el modelo nunca los vio durante el entrenamiento.

El pretraining se realizó desde cero sobre texto plano de Wikipedia en inglés (los mismos 4.885.877 artículos que el modelo emparejado, con 54.582 artículos reservados para evaluación), sin bloques de búsqueda ni anotación. Se usó AdamW con LR pico de 5e-4 y weight decay 0,1, batches de 256 secuencias de 4.096 tokens (1.048.576 tokens por actualización), warmup del 2% y decaimiento coseno hasta cero durante 8 épocas. El total fue de 30.600 actualizaciones, 32,1 mil millones de tokens y 6,06e19 FLOPs en bf16. El checkpoint publicado corresponde al paso 30.600 (final de la época 8, schedule completado). No hubo RLHF, DPO ni ninguna fase de alineación.

## Capacidades

- Generación de texto por continuación: el modelo es un base model y completa secuencias; el formato pregunta-respuesta solo emerge mediante ejemplos few-shot en el prompt.
- Razonamiento y conocimiento enciclopédico limitado al dominio de Wikipedia en inglés.
- Comprensión y generación en inglés exclusivamente.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo de razonamiento explícito ni etiquetas think.
- No tiene capacidades de visión ni audio.
- No tiene formato de chat ni plantilla de conversación.

## Casos de uso

- Estudio de ablación en investigación: sirve como control para cuantificar la contribución del pretraining con búsqueda comparándolo directamente con `Kausp11/querylm-wiki-360m`, que comparte arquitectura, tokenizador y presupuesto de cómputo.
- Reproducción de experimentos académicos: al publicarse el hash del checkpoint, la configuración de entrenamiento y los FLOPs exactos, permite replicar el baseline en estudios sobre pretraining.
- Evaluación de técnicas de RAG frente a pretraining nativo: al ser un modelo sin búsqueda integrada, es el punto de partida natural para comparar pipelines de recuperación externa contra el enfoque search-native.
- Prototipado de continuación de texto en dominios enciclopédicos: útil para generar o completar pasajes de Wikipedia en inglés en entornos de bajo coste computacional.
- Fine-tuning ligero como base pequeña: sus 361,8M de parámetros y su licencia Apache-2.0 lo hacen adecuado como punto de partida para ajustes supervisados en tareas de texto en inglés (de hecho, el autor publica una versión SFT).
- Experimentos educativos y de docencia: modelo pequeño que cabe en CPU o GPU consumer para ilustrar el funcionamiento de un transformer causal y el efecto del formato few-shot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los resultados de evaluación se añadirán más adelante.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en bf16/fp16 (361,8M parámetros), en torno a 0,4 GB en cuantización de 8 bits y 0,2 GB en 4 bits, sin contar el overhead de activaciones y KV cache.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona sin problemas en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU (la model card muestra una ejecución en CPU en bf16 con `transformers` 4.56.0 y torch 2.8.0).
- Opciones de despliegue: `transformers` nativo, text-generation-inference (el tag `text-generation-inference` está presente), endpoints compatibles, y previsiblemente llama.cpp/Ollama tras conversión a GGUF (no documentado en la model card).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Standard 360M (Wikipedia) | 361,8M | 4.096 | Apache-2.0 | Hugging Face | Base model, solo inglés, sin benchmarks publicados |
| QueryLM Wiki 360M (`Kausp11/querylm-wiki-360m`) | ~360M | 4.096 | no disponible en la información | Hugging Face | Modelo emparejado con pretraining search-native; mismo cómputo (+4% FLOPs) |
| SmolLM2-360M (HuggingFaceTB) | 362M | 8.192 (según versión) | Apache-2.0 | Hugging Face | Referencia arquitectónica; entrenado con dataset mucho mayor y multimodal de texto |

La comparación con SmolLM2-360M es relevante porque Standard 360M adopta su configuración, pero el volumen de entrenamiento (32,1B tokens frente a los ~4 billones de tokens de SmolLM2) y la diversidad de datos son muy inferiores, por lo que el rendimiento en tareas generales será previsiblemente peor.

## Limitaciones y advertencias

- Es un artefacto de investigación, no un producto: el autor lo describe explícitamente como modelo de control para estudiar pretraining search-augmented.
- Base model sin formato de chat: no responde a instrucciones de forma nativa; requiere few-shot para tareas de pregunta-respuesta.
- Entrenado solo con Wikipedia en inglés: rendimiento débil fuera de texto enciclopédico y nulo en otros idiomas.
- Sin entrenamiento de seguridad ni de rechazo: puede generar contenido inapropiado o dañino sin filtro.
- Alta propensión a la alucinación: el autor advierte que "afirmará cosas falsas con fluidez".
- Sesgos: al derivar de Wikipedia en inglés, hereda los sesgos de cobertura, perspectiva y representación de esa fuente.
- Ventana de contexto limitada a 4.096 tokens, insuficiente para documentos largos o conversaciones extensas.
- Licencia Apache-2.0 permite uso comercial, pero el texto de entrenamiento es Wikipedia (CC BY-SA 4.0), lo que conviene tener en cuenta para atribuciones.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su calidad, por lo que no debería desplegarse en producción sin evaluación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kausp11/standard-wiki-360m
- Modelo emparejado QueryLM: https://huggingface.co/Kausp11/querylm-wiki-360m
- Versión SFT: https://huggingface.co/Kausp11/standard-wiki-360m-sft-search
- Paper: https://arxiv.org/abs/2611.26809
- Página del proyecto: https://kaustubhp11.github.io/querylm/
