# Hooshaai/qwen-2.5-0.5b-lola-attention-wikitext2

## Resumen
`Hooshaai/qwen-2.5-0.5b-lola-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que se han sustituido quirurgicamente 18 de sus 24 bloques de atencion por el operador `lola_attention` (`LoLAAttention`, atencion lineal de bajo rango con cache dispersa) procedente de la libreria NeuralOps. El resultado es un modelo hibrido 3:1 que combina 18 capas con atencion subcuadratica y 6 capas que conservan la atencion GQA softmax original como anclas de recuperacion contextual. Tras el transplante, el autor aplica una destilacion de conocimiento en dos etapas sobre WikiText-2 para recuperar el rendimiento.

El modelo lo publica Hooshaai como parte de su "Attention Surgery Zoo", un banco de pruebas controlado para comparar arquitecturas de atencion en modelos causales pequenos. Con 481,7 millones de parametros y una ventana de contexto heredadada de Qwen2.5-0.5B, su interes no es la capacidad conversacional bruta, sino servir como referencia empirica de cuanto rendimiento se pierde (y cuanto se recupera con destilacion) al reemplazar atencion cuadratica por atencion lineal en la mayoria de las capas.

La relevancia actual es metodologica: el autor documenta que el transplante zero-shot hunde la perplejidad hasta 342.001 en WikiText-2 y que la destilacion la reduce a 78,79, todavia muy lejos del baseline del profesor (15,38). Es, por tanto, un artefacto de investigacion, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido (Qwen2) con 18/24 capas `lola_attention` y 6/24 capas GQA softmax nativa |
| Parametros totales | 481.690.240 (metadatos del Hub); el autor cita 494M para el modelo base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-0.5B) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 completo, 918,81 MB, mas adaptador) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (pesos completos FP16 mas adaptador) |

## Arquitectura y entrenamiento
El modelo parte de `Qwen/Qwen2.5-0.5B` (24 capas, dimension 896, 14 cabezas de consulta y 2 de clave/valor, cabeza de 64, RoPE con theta = 1.000.000). Sobre esa base, NeuralOps aplica una "cirugia de atencion" con ratio hibrido `hybrid_3_1`: las capas [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] usan `LoLAAttention` envuelto en `QwenAttentionAdapter`, mientras que las capas [3, 7, 11, 15, 19, 23] mantienen la atencion softmax GQA preentrenada. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con una unica `o_proj` y expansion de cabezas KV de 2 a 14, para evitar el colapso de proyecciones sin inicializar.

`LoLAAttention` es una atencion lineal de bajo rango con cache dispersa: los subsistemas de cache (reciente, disperso y de bajo rango) solo se activan durante la decodificacion autorregresiva (cuando el numero de consultas es 1); en prefill y entrenamiento se omiten para preservar el enmascaramiento causal. El operador expone despacho de kernel en tres niveles (CUDA, Triton, PyTorch) y soporta GQA y RoPE.

El entrenamiento consiste en una destilacion de representaciones ocultas en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`, longitud de secuencia 512, `batch_size=8`, `grad_accum=4`) ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB con cacheado offline de representaciones y 0 MB de VRAM de profesor. La etapa 1 (frozen-backbone subspace alignment, 30 % del presupuesto, 123 pasos) entrena solo modulos de atencion y capas de normalizacion, manteniendo congelados embeddings, MLP y `lm_head`, con pesos maestros FP32, AMP FP16 con `GradScaler` y AdamW (`lr=2.0e-4`, `weight_decay` truncado en la informacion disponible). Los detalles completos de la etapa 2 no aparecen en la informacion proporcionada.

## Capacidades
- Generacion de texto causal en ingles y conversacion multi-turno (pipeline `text-generation`).
- Razonamiento basico, codigo y matematicas heredados del modelo base, aunque degradados por el transplante y la destilacion parcial.
- Atencion subcuadratica en 18 de las 24 capas, orientada a reducir el coste de secuencias largas frente a la atencion softmax original.
- Uso de cache en decodificacion autorregresiva (reciente, disperso y de bajo rango) durante la generacion token a token.
- Soporte de GQA y RoPE, necesario para injertar el operador en un backbone Qwen2 sin rediseñar el modelo.
- Capacidades multilingues: solo ingles declarado.
- No se documentan tool calling, function calling, modo razonamiento, vision ni audio.

## Casos de uso
- Investigacion sobre atencion subcuadratica: el checkpoint permite medir de forma aislada el impacto de sustituir atencion cuadratica por atencion lineal de bajo rango en un modelo causal pequeno, con el baseline y las metricas publicadas en el propio repositorio.
- Experimentos de "attention surgery": util como plantilla para replicar el transplante de capas en otros modelos Qwen2 y comparar ratios hibridos (por ejemplo 3:1 frente a otros repartos) usando el mismo protocolo de destilacion.
- Docencia y divulgacion sobre GQA y atencion lineal: al conservar 6 capas softmax como anclas, permite inspeccionar visualmente la diferencia entre mecanismos de atencion dentro de una misma red.
- Validacion de pipelines de destilacion: sirve para comprobar la eficacia de la destilacion de representaciones ocultas en dos etapas con cacheado offline de representaciones y presupuesto de VRAM reducido (0 MB de profesor en GPU).
- Pruebas de integracion con la libreria NeuralOps: el modelo usa `library_name: neuralops` y el registro `ATTENTION_REGISTRY`, por lo que es un caso de prueba real para el despacho de kernels CUDA/Triton/PyTorch.
- Evaluacion comparativa en el Attention Zoo Leaderboard: sus 168 descargas y los resultados en `Hooshaai/neuralops-results` permiten incorporarlo a comparativas reproducibles de perplejidad en WikiText-2.

## Benchmarks y rendimiento
Resultados declarados por el autor (no verificados, `verified: false`), medidos en el split de validacion de WikiText-2 (`wikitext-2-raw-v1`) con longitud de secuencia 512:

| Metrica | Valor | Notas |
|---|---|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia GQA softmax causal exacta |
| Perplejidad zero-shot del estudiante tras el transplante | 342.001,00 | Inmediatamente despues de sustituir 18/24 capas |
| Perplejidad tras destilacion (post-KD) | 78,79 | Tras destilacion de representaciones en 2 etapas |
| Delta absoluto de perplejidad | -341.922,20 | Cambio logrado con la destilacion |
| Reduccion relativa de perplejidad | 99,98 % | Recuperacion frente al pico posterior a la cirugia |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La brecha entre 78,79 y el baseline de 15,38 indica que el modelo destilado sigue muy por debajo del profesor en modelado de lenguaje.

## Requisitos de hardware
- VRAM estimada para inferencia: alrededor de 1 GB en FP16 para 481,7 millones de parametros, mas overhead de cache KV y activaciones; el repositorio pesa 1,0 GB (pesos completos FP16 de 918,81 MB mas adaptador).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para FP16; el autor uso una NVIDIA GeForce RTX 3090 (24 GB) para la destilacion con cacheado offline de representaciones y 0 MB de VRAM de profesor.
- Cabe en GPU de consumo: si, incluidas RTX 3060, RTX 4060, RTX 4070 y RTX 4090 con holgura, y tambien en GPUs integradas o CPU con cuantizacion, aunque no se publican pesos cuantizados.
- Opciones de despliegue: requiere la libreria `neuralops` para el operador `lola_attention`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y la ausencia de formatos GGUF en el repositorio hace improbable el despliegue directo en esas pilas sin conversion previa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento WikiText-2 (validacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/qwen-2.5-0.5b-lola-attention-wikitext2` | 481,7 M (FP16) | No disponible | PPL 78,79 (post-KD, declarada por el autor) | MIT | Hugging Face, libreria `neuralops` |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494 M | No disponible en la informacion | PPL 15,38 (referencia del autor) | No disponible en la informacion | Hugging Face |
| Otras variantes de Attention Zoo (mismo autor) | ~0,5 B | No disponible | Comparables en el leaderboard del autor | MIT (segun el repositorio NeuralOps) | Hugging Face Spaces del leaderboard |

No se dispone de datos de otros modelos de 0,5 B de la misma categoria (por ejemplo, variantes con atencion lineal o SSM) en la informacion proporcionada, por lo que la comparativa se limita al profesor y a las variantes del propio banco de pruebas.

## Limitaciones y advertencias
- Perplejidad muy superior a la del profesor (78,79 frente a 15,38): la calidad del modelado de lenguaje esta degradada de forma sustancial incluso tras la destilacion.
- El transplante zero-shot produce un colapso extremo (PPL 342.001), lo que advierte de que cualquier reutilizacion del checkpoint sin el protocolo completo de destilacion es inviable.
- Solo ingles declarado; no hay soporte multilingue documentado.
- La ventana de contexto no se especifica en la informacion disponible y el comportamiento de la cache dispersa solo se activa en decodificacion con una consulta, por lo que el rendimiento en prefill y en lotes grandes puede diferir del esperado.
- Riesgo de alucinacion elevado por el tamano reducido y la degradacion del rendimiento; no se recomienda para tareas factuales sin verificacion.
- Sesgos conocidos: no documentados en la informacion proporcionada, mas alla de los heredados del corpus WikiText-2 y del modelo base.
- Restricciones de licencia: MIT, segun el enlace al LICENSE del repositorio NeuralOps; no se detallan restricciones adicionales de uso comercial, aunque el modelo base Qwen2.5 tiene su propia licencia que conviene revisar.
- Dependencia de una libreria no estandar (`neuralops`) y de un operador personalizado (`LoLAAttention`): no hay pesos GGUF ni cuantizaciones publicadas, lo que limita las opciones de despliegue en pilas habituales.
- Estado del artefacto: es un checkpoint de investigacion dentro de un banco de pruebas controlado; la model card esta parcialmente truncada en la informacion disponible (etapa 2 de destilacion y detalles del optimizador incompletos).
- Metricas no verificadas: el `model-index` marca el resultado como `verified: false`.

## Enlaces
- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-lola-attention-wikitext2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de `lola_attention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/adaptive/lola_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Leaderboard del Attention Zoo: https://huggingface.co/spaces/Hooshaai/Attention-Zoo-Leaderboard
- Metricas brutas: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Dataset WikiText: https://huggingface.co/datasets/Salesforce/wikitext
