# gavinlaw/gui-reskin-rl-binary-x85-s0

## Resumen

`gui-reskin-rl-binary-x85-s0` es un checkpoint de investigación publicado por el usuario gavinlaw, consistente en un ajuste fino (post-entrenamiento) de Qwen/Qwen3-VL-4B-Instruct mediante GRPO con recompensa binaria sobre tareas de entrenamiento de MobileGym. El objetivo del experimento es adaptar un agente visual de interfaz gráfica (GUI agent) a una variante de apariencia concreta denominada `scale85`, en la que el texto de la interfaz se renderiza al 85 % de su tamaño.

El modelo conserva la arquitectura y el tamaño del base: un modelo multimodal Qwen3-VL de aproximadamente 4.830 millones de parámetros (4,826.771.968 según los metadatos del Hub), con pesos en formato safetensors y un repositorio de 9,7 GB. El entrenamiento fue muy acotado: una época, 29 actualizaciones de 12 tareas con 8 rollouts cada una, tasa de aprendizaje 1e-6, con verl y FSDP en bf16.

Su relevancia es metodológica más que práctica: documenta un protocolo reproducible de RL con recompensa binaria para agentes GUI y sirve como punto de partida para estudiar la robustez de agentes visuales ante cambios de escala de la interfaz. El propio autor lo describe explícitamente como un checkpoint de investigación no ajustado para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (modelo multimodal visión-lenguaje de la familia Qwen3; detalles internos de capas no disponibles) |
| Parametros totales | 4.826.771.968 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16/safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-VL-4B-Instruct (revisión `ebb281ec70b05090aa6165b016eac8ec08e71b17`), un modelo multimodal de la familia Qwen3-VL que procesa entradas de imagen y texto. Sobre esa base se aplicó un post-entrenamiento con GRPO (Group Relative Policy Optimization) de recompensa binaria sobre tareas de entrenamiento de MobileGym, un entorno de evaluación de agentes que operan interfaces móviles.

Los hiperparámetros documentados son: una época, 29 actualizaciones, cada una con 12 tareas y 8 rollouts por tarea, tasa de aprendizaje 1e-6, entrenamiento en bf16 con verl y FSDP. Todas las episodios de entrenamiento se renderizaron con la skin de apariencia `scale85`, es decir, con el texto de la interfaz al 85 % de su tamaño nominal. No se documentan datos sobre número total de tokens de entrenamiento, composición del dataset, ni uso de RLHF o DPO adicionales. La innovación técnica destacable es el propio protocolo de RL con recompensa binaria aplicado a una condición visual controlada, útil para medir la sensibilidad de los agentes GUI a perturbaciones de escala.

## Capacidades

- Percepción visual de capturas de pantalla e interfaces de usuario, heredada del modelo base Qwen3-VL-4B-Instruct.
- Generación de texto y razonamiento multimodal en el contexto de tareas de agente GUI.
- Operación como agente de interfaz móvil en el entorno MobileGym: interpretación de pantalla y propuesta de acciones.
- Ajuste específico a la condición visual `scale85` (texto de UI al 85 %), lo que puede mejorar la robustez en esa condición concreta.
- Soporte de tool calling y function calling: no disponible en la información proporcionada (depende de las capacidades del base, no documentadas aquí).
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Investigación en agentes GUI: el checkpoint sirve como referencia para reproducir el efecto de un ajuste GRPO con recompensa binaria sobre un agente visual, comparando el rendimiento antes y después del post-entrenamiento en tareas de MobileGym.
- Estudio de robustez ante cambios de escala de interfaz: permite evaluar si un agente Qwen3-VL entrenado con texto al 85 % generaliza a interfaces con tamaños de fuente nominales u otras escalas.
- Línea base para experimentos de RL: al estar documentados los hiperparámetros (29 pasos, 12 tareas, 8 rollouts, lr 1e-6), se puede usar como punto de partida para barrer configuraciones de GRPO en entornos móviles.
- Evaluación de recompensas binarias: útil para analizar la estabilidad y la varianza del aprendizaje con señales de recompensa 0/1 en tareas de interacción con UI.
- Análisis de sesgos visuales: permite comparar cómo un mismo modelo base responde a renderizados de interfaz con distinta escala de texto, un factor relevante para accesibilidad.
- Docencia y reproducción: ejemplo práctico de post-entrenamiento multimodal con verl y FSDP sobre un modelo de 4,8 B de parámetros, con un coste computacional acotado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de evaluación (ni de MobileGym ni de benchmarks estándar como MMLU, HumanEval o GSM8K) para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,7 GB solo para pesos (4,83 B parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica se recomienda al menos 12-16 GB para secuencias cortas y más si se procesan imágenes de alta resolución.
- Cuantización a 8 bits: alrededor de 5 GB de pesos; a 4 bits, alrededor de 2,5-3 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A6000 para inferencia cómoda en bf16; en consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) permiten cargar el modelo en bf16 con margen.
- ¿Cabe en consumer GPU? Sí, en GPUs de 12-16 GB o superiores en bf16 con secuencias moderadas; en GPUs de 8 GB sería necesario cuantizar, y el autor no proporciona pesos cuantizados.
- Opciones de despliegue: al ser un modelo Qwen3-VL con pesos safetensors, es compatible con frameworks que soporten Qwen3-VL, como vLLM, Transformers y TGI; la conversión a GGUF para llama.cpp u Ollama no está publicada por el autor.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gui-reskin-rl-binary-x85-s0 | 4,83 B | no disponible | Agente GUI multimodal (Qwen3-VL + GRPO) | Apache-2.0 | Hugging Face (checkpoint de investigación) |
| Qwen/Qwen3-VL-4B-Instruct | 4,83 B (aprox.) | no disponible | Modelo base multimodal instruido | Apache-2.0 | Hugging Face (modelo oficial) |
| Otros agentes GUI de ~4 B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa más directa es con el propio modelo base Qwen/Qwen3-VL-4B-Instruct: mismo tamaño y licencia, pero el checkpoint de gavinlaw añade un post-entrenamiento específico para tareas MobileGym bajo la skin `scale85`. No se dispone de datos de rendimiento para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Checkpoint de investigación: el autor indica explícitamente que no está ajustado para uso en producción.
- Entrenamiento mínimo: 29 actualizaciones sobre 12 tareas y 8 rollouts por actualización; el riesgo de sobreajuste a las tareas concretas de MobileGym y a la skin `scale85` es alto.
- Sesgo de dominio: el ajuste se realizó exclusivamente sobre tareas de MobileGym renderizadas con texto al 85 %; el comportamiento en otras interfaces, resoluciones o escalas no está caracterizado.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo multimodal de 4,8 B, cabe esperar errores en la localización de elementos y en la interpretación de pantallas complejas.
- Idiomas: no se documentan; no se puede asumir cobertura multilingüe más allá de la del modelo base.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen3-VL-4B-Instruct puede tener términos adicionales que conviene revisar antes de un despliegue comercial.
- Sin cuantizaciones oficiales ni benchmarks publicados: cualquier uso en producción requeriría evaluación propia y, probablemente, cuantización y ajuste adicionales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gavinlaw/gui-reskin-rl-binary-x85-s0
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Repositorio verl (framework de RL usado en el entrenamiento): https://github.com/volcengine/verl
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos específicos de este checkpoint.
