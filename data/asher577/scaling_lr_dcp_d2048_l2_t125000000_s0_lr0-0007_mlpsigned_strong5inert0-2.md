# asher577/scaling_lr_dcp_d2048_L2_t125000000_s0_lr0.0007_mlpsigned_strong5inert0.2

## Resumen

`scaling_lr_dcp_d2048_L2_t125000000_s0_lr0.0007_mlpsigned_strong5inert0.2` es un checkpoint de investigación publicado por el usuario asher577 en Hugging Face. No se trata de un modelo de propósito general, sino de un experimento a pequeña escala sobre transformers con pesos dispersos (weight-sparse), entrenado siguiendo el procedimiento descrito por Gao et al. (2025). Su interés es académico: sirve para estudiar cómo se comporta el entrenamiento con dispersión estructural en pesos y activaciones bajo distintas configuraciones de tasa de aprendizaje y regularización.

El modelo es deliberadamente diminuto: solo 2 capas, dimensión de modelo 2048, dimensión de cabeza 16 y un vocabulario de 4096 tokens. Se entrenó sobre el dataset `jacobcd52/simplestories-tokenized` con el tokenizador de SimpleStories-1.25M durante 125 millones de tokens. El nombre del repositorio codifica los hiperparámetros del experimento (learning rate 0.0007, fracción L0 objetivo 0.01, configuración "mlpsigned strong5 inert0.2"), lo que confirma su naturaleza de barrido experimental más que de artefacto listo para producción.

No hay información sobre licencia, idiomas soportados ni pipeline declarado. El repositorio pesa 0.8 GB y contiene pesos en formato PyTorch (`pytorch_model.bin`), no en safetensors. No debe confundirse con un modelo conversacional: carece de instrucciones, de alineamiento y de cualquier capacidad de uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con pesos dispersos (weight-sparse) y activaciones dispersas |
| Parametros totales | no disponible (2 capas, dim 2048, vocab 4096) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`pytorch_model.bin`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de 2 capas con dimensión de modelo 2048 y dimensión de cabeza 16, lo que implica 128 cabezas de atención por capa. El vocabulario es de 4096 tokens. El rasgo distintivo es la dispersión: el modelo declara `Weight Sparsity: True` con una fracción L0 objetivo de 0.01 (es decir, aproximadamente el 1 % de los pesos activos) y `Activation Sparsity: True`. El procedimiento de entrenamiento sigue a Gao et al. (2025), orientado a obtener redes con dispersión estructural sin degradar excesivamente la calidad.

El entrenamiento se realizó sobre `jacobcd52/simplestories-tokenized`, un corpus de historias simples tokenizado con SimpleStories-1.25M, durante 125 millones de tokens. El nombre del checkpoint sugiere variantes de regularización ("mlpsigned", "strong5", "inert0.2") y una tasa de aprendizaje de 0.0007. No se documentan fases de RLHF, DPO ni ajuste por instrucciones; es un modelo base de investigación. La model card no detalla la composición del dataset más allá del identificador, ni el número exacto de parámetros.

## Capacidades

- Generación de texto a nivel de modelo base sobre el dominio de historias simples (SimpleStories).
- Modelado de lenguaje autorregresivo con contexto máximo de 512 tokens.
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso de forma fiable.
- Capacidades multilingües: no documentadas; el tokenizador y el corpus son de dominio específico.
- No incluye modo de razonamiento (thinking), visión ni audio.
- Su valor real es como objeto de estudio de dispersión de pesos, no como modelo de uso práctico.

## Casos de uso

- Investigación sobre dispersión de pesos: reproducir o comparar el efecto de la fracción L0 = 0.01 en la calidad del modelado de lenguaje frente a checkpoints densos equivalentes.
- Estudio de barridos de tasa de aprendizaje: el nombre del repositorio codifica lr = 0.0007, lo que permite emparejarlo con otras variantes del mismo autor para analizar curvas de entrenamiento.
- Análisis de dispersión de activaciones: verificar empíricamente qué neuronas se activan con el corpus SimpleStories y cómo se relaciona con la dispersión de pesos.
- Reproducción de experimentos académicos: servir como referencia para implementar el procedimiento de Gao et al. (2025) en entornos de investigación con recursos limitados.
- Docencia y divulgación: ejemplo mínimo (2 capas, 0.8 GB) para explicar transformers dispersos sin necesidad de infraestructura grande.
- Pruebas de herramientas de perfilado y poda: usar el checkpoint como caso de prueba para pipelines de análisis de sparsity y de conversión de formatos.
- No es adecuado para atención al cliente, generación de código en producción, agentes ni aplicaciones comerciales de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0.8 GB, por lo que cabe holgadamente en cualquier GPU consumer con 4 GB o más, e incluso en CPU.
- GPU recomendadas: cualquier GPU moderna (RTX 3060, RTX 4090, A100, H100); el modelo no aprovecha la capacidad de estas GPU por su tamaño.
- Cabe en GPU consumer: sí, en todas las GPU con al menos 4 GB de VRAM.
- Opciones de despliegue: carga directa con PyTorch; requiere la clase `SparseGPT` del repositorio del autor. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al ser un modelo de 2 capas, la latencia sería muy baja, pero no se han publicado medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| scaling_lr_dcp_d2048_L2 (este) | no disponible (2 capas, dim 2048) | 512 | no disponible | Hugging Face, 0 descargas |
| SimpleStories-1.25M (tokenizador/base asociado) | no disponible | no disponible | no disponible | Hugging Face |
| Checkpoints densos equivalentes de 2 capas | no disponible | no disponible | no disponible | no disponibles en la informacion |

No se dispone de datos de rendimiento ni de parámetros exactos de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Modelo de investigación sin alineamiento: no sigue instrucciones y no debe usarse como asistente.
- Contexto muy corto (512 tokens), insuficiente para la mayoría de aplicaciones reales.
- Vocabulario reducido (4096 tokens) y entrenamiento sobre un corpus de historias simples: el dominio es muy estrecho.
- Riesgo elevado de alucinación y de generar texto incoherente fuera del dominio de SimpleStories.
- Licencia no especificada: no se puede asumir uso comercial; conviene contactar con el autor antes de cualquier uso más allá de la investigación.
- Idiomas soportados no documentados; probablemente solo inglés simple.
- Formato de pesos en `pytorch_model.bin` (pickle), lo que implica riesgos de seguridad al cargarlo y requiere `torch.load` con precaución.
- Requiere una clase `SparseGPT` específica del repositorio; no es plug-and-play con `transformers`.
- Cero descargas y cero likes: no hay validación comunitaria ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/asher577/scaling_lr_dcp_d2048_L2_t125000000_s0_lr0.0007_mlpsigned_strong5inert0.2
- W&B run: https://wandb.ai/asher577/scd_scaling/runs/k34236kk
- Dataset: https://huggingface.co/datasets/jacobcd52/simplestories-tokenized
- Tokenizador: https://huggingface.co/SimpleStories/SimpleStories-1.25M
- Referencia del procedimiento: Gao et al. (2025), citado en la model card (sin enlace directo disponible).
