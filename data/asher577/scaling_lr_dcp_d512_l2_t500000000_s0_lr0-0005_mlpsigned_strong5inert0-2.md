# asher577/scaling_lr_dcp_d512_L2_t500000000_s0_lr0.0005_mlpsigned_strong5inert0.2

## Resumen

`scaling_lr_dcp_d512_L2_t500000000_s0_lr0.0005_mlpsigned_strong5inert0.2` es un modelo de investigacion publicado por el usuario asher577 en Hugging Face. No es un modelo de proposito general ni un asistente conversacional: es un artefacto experimental de un estudio sobre transformers con pesos dispersos (weight-sparse), entrenado siguiendo el procedimiento descrito por Gao et al. (2025). Su interes es academico, orientado a reproducir y analizar el comportamiento de la dispersion de pesos y activaciones durante el entrenamiento.

El modelo es muy pequeno: 2 capas, dimension de modelo 512, dimension de cabeza 16 y un vocabulario de solo 4096 tokens. Se entreno sobre 500 millones de tokens del dataset `jacobcd52/simplestories-tokenized` con el tokenizador de SimpleStories-1.25M, es decir, sobre un corpus de historias simples sinteticas, no sobre datos web generales. La longitud de contexto es de 512 tokens.

Su relevancia actual es limitada fuera del ambito de la investigacion en eficiencia y sparsity. El nombre del repositorio codifica los hiperparametros del experimento (learning rate 0.0005, semilla 0, objetivo de fraccion L0 de 0.01, configuracion "mlpsigned_strong5inert0.2"), lo que sugiere que forma parte de un barrido de escalado de learning rate. No dispone de descargas ni de likes, y el repositorio ocupa 0.1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con pesos dispersos (weight-sparse), segun Gao et al. (2025) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en `pytorch_model.bin`) |
| Idiomas soportados | no disponible (entrenado sobre SimpleStories, corpus sintetico en ingles) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`pytorch_model.bin`) y `config.json` |

Otros datos de configuracion: 2 capas, dimension de modelo 512, dimension de cabeza 16, vocabulario de 4096 tokens, fraccion L0 objetivo de 0.01, dispersion de pesos activada y dispersion de activaciones activada.

## Arquitectura y entrenamiento

Se trata de un transformer de 2 capas y dimension 512 con dispersion tanto en pesos como en activaciones. El objetivo de fraccion L0 de 0.01 implica que se busca que solo un 1 % de los pesos o activaciones sean distintos de cero, una configuracion extrema orientada a estudiar los limites de la sparsity en redes pequenas. El nombre del experimento incluye la etiqueta "mlpsigned", que apunta a una variante concreta del bloque MLP con signos, y "strong5inert0.2", que probablemente codifica parametros de regularizacion o inercia del procedimiento de entrenamiento.

El entrenamiento uso 500 millones de tokens del dataset `jacobcd52/simplestories-tokenized`, tokenizado con SimpleStories-1.25M. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion; es un entrenamiento de lenguaje puramente autoregresivo sobre un corpus sintetico de historias. La unica referencia metodologica es el procedimiento de Gao et al. (2025), sin mas detalle en la model card. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autoregresiva limitada al dominio de SimpleStories (historias cortas y simples).
- No hay evidencia de capacidades de razonamiento, codigo o matematicas; el corpus de entrenamiento no las cubre.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso.
- Multilingue: no disponible; el tokenizador y el corpus sugieren un unico idioma (ingles sintetico).
- Sin modo thinking, vision ni audio.
- Su valor real es como objeto de estudio de tecnicas de sparsity, no como modelo de produccion.

## Casos de uso

- Reproduccion de experimentos de sparsity: cargar el checkpoint y analizar la distribucion de pesos y activaciones para validar el procedimiento de Gao et al. (2025).
- Estudio de escalado de learning rate: el nombre del repositorio codifica el learning rate (0.0005) y la semilla (0), lo que permite compararlo con otras ejecuciones del mismo barrido.
- Analisis de la relacion entre fraccion L0 objetivo y calidad de generacion en modelos diminutos de 2 capas.
- Docencia e investigacion: ejemplo minimo y de bajo coste computacional para ilustrar transformers dispersos en un curso o seminario.
- Pruebas de infraestructura de evaluacion: validar pipelines de carga de checkpoints PyTorch personalizados (requiere la clase SparseGPT del repositorio del autor).
- Generacion de historias sinteticas de dominio muy restringido, como prueba de concepto de un modelo de juguete entrenado desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: muy baja; con 2 capas, dimension 512 y vocabulario 4096, el modelo cabe holgadamente en cualquier GPU consumer, incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; una RTX 3060 o superior es mas que suficiente. Para entrenamiento o experimentos de sparsity, una RTX 4090 o A100 acelera el proceso.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas.
- Opciones de despliegue: al ser un checkpoint PyTorch con una clase de modelo personalizada (SparseGPT), no es compatible directamente con vLLM, llama.cpp, Ollama o TGI sin adaptacion. Requiere cargar el `state_dict` con la implementacion del autor.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

No disponible. No se conocen en la informacion proporcionada modelos comparables de la misma categoria (transformers dispersos de 2 capas entrenados sobre SimpleStories). Como referencia metodologica, el trabajo de Gao et al. (2025) seria el punto de comparacion natural, pero no se dispone de sus resultados en esta ficha.

## Limitaciones y advertencias

- Modelo de investigacion sin alineacion ni filtrado; puede generar texto incoherente o inapropiado.
- Entrenado exclusivamente sobre SimpleStories, un corpus sintetico de historias simples; su vocabulario y dominio son extremadamente limitados.
- Contexto de solo 512 tokens, insuficiente para la mayoria de aplicaciones reales.
- Vocabulario de 4096 tokens, muy reducido, lo que limita la cobertura lexica.
- Licencia no especificada: no se puede asumir uso comercial permitido; hay que contactar con el autor.
- Requiere codigo personalizado (clase SparseGPT) para cargar el modelo, lo que anade friccion y riesgo de incompatibilidad.
- Riesgo alto de alucinacion y de generar texto sin sentido fuera del dominio de entrenamiento.
- No apto para produccion; su uso previsto es la investigacion sobre sparsity.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asher577/scaling_lr_dcp_d512_L2_t500000000_s0_lr0.0005_mlpsigned_strong5inert0.2
- Ejecucion de W&B: https://wandb.ai/asher577/scd_scaling/runs/hzxtxz8i
- Dataset de entrenamiento: https://huggingface.co/datasets/jacobcd52/simplestories-tokenized
- Tokenizador: https://huggingface.co/SimpleStories/SimpleStories-1.25M
- Referencia metodologica: Gao et al. (2025), citado en la model card (sin enlace directo disponible).
