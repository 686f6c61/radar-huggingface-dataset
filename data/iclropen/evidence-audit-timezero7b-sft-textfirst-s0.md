# iclropen/evidence-audit-timezero7b-sft-textfirst-s0

## Resumen
`iclropen/evidence-audit-timezero7b-sft-textfirst-s0` es un adaptador LoRA (PEFT) sobre el modelo base `wwwyyy/TimeZero-Charades-7B`, desarrollado por el autor `iclropen` en el marco del articulo *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding*, aceptado en ICLR 2027. El checkpoint se publico como copia anonima para la revision del articulo y se mantiene sin cambios tras la publicacion nominal de los autores.

El adaptador esta especializado en video temporal grounding, en particular sobre el conjunto de datos Charades-STA: dada una consulta en texto y un video, el modelo debe localizar el intervalo temporal que responde a la consulta. El modelo base hereda la arquitectura Qwen2.5-VL de 7B parametros (se carga con `Qwen2_5_VLForConditionalGeneration`), y el adaptador se entrena con supervisado fino (SFT) colocando el texto antes del video en la plantilla de entrada (`timer1_default`).

Es relevante porque forma parte de un estudio metodologico que mide no solo la precision del grounding, sino la dependencia real de la evidencia visual: el modelo se entrena con "placebo-controlled" objectives para auditar si el modelo responde al video o a sesgos de la consulta. El adaptador concreto que aqui se documenta corresponde a la variante SFT estandar con orden texto-primero y semilla 0, y aparece en las tablas 10, 18 y 21 y en la figura 5 del articulo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2.5-VL (transformer multimodal vision-language) con adaptador LoRA PEFT |
| Parametros totales | 7B en el modelo base; adaptador LoRA (r=16, alpha=32) sobre proyecciones q/k/v/o y gate/up/down |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el modelo base en bfloat16 en los ejemplos de uso) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); repo de 0.2 GB |

## Arquitectura y entrenamiento
El adaptador se aplica sobre `wwwyyy/TimeZero-Charades-7B`, un modelo de la familia Qwen2.5-VL de 7B parametros. El LoRA usa rango r=16, alpha=32, dropout 0.05 y actua sobre las proyecciones de atencion q/k/v/o y sobre las proyecciones MLP gate/up/down. El entrenamiento emplea la misma configuracion que los modelos placebo-control: solo la verosimilitud de la respuesta, con los terminos de margen desactivados.

Los datos de entrenamiento son 2.400 pares del split de entrenamiento de Charades-STA. Se realizan 300 pasos de optimizador con acumulacion de gradiente 8, tasa de aprendizaje 5e-6 y semilla 0. La entrada de video se muestrea a 2 fps con un maximo de 768 fotogramas, usando la plantilla de prompt `timer1_default` y orden de mensajes texto primero, video despues. El trainer de referencia es `code/27_papo_train_qcdro_v3seln_r5.py` en el repositorio de codigo.

## Capacidades
- Localizacion temporal de eventos en video (video temporal grounding) a partir de consultas en texto, entrenado sobre Charades-STA.
- Razonamiento multimodal texto-video heredado de Qwen2.5-VL (procesamiento de hasta 768 fotogramas a 2 fps en entrenamiento).
- Generacion de texto y respuestas condicionadas a la consulta y al video.
- Capacidad de recibir el texto antes del video en el orden del prompt (text-first) y con la plantilla `timer1_default`.
- Integracion con `transformers` 5.x y `peft` 0.19.1 o superior (probado con transformers 5.12.1).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (thinking): no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles en la informacion proporcionada.

## Casos de uso
- Anotacion automatica de intervalos temporales en conjuntos de video: el modelo localiza el inicio y fin de un evento descrito en texto, util para preetiquetar Charades-STA o corpus similares antes de revision humana.
- Recuperacion de fragmentos en archivos audiovisuales: dado un catalogo de videos y una consulta, el modelo devuelve el tramo concreto donde ocurre la accion, integrable en pipelines de busqueda de video.
- Auditoria de dependencia de evidencia: el adaptador sirve como punto de comparacion (SFT estandar, texto-primero) frente a variantes placebo-controlled para medir si el modelo responde al contenido del video o a sesgos de la pregunta.
- Generacion de resenas o resumenes con marcas temporales: el modelo asocia descripciones a intervalos concretos, util para resumentes navegables con enlaces a minutos especificos.
- Investigacion academica en grounding multimodal: reproduccion de las tablas 10, 18 y 21 del articulo usando los scripts `--model  --adapter <repo>`.
- Evaluacion comparativa de tecnicas LoRA: al ser un adaptador pequeno (0.2 GB), se puede cargar y descargar rapidamente para A/B tests con otras semillas o variantes de entrenamiento.
- Integracion en demos interactivas: con Qwen2.5-VL + PEFT bajo `transformers` 5.x, se puede montar una demo en Gradio que suba un video y una consulta y devuelva el intervalo localizado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El articulo referencia resultados del modelo en las tablas 10, 18 y 21 y en la figura 5, pero no se incluyen cifras concretas en la informacion proporcionada.

## Requisitos de hardware
- VRAM estimada para inferencia: el base de 7B en bfloat16 requiere alrededor de 16-18 GB de VRAM si se carga completo con `device_map="auto"`; el adaptador LoRA anade solo unos 0.2 GB.
- GPU recomendadas: A100 40GB, H100 80GB o L40S 48GB para cargar el base en bfloat16 con holgura y procesar 768 fotogramas.
- Consumidor: cabe en GPU consumer de 24 GB (RTX 4090, RTX 3090) en bfloat16 con margen ajustado; con cuantizacion (no verificada en la informacion) podria caber en 12-16 GB, pero no hay confirmacion.
- Despliegue: el uso documentado es `transformers>=5.12` + `peft>=0.19.1` + `qwen-vl-utils`. No se documenta vLLM, llama.cpp, Ollama ni TGI para el adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada. El coste principal es la codificacion de hasta 768 fotogramas por clip.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| evidence-audit-timezero7b-sft-textfirst-s0 (adapter) | 7B base + LoRA | no disponible | Video temporal grounding (Charades-STA) | other | HF, 16 descargas |
| TimeZero-Charades-7B (base) | 7B | no disponible | Video temporal grounding (Charades-STA) | no disponible | HF |
| Variantes placebo-controlled del articulo | 7B base + LoRA | no disponible | Auditoria de dependencia de evidencia | no disponible | HF (`jinzijie-bupt`) |
| Otros modelos de Qwen2.5-VL 7B (sin adaptador) | 7B | no disponible | Vision-language general | no disponible | HF |

No se dispone de cifras publicadas de comparacion cuantitativa en la informacion disponible.

## Limitaciones y advertencias
- Versiones de `transformers`: el adaptador se guardo con `transformers` 5.x; cargarlo bajo `transformers` 4.51 no lanza error pero deja los pesos LoRA sin usar en silencio. Usar `tools/check_lora_keys.py` para verificar la carga.
- Sesgos: no se documentan sesgos especificos en la informacion proporcionada; el modelo hereda los sesgos del base Qwen2.5-VL y del corpus Charades-STA.
- Alucinacion: riesgo no cuantificado en la informacion; el articulo mide dependencia de evidencia, pero no se aportan tasas de alucinacion.
- Dominio limitado: el adaptador se entrena solo sobre Charades-STA (2.400 pares, 300 pasos), lo que puede limitar su generalizacion a otros conjuntos o generos de video.
- Idiomas: no se especifica que idiomas soporta el adaptador.
- Licencia: `other`; no se detallan los terminos de uso comercial. Revisar la licencia del modelo base y del repositorio del articulo antes de uso en produccion.
- Reproducibilidad: es un checkpoint anonimizado de revision de ICLR 2027; los pesos pueden no coincidir con los modelos finales publicados bajo `jinzijie-bupt`.
- No apto para cargas de produccion sin validacion previa: solo 16 descargas registradas y sin resultados de benchmark en la informacion disponible.

## Enlaces
- Hugging Face (adaptador): https://huggingface.co/iclropen/evidence-audit-timezero7b-sft-textfirst-s0
- Modelo base: https://huggingface.co/wwwyyy/TimeZero-Charades-7B
- Repositorio de codigo del articulo: https://huggingface.co/iclropen/evidence-audit-code
- GitHub: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
- Modelos y datos (autoria): https://huggingface.co/jinzijie-bupt
- Project page: https://jinzijie-bupt.github.io/Accuracy-Is-Not-Evidence/
- Paper (arXiv): https://arxiv.org/abs/2611.30320
