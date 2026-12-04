# adpretko/celerity-504m-8k-tpp-ablation-ad0p4-ild-tpp4

## Resumen

Celerity 504M 8K es un checkpoint de investigación de la familia Celerity, entrenado por Cerebras y convertido posteriormente al formato de Hugging Face por el usuario adpretko. Se trata de un modelo de lenguaje tipo transformer decoder con 504 millones de parámetros y una longitud máxima de secuencia de 8192 tokens, posicionado en el segmento de modelos pequeños orientados a experimentación controlada más que a despliegue en producción.

El checkpoint corresponde al experimento de ablación `ad0.4_ild_tpp4`, cuyo eje central es el estudio de schedules de attention dropout dependientes de la capa (escala lineal, endpoint 0.4). Se entrenó sobre un pool de CommonPile aumentado con un conjunto globalmente barajado de 103 mil millones de tokens (TPP), con 6823 pasos de entrenamiento y un total de 2.012.184.576 tokens vistos, es decir, aproximadamente 4 tokens por parámetro nominal.

Su relevancia es acotada y específica: sirve como referencia reproducible para quienes investigan el efecto del dropout en atención, el uso de ALiBi para extensión de contexto y el entrenamiento de modelos pequeños sobre corpus curados como CommonPile. No es un modelo pensado para uso comercial ni para tareas generales de producción, y su model card no documenta evaluaciones de capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Celerity), embeddings posicionales ALiBi |
| Parametros totales | 504 millones (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible (pesos en formato nativo PyTorch) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (custom_code, requiere trust_remote_code=True) |
| Tamano del repositorio | 1.0 GB |
| Dropout de atencion | endpoint 0.4, schedule lineal por capa |
| Dropout residual | 0.0 |
| Stochastic depth / LayerDrop | 0.0 / 0.0 |
| Tokens de entrenamiento | 2.012.184.576 |
| Tokens por parametro (nominal) | 4 |
| Pasos de entrenamiento | 6823 |
| Batch global | 36 |
| Learning rate pico | 0.15 |
| Weight decay | 0.002504107311062507 |
| tau_ema | 0.3901938620737132 |
| Sistema de entrenamiento | Cerebras CSX (2 sistemas), runtime cbcore 2.6.0 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder con embeddings posicionales de tipo ALiBi, lo que permite manejar secuencias de hasta 8192 tokens sin embeddings posicionales aprendidos. La innovación metodológica del checkpoint no está en la arquitectura sino en el régimen de regularización: el dropout de atención no es uniforme, sino que sigue un schedule lineal dependiente de la capa con endpoint 0.4. Es decir, las capas profundas reciben tasas de dropout de atención más altas que las superficiales, según una interpolación lineal. El resto de regularizadores están desactivados: dropout residual a 0.0, stochastic depth a 0.0 y LayerDrop a 0.0.

El entrenamiento se realizó sobre CommonPile, un corpus abierto, aumentado con un pool TPP de 103 mil millones de tokens barajado globalmente; la model card advierte de posible repetición limitada para la porción de Pressbooks. Se completaron 6823 pasos con un batch global de 36 y un learning rate pico de 0.15, lo que arroja los 2.012 millones de tokens efectivos. No se documenta en la información disponible el uso de RLHF, DPO ni fases de ajuste fino posteriores al preentrenamiento. El checkpoint se convirtió desde el formato nativo de Cerebras (`checkpoint_6823.mdl`) mediante un conversor con commit `0e3d5d375695293479df9d2a3717f05f71a345b4`.

## Capacidades

- Generación de texto autoregresiva propia de un transformer decoder preentrenado.
- Manejo de contexto largo de hasta 8192 tokens gracias a ALiBi.
- Capacidad multilingüe: no documentada; depende de la composición de CommonPile, no especificada en la model card.
- Tool calling / function calling: no documentado.
- Razonamiento multi-paso o modo agente: no documentado.
- Modo thinking, visión o audio: no disponible.
- El modelo está pensado como artefacto de ablación; sus capacidades funcionales no han sido evaluadas ni publicadas.

## Casos de uso

- Investigación sobre regularización en atención: el checkpoint permite reproducir y comparar el efecto del schedule lineal de attention dropout con endpoint 0.4 frente a configuraciones uniformes o sin dropout, usando el mismo corpus y presupuesto de tokens.
- Estudios de escalado de contexto con ALiBi: sirve para analizar cómo se comporta un modelo de 504M con ventana de 8192 tokens en tareas de recuperación de información dentro del contexto.
- Reproducibilidad de entrenamientos en Cerebras: al documentar runtime (cbcore 2.6.0), número de sistemas CSX y commit del conversor, el checkpoint es útil para validar pipelines de entrenamiento y conversión en hardware Cerebras.
- Baseline en experimentos de corpus: CommonPile como fuente permite usarlo como referencia para comparar mezclas de datos o técnicas de deduplicación en modelos pequeños.
- Docencia y formación: un modelo de 504M con contexto de 8K es manejable en laboratorios académicos para ilustrar el efecto de hiperparámetros de regularización.
- Pruebas de infraestructura de inferencia: útil para validar pipelines de carga con `trust_remote_code=True`, integración de código personalizado y despliegue de checkpoints no estándar en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión nativa (fp32): aproximadamente 2 GB solo para pesos, más overhead de activaciones y caché KV para 8192 tokens.
- VRAM estimada en fp16/bf16: alrededor de 1 GB para pesos, más caché KV; viable en GPUs consumer con 8 GB o más.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para contexto completo en fp16; A100 o H100 no son necesarias pero aceleran el procesamiento por lotes.
- Cabe en GPUs consumer: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores, siempre que se gestione la caché KV para 8192 tokens.
- Opciones de despliegue: al requerir `trust_remote_code=True` y código personalizado, la integración con vLLM, TGI o llama.cpp no está garantizada; el camino más directo es PyTorch con Transformers y el código del repositorio.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Celerity 504M 8K (este) | ~504M | 8192 | no disponible | Hugging Face, custom_code | Checkpoint de ablación, sin benchmarks |
| Pythia 410M | 410M | 2048 | Apache 2.0 | Hugging Face, transformers nativo | Suite de investigación con benchmarks publicados |
| GPT-2 medium | 355M | 1024 | MIT | Hugging Face, transformers nativo | Referencia histórica, ampliamente evaluado |
| TinyLlama 1.1B | 1.1B | 2048 | Apache 2.0 | Hugging Face, transformers nativo | Mayor tamaño y contexto menor |

La comparación es aproximada: los modelos alternativos tienen benchmarks públicos y licencias claras, mientras que este checkpoint carece de ambos. La ventaja diferencial es su contexto de 8192 tokens y su carácter de artefacto de ablación reproducible; la desventaja es la ausencia de evaluaciones y de licencia declarada.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia de rendimiento en MMLU, HumanEval, GSM8K ni tareas similares.
- Licencia no disponible: no puede asumirse uso comercial; debe contactarse con el autor o con Cerebras antes de cualquier despliegue productivo.
- Idiomas soportados no documentados: la cobertura lingüística depende de CommonPile y no está caracterizada.
- Riesgo elevado de alucinación y de generación incoherente en tareas abiertas, dado el bajo presupuesto de entrenamiento (4 tokens por parámetro nominal) y el tamaño reducido.
- Requiere `trust_remote_code=True`: implica ejecutar código personalizado del repositorio, con el riesgo de seguridad asociado.
- No es compatible de forma garantizada con motores de inferencia estándar (vLLM, llama.cpp, TGI) sin adaptación.
- El schedule de attention dropout con endpoint 0.4 está desactivado en `model.eval()`; cualquier evaluación debe hacerse en modo eval para reproducir el comportamiento previsto.
- Posible repetición limitada de datos de Pressbooks en el corpus, lo que puede introducir sesgos de memorización en ese subconjunto.
- Sin información sobre sesgos, filtrado de datos tóxicos ni alineación; no apto para aplicaciones orientadas a usuarios finales sin evaluación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adpretko/celerity-504m-8k-tpp-ablation-ad0p4-ild-tpp4
- CommonPile (corpus de entrenamiento): no disponible en la informacion proporcionada
- Cerebras (organización entrenadora): no disponible en la informacion proporcionada
- Paper o blog del experimento: no disponible en la informacion proporcionada
