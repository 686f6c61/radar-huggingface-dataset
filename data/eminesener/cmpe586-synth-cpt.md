# eminesener/cmpe586-synth-cpt

## Resumen

`eminesener/cmpe586-synth-cpt` es un modelo derivado de Qwen3-4B-Instruct-2507 obtenido mediante preentrenamiento continuado (continued pre-training, CPT) sobre texto sintetico. Lo publica el usuario eminesener como parte de un experimento de investigacion del curso CMPE586 ("synthetic-world"), y su proposito declarado es estudiar el efecto de seguir entrenando un modelo instructivo con datos generados artificialmente. No es un modelo de proposito general pensado para produccion, sino un artefacto de investigacion academica con cero descargas y cero likes en el momento de la consulta.

El modelo parte de la arquitectura Qwen3 de 4.000 millones de parametros (4.022.468.096 segun los pesos en safetensors) y se distribuye en formato MLX, la libreria de Apple para ejecutar modelos en silicio de la compania (chips M-series). El repositorio contiene el modelo fusionado seleccionado o el mejor adaptador LoRA, segun indica el autor, con los checkpoints intermedios archivados en un repositorio companero.

La relevancia es limitada fuera del contexto del experimento: se trata de una variante de CPT con 9.800 ejemplos de entrenamiento y 200 de validacion durante 2 epocas (2.450 pasos), sin licencia declarada, sin idiomas declarados y sin resultados de benchmarks publicados. Cualquier evaluacion de su calidad debe hacerse contra el modelo base, no de forma absoluta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen3-4B-Instruct-2507 soporta contexto largo, pero el autor no lo declara) |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors sin cuantizar; el formato MLX permite cuantizacion posterior, no declarada) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria mlx) |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Repositorio companero | eminesener/cmpe586-synth-cpt-lora |
| Tamano del repositorio | 8,1 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer decoder-only de Qwen3-4B-Instruct-2507, un modelo denso de aproximadamente 4.000 millones de parametros. Sobre esa base se aplico un proceso de continued pre-training con LoRA (segun los tags `lora` y `mlx`), es decir, no se reentreno el modelo completo sino que se adaptaron pesos de bajo rango y posteriormente se fusionaron con la base (el autor indica que la raiz contiene "el modelo fusionado seleccionado o el mejor adaptador").

Los datos de entrenamiento son texto sintetico generado para el experimento CMPE586. El autor declara 9.800 ejemplos de entrenamiento, 200 de validacion, 2,0 epocas y 2.450 pasos. No se especifica el numero de tokens, la composicion del dataset sintetico, ni si hubo etapas de RLHF o DPO adicionales. El autor advierte explicitamente que las metricas de validacion "no son resultados de test independientes", lo que limita cualquier conclusion sobre generalizacion. No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) mas alla del propio proceso de CPT.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base Qwen3-4B-Instruct-2507, aunque el CPT sobre datos sinteticos puede haberlas modificado (no se documenta en que direccion).
- Codigo y matematicas: capacidades presumibles del modelo base, no verificadas en esta variante.
- Tool calling / function calling: presumible del modelo base; el autor no lo declara ni lo verifica.
- Razonamiento multi-paso y uso como agente: presumible del modelo base; no verificado tras el CPT.
- Capacidades multilingues: no declaradas; el autor no especifica idiomas.
- Modo thinking: el modelo base Qwen3 incluye etiquetas think, pero no se confirma que se conserven tras el CPT.
- Vision o audio: no disponible.

## Casos de uso

- Investigacion academica sobre CPT con datos sinteticos: el caso de uso principal y declarado. Sirve para comparar el comportamiento del modelo fusionado frente al base Qwen3-4B-Instruct-2507 en tareas controladas, midiendo el efecto de 2.450 pasos de entrenamiento sintetico.
- Reproduccion de experimentos en cursos: el repositorio companero con el adaptador LoRA y los checkpoints intermedios permite reproducir el proceso y analizar la evolucion del entrenamiento.
- Estudio de olvido catastrofico: al ser una variante CPT de un modelo instructivo, es util para medir cuanto rendimiento instructivo se degrada o se conserva tras el preentrenamiento continuado.
- Pruebas de inferencia en Apple Silicon: al estar en formato MLX, sirve para validar pipelines de despliegue en chips M-series con un modelo de 4.000 millones de parametros.
- Generacion de texto sintetico de dominio especifico: si el corpus sintetico del experimento cubre un dominio concreto, el modelo podria usarse para generar mas texto de ese dominio, siempre con validacion humana.
- Baseline para comparativas de adaptadores: util como punto de referencia frente a otros adaptadores LoRA o modelos fusionados del mismo curso o experimento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas de validacion interna (200 ejemplos) y advierte que no constituyen resultados de test independientes.

## Requisitos de hardware

- VRAM estimada para inferencia: en precision completa (fp16/bf16), aproximadamente 8 GB solo para los pesos, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits, unos 4-5 GB; en 4 bits, unos 2,5-3 GB.
- GPU recomendadas: cualquier GPU con al menos 8-10 GB de VRAM para fp16 (RTX 3070/4060 Ti en adelante, A10, L4, A100, H100). Para cuantizaciones de 4 bits, GPUs con 4-6 GB pueden ser suficientes.
- Apple Silicon: al distribuirse en formato MLX, el entorno natural es un Mac con chip M1/M2/M3/M4 y al menos 8 GB de memoria unificada (16 GB recomendable).
- Opciones de despliegue: MLX (libreria nativa del repo), llama.cpp u Ollama si se convierte a GGUF, y vLLM o TGI si se convierte a safetensors estandar de transformers (el repo esta en formato MLX, por lo que la conversion es un paso previo necesario).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| eminesener/cmpe586-synth-cpt | 4.022 M | no disponible | no disponible | safetensors (MLX) | CPT sintetico, experimento academico |
| Qwen/Qwen3-4B-Instruct-2507 | ~4.000 M | no disponible en esta ficha | Apache 2.0 (licencia habitual de Qwen3) | safetensors, GGUF | Modelo base, ampliamente evaluado |
| Otros adaptadores del mismo curso | no disponible | no disponible | no disponible | no disponible | Sin datos publicos |

La comparativa con alternativas del mismo tamano (Llama 3.2 3B, Gemma 3 4B, Phi-4-mini) no se puede completar con datos verificados de esta variante, ya que no hay benchmarks publicados. La unica comparacion defendible es contra su propio modelo base.

## Limitaciones y advertencias

- Sin licencia declarada: no se puede asumir uso comercial permitido; hay que contactar con el autor o consultar la licencia del modelo base (Qwen3-4B-Instruct-2507) antes de cualquier despliegue.
- Sin idiomas declarados: no se garantiza soporte multilingue ni la calidad en castellano.
- Entrenado sobre texto sintetico: riesgo elevado de artefactos, repeticiones y degradacion de capacidades instructivas respecto al modelo base (olvido catastrofico).
- Metricas de validacion no independientes: el propio autor advierte que no son resultados de test; no hay benchmarks publicados.
- Riesgo de alucinacion: inherente a los modelos de 4.000 millones de parametros y potencialmente agravado por el CPT sintetico.
- Cero adopcion: 0 descargas y 0 likes en el momento de la consulta; sin validacion por parte de la comunidad.
- Formato MLX: requiere conversion para su uso en ecosistemas CUDA (vLLM, TGI, llama.cpp).
- Fecha de creacion futura en los metadatos (2026-12-11): conviene verificar la integridad del repositorio antes de usarlo.
- No apto para produccion sin evaluacion previa contra el modelo base en las tareas objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/eminesener/cmpe586-synth-cpt
- Repositorio companero con adaptador LoRA: https://huggingface.co/eminesener/cmpe586-synth-cpt-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
