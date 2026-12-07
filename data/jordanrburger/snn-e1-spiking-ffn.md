# jordanrburger/snn-e1-spiking-ffn

## Resumen

`jordanrburger/snn-e1-spiking-ffn` es un repositorio de investigación publicado por Jordan R. Burger que contiene cuatro modelos Transformer de 5,8 millones de parámetros entrenados desde cero sobre el dataset TinyStories. Su particularidad es que los cuatro son idénticos salvo por la función de activación de las capas feed-forward: uno emplea neuronas de pico (spiking, LIF con integración de 4 pasos), y los otros tres actúan como controles densos (GELU, ReLU con penalización L1 y ReLU cuantizado). El objetivo es aislar qué aportan los picos frente a la mera dispersión o la cuantización.

El resultado es deliberadamente un "negative result": tras 200 millones de tokens de entrenamiento, el modelo spiking obtiene una pérdida de validación un 3,99 % peor que GELU, y un ReLU disperso equivalente lo supera en un 3,31 % entrenando 3,3 veces más rápido. La capa spiking, al no tener estado entre tokens, se comporta en la práctica como una activación cuantizada de 5 niveles. Es relevante para investigadores que evalúan la viabilidad de SNN en lenguaje, porque demuestra que la comparación honesta exige controles de dispersión y cuantización, no solo un baseline denso.

Los modelos son diminutos (5,8 M de parámetros, contexto corto, solo inglés, entrenados sobre TinyStories) y no están pensados para producción: son artefactos de experimentación reproducibles bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (definición en `code/snnlib.py`), variantes con activación feed-forward spiking (LIF, 4 pasos) y controles densos (GELU, ReLU+L1, ReLU cuantizado) |
| Parametros totales | 5.839.360 (GELU, ReLU+L1, ReLU cuantizado); 5.845.504 (spiking) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | no disponible; el repo incluye una variante con activación ReLU cuantizada a 5 niveles, no pesos cuantizados |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (metadatos de configuración embebidos en la cabecera del archivo) |

## Arquitectura y entrenamiento

Se trata de cuatro Transformers decoder-only de 5,8 M de parámetros entrenados desde cero sobre TinyStories (dataset de cuentos infantiles sintéticos de Ronen Eldan). La única diferencia entre ellos es la activación de las capas feed-forward. La variante spiking usa el recuento de picos de una neurona leaky integrate-and-fire a lo largo de 4 pasos temporales, sin estado recurrente entre tokens; por eso se comporta como una activación cuantizada de 5 niveles. Los controles son GELU denso, ReLU con penalización L1 (λ = 0,01) para forzar dispersión, y ReLU recortado a [0, 4] y redondeado para imitar la cuantización.

Todos los modelos vieron los mismos 200 millones de tokens en el mismo orden. No se menciona RLHF, DPO ni ajuste fino posterior. La innovación metodológica es el diseño experimental: controles que igualan la dispersión (ReLU+L1, 92,4 % de silencio) y la cuantización (ReLU cuantizado, 5 niveles) del modelo spiking (90,4 % de silencio), algo que las comparaciones habituales con un baseline denso no permiten. No hay medición de consumo energético.

## Capacidades

- Generación de texto en inglés a nivel de cuento infantil (dominio TinyStories).
- Continuación de prompts cortos; el snippet de la model card muestra carga de pesos y continuación de una frase.
- Activación feed-forward dispersa (90,4 % de ceros en el modelo spiking) y comportamiento tipo cuantización de 5 niveles.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades multimodales (visión, audio), sin modo thinking.
- Multilingüe: no, solo inglés.
- Capacidad de razonamiento, matemáticas y código: no demostrada; el dominio de entrenamiento es narrativo y de vocabulario muy restringido.

## Casos de uso

- Reproducción de experimentos de dispersión y cuantización en activaciones: sirve para comparar de forma controlada una capa spiking frente a ReLU+L1 y ReLU cuantizado, con los cuatro checkpoints ya entrenados y pesos listos para cargar.
- Investigación sobre SNN en procesamiento de lenguaje: punto de partida para añadir estado temporal entre tokens o dinámicas LIF más ricas y medir si el resultado cambia respecto a este baseline sin estado.
- Docencia y divulgación: los modelos son lo bastante pequeños para correr en CPU y mostrar en clase cómo se comporta una red con neuronas de pico frente a activaciones convencionales.
- Estudio de eficiencia energética en neuromórfico: aunque no se midió consumo, el repo sirve para diseñar experimentos posteriores que sí lo cuantifiquen sobre hardware neuromórfico.
- Validación de pipelines de entrenamiento desde cero: los scripts y la clase `LM` de `code/snnlib.py` permiten reutilizar el setup para TinyStories con otras activaciones.
- Generación de texto de juguete: continuación de cuentos infantiles con fines de prueba, no para aplicaciones reales.
- Análisis de unidades muertas y silencio: útil para estudiar la relación entre dispersión, unidades muertas (6,8 % en spiking frente a 4,0 % en ReLU+L1) y pérdida de validación.

## Benchmarks y rendimiento

Resultados publicados en la model card. Pérdida de validación en nats por token sobre el split completo de TinyStories (4,88 M de tokens); todos vieron los mismos 200 M de tokens de entrenamiento.

| Modelo | Activación feed-forward | Parámetros | Pérdida validación | Diferencia vs GELU | Silencio | Unidades muertas | Velocidad entrenamiento |
|---|---|---|---|---|---|---|---|
| Dense GELU | GELU | 5.839.360 | 1,6570 | — | 0,0 % | 0,0 % | 1,00× |
| Sparse ReLU | ReLU + L1 (λ = 0,01) | 5.839.360 | 1,6678 | +0,65 % | 92,4 % | 4,0 % | 1,01× |
| Spiking | LIF, 4 pasos | 5.845.504 | 1,7230 | +3,99 % | 90,4 % | 6,8 % | 0,30× |
| Quantised ReLU | ReLU recortado [0,4] y redondeado | 5.839.360 | 1,7502 | +5,62 % | 84,9 % | 4,7 % | 1,04× |

Notas: la velocidad es relativa a GELU sobre una GPU Apple Silicon (53.558 tokens/s); el modelo spiking tardó 3,43 h frente a ~1 h de los densos. Silencio y unidades muertas medidas sobre los primeros 131.072 tokens de validación. Una sola semilla por modelo, sin barras de error. El gap del spiking frente a GELU se mantuvo entre el 4,2 % y el 4,8 % desde los 20 M de tokens.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 para cualquiera de los cuatro checkpoints (5,8 M de parámetros); el repo completo ocupa 0,4 GB.
- Cabe holgadamente en CPU y en cualquier GPU consumer (RTX 3060, RTX 4090, etc.).
- GPU recomendadas: ninguna en particular; el autor entrenó sobre GPU Apple Silicon a 53.558 tokens/s para el modelo GELU.
- Despliegue: PyTorch + safetensors + tokenizers; la clase `LM` se importa desde `code/snnlib.py` incluido en el repo. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput de inferencia: no disponibles; solo se reporta velocidad de entrenamiento.

## Comparativa con modelos similares

No se han publicado comparaciones con otros modelos en la información disponible más allá de los controles internos del propio repo. Como referencia, la comparación relevante es entre las cuatro variantes del mismo estudio:

| Modelo | Parámetros | Contexto | Pérdida validación | Licencia |
|---|---|---|---|---|
| Spiking (este) | 5.845.504 | no disponible | 1,7230 | apache-2.0 |
| Dense GELU (control) | 5.839.360 | no disponible | 1,6570 | apache-2.0 |
| Sparse ReLU (control) | 5.839.360 | no disponible | 1,6678 | apache-2.0 |
| Quantised ReLU (control) | 5.839.360 | no disponible | 1,7502 | apache-2.0 |

Modelos comparables de otros autores: no disponible.

## Limitaciones y advertencias

- Resultado negativo: el modelo spiking rinde peor que GELU y que un ReLU disperso equivalente; no debe presentarse como una mejora.
- Entrenamiento con una sola semilla por variante: no hay barras de error ni significación estadística.
- No se midió consumo energético, que es precisamente la motivación habitual de los SNN.
- Dominio muy restringido: TinyStories, inglés, vocabulario y sintaxis infantiles; no generaliza a otros dominios.
- Longitud de contexto no documentada en la información disponible.
- Sin estado entre tokens: la capa spiking equivale funcionalmente a una cuantización de 5 niveles, lo que limita extraer conclusiones sobre SNN con dinámica temporal real.
- Riesgo de alucinación y sesgos: no evaluados; al ser un modelo de juguete, la generación es de baja calidad fuera del dominio.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no es apto para producción por tamaño, dominio y rendimiento.
- El código de inferencia depende de `code/snnlib.py` del propio repo; no hay integración con ecosistemas estándar (transformers, vLLM).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jordanrburger/snn-e1-spiking-ffn
- Repo relacionado `gemma3-270m-continual-memory`: https://huggingface.co/jordanrburger/gemma3-270m-continual-memory
- Repo relacionado `qwen2.5-1.5b-continual-memory`: https://huggingface.co/jordanrburger/qwen2.5-1.5b-continual-memory
- Repo relacionado `continual-editing-topk-saes`: https://huggingface.co/jordanrburger/continual-editing-topk-saes
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Paper referenciado (arXiv 2409.08290): https://arxiv.org/abs/2409.08290
- Paper referenciado (arXiv 2311.10802): https://arxiv.org/abs/2311.10802
- Paper referenciado (arXiv 2505.11151): https://arxiv.org/abs/2505.11151
