# bwinborne/varmint

## Resumen

Varmint v1 es un modelo de lenguaje experimental de 465.643 parámetros desarrollado por el usuario bwinborne y publicado bajo licencia MIT. Su rasgo distintivo es que prescinde por completo de la atención: no hay proyecciones QKV, ni softmax attention, ni codificaciones posicionales. En su lugar, el mezclador de secuencia es un banco de 64 osciladores de Kuramoto acoplados, donde cada token inyecta una firma aprendida en el estado de fase del resonador y el contexto se transporta mediante la propia dinámica del sistema.

La arquitectura intercala el mezclador con una pila FFN residual pre-norm y un bucle de realimentación normalizado con RMSNorm, de modo que el modelo funciona como un sistema dinámico recurrente en lugar de un clasificador por token. Se entrenó desde cero sobre un subconjunto de TinyStories (4.951.614 caracteres) con un vocabulario reducido a 1.001 tokens, en aproximadamente 78 minutos sobre una única RTX 4090.

Su relevancia es fundamentalmente investigadora: explora si la memoria por atractores de un sistema de osciladores acoplados puede sustituir a la atención en modelado de lenguaje. El núcleo resonador se validó previamente manteniendo una entidad plantada con retardos de hasta 320 pasos con 100% de precisión, lo que sugiere memoria de largo horizonte sin techo observado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Kuramoto state-space LM (intercalada: mix → FFN → mix → FFN, con realimentación) |
| Parámetros totales | 465.643 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventanas de entrenamiento de 64 tokens; estado de fase recurrente por episodio |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (entrenado sobre TinyStories en inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) |
| Vocabulario | 1.001 tokens (top-1.000 BPE + UNK) |
| Osciladores | 64 acoplados (banco de frecuencias log-espaciadas, 0,02 → 1,5 rad/paso) |
| Dimensión FFN | d_ff = 512, GELU, dos bloques residuales |
| Entrenamiento desde cero | Sí (sin modelo base) |

## Arquitectura y entrenamiento

La arquitectura es un modelo de lenguaje state-space sin atención basado en un banco de 64 osciladores de Kuramoto acoplados mediante un término de campo medio sin(θ_j − θ_i). En cada paso temporal se aplican cuatro operaciones: MIX, que actualiza la fase θ ← (θ + kick + ω + K·couple(θ)) mod 2π, donde el kick combina la firma del token actual y la realimentación del paso anterior; TRANSFORM, que proyecta la fase a φ = [cos θ, sin θ] y la pasa por dos bloques FFN residuales pre-normalizados; FEEDBACK, que reinyecta s · RMSNorm(W_fb·h) con escala aprendida s (inicializada en 0,5); y READOUT, que aplica un LayerNorm final antes de la cabeza de logits. No existe codificación posicional explícita: el orden se captura por la aplicación secuencial de kicks y por la acumulación de fase ω·t, que actúa como reloj multi-escala.

El entrenamiento se realizó sobre un subconjunto de TinyStories (Eldan & Li, 2023) de 4.951.614 caracteres, tokenizado con un BPE propio de 16.004 tokens y reducido a los 1.000 tokens más frecuentes más UNK (el 9,07% de los tokens del corpus caen en UNK). Se usaron ventanas de 64 tokens con objetivo de siguiente token en cada posición, partición 95/5 por posición de flujo (17.657 chunks de entrenamiento), 20.000 pasos, batch 32, Adam con lr 3e-3 → 3e-5 coseno, grad clip 1,0 y semilla 0. La parte crítica fue estabilizar la recurrencia de realimentación: se pasó de realimentación sin acotar (NaN por ∞ mod 2π) a acotado con tanh (saturación y gradientes a 10¹⁴), luego a reinyección normalizada con RMSNorm (magnitud fijada sin saturación) y finalmente a un LayerNorm de flujo antes de la cabeza, lo que produjo un descenso monótono con gradientes en O(10⁰) durante los 19.500 pasos restantes.

## Capacidades

- Generación de texto autoregresiva sobre vocabulario reducido de 1.001 tokens, orientada a historias cortas sintéticas del estilo TinyStories.
- Modelado de secuencias sin atención ni codificación posicional, con memoria de estado recurrente por episodio inicializada en reposo (θ = 0).
- Memoria de atractores de largo horizonte demostrada en el núcleo resonador (retención de entidad plantada hasta 320 pasos con 100% de precisión en la validación previa).
- Reloj multi-escala implícito mediante el banco de frecuencias log-espaciadas.
- No dispone de soporte de tool calling, function calling, agentes, razonamiento multi-paso explícito, visión, audio ni modo de pensamiento.
- Capacidades multilingües: no disponibles; el entrenamiento es exclusivamente en inglés.
- Generación con decodificación por muestreo (se reportan ejemplos a temperatura 1,0 con distinct-token ratio de 0,64 a 0,72).

## Casos de uso

- Investigación en arquitecturas sin atención: sirve como banco de pruebas reproducible (entrenamiento completo en 78 minutos en una RTX 4090) para estudiar si los osciladores de Kuramoto acoplados pueden sustituir a la atención en tareas de modelado de lenguaje.
- Estudio de estabilidad de sistemas dinámicos recurrentes: el modelo documenta cuatro regímenes de realimentación (sin acotar, tanh, RMSNorm, LayerNorm final) y sus patologías, útil para investigar técnicas de estabilización de recurrencias en redes neuronales.
- Experimentos de memoria por atractores: el núcleo resonador mantiene entidades plantadas hasta 320 pasos, lo que permite diseñar experimentos de retención de información a largo plazo en secuencias.
- Benchmark de referencia para modelos de juguete: con 465.643 parámetros y una ventana de 64 tokens, es adecuado como línea base de bajo coste en estudios comparativos de mezcladores de secuencia (atención frente a SSM frente a osciladores).
- Docencia y divulgación: su tamaño reducido y su entrenamiento rápido permiten ilustrar conceptos de state-space models, sistemas dinámicos y tokenización con vocabulario reducido en cursos de aprendizaje profundo.
- Exploración de tokenización con vocabulario mínimo: el compromiso entre 1.001 tokens y un 9,07% de UNK es un caso de estudio concreto sobre el impacto de la capacidad del vocabulario en modelos pequeños.

## Benchmarks y rendimiento

| Métrica | Varmint v1 | Línea base resonador feed-forward |
|---|---|---|
| Entropía cruzada de validación | 2,545 | 2,940 |
| Precisión top-1 de validación | 41,56% | 35,24% |
| Parámetros | 465.643 | 354.347 |

Puntos de referencia indicados en la model card: distribución uniforme sobre el vocabulario reducido = ln(1001) ≈ 6,91 nats; oráculo de predecir el token más común = 0,09%. La línea base es el mismo núcleo resonador sin pila FFN ni bucle de realimentación (lectura feed-forward), entrenado con protocolo idéntico; la arquitectura intercalada supera a la línea base en todas las métricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 465.643 parámetros en precisión completa (FP32) los pesos ocupan aproximadamente 1,9 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: el entrenamiento completo se realizó en una única RTX 4090 (PyTorch 2.14, CUDA 13.0, ~78 minutos); para inferencia basta cualquier GPU con unos pocos MB de VRAM libre.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: el modelo se distribuye en formato safetensors para PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no disponibles).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Varmint v1 | 465.643 | Ventanas de 64 tokens | Kuramoto state-space sin atención | MIT | Hugging Face (bwinborne/varmint) |
| Línea base resonador feed-forward | 354.347 | Ventanas de 64 tokens | Resonador sin FFN ni realimentación | MIT (mismo repositorio) | Incluida en la model card |
| Mamba (referencia citada, arXiv:2312.00752) | no disponible en la información | no disponible | State-space selectivo | no disponible | no disponible |
| Transformer estándar (referencia citada, arXiv:1706.03762) | no disponible en la información | no disponible | Atención con softmax | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con modelos externos en la información proporcionada; la única comparación cuantitativa publicada es frente a la línea base feed-forward del propio autor.

## Limitaciones y advertencias

- Vocabulario extremadamente reducido (1.001 tokens): el 9,07% de los tokens del corpus de entrenamiento caen en UNK, lo que degrada la fidelidad léxica de las generaciones.
- Contexto limitado a ventanas de 64 tokens durante el entrenamiento; no se documenta generalización a secuencias más largas en tareas de lenguaje.
- Entrenado exclusivamente sobre TinyStories (inglés, historias infantiles sintéticas); no hay evidencia de capacidades multilingües ni de dominio general.
- No dispone de tool calling, agentes, razonamiento explícito, visión ni audio; no es apto para aplicaciones de producción que requieran esas capacidades.
- Riesgo de alucinación y de generación incoherente fuera del dominio TinyStories; los propios ejemplos muestran marcas UNK (`·`) frecuentes en la salida.
- La ausencia de codificación posicional explícita deja abierta la pregunta de si la información de posición ayudaría; el propio autor lo señala como cuestión abierta.
- La recurrencia de realimentación es una fuente de inestabilidad documentada; cualquier modificación de la arquitectura o del régimen de entrenamiento debe vigilar la aparición de NaN y la saturación de gradientes.
- Licencia MIT: permite uso comercial, pero el modelo es de investigación y no se han publicado evaluaciones de seguridad, sesgos ni robustez.
- El repositorio presenta 0 descargas y 0 likes en el momento de la consulta; no hay comunidad ni soporte documentado.

## Enlaces

- Hugging Face: https://huggingface.co/bwinborne/varmint
- Licencia MIT: https://opensource.org/licenses/MIT
- TinyStories (Eldan & Li, 2023): https://arxiv.org/abs/2305.07759
- Pre-norm residual networks (Xiong et al., 2020): https://arxiv.org/abs/2002.04745
- Attention Is All You Need (Vaswani et al., 2017): https://arxiv.org/abs/1706.03762
- Mamba (Gu & Dao, 2023): https://arxiv.org/abs/2312.00752
- Referencia adicional citada en los tags (arXiv:2111.00396): https://arxiv.org/abs/2111.00396
- Referencia adicional citada en los tags (arXiv:2606.12059): https://arxiv.org/abs/2606.12059
