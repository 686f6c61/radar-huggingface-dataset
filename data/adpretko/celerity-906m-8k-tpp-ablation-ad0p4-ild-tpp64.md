# adpretko/celerity-906m-8k-tpp-ablation-ad0p4-ild-tpp64

## Resumen

Celerity 906M 8K es un checkpoint de la familia Celerity, un modelo de lenguaje de aproximadamente 906 millones de parámetros entrenado por Cerebras y publicado en Hugging Face por el usuario adpretko. Se trata concretamente de una ablación de un experimento de entrenamiento a gran escala centrado en el efecto del *tokens per parameter* (TPP) y de un esquema de *attention dropout* dependiente de la capa. El identificador del repositorio (`ad0p4-ild-tpp64`) codifica los hiperparámetros del experimento: dropout de atención final de 0,4 con escalado lineal por capa y 64 tokens por parámetro nominales.

El modelo ha sido entrenado sobre CommonPile, un corpus de datos abiertos, con un total de 58 010 763 264 tokens de entrenamiento distribuidos en 57 108 pasos y un tamaño de lote global de 124. Emplea embeddings posicionales ALiBi y una longitud máxima de secuencia de 8192 tokens, lo que lo sitúa en la gama de modelos pequeños con contexto largo orientados a investigación sobre eficiencia de entrenamiento más que a despliegue comercial.

Su relevancia es fundamentalmente experimental: al ser una ablación concreta de un estudio más amplio, permite a investigadores reproducir y analizar el impacto de la tasa de dropout de atención y del régimen de tokens por parámetro en un transformer de escala media. No es un modelo pensado para producción ni para tareas de usuario final, sino una pieza de un conjunto de experimentos científicos sobre entrenamiento de LLM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con embeddings posicionales ALiBi (implementación personalizada, `custom_code`) |
| Parámetros totales | ~906 M (según nombre del modelo) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos PyTorch (`pytorch`); requiere `trust_remote_code=True` |
| Tamaño del repositorio | 1,8 GB |
| Tokens de entrenamiento | 58 010 763 264 |
| Pasos de entrenamiento | 57 108 |
| Batch global | 124 |
| Learning rate pico | 0,15 |
| Weight decay | 0,0011967166900174744 |
| tau_ema | 0,09754846551842833 |
| Dropout de atención (extremo) | 0,4 con escalado lineal por capa |
| Dropout residual | 0,0 |
| Stochastic depth | 0,0 |
| LayerDrop | 0,0 |
| Dataset | CommonPile (pool TPP de 103 B tokens, barajado global) |
| Runtime de origen | cbcore 2.6.0 |
| Sistemas CSX | 4 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con embeddings posicionales ALiBi, una elección que favorece la extrapolación a secuencias largas y que aquí se combina con una ventana máxima de 8192 tokens. La innovación técnica central del checkpoint no está en la arquitectura sino en el régimen de entrenamiento: se trata de una ablación que estudia el efecto de un *attention dropout* dependiente de la capa, con una tasa final de 0,4 que decae linealmente hacia las capas inferiores (el autor aclara explícitamente que los valores no nulos son extremos de una programación lineal, no probabilidades uniformes). El resto de regularizadores están desactivados: dropout residual 0,0, stochastic depth 0,0 y LayerDrop 0,0.

El entrenamiento se realizó sobre CommonPile, un corpus de datos abiertos, con un pool de 103 B tokens barajado globalmente y cierta repetición posible en la porción de Pressbooks. Se completaron 57 108 pasos con un batch global de 124, un learning rate pico de 0,15 y weight decay de 0,0011967, acumulando 58 010 763 264 tokens vistos, lo que corresponde a 64 tokens por parámetro nominal (TPP64). El checkpoint se ejecutó originalmente en 4 sistemas CSX de Cerebras con el runtime cbcore 2.6.0 y se convirtió a formato Hugging Face mediante un commit concreto del conversor. No se documenta en la información disponible el uso de RLHF, DPO ni fases de alineación posteriores.

## Capacidades

- Generación de texto autoregresiva con contexto de hasta 8192 tokens.
- Modelado de lenguaje base; no se documenta ajuste por instrucciones ni alineación.
- Razonamiento y matemáticas: no se documenta capacitación específica ni resultados.
- Generación de código: no se documenta capacitación específica.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no documentadas; el dataset base (CommonPile) es mayoritariamente en inglés, pero no se confirma.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.
- Evaluación: el autor indica que el dropout se desactiva con `model.eval()` durante la evaluación ordinaria.

## Casos de uso

- Investigación sobre eficiencia de entrenamiento: el checkpoint permite reproducir el efecto del *attention dropout* dependiente de la capa y del régimen TPP64 en un transformer de ~900 M, comparándolo con otras ablaciones de la misma familia.
- Estudios de extrapolación posicional con ALiBi: al usar ALiBi y 8192 tokens de contexto, sirve para analizar el comportamiento en secuencias largas frente a modelos con RoPE.
- Baseline en experimentos de scaling laws: con 58 B tokens vistos y 906 M de parámetros, es un punto de referencia útil para curvas de pérdida frente a tokens por parámetro.
- Generación de texto de dominio general en entornos de laboratorio: puede emplearse para completar texto o generar borradores sobre el corpus CommonPile, siempre con revisión humana.
- Fine-tuning académico: su tamaño (1,8 GB en pesos) permite ajustarlo en una sola GPU de gama alta para tareas de clasificación o generación específicas.
- Reproducibilidad de pipelines Cerebras: el checkpoint documenta runtime, sistemas y commit del conversor, lo que facilita replicar el flujo de conversión a Hugging Face.
- Docencia sobre entrenamiento de LLM: útil para ilustrar el impacto de hiperparámetros como dropout de atención, weight decay y tau_ema en un modelo de escala manejable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,8 GB de pesos más overhead de activaciones y caché KV; en la práctica, entre 3 y 4 GB para secuencias cortas.
- VRAM estimada en cuantización de 8 bits: ~1 GB de pesos; en 4 bits: ~0,5 GB (no se documentan cuantizaciones oficiales).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 6 GB o más.
- Opciones de despliegue: requiere `trust_remote_code=True` por el código personalizado; compatible con PyTorch nativo y, previsiblemente, con frameworks que soporten `custom_code` (no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Celerity 906M 8K (este) | ~906 M | 8192 | no disponible | Hugging Face | Ablación de investigación Cerebras |
| Pythia 1B | ~1 B | 2048 | Apache 2.0 | Hugging Face | Suite de investigación con checkpoints intermedios |
| OLMo 1B | ~1 B | 2048 | Apache 2.0 | Hugging Face | Modelo abierto con datos y recetas publicadas |
| TinyLlama 1.1B | ~1,1 B | 2048 | Apache 2.0 | Hugging Face | Entrenado con 3 T tokens, orientado a uso general |

La comparación se ofrece a título orientativo: no hay datos de benchmarks del modelo Celerity en la información disponible, por lo que no puede establecerse una comparación de rendimiento cuantitativa.

## Limitaciones y advertencias

- Modelo base sin alineación: no se documenta ajuste por instrucciones, RLHF ni DPO, por lo que puede generar contenido inapropiado o poco útil en formato conversacional.
- Riesgo de alucinación: al ser un modelo de lenguaje base de ~900 M, la probabilidad de generar afirmaciones falsas es alta, especialmente fuera del dominio de CommonPile.
- Sesgos: el corpus CommonPile puede contener sesgos de género, raza o ideología; no se documenta ningún proceso de mitigación.
- Idiomas: no se confirma el soporte multilingüe; es probable que el rendimiento fuera del inglés sea limitado.
- Licencia: no disponible, lo que impide confirmar si se permite uso comercial; debe consultarse con el autor antes de cualquier despliegue productivo.
- Código personalizado: requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene auditar la implementación antes de usarlo en entornos sensibles.
- Naturaleza experimental: es una ablación concreta de un estudio, no un modelo validado para producción; no hay benchmarks publicados que respalden su calidad.
- Contexto largo: aunque soporta 8192 tokens, no se documenta su rendimiento efectivo en secuencias largas; ALiBi ayuda pero no garantiza calidad.
- Dropout de atención: el valor 0,4 es un extremo de una programación lineal, no una probabilidad uniforme; interpretarlo mal puede llevar a conclusiones erróneas en experimentos.

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-906m-8k-tpp-ablation-ad0p4-ild-tpp64
- Model card del autor: incluida en la página de Hugging Face del modelo
- Cerebras (organización): https://www.cerebras.ai
- CommonPile (dataset): no se proporciona enlace directo en la información disponible
- Conversor (commit): `0e3d5d375695293479df9d2a3717f05f71a345b4` (no se proporciona URL)
