# asher577/scaling_lr_plain_d512_L2_t500000000_s0_lr0.0005

## Resumen

El modelo `scaling_lr_plain_d512_L2_t500000000_s0_lr0.0005`, publicado por el usuario asher577 en Hugging Face, es un transformer disperso en pesos (weight-sparse transformer) de pequeno tamano entrenado siguiendo el procedimiento descrito por Gao et al. (2025). Se trata de un artefacto de investigacion orientado al estudio del escalado de la tasa de aprendizaje y de la dispersion de pesos, no de un modelo destinado a uso en produccion. Su configuracion es minimalista: 2 capas, dimension de modelo de 512, ventana de contexto de 512 tokens y un vocabulario de solo 4096 tokens.

El modelo se entrena sobre el dataset SimpleStories (jacobcd52/simplestories-tokenized) con un total de 500 millones de tokens, empleando el tokenizador SimpleStories-1.25M. Incorpora tanto dispersion en pesos como dispersion en activaciones, con una fraccion L0 objetivo del 0,01. El identificador del repositorio codifica los hiperparametros del experimento (dimension d512, 2 capas, 500M tokens, semilla 0, tasa de aprendizaje 0.0005).

Por su naturaleza, es relevante unicamente en el contexto de la investigacion sobre eficiencia y dispersión en transformers de escala reducida. No dispone de model card orientada a uso general, no declara licencia y el repositorio aparece vacio (0.0 GB) en el momento de la consulta, lo que limita su reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer disperso en pesos (weight-sparse transformer), segun procedimiento de Gao et al. (2025) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre SimpleStories, corpus en ingles) |
| Licencia | no disponible |
| Formato de pesos | pytorch_model.bin (PyTorch state_dict) y config.json |
| Capas | 2 |
| Dimension del modelo | 512 |
| Dimension de cabeza | 16 |
| Tamano de vocabulario | 4096 |
| Dispersion en pesos | Si (target L0 fraction 0.01) |
| Dispersion en activaciones | Si |
| Tokens de entrenamiento | 500.000.000 |
| Dataset | jacobcd52/simplestories-tokenized |
| Tokenizador | SimpleStories/SimpleStories-1.25M |

## Arquitectura y entrenamiento

La arquitectura es un transformer de 2 capas con dimension de modelo 512 y dimension de cabeza 16, lo que implica 32 cabezas de atencion. La innovacion principal no reside en la topologia sino en el regimen de entrenamiento: se aplica dispersion en pesos con una fraccion L0 objetivo de 0,01 (es decir, aproximadamente el 1% de los pesos permanecen activos) combinada con dispersion en activaciones. Este esquema sigue el procedimiento de Gao et al. (2025), orientado a estudiar como la dispersion estructural afecta al aprendizaje y al escalado de la tasa de aprendizaje.

El entrenamiento se realiza sobre 500 millones de tokens del dataset SimpleStories, un corpus de historias simples tokenizado con el tokenizador SimpleStories-1.25M (vocabulario de 4096 tokens). El identificador del modelo sugiere un barrido de escalado de la tasa de aprendizaje con valor 0.0005 y semilla 0. No se documenta en la informacion disponible si hubo RLHF, DPO u otras fases de alineamiento, ni detalles sobre la composicion exacta del dataset mas alla de su origen. La longitud de contexto de entrenamiento es de 512 tokens, coherente con la ventana declarada.

## Capacidades

- Generacion de texto a nivel de caracter o subpalabra sobre el dominio de historias simples (SimpleStories), con vocabulario reducido de 4096 tokens.
- Modelado de lenguaje autoregresivo basico dentro de la ventana de 512 tokens.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el corpus de entrenamiento es en ingles.
- No se documentan modos especiales (thinking mode, vision, audio) ni capacidades de codigo o matematicas mas alla de lo que el corpus de historias pueda contener.
- Dispersion en pesos y activaciones como caracteristica estructural del modelo, relevante para estudios de eficiencia.

## Casos de uso

- Investigacion sobre dispersion en transformers: el modelo sirve como punto de datos en experimentos que estudian el efecto de la dispersion en pesos (L0 0,01) sobre la calidad del modelado, comparando con variantes densas del mismo tamano.
- Estudio del escalado de la tasa de aprendizaje: el identificador codifica lr=0.0005 y semilla 0, lo que permite reproducir y comparar curvas de aprendizaje dentro de un barrido sistematico.
- Experimentos de ablacion de arquitectura en escala reducida: con 2 capas y d=512, es adecuado para validar hipotesis antes de escalar a modelos mayores.
- Generacion de texto sintetico controlado sobre el dominio SimpleStories: util para estudiar la fidelidad de modelos pequenos en dominios acotados.
- Docencia y prototipado de pipelines de entrenamiento disperso: el codigo de carga y el state_dict permiten integrarlo en flujos de PyTorch con la clase SparseGPT del repositorio del autor.
- Reproduccion de resultados de Gao et al. (2025): como artefacto de un barrido de escalado, sirve para verificar hallazgos publicados sobre dispersion y tasas de aprendizaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision al no conocerse el numero total de parametros; por la configuracion (2 capas, d=512, vocab 4096) el modelo es de escala muy reducida y cabria holgadamente en cualquier GPU consumer, pero no se aportan cifras oficiales.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) seria suficiente por el tamano; no hay datos oficiales de requisitos.
- Cabe en GPU consumer: si, por la escala declarada (2 capas, d=512), aunque no se confirma con mediciones publicadas.
- Opciones de despliegue: carga mediante PyTorch y la clase SparseGPT del repositorio del autor; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (transformers dispersos de investigacion con procedimiento Gao et al. 2025) con datos verificables de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Modelo de investigacion sin model card orientada a uso general; no esta pensado para produccion.
- Licencia no declarada: no se puede asumir permiso para uso comercial.
- Repositorio de 0.0 GB en el momento de la consulta, lo que sugiere que los pesos podrian no estar disponibles o el repositorio estar vacio; la reproducibilidad no esta garantizada.
- Ventana de contexto muy limitada (512 tokens).
- Vocabulario reducido (4096 tokens) y entrenamiento sobre un unico corpus de historias simples; el dominio y la calidad de generacion estan fuertemente acotados.
- Riesgo de alucinacion y de degradacion fuera del dominio de SimpleStories.
- No se documentan sesgos, pero el corpus de historias simples puede contener sesgos propios del dataset de origen.
- No se documenta soporte de tool calling, agentes ni multilingueismo; no debe emplearse en esos escenarios.
- La carga requiere la clase SparseGPT del repositorio del autor; no es compatible directamente con cargadores estandar sin ese codigo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asher577/scaling_lr_plain_d512_L2_t500000000_s0_lr0.0005
- Run de Weights & Biases: https://wandb.ai/asher577/scd_scaling/runs/oz6bd0s4
- Dataset de entrenamiento: https://huggingface.co/datasets/jacobcd52/simplestories-tokenized
- Tokenizador: https://huggingface.co/SimpleStories/SimpleStories-1.25M
- Referencia del procedimiento: Gao et al. (2025), citado en la model card (enlace al paper no disponible en la informacion proporcionada)
