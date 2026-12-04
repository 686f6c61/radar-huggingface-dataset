# adpretko/celerity-504m-8k-tpp-ablation-ad0p8-ild-tpp4

## Resumen

Celerity 504M 8K es un checkpoint de la familia Celerity, entrenado por Cerebras y convertido al formato de Hugging Face por el usuario adpretko. Se trata de un modelo de lenguaje de aproximadamente 504 millones de parametros con una longitud de contexto maxima de 8192 tokens, disenado como parte de un experimento de ablacion sobre tecnicas de entrenamiento (TPP, tokens per parameter) y schedules de attention dropout. El identificador del repositorio (`ad0p8-ild-tpp4`) refleja la configuracion concreta: attention dropout endpoint de 0.8 con escalado lineal por capa y 4 tokens por parametro nominales.

El modelo se entreno sobre CommonPile, un pool de datos globalmente barajado de 103 mil millones de tokens, con un total de 2.012.184.576 tokens procesados en 6823 pasos. Emplea embeddings posicionales ALiBi en lugar de posiciones aprendidas o RoPE, lo que le permite manejar secuencias de hasta 8192 tokens. El checkpoint se distribuye con codigo personalizado (`trust_remote_code=True`), lo que implica que la arquitectura debe cargarse con la implementacion incluida en el repositorio.

Su relevancia es acotada: se trata de un artefacto de investigacion procedente de un experimento de ablacion, no de un modelo orientado a produccion. No dispone de model card con benchmarks, idiomas declarados ni licencia especificada, y su pipeline no esta definido. Resulta util para reproducir experimentos de entrenamiento de Cerebras o para estudiar el efecto de schedules de dropout en modelos de ~500M, pero no como base para despliegues comerciales sin una evaluacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con embeddings posicionales ALiBi (familia Celerity); detalles completos de capas no disponibles |
| Parametros totales | ~504 millones (segun nombre del modelo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible (pesos en formato nativo PyTorch; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`pytorch`), con `custom_code`; requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Celerity de Cerebras, un transformer decoder con embeddings posicionales ALiBi (Attention with Linear Biases), lo que evita parametros posicionales aprendidos y permite extrapolar a la longitud de contexto de 8192 tokens. El checkpoint se entreno con el runtime `cbcore 2.6.0` sobre 2 sistemas CSX (Cerebras) y se convirtio posteriormente a formato Hugging Face mediante el commit de conversion `0e3d5d375695293479df9d2a3717f05f71a345b4`.

Los hiperparametros documentados incluyen: learning rate pico de 0.15, batch global de 36, weight decay de 0.002504107311062507, tau_ema de 0.3901938620737132, residual dropout 0.0, stochastic depth 0.0 y LayerDrop 0.0. El attention dropout no es uniforme: el valor 0.8 es el extremo final de un schedule lineal dependiente de la capa, por lo que las capas iniciales tienen tasas menores y las finales se aproximan a 0.8. El dropout se desactiva con `model.eval()`. El entrenamiento cubre 6823 pasos y 2.012.184.576 tokens sobre CommonPile, un pool de 103B tokens globalmente barajado con posible repeticion limitada para Pressbooks. No se documenta RLHF, DPO ni fases de alineacion posteriores.

## Capacidades

- Generacion de texto autoregresiva en el marco de un modelo decoder de ~504M parametros.
- Manejo de contextos de hasta 8192 tokens gracias a ALiBi.
- Capacidad multilingue: no documentada; el dataset CommonPile es mayoritariamente ingles, pero no se declara cobertura de idiomas.
- Tool calling / function calling: no documentado; no se espera soporte nativo.
- Razonamiento multi-paso y uso como agente: no documentado; el tamano y la ausencia de alineacion lo hacen poco adecuado para estos fines.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.
- Modo de evaluacion estandar: el dropout debe desactivarse con `model.eval()` para inferencia correcta.

## Casos de uso

- Reproduccion de experimentos de entrenamiento: sirve para replicar la configuracion `ad0.8_ild_tpp4` y comparar el efecto del schedule de attention dropout lineal por capa frente a otras ablaciones de la familia Celerity.
- Investigacion sobre inicializacion y regularizacion: util para estudiar como afecta un attention dropout elevado (hasta 0.8) al aprendizaje en modelos de ~500M con 4 tokens por parametro.
- Fine-tuning academico en dominios acotados: al ser un modelo pequeno y con contexto de 8K, puede ajustarse en una unica GPU para tareas de clasificacion o generacion especifica de dominio, siempre que se verifique la licencia.
- Generacion de texto de bajo coste en entornos de laboratorio: inferencia en CPU o GPU de gama media para pruebas de pipelines sin requisitos de calidad de produccion.
- Estudio de extrapolacion posicional con ALiBi: evaluar el comportamiento del modelo en secuencias cercanas a 8192 tokens para analizar degradacion por posicion.
- Base para comparativas de eficiencia: medir throughput y latencia de un modelo de 504M con contexto largo en distintos backends, como referencia frente a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en fp16 para los pesos (~504M parametros x 2 bytes), mas overhead de activaciones y cache KV; en fp32, unos 2 GB. El tamano del repo es de 1.0 GB, coherente con pesos en precision reducida.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060) para fp16; A100/H100 no son necesarias pero acelerarian el throughput en lotes grandes.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna e incluso en CPU para inferencia lenta.
- Opciones de despliegue: requiere `trust_remote_code=True` con la implementacion incluida; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI. La conversion a GGUF no esta disponible en el repositorio.
- Latencia y throughput estimados: no disponibles; dependeran del backend y del soporte efectivo del codigo personalizado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Celerity 504M 8K (este) | ~504M | 8192 | no disponible | Hugging Face, requiere `trust_remote_code` |
| GPT-2 medium | 355M | 1024 | MIT | Ampliamente disponible, ecosistema maduro |
| Pythia 410M | 410M | 2048 | Apache 2.0 | Hugging Face, sin codigo personalizado |
| Cerebras-GPT 590M | 590M | 2048 | Apache 2.0 | Hugging Face, sin codigo personalizado |

La comparativa se limita a parametros, contexto y licencia; no hay datos de rendimiento publicados para este checkpoint que permitan contrastar calidad frente a las alternativas.

## Limitaciones y advertencias

- Ausencia de licencia declarada: no se puede asumir uso comercial; es necesario contactar con el autor o con Cerebras antes de cualquier despliegue productivo.
- Modelo de investigacion sin alineacion: no se documenta RLHF, DPO ni filtrado de seguridad, por lo que puede generar contenido sesgado, toxico o factualmente incorrecto.
- Riesgo elevado de alucinacion: con ~504M parametros y solo ~2B tokens de entrenamiento, la cobertura factual es limitada.
- Idiomas no declarados: el soporte multilingue no esta garantizado; el dataset CommonPile es predominantemente ingles.
- Dependencia de codigo personalizado: la carga exige `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; conviene auditar la implementacion antes de usarla en entornos sensibles.
- Sin benchmarks publicados: no hay evidencia de calidad frente a alternativas de tamano similar.
- Configuracion de dropout extrema: el attention dropout endpoint de 0.8 es parte de un schedule de entrenamiento; usarlo fuera de `model.eval()` degradaria la inferencia.
- Repositorio sin descargas ni likes: no hay senales de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adpretko/celerity-504m-8k-tpp-ablation-ad0p8-ild-tpp4
- Cerebras (organizacion que entrena la familia Celerity): https://www.cerebras.ai
- CommonPile (dataset de entrenamiento): no disponible en la informacion proporcionada
- Paper o blog de la familia Celerity: no disponible en la informacion proporcionada
