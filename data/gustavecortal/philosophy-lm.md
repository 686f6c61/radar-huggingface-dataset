# gustavecortal/philosophy-lm

## Resumen

PhiloLM es un modelo de lenguaje de 112,7 millones de parámetros entrenado desde cero por Gustave Cortal sobre un corpus abierto de filosofía (PhiloText). No es un ajuste fino de un modelo existente: la arquitectura, el tokenizador y los pesos se han construido íntegramente para esta tarea, con el objetivo de ofrecer un modelo pequeño, especializado y desplegable en hardware modesto (incluso en el navegador) para generación de texto filosófico en inglés.

El modelo emplea una arquitectura transformer decoder-only con atención local y global intercalada, embeddings de bigramas inyectados en el flujo residual y atención con RoPE parcial y QK norm. Se entrenó con 1.450 millones de tokens procesados (cuatro pasadas ponderadas sobre 450,8 millones de tokens únicos) en solo 15,2 horas sobre una única GPU Intel Arc A770 de 16 GB, lo que lo convierte en un caso interesante de entrenamiento eficiente en hardware de consumo.

Su relevancia actual radica en tres factores: es un ejemplo reproducible de entrenamiento from scratch con presupuesto reducido, incluye un motor de inferencia en WebAssembly de 8 bits que corre en el navegador a unas tres veces la velocidad de PyTorch en CPU, y su licencia Apache-2.0 permite uso comercial sin restricciones. Es un modelo base, sin instruction tuning, orientado a continuación de texto y experimentación más que a producción conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atención local (ventana de 256 tokens) y global intercaladas, embeddings de bigramas, QK norm, RoPE parcial, SwiGLU |
| Parametros totales | 112.752.208 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (ventanas de entrenamiento crecientes de 1.024 a 2.048) |
| Tipos de cuantizacion | 8 bits (motor WebAssembly incluido); no se documentan otras cuantizaciones |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); core.wasm y core.bin para el motor WebAssembly |

## Arquitectura y entrenamiento

PhiloLM es un transformer decoder-only de 112M parámetros con una disposición particular: cuatro grupos de cuatro bloques, donde cada grupo contiene tres bloques de atención local con ventana de 256 tokens y un bloque de atención global (9 cabezas de query y 3 de key-value). Los IDs de token pasan por un embedding de token y un embedding de bigramas; el vector de bigramas, multiplicado por una escala aprendida, se suma a las primeras 128 de las 576 dimensiones del flujo residual. Cada bloque usa RMSNorm, atención causal con QK norm y RoPE parcial, seguida de RMSNorm y una red feed-forward SwiGLU, ambas con conexiones residuales. La cabeza LM está atada al embedding de token.

El entrenamiento procesó 1.450 millones de tokens en cuatro pasadas ponderadas por fuente sobre los 450,8 millones de tokens de entrenamiento de PhiloText. Se usó atención con máscara a nivel de documento, ventanas que crecen de 1.024 a 2.048 tokens, el optimizador Muon para las matrices de pesos ocultas y AdamW para el resto de parámetros. La pasada final enfatiza fuentes de referencia y textos primarios seleccionados, y la release mezcla los pesos finales con una media móvil exponencial de la fase tardía del entrenamiento. El coste total fue de 15,2 horas en una Intel Arc A770 de 16 GB.

## Capacidades

- Generación de texto en inglés con estilo y vocabulario filosófico: continuación de ensayos, definiciones de conceptos y exposición de posiciones de autores.
- Continuación de texto a partir de un prompt corto, con coherencia local razonable en fragmentos de uno o varios párrafos.
- Reproducción de terminología y marcos conceptuales de la filosofía occidental (Kant, Hume, Husserl, ética, justicia, identidad personal, causalidad).
- Inferencia en navegador mediante motor WebAssembly de 8 bits, sin necesidad de GPU ni servidor.
- Ejecución en CPU con PyTorch estándar y con el script `generate_fast.py` incluido.
- No dispone de tool calling ni function calling.
- No dispone de modo de razonamiento explícito ni etiquetas think.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de visión, audio ni multimodalidad.
- Multilingüismo limitado al inglés; no se documenta soporte de otros idiomas.

## Casos de uso

- Generación de borradores filosóficos: dado un concepto o una tesis, el modelo produce un párrafo de exposición inicial que sirve como punto de partida para un ensayo, aprovechando su vocabulario especializado y su familiaridad con autores y corrientes.
- Herramienta educativa interactiva: integrado en una página web mediante el motor WebAssembly, permite a estudiantes explorar continuaciones de definiciones filosóficas sin instalar nada ni depender de una API externa.
- Prototipado de aplicaciones de escritura: al ser un modelo de 112M parámetros con licencia Apache-2.0, sirve para validar pipelines de generación de texto en local antes de escalar a modelos mayores.
- Investigación en entrenamiento eficiente: su receta (Muon, embeddings de bigramas, atención local/global, 15 horas en una GPU de consumo) es replicable y útil como referencia para estudiar arquitecturas pequeñas.
- Generación de datos sintéticos de dominio: puede producir textos filosóficos de estilo consistente para aumentar corpus de entrenamiento o para tareas de clasificación y recuperación en ese dominio.
- Demostraciones y workshops: su despliegue en navegador y su bajo coste de inferencia lo hacen adecuado para talleres donde se explica el funcionamiento interno de un LLM sin infraestructura cloud.
- Pruebas de robustez y evaluación de sesgos en dominios especializados: al ser un modelo base pequeño y abierto, facilita experimentos controlados sobre atribuciones y citas inventadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 0,45 GB solo para pesos (112,7M parámetros × 4 bytes), más overhead de activaciones y caché KV; en la práctica cabe holgadamente en cualquier GPU consumer.
- VRAM estimada en fp16/bf16: aproximadamente 0,23 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizó en una Intel Arc A770 de 16 GB, lo que indica que la inferencia es viable en GPUs de gama baja.
- Cabe en GPU consumer: sí, en cualquier RTX 20/30/40, GTX 16xx, AMD RX 6000/7000 e Intel Arc.
- Despliegue: PyTorch con `transformers` (requiere `trust_remote_code=True`), motor WebAssembly de 8 bits vía `wasmtime` y `numpy`, y ejecución en CPU con el script `generate_fast.py`.
- Latencia y throughput: no se publican cifras absolutas; la model card indica que el motor WebAssembly de 8 bits es aproximadamente tres veces más rápido que PyTorch en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| PhiloLM | 112,7M | 2.048 | Apache-2.0 | Filosofía, from scratch, inferencia en navegador | Hugging Face + demo web |
| GPT-2 small | 124M | 1.024 | MIT | Texto general en inglés | Hugging Face |
| Pythia-160M | 160M | 2.048 | Apache-2.0 | Texto general, investigación de interpretabilidad | Hugging Face |
| TinyLlama-1.1B | 1.100M | 2.048 | Apache-2.0 | Texto general, instruction tuning disponible | Hugging Face |

La comparación con GPT-2 small y Pythia-160M es la más directa por orden de magnitud de parámetros y contexto. PhiloLM se diferencia por su especialización temática, su receta de entrenamiento poco convencional (embeddings de bigramas, Muon) y su motor de inferencia en navegador. Frente a TinyLlama-1.1B, PhiloLM es diez veces más pequeño y no tiene ajuste por instrucciones, por lo que su uso previsto es distinto. No se dispone de datos de benchmarks que permitan comparar rendimiento de forma cuantitativa.

## Limitaciones y advertencias

- Es un modelo base sin instruction tuning: no sigue instrucciones de forma fiable y está pensado para continuación de texto.
- Puede repetirse, perder coherencia argumentativa e inventar citas o atribuciones; para uso factual hay que verificar contra las fuentes originales.
- Entrenado únicamente en inglés; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Contexto limitado a 2.048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Al entrenarse sobre un corpus filosófico, su vocabulario y estilo están sesgados hacia ese dominio y hacia la filosofía occidental; puede reproducir sesgos presentes en las fuentes.
- Riesgo de alucinación elevado en preguntas factuales, especialmente en atribuciones de ideas a autores.
- Licencia Apache-2.0 permite uso comercial, pero el modelo no incluye garantías ni soporte; el autor no documenta evaluaciones de seguridad.
- Requiere `trust_remote_code=True` para cargarse con `transformers`, lo que implica ejecutar código personalizado del repositorio.
- No apto para producción conversacional sin un ajuste posterior o un sistema de verificación de hechos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gustavecortal/philosophy-lm
- Dataset PhiloText: https://huggingface.co/datasets/gustavecortal/PhiloText
- Demo web en navegador: https://gustavecortal.com/philosophy-lm/
- Repositorio de pesos y scripts: https://huggingface.co/gustavecortal/philosophy-lm/tree/main
- Cita del autor: Cortal, Gustave (2026), "PhiloLM: a small language model trained on philosophy"
