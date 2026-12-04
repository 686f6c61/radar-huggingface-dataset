# anugrah55/spatialgym-qwen3.5-4b-grpo-v4

## Resumen
spatialgym-qwen3.5-4b-grpo-v4 es un ajuste fino del modelo Qwen3.5-4B de Alibaba Qwen, publicado por el usuario anugrah55 bajo el marco del proyecto SpatialGym. El modelo se ha entrenado mediante GRPO (Group Relative Policy Optimization), la técnica de aprendizaje por refuerzo introducida en DeepSeekMath, utilizando la librería TRL de Hugging Face. El resultado es un modelo de aproximadamente 4.000 millones de parámetros orientado a tareas de razonamiento, presumiblemente en el ámbito espacial o de resolución de problemas estructurados, aunque la model card no detalla la composición del dataset de entrenamiento.

La relevancia de esta ficha es doble: por un lado, muestra el flujo estándar de ajuste fino con GRPO sobre un modelo base reciente; por otro, su licencia restrictiva (todos los derechos reservados) limita seriamente su uso en producción, lo que conviene evaluar antes de adoptarlo. El repositorio ocupa 0,7 GB, lo que sugiere pesos en safetensors posiblemente en precisión reducida o con el adaptador fusionado.

Dado que la información publicada es muy escasa (sin pipeline declarado, sin idiomas especificados y sin benchmarks), esta ficha marca explícitamente como "no disponible" todos los datos que el autor no ha hecho públicos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-4B); detalles no disponibles |
| Parámetros totales | ~4.000 millones (según el nombre del modelo; cifra exacta no disponible) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, sin confirmar) |
| Tipos de cuantización | no disponible (el repo contiene safetensors; no se publican versiones GGUF ni AWQ) |
| Idiomas soportados | no disponible |
| Licencia | all-rights-reserved (todos los derechos reservados); modelo base Qwen3.5-4B: Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento
El modelo parte de Qwen3.5-4B, un transformer decoder-only de la familia Qwen3.5, y se ajusta mediante GRPO con TRL 1.19.0, Transformers 5.22.2, PyTorch 2.14.0, Datasets 5.2.0 y Tokenizers 0.23.3. GRPO es una variante de aprendizaje por refuerzo sin modelo crítico (critic-free) que estima la ventaja relativa de un grupo de respuestas muestreadas para la misma pregunta, reduciendo el coste de memoria frente a PPO clásico. Es la técnica empleada en DeepSeekMath para reforzar razonamiento matemático.

La model card no especifica el número de tokens de entrenamiento, la composición del dataset (aunque el nombre "spatialgym" sugiere tareas de razonamiento espacial o entornos tipo gym), ni si hubo etapas previas de SFT o DPO. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal. Toda esta información debe considerarse no disponible.

## Capacidades
- Generación de texto y razonamiento multi-paso, potenciado por el ajuste con GRPO orientado a recompensas verificables.
- Razonamiento espacial o de resolución de problemas estructurados (inferido del nombre del proyecto; no confirmado en la model card).
- Soporte de conversación multi-turno mediante el pipeline de transformers con formato de mensajes (role/content).
- Tool calling / function calling: no disponible (no se documenta).
- Capacidades de agente: no disponible (no se documenta).
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso
- Evaluación de técnicas GRPO: el modelo sirve como referencia práctica para reproducir un pipeline de RL con TRL sobre un base de 4B, comparando recompensas y curvas de entrenamiento.
- Investigación en razonamiento espacial: si el dataset SpatialGym aborda tareas de navegación o geometría, el modelo puede emplearse como baseline en experimentos académicos de razonamiento estructurado.
- Prototipado de asistentes conversacionales: gracias a su tamaño de 4B y a los 0,7 GB del repo, puede desplegarse en una GPU de consumo para pruebas de diálogo multi-turno.
- Generación de explicaciones paso a paso: el ajuste con GRPO tiende a producir cadenas de razonamiento más explícitas, útil para tareas educativas o de depuración de razonamiento.
- Fine-tuning posterior: al estar en safetensors y cargarse con transformers, puede servir como punto de partida para nuevos ajustes con LoRA o QLoRA en dominios específicos.
- Benchmarking interno: útil para comparar el efecto de GRPO frente al Qwen3.5-4B original en tareas de razonamiento, siempre que se respete la licencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en fp16/bf16: en torno a 8-9 GB para los pesos (~4B parámetros × 2 bytes) más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: ~4-5 GB; en 4 bits: ~2,5-3 GB (requiere cuantizar manualmente, ya que no se publican versiones GGUF).
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento o lotes grandes; RTX 4090, RTX 3090 o L40S para inferencia en fp16.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con holgura en fp16, y en GPUs de 8-12 GB si se cuantiza a 4 u 8 bits.
- Opciones de despliegue: transformers (pipeline nativo), vLLM y TGI para servir en fp16; llama.cpp/Ollama solo si se generan pesos GGUF a partir del safetensors.
- Latencia y throughput: no disponibles (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| spatialgym-qwen3.5-4b-grpo-v4 | ~4B | no disponible | all-rights-reserved | Hugging Face (repo del autor) |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | Apache-2.0 | Hugging Face oficial |
| DeepSeekMath-7B (referencia GRPO) | ~7B | no disponible | licencia propia | Hugging Face |
| Qwen2.5-Math-7B | ~7B | 4K-32K según variante | Apache-2.0 | Hugging Face |

La comparación con alternativas es limitada porque no se publican métricas del modelo ajustado. Frente al base Qwen3.5-4B, la diferencia clave es la licencia (Apache-2.0 frente a todos los derechos reservados) y el ajuste GRPO, cuyo efecto cuantitativo no está documentado.

## Limitaciones y advertencias
- Licencia all-rights-reserved: no se permite copiar, reutilizar, redistribuir ni entrenar sobre los pesos sin permiso escrito del autor, lo que invalida prácticamente cualquier uso comercial o de producción.
- Ausencia total de benchmarks: no hay evidencia pública de mejora sobre el modelo base.
- Sesgos conocidos: no documentados; al heredar el base Qwen3.5-4B, arrastra los sesgos de su dataset original, sin que el autor los analice.
- Riesgo de alucinación: no evaluado; el ajuste con RL sobre recompensas puede incrementar la confianza en respuestas incorrectas si la función de recompensa es imperfecta.
- Idiomas y contexto: no especificados, por lo que no se puede garantizar soporte multilingüe ni una ventana de contexto concreta.
- Sin información sobre el dataset de entrenamiento: imposible auditar la calidad o la procedencia de los datos.
- Repositorio con 0 descargas y 0 likes: modelo prácticamente sin validación por parte de la comunidad.
- Fecha de creación futura (2026-12-02) en los metadatos: conviene verificar la integridad y procedencia del repositorio antes de usarlo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/anugrah55/spatialgym-qwen3.5-4b-grpo-v4
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper de GRPO (DeepSeekMath): https://huggingface.co/papers/2402.03300
- Repositorio TRL: https://github.com/huggingface/trl
- Licencia del modelo: https://github.com/anugrah55/spatialgym/blob/main/LICENSE
- Repositorio SpatialGym: https://github.com/anugrah55/spatialgym
