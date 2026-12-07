# adpretko/celerity-906m-8k-tpp-ablation-ad0-tpp64

## Resumen

Celerity 906M 8K es un checkpoint de la familia Celerity, un conjunto de modelos de lenguaje entrenados por Cerebras en sus sistemas CSX y publicados por el usuario adpretko en Hugging Face. Este checkpoint concreto forma parte de una ablación (identificada como `ad0_ild_tpp64`) cuyo objetivo es estudiar el efecto del dropout de atención con una programación lineal dependiente de la capa, con un endpoint de dropout igual a 0. El modelo tiene aproximadamente 906 millones de parámetros y una longitud máxima de secuencia de 8192 tokens.

El entrenamiento se realizó sobre 58 010 763 264 tokens (unos 58 000 millones), lo que corresponde a 64 tokens por parámetro nominal, partiendo del dataset CommonPile aumentado con un pool TPP de 103 000 millones de tokens barajado globalmente. Se emplearon 4 sistemas CSX y 57 108 pasos de entrenamiento con un batch global de 124.

La relevancia de este checkpoint es fundamentalmente de investigación: al tratarse de una ablación concreta dentro de un barrido experimental, permite reproducir y comparar el efecto de distintas tasas de dropout de atención sobre el rendimiento final. No es un modelo orientado a producción ni cuenta con una model card descriptiva de capacidades, licencia o idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Celerity, entrenado en Cerebras CSX) |
| Parametros totales | 906M (aproximado, segun el nombre del checkpoint) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (custom_code, requiere trust_remote_code=True) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de la familia Celerity, un transformer decoder-only con embeddings posicionales de tipo ALiBi, lo que permite extrapolación posicional más allá de la longitud vista en entrenamiento. La longitud máxima de secuencia configurada es de 8192 tokens. No se aplican técnicas de regularización estructural como residual dropout (0.0), stochastic depth (0.0) ni LayerDrop (0.0); el único mecanismo de regularización destacable es el dropout de atención, cuyo endpoint en esta ablación es 0 con una programación lineal dependiente de la capa.

El entrenamiento se llevó a cabo sobre 4 sistemas Cerebras CSX con un batch global de 124, una tasa de aprendizaje pico de 0.15, weight decay de 0.0011967 y un tau_ema de 0.0975. Se procesaron 58 010 763 264 tokens en 57 108 pasos. El dataset es CommonPile aumentado con un pool TPP de 103 000 millones de tokens barajado globalmente, con posible repetición limitada en la porción de Pressbooks. El runtime de origen es cbcore 2.6.0 y el checkpoint se convirtió al formato de Hugging Face mediante el commit `0e3d5d375695293479df9d2a3717f05f71a345b4`. No se documenta en la información disponible el uso de RLHF, DPO ni otras fases de alineación posteriores al preentrenamiento.

## Capacidades

- Generación de texto autoregresiva propia de un modelo decoder-only preentrenado.
- Razonamiento y conocimiento general derivados del preentrenamiento sobre CommonPile.
- Capacidad multilingüe: no disponible en la información proporcionada; depende de la composición de CommonPile, no documentada aquí.
- Tool calling / function calling: no disponible; no se documenta entrenamiento específico para ello.
- Soporte de agentes y razonamiento multi-paso: no disponible; al ser un checkpoint de preentrenamiento sin alineación documentada, no se garantiza.
- Modo thinking: no disponible.
- Visión o audio: no disponible; el modelo es exclusivamente de texto según la información disponible.
- Capacidad de contexto largo: ventana de 8192 tokens con ALiBi.

## Casos de uso

- Investigación sobre regularización: el checkpoint permite reproducir el efecto de la ablación de dropout de atención (endpoint 0, programación lineal por capa) frente a otras configuraciones del barrido, comparando curvas de pérdida y métricas downstream.
- Reproducibilidad de experimentos Cerebras: sirve para validar pipelines de conversión desde el formato `.mdl` de Cerebras al formato Hugging Face, usando el commit de conversión documentado.
- Fine-tuning supervisado en dominios concretos: con 906M de parámetros y contexto de 8192 tokens, es viable ajustarlo en una sola GPU para tareas de clasificación, extracción o generación especializada.
- Generación de texto con contexto medio-largo: tareas como resumen de documentos de hasta 8K tokens o generación condicionada por pasajes extensos, aprovechando ALiBi.
- Base para estudios de escalado y tokens por parámetro: al estar entrenado con 64 tokens por parámetro nominal, permite analizar el equilibrio entre tamaño y datos en modelos de menos de 1000M.
- Evaluación comparativa de checkpoints intermedios: útil para estudiar la evolución del modelo a lo largo de los 57 108 pasos y su convergencia.
- Prototipado de pipelines de inferencia con `trust_remote_code=True`: sirve para validar la integración del código personalizado del modelo en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 1,8 GB solo para pesos (coherente con el tamaño del repo de 1,8 GB), más overhead de activaciones y caché KV; con contexto de 8192 tokens la caché KV añade varios cientos de MB según la configuración de cabezas.
- VRAM estimada en cuantización de 8 bits: aproximadamente 0,9-1,0 GB para pesos; en 4 bits, en torno a 0,5 GB (estimaciones teóricas, no verificadas para este checkpoint).
- GPU recomendadas: cualquier GPU consumer moderna con al menos 8 GB (RTX 3060, RTX 4060, RTX 4090) es suficiente para inferencia en precisión reducida; para fine-tuning completo se recomienda A100 40/80 GB o H100.
- Cabe en GPU consumer: sí, previsiblemente en la mayoría de tarjetas con 8 GB o más, dado el tamaño de 906M.
- Opciones de despliegue: PyTorch nativo con `trust_remote_code=True` es la vía documentada; la compatibilidad con vLLM, llama.cpp, Ollama o TGI no está confirmada en la información disponible y requeriría conversión a GGUF o soporte del código custom.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Celerity 906M 8K (este checkpoint) | 906M | 8192 | no disponible | Hugging Face, requiere trust_remote_code |
| Modelos de ~1B de la familia Llama (p. ej. Llama 3.2 1B) | ~1,2B | 128K | licencia comunitaria Llama | Hugging Face, ampliamente soportado |
| Modelos de ~1B de la familia Qwen (p. ej. Qwen2.5 1.5B) | ~1,5B | 32K | Apache 2.0 en varias versiones | Hugging Face, ecosistema amplio |
| Modelos de ~1B de la familia Gemma (p. ej. Gemma 2 2B) | ~2,6B | 8K | licencia Gemma | Hugging Face |

La comparación directa de rendimiento no es posible porque este checkpoint no publica benchmarks. Frente a las alternativas citadas, su principal diferencia es el origen (entrenamiento en Cerebras CSX), el uso de ALiBi en lugar de RoPE y su naturaleza de checkpoint de ablación, no de modelo listo para producción.

## Limitaciones y advertencias

- No se documenta licencia, por lo que el uso comercial no está garantizado y requiere contactar con el autor.
- Es un checkpoint de ablación experimental, no un modelo alineado ni ajustado con instrucciones; su comportamiento en diálogo o seguimiento de instrucciones no está garantizado.
- Riesgo de alucinación y de generar contenido sesgado o tóxico, propio de un modelo preentrenado sobre CommonPile sin filtrado posterior documentado.
- Idiomas soportados no documentados; el rendimiento fuera del inglés puede ser limitado según la composición del corpus.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio; conviene auditar el código antes de usarlo en producción.
- El dropout de atención se desactiva con `model.eval()`; usarlo en modo entrenamiento sin control puede alterar el comportamiento esperado.
- Posible repetición limitada de datos en la porción de Pressbooks del dataset, lo que puede afectar a la calidad en ese dominio.
- Sin benchmarks publicados, no hay evidencia cuantitativa de su calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-906m-8k-tpp-ablation-ad0-tpp64
- Repositorio de Cerebras (referencia de la familia Celerity): no disponible en la información proporcionada
- Paper o blog del experimento: no disponible en la información proporcionada
