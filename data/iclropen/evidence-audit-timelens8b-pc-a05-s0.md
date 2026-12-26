# iclropen/evidence-audit-timelens8b-pc-a05-s0

## Resumen

`evidence-audit-timelens8b-pc-a05-s0` es un adaptador LoRA sobre el modelo base TimeLens-8B (familia Qwen3-VL, de TencentARC) desarrollado por el grupo de investigación de jinzijie-bupt. Acompana al articulo *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding*, aceptado en ICLR 2027, y su proposito es el grounding temporal de eventos en video bajo un regimen de entrenamiento "placebo-controlled". El adaptador se entrena especificamente para que las predicciones dependan de la evidencia visual real y no de sesgos o atajos del dataset (como la posicion temporal o el estilo del clip).

El peso del adaptador es pequeno (el repositorio ocupa 0,2 GB) y se aplica unicamente a las capas del modelo de lenguaje del base de 8B parametros; el codificador visual no se modifica. La variante `pc-a05-s0` corresponde al objetivo placebo-controlled con alpha = 0,5 y semilla 0, entrenada sobre 2.400 pares del split de entrenamiento de Charades-STA en 300 pasos de optimizacion. Su relevancia actual esta en que aporta un metodo auditable para distinguir si un modelo de video grounding acierta por evidencia real o por artefactos del benchmark.

La utilidad practica es acotada: se trata de un checkpoint de investigacion orientado a reproducir los experimentos del articulo y a realizar auditorias de evidencia, no de un modelo de proposito general listo para produccion sin evaluacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen3-VL 8B (modelo base TimeLens-8B), con LoRA en capas del LLM (q/k/v/o y gate/up/down) |
| Parametros totales | No disponible (8B en el modelo base; tamano del adaptador no especificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-VL) |
| Tipos de cuantizacion | No disponible (adaptador entrenado en bfloat16; puede combinarse con cuantizacion del base) |
| Idiomas soportados | No disponibles |
| Licencia | Other (licencia no estandar; consultar condiciones del autor) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); libreria peft |
| Modelo base | TencentARC/TimeLens-8B |
| Configuracion LoRA | r=16, alpha=32, dropout 0,05 |
| Hyperparametros de entrenamiento | lr=5e-6, 300 pasos, grad accum 8, semilla 0, alpha=0,5, beta=0,1 |
| Framework recomendado | transformers >= 5.12.1, peft >= 0.19.1 |
| Rol de transferencia | Language model only |

## Arquitectura y entrenamiento

El adaptador se aplica sobre TimeLens-8B, que a su vez es un modelo de la familia Qwen3-VL (transformer multimodal con codificador visual y modelo de lenguaje). El adaptador LoRA congela el base y entrena matrices de bajo rango r=16 con alpha=32 sobre las proyecciones de atencion (q/k/v/o) y las proyecciones MLP (gate/up/down) del componente de lenguaje; el codificador visual permanece intacto. La inferencia requiere transformers 5.x, dado que Qwen3-VL no es compatible con versiones anteriores.

El entrenamiento emplea el objetivo placebo-controlled descrito en la seccion 4 del articulo: se conserva la verosimilitud de la respuesta (ponderada por alpha) y se anaden dos margenes por operador de edicion, exigiendo que la respuesta anotada sea mas probable sobre el video limpio y sobre un video con edicion placebo emparejada fuera del evento que sobre el video con el evento editado. Un termino hinge limita la caida bajo la edicion placebo a 1,25 x la caida de referencia + 0,10. Se usan cinco operadores de edicion (swap, mask, blur, tshift, shuffle), dos por ejemplo, con pesos por operador via Group-DRO. Datos: 2.400 pares del split de entrenamiento de Charades-STA. Entrada de video a 2 fps, maximo 768 frames, patch size 16, plantilla de prompt `timelens`. El entrenador es `code/27_papo_train_qcdro_v3seln_r5.py`.

## Capacidades

- Grounding temporal de eventos en video: localiza intervalos temporales (inicio y fin) de acciones descritas en texto sobre clips de video.
- Auditoria de evidencia: el objetivo de entrenamiento penaliza dependencias espurias, por lo que las predicciones deberian degradarse cuando se edita el evento real y mantenerse cuando se edita una region irrelevante (placebo).
- Razonamiento multimodal sobre video, heredado del base Qwen3-VL (vision + lenguaje).
- Evaluacion sobre Charades-STA, dataset de referencia para grounding temporal de acciones.
- Integracion via PEFT/LoRA: carga no destructiva sobre el modelo base, sin duplicar los pesos completos.
- No consta soporte explicito de tool calling, function calling, modo agente ni thinking mode en la model card; no disponible.
- Soporte multilingue: no disponible (heredado del base, pero no documentado en el adaptador).

## Casos de uso

- Evaluacion de evidencia en modelos de video grounding: se cargan el base y el adaptador, se ejecutan los scripts de auditoria del repositorio de codigo para medir la dependencia real de la evidencia frente a la exactitud estandar.
- Reproduccion de resultados del articulo: el checkpoint aparece en las tablas 3, 6, 7, 10-14 y 18 y figuras 1, 2 y 4; se usa para validar las cifras publicadas.
- Analisis de robustez frente a perturbaciones: aplicando los operadores de edicion (mask, blur, swap, tshift, shuffle) se cuantifica cuanto cae el rendimiento al destruir la evidencia visual.
- Recuperacion de segmentos en pipelines de video: localizar un evento descrito en texto dentro de un clip largo; adecuado en investigacion por su baja dependencia de atajos del dataset, aunque el tamano del base (8B) condiciona el coste.
- Deteccion de leakage o sesgos en datasets: comparar el comportamiento sobre ediciones placebo y ediciones del evento para diagnosticar si el benchmark premia senales espurias.
- Punto de partida para fine-tuning adicional o comparacion de metodos: al ser un adaptador LoRA ligero (0,2 GB), se puede ensamblar rapidamente con el base para experimentos controlados de metodos de defesamiento de evidencia.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card referencia tablas y figuras del articulo (tablas 3, 6, 7, 10-14, 18 y figura 1, 2, 4, y tabla 24 en apendice F) pero no incluye sus valores.

## Requisitos de hardware

- VRAM estimada: el base TimeLens-8B en bfloat16 requiere aproximadamente 16 GB de VRAM para los pesos, mas memoria para el codificador visual, activaciones y frames de video procesados (2 fps, hasta 768 frames); no hay cifras oficiales para el adaptador, que es despreciable en memoria (0,2 GB).
- GPU recomendadas: A100 40/80 GB, H100, o GPUs consumer de 24 GB (RTX 4090, RTX 3090) con cuantizacion o ajustes de precision; no disponible la configuracion exacta validada por el autor.
- Cabe en GPU consumer: probablemente si, en GPUs de 24 GB con cuantizacion del base; no hay confirmacion en la documentacion.
- Opciones de despliegue: transformers >= 5.12.1 con peft >= 0.19.1 y qwen-vl-utils, segun la model card. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponible.
- Nota adicional: el modelo base es Qwen3-VL y el adaptador solo toca el LLM, por lo que el coste dominante es el del base de 8B y el procesado de frames.

## Comparativa con modelos similares

| Modelo | Parametros | Modo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| evidence-audit-timelens8b-pc-a05-s0 | Adaptador LoRA sobre 8B | Adaptador PEFT (LLM only) | No disponible | Other | Hugging Face (iclropen y jinzijie-bupt) |
| TencentARC/TimeLens-8B (base) | 8B | Modelo completo multimodal | No disponible | No disponible | Hugging Face |
| TimeLens-8B sin adaptador | 8B | Modelo completo | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada; la comparativa se limita a la relacion adaptador-base.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; el objetivo placebo-controlled busca reducir atajos, pero no se garantiza la ausencia de sesgos en datos de Charades-STA.
- Riesgo de alucinacion: inherente a los modelos de lenguaje y a la localizacion temporal; no se ofrecen tasas de falsos positivos.
- Contexto e idioma: la longitud de contexto, los idiomas y el comportamiento fuera de Charades-STA no estan disponibles.
- Restricciones de licencia: licencia "other"; antes de uso comercial hay que consultar las condiciones del modelo base TimeLens-8B y del adaptador.
- Uso en produccion: es un checkpoint de investigacion vinculado a un articulo en revision ICLR 2027 (ahora aceptado y reatribuido a los autores), con evaluacion centrada en grounding temporal; no hay evidencia de robustez general.
- Dependencias fragiles: requiere transformers 5.x (probado 5.12.1) y peft >= 0.19.1; versiones anteriores pueden fallar.
- Entrenado sobre un subconjunto pequeno (2.400 pares) y 300 pasos, por lo que la generalizacion a otros dominios no esta verificada.

## Enlaces

- Hugging Face: https://huggingface.co/iclropen/evidence-audit-timelens8b-pc-a05-s0
- Copia mantenida por los autores: https://huggingface.co/jinzijie-bupt/evidence-audit-timelens8b-pc-a05-s0
- Modelo base: https://huggingface.co/TencentARC/TimeLens-8B
- Articulo: https://arxiv.org/abs/2611.30320
- Codigo: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
- Models and data: https://huggingface.co/jinzijie-bupt
- Project page: https://jinzijie-bupt.github.io/Accuracy-Is-Not-Evidence/
- Repositorio de codigo/evaluacion: https://huggingface.co/iclropen/evidence-audit-code
