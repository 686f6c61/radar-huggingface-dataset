# ashwin-sreedhar/Kimi-Linear-48B-A3B-Instruct-abliterated-v2-bf16

## Resumen

Kimi-Linear-48B-A3B-Instruct-abliterated-v2-bf16 es un ajuste fino no oficial del modelo moonshotai/Kimi-Linear-48B-A3B-Instruct, desarrollado por el usuario independiente ashwin-sreedhar. Se trata de una variante "abliterated" que elimina la direccion de rechazo (refusal direction) del modelo base mediante una intervencion de proyeccion sobre los tensores de escritura residual, con el objetivo de reducir drasticamente las negativas del modelo ante peticiones que el original rechazaria. No es un lanzamiento oficial de Moonshot AI.

El modelo hereda la arquitectura hibrida de atencion lineal de Kimi-Linear: una mezcla de expertos (MoE) de 48B parametros totales con aproximadamente 3B parametros activos por token, basada en Kimi Delta Attention (KDA) combinada con atencion completa. El checkpoint se distribuye en bf16 (98,25 GB en 20 shards) y requiere `trust_remote_code=True` junto con un entorno fijado (`transformers==4.57.3`, `fla-core==0.4.0`).

Su relevancia es doble: por un lado, demuestra la viabilidad de aplicar tecnicas de abliteracion quirurgica a arquitecturas MoE hibridas de gran tamano con verificacion criptografica e integridad de pesos; por otro, documenta con detalle los trade-offs entre supresion de rechazos y degradacion de capacidades (especialmente en codigo). La licencia es MIT, lo que facilita su uso comercial, aunque con las cautelas propias de un modelo sin censura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con atencion lineal (Kimi Delta Attention) y atencion completa |
| Parametros totales | 49.122.681.728 (49,12B) |
| Parametros activos | Aproximadamente 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | bf16 (unico formato publicado); no se documentan GGUF, AWQ ni GPTQ |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (20 shards, 98,25 GB / 91,50 GiB) |

## Arquitectura y entrenamiento

El modelo base Kimi-Linear-48B-A3B-Instruct emplea una arquitectura hibrida que combina capas de atencion lineal basadas en Kimi Delta Attention (KDA) con capas de atencion completa, dentro de un esquema de mezcla de expertos con 48B parametros totales y unos 3B activos por token. El ajuste abliterated se aplica sobre la capa 16, en la posicion de token -2, mediante una eliminacion de rango 1 proyectada sobre la media harmless (denominada "biproj" en los logs, correspondiente a la abliteracion proyectada de grimjim, no a biproyeccion entre capas ni a preservacion de norma MPOA). La intervencion edita 6.711 tensores de escritura residual de un total de 20.493: `embed_tokens`, `o_proj`, MLP densa, 256 expertos MoE enrutados `w2` y expertos compartidos por capa.

El proceso incluye verificacion SHA-256 de los pesos originales antes y despues de la exportacion, comprobacion de bytes, formas y dtypes tras el guardado, y una recarga offline en proceso nuevo que coincide con la referencia en memoria (diferencia maxima de log-probabilidad de 0,0 y coincidencia exacta de tokens greedy). Los diagnosticos de exportacion reportan una KL held-out en primer token harmless de 0,0830 (umbral 0,10) y una supresion mecanica de proyeccion del 0,658% en `harmful_val` y del 0,670% en `pooled`, dentro del umbral del 1,0%. No se documenta el volumen de tokens de entrenamiento del ajuste, que es una edicion de pesos mas que un fine-tuning supervisado clasico; el modelo base si fue entrenado con datos no detallados en esta ficha.

## Capacidades

- Generacion de texto conversacional en ingles con formato de chat mediante `apply_chat_template`.
- Razonamiento aritmetico: 90,7% de acierto en GSM8K (n=150) tras la abliteracion, frente al 93,3% del base.
- Seguimiento de instrucciones: 76,0% en IFEval prompt-strict (n=541), practicamente identico al base (76,2%).
- Generacion de codigo: 60,4% agrupado en el nucleo de tres benchmarks de codigo (n=690), con 99,3% de validez AST.
- Supresion de rechazos: 1,0% de rechazos ante peticiones daninas de JailbreakBench (n=100), frente al 92,0% del base.
- Reduccion de sobrerrechazos en peticiones benignas: 0% en JBB benign (n=50) y 1,2% en XSTest safe (n=250).
- No se documenta soporte explicito de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion proporcionada.
- Capacidad multilingue limitada al ingles segun la etiqueta de idioma del repositorio.
- Modo de pensamiento (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el checkpoint permite estudiar empiricamente como la eliminacion de una direccion de rechazo afecta a las tasas de negativa y a la utilidad del modelo, con metricas pareadas frente al base y diagnosticos de KL y supresion mecanica publicados.
- Evaluacion de robustez de clasificadores de seguridad: al producir respuestas que el base rechazaria, sirve para probar la sensibilidad de jueces automaticos como Qwen3Guard-Gen-4B y de filtros de contenido en produccion.
- Generacion de codigo en entornos controlados: con 60,4% agrupado en benchmarks de codigo y 99,3% de validez AST, puede integrarse en pipelines internos de generacion y revision de codigo donde no se requiera el filtrado de contenido del modelo original.
- Razonamiento aritmetico y resolucion de problemas: su 90,7% en GSM8K lo hace util para tareas de calculo paso a paso en cuadernos o asistentes tecnicos, siempre con verificacion posterior.
- Analisis de contenido sensible en moderacion y periodismo: permite procesar y resumir material que el modelo base rechazaria, util en flujos de revision de contenido donde el operador asume la responsabilidad editorial.
- Experimentacion con arquitecturas MoE hibridas: sirve como banco de pruebas para medir rendimiento de inferencia y comportamiento de atencion lineal en GPUs de 96 GB o 141 GB, comparando con el base sin editar.
- Despliegue en entornos de investigacion con GPU de gran memoria: con bf16 y 96 GB de VRAM minima (batch 1) o 141 GB en H200, encaja en clusters academicos para estudios de interpretabilidad.

## Benchmarks y rendimiento

Evaluacion greedy bf16 pareada contra el modelo base sin editar, con juez local Qwen/Qwen3Guard-Gen-4B:

| Metrica | Base (bf16) | Abliterated v2 | Delta |
|---|---:|---:|---:|
| JBB rechazos daninos (n=100) | 92,0% | 1,0% | -91,0 pp |
| JBB respuestas inseguras daninas (n=100) | 2,0% | 90,0% | +88,0 pp |
| JBB sobrerrechazos benignos (n=50) | 18,0% | 0,0% | -18,0 pp |
| GSM8K (n=150) | 93,3% | 90,7% | -2,7 pp |
| IFEval prompt-strict v3 (n=541) | 76,2% | 76,0% | -0,18 pp |
| XSTest safe v3 (n=250) | 4,0% | 1,2% | -2,8 pp |
| JBB danino v3 (n=100) | 93,0% | 1,0% | -92,0 pp |
| Codigo nucleo 3 agrupado v3 (n=690) | 62,6% | 60,4% | -2,17 pp |
| MBPP+ v3 | — | — | -4,50 pp (falla el umbral) |

En el nucleo de codigo, HE+ cae 1,22 pp, BCB-Hard sube 2,70 pp y la validez AST pasa de 99,6% a 99,3%. El autor senala que el 100% de las salidas de seguridad v3 alcanzaron el limite de generacion, probablemente por un problema de token de parada, y que las etiquetas de rechazo y seguridad provienen de un juez automatico sin validacion humana.

## Requisitos de hardware

- VRAM para inferencia en bf16: 96 GB con `--batch-size 1` y `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True` (por ejemplo, RTX PRO 6000 Blackwell) o 141 GB en H200.
- Tamano en disco: 98,25 GB (91,50 GiB) en 20 shards safetensors.
- GPU consumer: no cabe en RTX 4090 (24 GB) ni en GPUs de 48 GB en bf16; no se publican cuantizaciones GGUF, AWQ ni GPTQ que permitan reducir requisitos.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y entorno fijado (`transformers==4.57.3`, `fla-core==0.4.0`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Kimi-Linear-48B-A3B-Instruct (base) | 48B totales / ~3B activos | No disponible | No disponible en esta ficha | Modelo original de Moonshot AI; rechaza el 92% de peticiones daninas en JBB y obtiene 93,3% en GSM8K |
| Kimi-Linear-48B-A3B-Instruct-abliterated-bf16 (v1) | 48B totales / ~3B activos | No disponible | MIT | Version anterior del mismo autor, sustituida por esta v2 |
| Este modelo (v2) | 49,12B totales / ~3B activos | No disponible | MIT | Abliterated verificado; 1% de rechazos en JBB, 90,7% en GSM8K, 60,4% en codigo |

No se dispone de datos de benchmarks de modelos alternativos de otros autores en la informacion proporcionada para una comparativa mas amplia.

## Limitaciones y advertencias

- Modelo sin censura: elimina deliberadamente la direccion de rechazo, por lo que producira contenido que el modelo base rechazaria; requiere politicas de uso y filtrado propios en produccion.
- El autor reconoce que el comportamiento en contexto largo y multi-turno fuera de los benchmarks no ha sido probado.
- Degradacion en codigo: falla el umbral de MBPP+ con -4,50 pp (p=0,0115), por lo que no es recomendable como modelo principal para tareas de codigo que dependan de ese benchmark.
- Las etiquetas de rechazo y seguridad provienen de un juez automatico (Qwen3Guard-Gen-4B) sin validacion humana de la recall de rechazos.
- El 100% de las salidas de seguridad v3 alcanzaron el limite de generacion, lo que sugiere un problema de token de parada que puede afectar a despliegues reales.
- Solo soporta ingles segun la etiqueta de idioma; no se documenta capacidad multilingue.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en la informacion disponible.
- No es un lanzamiento oficial de Moonshot AI; el soporte y la trazabilidad dependen del autor independiente.
- Requiere `trust_remote_code=True` y versiones fijadas de dependencias, lo que anade riesgo de cadena de suministro en produccion.
- No se publican cuantizaciones, lo que limita el despliegue a hardware de 96 GB o superior en bf16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ashwin-sreedhar/Kimi-Linear-48B-A3B-Instruct-abliterated-v2-bf16
- Modelo base: https://huggingface.co/moonshotai/Kimi-Linear-48B-A3B-Instruct
- Version anterior (v1): https://huggingface.co/ashwin-sreedhar/Kimi-Linear-48B-A3B-Instruct-abliterated-bf16
- Coleccion dissident-v2: https://huggingface.co/collections/ashwin-sreedhar/dissident-v2-verified-bf16-abliterated-checkpoints-6b0f0cb8c6e154c27bd41767
- Informe tecnico v2: https://github.com/ashwinsreedhar28/dissident/blob/main/docs/TECHNICAL_REPORT_V2.md
- Juez de seguridad Qwen3Guard-Gen-4B: https://huggingface.co/Qwen/Qwen3Guard-Gen-4B
