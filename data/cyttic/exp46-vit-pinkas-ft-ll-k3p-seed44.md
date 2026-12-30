# cyttic/exp46-vit-pinkas-ft-ll-k3p-seed44

## Resumen

`exp46-vit-pinkas-ft-ll-k3p-seed44` es un modelo de reconocimiento de texto manuscrito (OCR/HWR histórico) desarrollado por el usuario `cyttic`. Se trata de un modelo Vision Transformer (ViT) con cabeza CTC entrenado para leer líneas de texto procedentes del corpus histórico *The Pinkas Dataset* (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019). El modelo es un ajuste fino de `cyttic/exp46-vit-pre-k3p-k3p` con semilla 44, sobre 83 líneas reales del split Pinkas.

Su relevancia radica en que aborda un problema poco cubierto: la transcripción automática de manuscritos históricos (libros de registro comunitarios o *pinkasim*), un dominio con escritura cursiva y ortografía variable donde los OCR genéricos fallan. El modelo ocupa 0,4 GB en disco, con 88,5 millones de parámetros, lo que permite ejecutarlo en una GPU de gama media sin problemas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabeza CTC para reconocimiento de lineas de texto |
| Parametros totales | 88.496.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto autoregresivo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponibles (dominio basado en el corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema de lectura de línea: un codificador Vision Transformer procesa la imagen de una línea manuscrita y una cabeza CTC produce la secuencia de caracteres. Se ajustó a partir del checkpoint `cyttic/exp46-vit-pre-k3p-k3p` (misma línea experimental exp46), con la semilla 44, sobre 83 líneas reales de 3 páginas de adaptación del corpus Pinkas.

Durante el entrenamiento se aplicó aumento de datos (train-time augmentation) mediante el script `exp42_pinkas/pinkas_augment.py`. El autor no documenta en la model card el número de tokens (no aplicable en CTC), el tamaño del dataset completo, ni si se empleó RLHF/DPO (no relevante para un modelo CTC supervisado). No se han publicado detalles sobre la dimensión de los parches, profundidad del transformer ni estrategia de decodificación más allá de la decodificación greedy en evaluación.

## Capacidades

- Reconocimiento de texto manuscrito sobre líneas de imágenes del corpus Pinkas.
- Transcripción de líneas individuales con salida de secuencia de caracteres mediante CTC.
- Entrenamiento con aumento de datos, orientado a robustez frente a variación de manuscritos.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no documentadas.
- Capacidades especiales adicionales (modo pensamiento, visión general, audio): no disponibles; la capacidad de visión está limitada al reconocimiento de líneas manuscritas.

## Casos de uso

- Digitalización de libros de registro históricos (*pinkasim*): el modelo transcribe líneas manuscritas directamente desde imágenes escaneadas, permitiendo acelerar la catalogación de archivos de comunidades históricas con texto cursivo.
- Proyectos de investigación en paleografía y humanidades digitales: sirve como punto de partida para construir transcripciones automáticas de colecciones históricas donde los OCR comerciales fallan.
- Pipeline de anotación asistida: el modelo genera transcripciones preliminares (CER 0.2071 en dev, WER 0.6187) que un transcriptor humano puede revisar, reduciendo el trabajo manual de tecleo.
- Evaluación de técnicas de aumento de datos en HWR histórico: el script `pinkas_augment.py` y los resultados en `results.json` permiten reproducir y comparar configuraciones de entrenamiento.
- Base para fine-tuning adicional: con 88,5 M de parámetros y pesos en safetensors, es adecuado como checkpoint inicial para ajustes sobre colecciones específicas con pocas líneas anotadas.
- Integración en herramientas de búsqueda documental: las transcripciones pueden alimentar índices de texto completo sobre fondos históricos digitalizados, haciendo buscables colecciones hasta ahora solo consultables en papel.
- Prototipado en entornos con recursos limitados: su tamaño (0,4 GB) permite experimentar en GPU de consumo para validar el enfoque antes de escalar a datasets mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar comparables en la informacion disponible. El autor reporta únicamente métricas en el split de desarrollo:

| Metrica | Valor |
|---|---|
| Dev pages | 3 páginas (108 líneas), contraste estirado, decodificación greedy |
| CER | 0.2071 |
| WER | 0.6187 |

## Requisitos de hardware

- VRAM estimada: con 88,5 M de parámetros en FP32 se necesitan aproximadamente 0,4 GB solo de pesos; en FP16 alrededor de 0,2 GB, más activaciones y memoria de entrada (imágenes de línea). Un perfil estimado de 1-2 GB es razonable, aunque el autor no lo documenta.
- GPU recomendadas: cualquier GPU con >=2 GB de VRAM debería ser suficiente; no hay mediciones publicadas en A100, H100 o RTX 4090.
- Compatibilidad con GPU de consumo: sí, cabe en GPUs de gama media y en tarjetas integradas con memoria compartida si se ejecuta en CPU.
- Opciones de despliegue: al ser un modelo ViT+CTC con pesos safetensors, puede servir con PyTorch/Transformers o exportarse a ONNX; no se documenta soporte de vLLM, llama.cpp ni Ollama (no son aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han encontrado en la información proporcionada modelos comparables con métricas equivalentes sobre el corpus Pinkas.

## Limitaciones y advertencias

- Rendimiento limitado: CER 0.2071 y WER 0.6187 en dev indican una tasa de error alta para uso productivo sin revisión humana.
- Entrenamiento con muy pocos datos: solo 83 líneas reales de 3 páginas de adaptación más el preentrenamiento en `exp46-vit-pre-k3p-k3p`; riesgo elevado de sobreajuste.
- Sesgos de dominio: el modelo está especializado en el corpus Pinkas; su comportamiento en otros manuscritos, escrituras o idiomas no está documentado.
- Riesgo de alucinación: al ser un modelo CTC no autoregresivo, no genera texto libre, pero puede producir transcripciones incorrectas en caracteres ambiguos o líneas mal segmentadas.
- Idioma no especificado: la card no declara los idiomas soportados; el corpus Pinkas es histórico y multilingüe (hebreo, judeo-español, etc.), pero el modelo no lo explicita.
- Licencia MIT: permite uso comercial sin restricciones, pero el corpus fuente (Pinkas Dataset) está bajo CC-BY-4.0, lo que exige atribución si se redistribuyen datos derivados.
- Limitaciones de contexto: no aplica en el sentido de LLM, pero el modelo procesa una línea por imagen; no está documentado el manejo de líneas muy largas o páginas completas.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp46-vit-pinkas-ft-ll-k3p-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp46-vit-pre-k3p-k3p
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0)
