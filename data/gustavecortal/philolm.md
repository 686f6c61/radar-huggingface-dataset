# gustavecortal/PhiloLM

## Resumen

PhiloLM es un modelo de lenguaje de 112,7 millones de parámetros entrenado desde cero por Gustave Cortal sobre datos abiertos de filosofía (el corpus PhiloText). Se trata de un modelo base, sin ajuste por instrucciones, concebido como experimento de investigación sobre modelos pequeños especializados en un dominio concreto, no como un asistente conversacional generalista.

La arquitectura es un transformer decoder-only con una innovación destacable: incorpora embeddings de bigramas que se suman a las primeras 128 dimensiones del flujo residual, combinando información local de pares de tokens con el procesamiento contextual habitual. El modelo alterna bloques de atención local (ventana de 256 tokens) con bloques de atención global, y emplea normalización QK, RoPE parcial y una red feed-forward SwiGLU.

Su relevancia radica en dos factores: por un lado, demuestra que es posible entrenar un modelo de dominio específico con recursos mínimos (15,2 horas en una única GPU Intel Arc A770 de 16 GB); por otro, distribuye una versión en WebAssembly de 8 bits que permite ejecutar inferencia directamente en el navegador, un caso poco habitual en modelos publicados en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atención local/global alternada y embeddings de bigramas |
| Parametros totales | 112.752.208 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de entrenamiento de 1.024 a 2.048 tokens; atención local de 256 tokens |
| Tipos de cuantizacion | 8 bits (motor WebAssembly propio); pesos safetensors en precisión original |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors; núcleo WebAssembly (core.wasm + core.bin) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 112M parámetros organizado en cuatro grupos de cuatro bloques. Cada grupo contiene tres bloques de atención local con ventana de 256 tokens y un bloque de atención global con 9 cabezas de consulta y 3 cabezas clave-valor (GQA). Cada bloque aplica normalización QK, RoPE parcial, RMSNorm y una red feed-forward SwiGLU con conexiones residuales. La peculiaridad principal es la inyección de un vector de embedding de bigramas, escalado por un factor aprendido, sobre las primeras 128 de las 576 dimensiones del flujo residual.

El entrenamiento procesó 1.450 millones de tokens mediante cuatro pasadas ponderadas por fuente sobre los 450,8 millones de tokens de entrenamiento de PhiloText. Se usó atención con enmascaramiento por documento, ventanas crecientes de 1.024 a 2.048 tokens, el optimizador Muon para las matrices de pesos ocultas y AdamW para el resto de parámetros. La pasada final prioriza fuentes de referencia y textos primarios seleccionados. Los pesos publicados combinan los pesos finales con una media móvil exponencial de la fase tardía del entrenamiento. El cómputo total fue de 15,2 horas en una Intel Arc A770 de 16 GB.

## Capacidades

- Generación de texto en inglés con estilo expositivo y filosófico, incluyendo continuaciones de ensayos y definiciones de conceptos.
- Continuación de prompts sobre historia de la filosofía, corrientes (kantismo, empirismo, fenomenología) y autores concretos.
- Producción de texto académico aproximado: párrafos argumentativos, definiciones y resúmenes conceptuales.
- Inferencia en navegador mediante un motor WebAssembly de 8 bits incluido en el repositorio.
- Ejecución en CPU con un script específico (`generate_fast.py`) que resulta aproximadamente tres veces más rápido que PyTorch.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento explícito.
- No está ajustado por instrucciones: no sigue órdenes ni mantiene diálogos multi-turno de forma fiable.

## Casos de uso

- Exploración de corpus filosófico: dado un concepto o autor, el modelo genera continuaciones que sirven como punto de partida para localizar pasajes relevantes en las fuentes originales, siempre con verificación posterior.
- Demostración educativa de entrenamiento de modelos pequeños: el repositorio documenta arquitectura, optimizadores y presupuesto de cómputo, lo que permite reproducir el pipeline en hardware de consumo.
- Inferencia en el navegador sin servidor: el motor WebAssembly de 8 bits permite desplegar una demo interactiva de generación de texto estática, sin backend ni costes de GPU.
- Prototipado de asistentes de estudio de filosofía: como base para un ajuste fino posterior (SFT/DPO) sobre preguntas y respuestas del dominio, partiendo de un modelo que ya ha visto vocabulario y estilo filosóficos.
- Generación de borradores de ensayo: útil para producir párrafos iniciales sobre temas clásicos que el usuario reescribirá y verificará con fuentes primarias.
- Investigación sobre embeddings de bigramas: la arquitectura permite estudiar el efecto de la información local de pares de tokens en modelos pequeños, comparándola con arquitecturas convencionales del mismo tamaño.
- Experimentos de eficiencia en hardware no NVIDIA: el entrenamiento en una Intel Arc A770 y la inferencia en CPU/navegador lo convierten en banco de pruebas para pipelines sin GPUs de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,45 GB de pesos (112,7M parámetros × 4 bytes), más overhead de activaciones y caché KV; por debajo de 1 GB en la práctica.
- VRAM estimada en 8 bits: alrededor de 0,12 GB de pesos; el motor WebAssembly cabe holgadamente en cualquier equipo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria es suficiente; el autor entrenó el modelo en una Intel Arc A770 de 16 GB, pero la inferencia no requiere esa capacidad.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4060, RTX 4090) e incluso en iGPU y CPU.
- Opciones de despliegue: transformers con `trust_remote_code=True`, script `generate_fast.py` con wasmtime para CPU, y el motor WebAssembly para navegador. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma numérica; el autor indica que el motor WebAssembly de 8 bits es aproximadamente tres veces más rápido que PyTorch en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhiloLM | 112,7M | 2.048 tokens (entrenamiento) | Filosofía (inglés) | Apache-2.0 | Hugging Face + demo web |
| GPT-2 small | 124M | 1.024 tokens | Generalista (inglés) | MIT | Hugging Face |
| Pythia-160M | 160M | 2.048 tokens | Generalista (inglés) | Apache-2.0 | Hugging Face |
| TinyLlama-1.1B | 1,1B | 2.048 tokens | Generalista | Apache-2.0 | Hugging Face |

La comparación se limita a parámetros, contexto y licencia: no hay datos de benchmarks publicados para PhiloLM que permitan contrastar rendimiento con estas alternativas. Frente a GPT-2 small y Pythia-160M, PhiloLM es más pequeño y está especializado en un dominio, lo que reduce su cobertura general pero concentra el entrenamiento en vocabulario y estilo filosóficos. TinyLlama-1.1B es un orden de magnitud mayor y no es directamente comparable en coste de entrenamiento ni de inferencia.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no sigue órdenes, puede repetirse y perder coherencia argumentativa en generaciones largas.
- Riesgo alto de alucinación en citas y atribuciones: el autor advierte explícitamente de que puede inventar referencias y atribuciones, por lo que cualquier uso factual requiere verificación con las fuentes originales.
- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- Ventana de contexto efectiva limitada: entrenado con ventanas de 1.024 a 2.048 tokens y atención local de 256 tokens, no es adecuado para documentos largos.
- Entrenado sobre un corpus de dominio estrecho (450,8M tokens de filosofía); su conocimiento general fuera del dominio es muy limitado.
- Licencia Apache-2.0 para pesos y código de inferencia, lo que permite uso comercial, pero el modelo no está validado para producción en tareas sensibles.
- La demo web y el motor WebAssembly dependen de código personalizado (`trust_remote_code=True`), lo que exige revisar el código antes de ejecutarlo en entornos de producción.
- No se han publicado evaluaciones de sesgo; al entrenarse sobre textos filosóficos históricos, es esperable que reproduzca sesgos presentes en esas fuentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gustavecortal/PhiloLM
- Dataset PhiloText: https://huggingface.co/datasets/gustavecortal/PhiloText
- Demo web en navegador: https://gustavecortal.com/philosophy-lm/
- Cita del autor (BibTeX en la model card): Cortal, Gustave (2026), "PhiloLM: a small language model trained on philosophy"
