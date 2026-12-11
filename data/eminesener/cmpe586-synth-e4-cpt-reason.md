# eminesener/cmpe586-synth-e4-cpt-reason

## Resumen

`eminesener/cmpe586-synth-e4-cpt-reason` es un modelo de lenguaje derivado de `eminesener/cmpe586-synth-cpt`, publicado por el autor eminesener en el marco del experimento de investigación CMPE586 sobre "synthetic world". Se trata de un ajuste fino en dos fases: primero un continued pre-training (CPT) sobre el modelo base y después un fine-tuning orientado a razonamiento, con 2.100 ejemplos de entrenamiento y 210 de validación durante 4 épocas (1.050 pasos).

El artefacto se distribuye en formato MLX (Apple Silicon) e incluye pesos safetensors con 4.022.468.096 parámetros totales, lo que lo sitúa en la categoría de modelos de aproximadamente 4B. La arquitectura subyacente es de la familia Qwen3, según las etiquetas del repositorio, y el ajuste se realizó mediante LoRA con posterior fusión (merged) en el repositorio raíz.

Su relevancia es limitada fuera del contexto académico del curso CMPE586: no dispone de model card detallada, licencia declarada, idiomas especificados ni resultados de benchmarks. Es un artefacto de investigación reproducible más que un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, según tags) |
| Parámetros totales | 4.022.468.096 (≈4,02B) |
| Parámetros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos safetensors en formato MLX; cuantizaciones adicionales no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería MLX) |
| Modelo base | eminesener/cmpe586-synth-cpt |
| Tamaño del repositorio | 8,1 GB |
| Librería de inferencia | MLX |
| Metadatos de entrenamiento | 2.100 ejemplos de entrenamiento, 210 de validación, 4 épocas, 1.050 pasos |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer de la familia Qwen3 con aproximadamente 4.022 millones de parámetros, adaptado mediante LoRA sobre el checkpoint `eminesener/cmpe586-synth-cpt`. El pipeline de entrenamiento declarado consta de dos etapas: un continued pre-training (CPT) sobre el modelo base y, a continuación, un fine-tuning orientado a razonamiento ("reasoning fine-tuning") con 2.100 ejemplos y 210 de validación, ejecutado durante 4 épocas y 1.050 pasos. El repositorio raíz contiene el modelo fusionado seleccionado o el mejor adaptador; los checkpoints intermedios se archivan en el repositorio complementario de adaptadores.

No se especifican en la información disponible el número de tokens de pre-entrenamiento, la composición del dataset sintético, ni si se aplicaron técnicas de RLHF, DPO o decodificación especulativa. El autor advierte explícitamente que las métricas de validación no constituyen resultados de test independientes, lo que limita cualquier conclusión sobre generalización.

## Capacidades

- Generación de texto y razonamiento: el ajuste final está orientado explícitamente a tareas de razonamiento, aunque no se documentan evaluaciones que lo cuantifiquen.
- Continuación de pre-entrenamiento sobre un dominio sintético ("synthetic world"), según la descripción del experimento CMPE586.
- Ajuste mediante LoRA fusionado: el repositorio raíz contiene el modelo merged listo para cargar con MLX.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el fine-tuning de razonamiento sugiere capacidad potencial, pero sin evidencia publicada.
- Capacidades multilingües: no disponibles; no se declaran idiomas.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.
- Etiquetas think: la model card no las menciona.

## Casos de uso

- Investigación académica sobre continued pre-training: el modelo sirve como punto de comparación reproducible en experimentos de CPT seguido de fine-tuning de razonamiento, dado que el autor publica configuración y artefactos de entrenamiento.
- Reproducción de experimentos en Apple Silicon: al distribuirse en formato MLX, permite ejecutar y validar el pipeline completo en hardware de Apple sin conversión previa.
- Estudio de ajuste LoRA fusionado: útil para analizar el efecto de fusionar adaptadores LoRA sobre un checkpoint CPT en un modelo de ~4B.
- Docencia y formación: ejemplo práctico de un flujo CPT + SFT con partición de validación declarada, adecuado para ilustrar buenas prácticas (y sus límites) en cursos de machine learning.
- Generación de texto en dominios sintéticos: si el "synthetic world" del experimento define un vocabulario o estilo concreto, el modelo puede emplearse para generar texto coherente con ese dominio, siempre con validación humana.
- Base para nuevos ajustes: al ser un checkpoint de ~4B con licencia no declarada, puede servir como inicialización para experimentos posteriores de fine-tuning dentro del mismo grupo de investigación, previa verificación de términos de uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta métricas de validación interna (210 ejemplos) y advierte que no son resultados de test independientes; no se incluyen valores numéricos de MMLU, HumanEval, GSM8K ni de ninguna otra evaluación estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4,02B parámetros, en fp16 se requieren aproximadamente 8 GB de pesos; en cuantización de 8 bits, unos 4 GB; en 4 bits, unos 2-2,5 GB (estimación teórica, no publicada por el autor).
- GPU recomendadas: no disponibles en la información del autor. Por tamaño, el modelo es apto para GPU con 8-16 GB de VRAM (RTX 3060 Ti/4060 Ti en adelante) si se convierte a formatos estándar.
- Consumer GPU: sí cabe en GPU de consumo con 8 GB o más en fp16, y en 4-6 GB con cuantización, siempre que se realice la conversión desde MLX.
- Opciones de despliegue: el formato nativo es MLX (Apple Silicon, `mlx-lm`). Para vLLM, llama.cpp, Ollama o TGI sería necesaria una conversión previa a safetensors estándar o GGUF, no documentada por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| eminesener/cmpe586-synth-e4-cpt-reason | ≈4,02B | no disponible | no disponible | Hugging Face (MLX) | Artefacto de investigación, sin benchmarks |
| Qwen3-4B (familia base) | ≈4B | no disponible en esta ficha | según versión de Qwen3 | Hugging Face | Modelo de referencia de la familia; el ajuste deriva de ella |
| eminesener/cmpe586-synth-cpt | no disponible | no disponible | no disponible | Hugging Face | Checkpoint base antes del fine-tuning de razonamiento |

La comparación con alternativas comerciales o de investigación consolidadas no es posible con rigor: no hay benchmarks publicados ni licencia declarada, y el modelo base intermedio tampoco documenta especificaciones completas.

## Limitaciones y advertencias

- Ausencia de licencia declarada: no se especifican términos de uso comercial; debe contactarse con el autor antes de cualquier despliegue productivo.
- Sin idiomas declarados: se desconoce el soporte multilingüe real y el comportamiento fuera del dominio sintético de entrenamiento.
- Riesgo de alucinación: no evaluado; un fine-tuning de razonamiento con 2.100 ejemplos no garantiza fidelidad factual.
- Métricas de validación no independientes: el propio autor advierte que no constituyen resultados de test, por lo que no hay evidencia de generalización.
- Sesgos: no documentados; el dataset sintético del experimento CMPE586 puede introducir sesgos de dominio no caracterizados.
- Contexto desconocido: no se publica la longitud de ventana, lo que impide planificar casos de uso con documentos largos.
- Formato MLX: requiere Apple Silicon o conversión manual para otros entornos; no hay GGUF ni integración con vLLM/Ollama documentada.
- Madurez: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado; es un artefacto de curso, no un modelo mantenido.
- Repositorio de 8,1 GB: incluye pesos en precisión completa o fusionados; conviene verificar el espacio antes de descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eminesener/cmpe586-synth-e4-cpt-reason
- Modelo base: https://huggingface.co/eminesener/cmpe586-synth-cpt
- Repositorio complementario de adaptadores: https://huggingface.co/eminesener/cmpe586-synth-e4-cpt-reason-lora
- Paper, blog, repositorio de código o demo: no disponibles en la información proporcionada.
