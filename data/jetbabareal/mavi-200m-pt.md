# jetbabareal/mavi-200m-pt

## Resumen

Mavi-200M-PT es un modelo de lenguaje de tipo decoder-only, denso y causal, con aproximadamente 197,4 millones de parámetros, desarrollado por el usuario jetbabareal y publicado en Hugging Face bajo licencia Apache 2.0. Está diseñado específicamente para turco y orientado a investigación ligera y despliegue a escala móvil, lo que lo sitúa en la categoría de modelos pequeños que priorizan la eficiencia de parámetros frente a la capacidad bruta. No es un modelo de chat ni está alineado con instrucciones: se distribuye como checkpoint base preentrenado para continuación de texto y ajuste fino posterior.

El repositorio incluye dos checkpoints: `stage1`, resultado de un preentrenamiento inicial sobre texto de rastreo web en turco filtrado, y `stage2`, que continúa el preentrenamiento sobre texto web y enciclopédico turco más limpio. La arquitectura emplea 24 capas, dimensión oculta de 768, atención con consultas agrupadas (GQA) con 12 cabezas de consulta y 4 de clave-valor, normalización RMSNorm con QK-Norm, codificación posicional RoPE híbrida y MLP SwiGLU. La longitud de contexto es de 1024 tokens.

Su relevancia actual reside en la escasez de modelos base pequeños y abiertos centrados en turco, un idioma con menor representación en los grandes corpus multilingües. Con 197 millones de parámetros y pesos en safetensors de aproximadamente 0,8 GB en total, es un candidato práctico para experimentación académica, destilación, ajuste fino con SFT y evaluación de técnicas de entrenamiento en un idioma de recursos medios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso, causal |
| Parametros totales | 197.435.136 (~197,4 M) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en precisión original; no se documentan variantes GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch), con modulo `modeling_mavi.py` y tokenizer BPE en JSON |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Transformer decoder-only densa con un diseño "profundo y estrecho": 24 capas con dimensión oculta de 768 y MLP SwiGLU con dimensión intermedia de 2432. La atención usa consultas agrupadas (GQA) con 12 cabezas de consulta y 4 de clave-valor, con `head_dim` de 64, lo que reduce el coste de memoria del KV cache respecto a atención multi-cabeza completa. Incorpora Pre-Norm con RMSNorm y QK-Norm (RMSNorm aplicado a las cabezas de consulta y clave), una codificación posicional RoPE híbrida con base 10.000 en las capas locales y base 1.000.000 cada cuarta capa y en la capa final, embeddings de entrada y salida compartidos (tied) y logit soft-capping con tope de 30,0. El tokenizer es un BPE a nivel de byte implementado en Rust, con vocabulario de 32.768 tokens, separación individual de dígitos e inclusión de tokens especiales de chat y razonamiento.

El entrenamiento se realizó en dos etapas. La etapa 1 consistió en preentrenamiento sobre texto de rastreo web turco filtrado. La etapa 2 continuó el preentrenamiento sobre texto web y enciclopédico turco curado. La model card no especifica el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste por instrucciones; tampoco documenta innovaciones como decodificación especulativa o atención lineal. El modelo se distribuye únicamente como base preentrenada para predicción del siguiente token.

## Capacidades

- Generación y continuación de texto en turco mediante predicción del siguiente token.
- Modelo base preentrenado: no está ajustado con instrucciones ni alineado para conversación zero-shot.
- Punto de partida para ajuste fino supervisado (SFT), destilación y alineación.
- Tokenizer con tokens especiales de chat y razonamiento incluidos, lo que facilita la adaptación posterior a formatos conversacionales.
- Capacidad multilingüe limitada al turco; no se documenta soporte de otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- No se documenta capacidad específica de código o matemáticas más allá de la que pueda emerger del preentrenamiento web.

## Casos de uso

- Investigación académica sobre modelos pequeños en turco: sirve como línea base reproducible para estudiar escalado, tokenización y técnicas de preentrenamiento en un idioma de recursos medios, con un coste computacional bajo.
- Ajuste fino supervisado (SFT) para asistentes turcos especializados: partiendo de `stage2`, se puede entrenar un modelo de chat o de dominio concreto (atención al cliente, soporte técnico) sin partir de cero.
- Destilación de modelos mayores: el tamaño de 197 M lo convierte en un estudiante adecuado para destilar capacidades de modelos turcos de mayor tamaño, con contexto de 1024 tokens suficiente para muchas tareas de generación corta.
- Experimentación en despliegue móvil y edge: con ~197 M de parámetros y pesos safetensors de tamaño reducido, es viable probar inferencia en dispositivos con recursos limitados, aunque no se publican cuantizaciones oficiales.
- Generación de texto y autocompletado en turco: continuación de frases, redacción asistida o generación de descripciones breves en aplicaciones donde el contexto no supere 1024 tokens.
- Evaluación comparativa de checkpoints: los dos stages permiten estudiar el efecto de la calidad del corpus (web filtrado frente a web más enciclopédico) sobre el rendimiento en tareas de lenguaje.
- Base para investigación en tokenización: el tokenizer BPE a nivel de byte con separación de dígitos permite analizar el impacto de decisiones de tokenización en turco, un idioma con morfología aglutinante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~197 M de parámetros, en precisión FP32 los pesos ocupan aproximadamente 0,8 GB; en FP16/BF16, unos 0,4 GB; en cuantización de 8 bits, ~0,2 GB, y en 4 bits, ~0,1 GB (estimaciones teóricas a partir del número de parámetros; no se publican cuantizaciones oficiales).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM puede ejecutar el modelo en FP16; una RTX 3060, RTX 4060 o superior es más que suficiente. Para entrenamiento de ajuste fino, se recomienda una RTX 4090, A100 o H100 según el tamaño de lote.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU para inferencia de baja latencia.
- Opciones de despliegue: al publicarse solo en PyTorch con un módulo propio (`modeling_mavi.py`), el despliegue estándar es mediante PyTorch y `huggingface_hub`. No se documenta soporte oficial para vLLM, llama.cpp, Ollama o TGI; sería necesario convertir los pesos a GGUF u otros formatos para esos entornos.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mavi-200M-PT | ~197,4 M | 1024 | Turco | Apache 2.0 | Hugging Face (PyTorch, safetensors) |
| Modelos base pequeños tipo GPT-2 small | ~124 M | 1024 | Inglés principalmente | MIT / modificada | Amplia, con múltiples formatos (GGUF, etc.) |
| Modelos turcos pequeños de la comunidad | no disponible | no disponible | Turco | variable | no disponible |

No se dispone de datos de benchmarks ni de modelos turcos comparables documentados en la información proporcionada, por lo que la comparación de rendimiento no está disponible. La comparación con GPT-2 small se incluye únicamente como referencia de categoría (modelo base denso de tamaño similar), no como evaluación de rendimiento.

## Limitaciones y advertencias

- Modelo base preentrenado: no está ajustado con instrucciones, por lo que no debe usarse como chatbot zero-shot sin un ajuste fino previo.
- Entrenado sobre texto de rastreo web: puede reproducir sesgos, toxicidad y desinformación presentes en el corpus, y presenta riesgo elevado de alucinación en tareas factuales.
- Contexto limitado a 1024 tokens, insuficiente para tareas que requieran documentos largos o conversaciones multi-turno extensas.
- Soporte exclusivo de turco; el rendimiento en otros idiomas no está documentado y probablemente sea deficiente.
- No se documentan evaluaciones de seguridad, sesgo ni robustez; el uso en producción requiere auditoría previa.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero el autor no ofrece garantías ni soporte.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- No se publican cuantizaciones oficiales ni integración con frameworks de inferencia optimizados, lo que añade trabajo de ingeniería para despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/jetbabareal/mavi-200m-pt
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
