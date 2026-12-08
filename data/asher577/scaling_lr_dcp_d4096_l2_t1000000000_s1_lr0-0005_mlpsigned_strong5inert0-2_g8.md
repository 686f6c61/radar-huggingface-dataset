# asher577/scaling_lr_dcp_d4096_L2_t1000000000_s1_lr0.0005_mlpsigned_strong5inert0.2_g8

## Resumen

Este repositorio contiene un transformer disperso en pesos (weight-sparse transformer) entrenado por el usuario asher577 siguiendo el procedimiento descrito por Gao et al. (2025). No se trata de un modelo de proposito general ni de un asistente conversacional, sino de un artefacto de investigacion disenado para estudiar el escalado de la tasa de aprendizaje en regimenes de fuerte dispersion de pesos. El modelo es deliberadamente pequeno en profundidad (2 capas) pero ancho (dimension 4096), con una ventana de contexto de 512 tokens y un vocabulario de 4096 entradas, y se entreno sobre 1.000 millones de tokens del dataset SimpleStories.

La relevancia de este checkpoint es experimental: permite reproducir y auditar un punto concreto de una campana de barrido de hiperparametros (learning rate 5e-4, L0 objetivo del 1 %, dispersion tambien en activaciones). No esta pensado para despliegue en produccion, sino como evidencia empirica sobre como interactuan la dispersion estructural y la tasa de aprendizaje a gran escala de tokens.

El nombre del repositorio codifica la configuracion del experimento: d4096 (dimension), L2 (capas), t1000000000 (tokens), s1 y lr0.0005 (tasa de aprendizaje), mlpsigned_strong5inert0.2 (variante de inicializacion o regularizacion del MLP) y g8. La licencia y los idiomas no estan declarados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con dispersion en pesos y en activaciones |
| Parametros totales | no disponible (no declarado; estimable solo de forma aproximada a partir de capas y dimension) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre SimpleStories, corpus sintetico en ingles) |
| Licencia | no disponible |
| Formato de pesos | pytorch_model.bin (PyTorch, requiere la clase SparseGPT del repositorio del autor) |

Otros datos declarados en la model card: 2 capas, dimension de modelo 4096, dimension de cabeza 16, vocabulario de 4096, L0 objetivo del 1 %, dispersion de pesos activa y dispersion de activaciones activa.

## Arquitectura y entrenamiento

Se trata de un transformer de 2 capas con dimension 4096 y dimension de cabeza 16, entrenado con el procedimiento de Gao et al. (2025) para obtener dispersión en los pesos con un objetivo L0 del 1 por ciento, es decir, que solo una fraccion minima de los pesos permanezca activa. Ademas de la dispersion en pesos, el modelo incorpora dispersion en activaciones, lo que lo situa en la linea de trabajo sobre redes dispersas de extremo a extremo. La configuracion del nombre sugiere una variante de MLP con inicializacion o regularizacion especifica ("mlpsigned_strong5inert0.2") y un factor de escala g8.

El entrenamiento utilizo 1.000 millones de tokens del dataset jacobcd52/simplestories-tokenized con el tokenizador SimpleStories/SimpleStories-1.25M, un corpus de historias sinteticas de complejidad controlada habitual en experimentos de interpretabilidad y escalado. La tasa de aprendizaje fue de 5e-4. No se documentan fases de RLHF, DPO ni ajuste por instrucciones; el objetivo es modelado de lenguaje puro bajo restricciones de dispersion. El run de entrenamiento esta registrado en Weights & Biases (identificador rfm2z82y).

## Capacidades

- Modelado de lenguaje autoregresivo sobre texto de estilo SimpleStories (narrativa sintetica sencilla en ingles).
- Generacion de texto condicionada a un contexto maximo de 512 tokens.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso documentadas.
- Cobertura multilingue no declarada; el corpus de entrenamiento es sintetico y en ingles.
- No incluye modo de razonamiento explicito, vision ni audio.
- Su interes principal es como objeto de estudio de dispersion estructural, no como modelo de proposito general.

## Casos de uso

- Investigacion sobre dispersion en pesos: permite reproducir el punto de la campana correspondiente a lr=5e-4 y L0=1 % para analizar curvas de perdida frente a la tasa de aprendizaje.
- Estudio de escalado de tokens: con 1.000 millones de tokens sobre un corpus sintetico controlado, sirve para comparar trayectorias de entrenamiento en regimen de muchos tokens y modelo pequeno.
- Analisis de dispersion en activaciones: util para medir que fraccion de neuronas se activa y como se relaciona con la dispersion de pesos en un transformer de 2 capas.
- Reproducibilidad de experimentos: el checkpoint y el run de W&B permiten verificar resultados de trabajos que sigan la metodologia de Gao et al. (2025).
- Docencia y divulgacion: modelo pequeno y rapido de inspeccionar para explicar mecanismos de poda y dispersión en transformers.
- Pruebas de herramientas de analisis de pesos: al estar en formato PyTorch plano, es comodo para validar pipelines de inspeccion, visualizacion de mascaras de dispersion o tecnicas de compresion.
- Baseline en experimentos de interpretabilidad: el vocabulario reducido (4096) y el corpus sintetico facilitan analisis de circuitos y de representaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 2,4 GB en pesos, de modo que la inferencia en precision original requiere del orden de 3 a 4 GB de VRAM incluyendo estados de activacion para contexto de 512 tokens; no se dispone de mediciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM es suficiente en la practica; una RTX 3060, RTX 4060 o superiores cubren el caso con holgura.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna de consumo con 8 GB o mas.
- Opciones de despliegue: al requerir la clase SparseGPT del repositorio del autor, no es directamente compatible con vLLM, llama.cpp, Ollama o TGI sin trabajo de adaptacion; el uso previsto es carga directa con PyTorch mediante torch.load.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (transformers dispersos de 2 capas entrenados sobre SimpleStories con la metodologia de Gao et al. 2025).

## Limitaciones y advertencias

- Modelo de investigacion: no esta disenado ni validado para uso en produccion.
- Contexto muy limitado (512 tokens), insuficiente para la mayoria de aplicaciones reales.
- Vocabulario reducido (4096 entradas) que restringe la cobertura lexica y la calidad del texto generado.
- Entrenado exclusivamente sobre un corpus sintetico de historias; el riesgo de alucinacion y de degradacion fuera de dominio es alto.
- Profundidad minima (2 capas), lo que limita severamente la capacidad de razonamiento y de modelado de dependencias largas.
- Licencia no declarada: no se puede asumir permiso para uso comercial sin consultar al autor.
- Idiomas no declarados; no hay evidencia de competencia multilingue.
- Requiere codigo especifico del autor para cargar los pesos, lo que anade friccion de integracion y riesgo de mantenimiento.
- No se han publicado evaluaciones de sesgo, seguridad ni robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asher577/scaling_lr_dcp_d4096_L2_t1000000000_s1_lr0.0005_mlpsigned_strong5inert0.2_g8
- Run de entrenamiento en Weights & Biases: https://wandb.ai/asher577/scd_scaling/runs/rfm2z82y
- Dataset de entrenamiento: https://huggingface.co/datasets/jacobcd52/simplestories-tokenized
- Tokenizador: https://huggingface.co/SimpleStories/SimpleStories-1.25M
