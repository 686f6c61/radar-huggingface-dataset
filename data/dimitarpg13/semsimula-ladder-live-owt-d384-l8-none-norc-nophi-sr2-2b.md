# dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-2b

## Resumen

SR2-NP-L8-2B es un modelo de lenguaje de investigación desarrollado por dimitarpg13 dentro de la familia "semsimula", un programa experimental que explora modelos de lenguaje conservativos basados en mecánica lagrangiana en lugar de la arquitectura transformer con atención. El modelo es la versión entrenada a 2.130 millones de tokens del modelo SR2-NP-L8, manteniendo idéntica arquitectura de ocho capas, anchura 384 y 76,6 millones de parámetros, pero con cuatro veces más tokens de entrenamiento y el mismo schedule de learning rate estirado.

La propuesta técnica es radical: sustituir la atención por un potencial escalar conservativo con integración exacta (BAOAB, "cfc"), geometría riemanniana con métricas de Jacobi y espacio de Fock, sin fuerza de pares y con canales de contexto compartidos entre profundidad. El modelo es, por tanto, un banco de pruebas de mecanismos de ablación (ladder study) pre-registrado, no un modelo orientado a producción.

Su relevancia es metodológica: a 2B tokens el modelo conservativo alcanza perplejidad 38,90 en OpenWebText, un 8,9% por debajo del GPT-2 emparejado en tokens y capas (42,69), invirtiendo el resultado a 0,53B tokens donde el orden era el contrario. El autor advierte que la paridad a igual número de parámetros aún no está decidida, porque el GPT-2 emparejado en parámetros (FF14) no tiene run a 2B tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no-transformer, sin atención; potencial escalar con integración exacta (BAOAB, esquema cfc), espacio de Fock, geometría riemanniana con métrica de Jacobi |
| Parametros totales | 76.594.057 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluación a bloque 512 en OpenWebText; el contexto de entrenamiento parece ser 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | no disponible (repo de 1,2 GB en PyTorch; pesos probablemente en formato PyTorch, no se especifica safetensors) |

## Arquitectura y entrenamiento

La arquitectura abandona el transformer y la atención. Se trata de un modelo conservativo basado en un potencial escalar anisotrópico gaussiano, integrado mediante el esquema BAOAB con formulación "cfc" (fully conservative). Los ocho niveles de profundidad comparten el potencial, los canales de contexto y los embeddings; las capas solo difieren en sus códigos de profundidad y compuertas de registro (register gates), que no tienen camino hacia los tokens con el canal inverso desactivado. El modelo no incluye fuerza de pares ("no-pair-force", NP), y emplea geometría riemanniana con geodésicas y métrica de Jacobi.

El entrenamiento usó el dataset OpenWebText (Skylion007/openwebtext), exactamente 2.129.920.000 tokens (130.000 pasos × 32 × 512), unas 28 tokens por parámetro frente a las ~63 del GPT-2 emparejado a 2B. El schedule de learning rate es el mismo que en el run de 0,53B tokens, estirado. No se menciona RLHF ni DPO. El autor documenta auditorías de fuga (SCAF) cada 5.000 pasos: 25 limpias de 26, con un veredicto LEAK en el paso 85.000 atribuido a redondeo bajo TF32 y descartado en reruns en CPU (float32 y float64); desde el paso 90.000 la auditoría corre sin TF32. Hubo un paso saltado (59.034) por gradiente no finito debido a un underflow en el readout de registro sin camino a los tokens; el readout se corrigió desde la sesión 4 sin alterar los logits.

## Capacidades

- Generación de texto autorregresiva en inglés, con pipeline `text-generation`.
- Modelo de investigación orientado a estudiar mecanismos conservativos; no se documentan capacidades de razonamiento, código o matemáticas.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés (único idioma declarado).
- Sin modo thinking, visión ni audio.
- Sin atención: no hay mecanismo de atención clásico que explotar para contexto largo.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como referencia reproducible para estudiar si un potencial conservativo con integración exacta puede competir con attention-free baselines en perplejidad, dado su diseño pre-registrado y sus auditorías de fuga documentadas.
- Estudios de ablación de mecanismos: al compartir potencial, canales de contexto y embeddings entre las ocho capas y diferir solo en códigos de profundidad y compuertas, permite aislar el efecto de la profundidad frente al número de parámetros en experimentos controlados.
- Reproducción de experimentos de scaling en tokens: el par SR2-NP-L8 a 0,53B y a 2B tokens, junto con los GPT-2 emparejados, ofrece una curva de perplejidad frente a tokens para comparar familias de modelos bajo el mismo schedule.
- Validación de esquemas de integración numérica: el uso de BAOAB y "cfc" con integrador exacto permite estudiar la estabilidad del entrenamiento y la sensibilidad a underflows en el readout de registro, documentados en la model card.
- Benchmarking de modelos no-transformer en OpenWebText: investigadores que necesiten una línea base conservativa con perplejidad 38,90 a bloque 512 pueden usar este checkpoint como referencia en sus propias evaluaciones.
- Docencia y divulgación sobre modelos energy-based: el modelo ilustra de forma concreta cómo se entrena un modelo de lenguaje sin atención con mecánica lagrangiana, útil en cursos avanzados de arquitecturas de IA.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`):

| Modelo | Tokens | Parámetros | PPL settled (OpenWebText, bloque 512) | Este modelo frente a él |
|---|---:|---:|---:|---:|
| SR2-NP-L8-2B (este modelo) | 2,13B | 76,6M | 38,90 | — |
| SR2-NP-L8 (mismo modelo a 0,53B) | 0,53B | 76,6M | 49,27 | −21,0% |
| SR2-2B (dos capas con fuerza de pares) | 2,13B | 76,6M | 48,58 | −19,9% |
| GPT-2 emparejado a 2B (G2B, ocho capas) | 2,13B | 33,7M | 42,69 | −8,9% |
| GPT-2 emparejado a 0,53B (W2) | 0,53B | 33,7M | 48,37 | −19,6% |
| FF14 (GPT-2 emparejado en parámetros) a 0,53B | 0,53B | 76,6M | 44,07 | −11,7% |

Detalle: PPL settled = media de las tres últimas evaluaciones (38,81; 39,36; 38,53); mejor 37,91 en el paso 126.500; final 38,53. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 76,6M parámetros, en fp32 ocuparía ~306 MB de pesos; en fp16 ~153 MB. El repo pesa 1,2 GB, probablemente por el estado del optimizador u otros artefactos.
- GPU recomendadas: el autor entrenó en A100 80 GB y una G4 de Colab; para inferencia, cualquier GPU consumer con suficiente memoria para el framework PyTorch debería bastar.
- Cabe en GPU consumer: sí, por tamaño de parámetros; la limitación real es la implementación del integrador y del potencial, no la memoria.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser un modelo no-transformer con `library_name: pytorch`, requiere código propio del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PPL (OpenWebText, bloque 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| SR2-NP-L8-2B | 76,6M | no disponible | 38,90 | CC-BY-4.0 | Hugging Face |
| GPT-2 emparejado a 2B (G2B) | 33,7M | no disponible | 42,69 | no disponible | Hugging Face (repo del autor) |
| SR2-2B (dos capas con fuerza de pares) | 76,6M | no disponible | 48,58 | no disponible | Hugging Face (repo del autor) |
| FF14 (GPT-2 emparejado en parámetros) | 76,6M | no disponible | 44,07 (a 0,53B) | no disponible | Hugging Face (repo del autor) |

No se dispone de comparación con modelos de propósito general de tamaño similar (por ejemplo, GPT-2 small estándar) en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para producción ni para uso comercial directo, pese a la licencia CC-BY-4.0.
- Solo inglés; sin capacidades multilingües.
- Sin benchmarks estándar publicados (MMLU, HumanEval, GSM8K); solo perplejidad en OpenWebText.
- La paridad a igual número de parámetros no está resuelta: FF14 (GPT-2 emparejado en parámetros) no tiene run a 2B tokens, por lo que la comparación a igual tamaño queda pendiente.
- Contexto de evaluación limitado a bloque 512; no se documenta ventana de contexto mayor.
- Riesgo de alucinación: no evaluado; al ser un modelo de 76,6M parámetros entrenado con 2,13B tokens, su calidad generativa es limitada.
- Sesgos: no documentados, pero el dataset OpenWebText hereda sesgos de contenido web en inglés.
- Un paso de entrenamiento saltado por gradiente no finito y un veredicto LEAK en auditoría (atribuido a redondeo TF32) documentados por el autor; las auditorías posteriores son limpias.
- Requiere implementación propia: no hay soporte en herramientas estándar de inferencia (vLLM, llama.cpp, Ollama, TGI).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-2b
- Modelo base a 0,53B tokens: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2
- SR2-2B (dos capas con fuerza de pares): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-2b
- GPT-2 emparejado a 2B: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-2b
- FF14 (GPT-2 emparejado en parámetros): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-ff14
- Colección 2B tokens: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-2b-training-tokens-6ad56f3d2a560dd121e59b60
- Colección Gen 3 (ladder 0,53B): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
