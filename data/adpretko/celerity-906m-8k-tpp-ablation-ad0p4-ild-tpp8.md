# adpretko/celerity-906m-8k-tpp-ablation-ad0p4-ild-tpp8

## Resumen

Celerity 906M 8K es un checkpoint de investigación de la familia Celerity, un conjunto de modelos de lenguaje entrenados por Cerebras en sus sistemas CSX y publicados en Hugging Face por el usuario adpretko. Esta variante concreta corresponde a un experimento de ablación denominado `ad0.4_ild_tpp8`, en el que se estudia el efecto de un esquema de attention dropout dependiente de la capa (con un valor final de 0,4 y escalado lineal) sobre un modelo de aproximadamente 906 millones de parámetros entrenado con 8 tokens por parámetro (TPP).

El modelo emplea una arquitectura transformer con embeddings posicionales ALiBi y una longitud máxima de secuencia de 8192 tokens. Se entrenó sobre un pool de CommonPile de 103 mil millones de tokens con barajado global, y el checkpoint publicado corresponde al paso 17022, tras haber consumido unos 7250 millones de tokens. El objetivo de este tipo de ablaciones es aislar el impacto de decisiones de regularización y schedule de entrenamiento, no ofrecer un modelo listo para producción.

Por su naturaleza experimental, la ficha debe interpretarse como documentación de un artefacto de investigación: no hay model card orientada a uso, ni datos de benchmarks, ni licencia declarada. Es relevante para quienes estudian dinámicas de entrenamiento a gran escala en hardware Cerebras y quieren reproducir o comparar configuraciones de dropout y TPP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con embeddings posicionales ALiBi |
| Parametros totales | 906M (según el nombre del checkpoint) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos PyTorch con código personalizado (`trust_remote_code=True`) |
| Tokens de entrenamiento | 7 251 099 648 |
| Tokens por parametro (nominal) | 8 |
| Pasos de entrenamiento | 17022 |
| Batch global | 52 |
| Learning rate pico | 0.15 |
| Weight decay | 0.0014194912478198078 |
| tau_ema | 0.275908725849691 |
| Attention dropout (extremo) | 0.4, con escalado lineal por capa |
| Residual dropout | 0.0 |
| Stochastic depth | 0.0 |
| LayerDrop | 0.0 |
| Sistema de entrenamiento | 4 sistemas CSX (Cerebras), runtime cbcore 2.6.0 |
| Dataset | CommonPile, pool TPP de 103B tokens barajado globalmente |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con embeddings posicionales ALiBi en lugar de posiciones aprendidas o rotatorias, lo que permite extrapolación relativa de longitud dentro de la ventana de 8192 tokens. La innovación principal de este checkpoint no está en la arquitectura, sino en el esquema de regularización: el attention dropout no es uniforme, sino que sigue un schedule lineal por capa cuyo extremo es 0,4. La model card advierte explícitamente que ese 0,4 es el punto final de una programación dependiente de la capa, no una probabilidad constante. El dropout se desactiva con `model.eval()`.

El entrenamiento se realizó en 4 sistemas CSX de Cerebras durante 17022 pasos, con un batch global de 52 y un learning rate pico de 0,15. El dataset es CommonPile, aumentado con un pool TPP de 103B tokens barajado globalmente, con posible repetición limitada para Pressbooks. El objetivo nominal era de 8 tokens por parámetro, aunque los tokens efectivamente consumidos (unos 7250 millones) quedan por debajo de ese objetivo para un modelo de 906M. No se documentan fases de RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generación de texto autoregresiva con contexto de hasta 8192 tokens.
- Modelado de lenguaje base; no se documenta ajuste por instrucciones ni modo de razonamiento.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no documentadas; el dataset CommonPile es mayoritariamente inglés.
- Capacidades especiales (visión, audio, thinking mode): no disponibles.
- Uso previsto como checkpoint de investigación para análisis de ablaciones, no como modelo de producción.

## Casos de uso

- Estudio de ablaciones de dropout: comparar este checkpoint (`ad0.4_ild_tpp8`) con otras variantes de la misma familia para medir el impacto del attention dropout dependiente de la capa en la pérdida de validación y en la calidad de generación.
- Investigación sobre leyes de escalado: usar los 7250 millones de tokens y 906M de parámetros como punto de datos para ajustar curvas de escalado en regímenes de TPP bajos.
- Evaluación de ALiBi en contextos largos: probar la degradación de perplejidad más allá de la ventana de entrenamiento de 8192 tokens para caracterizar la extrapolación posicional.
- Reproducibilidad de entrenamiento en Cerebras: servir como referencia para validar pipelines de conversión desde `checkpoint_17022.mdl` al formato Hugging Face con el commit de conversión indicado.
- Generación de texto base para experimentos controlados: usar el modelo como línea base en tareas de continuación de texto donde se quiera aislar el efecto de la regularización sin contaminación de RLHF.
- Docencia e investigación académica: material para cursos sobre entrenamiento distribuido y regularización en modelos de menos de 1000M de parámetros que caben en una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,8 GB de pesos más overhead de activaciones y KV cache; en la práctica, entre 3 y 5 GB para contextos moderados.
- VRAM estimada en fp32: unos 3,6 GB solo de pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más; también en GPUs integradas con suficiente memoria compartida para contextos cortos.
- Opciones de despliegue: requiere `trust_remote_code=True` y código personalizado del repositorio; no se garantiza compatibilidad directa con vLLM, llama.cpp, Ollama o TGI sin conversión previa a GGUF o a un formato estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Celerity 906M 8K (este) | 906M | 8192 | no disponible | Hugging Face, código personalizado |
| Pythia 1B | 1000M | 2048 | Apache 2.0 | Hugging Face, transformers estándar |
| OLMo 1B | 1000M | 2048 | Apache 2.0 | Hugging Face, transformers estándar |
| TinyLlama 1.1B | 1100M | 2048 | Apache 2.0 | Hugging Face, transformers estándar |

La comparación es aproximada: los tres modelos alternativos tienen licencias permisivas, formatos estándar y documentación de benchmarks, mientras que este checkpoint carece de todo ello y está pensado para investigación de ablaciones.

## Limitaciones y advertencias

- Checkpoint experimental de ablación: no está ajustado por instrucciones ni alineado; las respuestas pueden ser incoherentes o repetitivas.
- Sin licencia declarada: no se puede asumir uso comercial permitido; contactar con el autor antes de cualquier despliegue.
- Riesgo de alucinación alto por ser un modelo base de 906M entrenado con pocos tokens por parámetro.
- Sesgos desconocidos: el dataset CommonPile y el pool TPP no están documentados en detalle en la model card.
- Idiomas no documentados; el entrenamiento probablemente está dominado por inglés.
- Requiere `trust_remote_code=True` y ejecuta código personalizado del repositorio: revisar el código antes de cargarlo en entornos sensibles.
- El attention dropout de 0,4 es un extremo de un schedule lineal, no una probabilidad uniforme; no interpretarlo como tal en experimentos.
- Posible repetición limitada de datos de Pressbooks en el pool de entrenamiento, lo que puede sesgar la distribución efectiva.
- No hay garantía de compatibilidad con herramientas estándar de inferencia sin conversión previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adpretko/celerity-906m-8k-tpp-ablation-ad0p4-ild-tpp8
- Cerebras (organización): https://huggingface.co/cerebras
- CommonPile (dataset): no disponible en la información proporcionada
- Commit de conversión: `0e3d5d375695293479df9d2a3717f05f71a345b4`
- Paper o blog del modelo: no disponible en la información proporcionada
