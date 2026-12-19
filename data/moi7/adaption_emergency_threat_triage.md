# Moi7/adaption_emergency_threat_triage

## Resumen

`adaption_emergency_threat_triage` es un adaptador LoRA de tipo PEFT entrenado sobre el modelo base `google/gemma-3-4b-pt`, un transformer decoder-only de 4.000 millones de parámetros desarrollado por Google. El adaptador lo publica el usuario Moi7 y ha sido generado con AutoScientist, la plataforma de Adaption Labs, mediante ajuste supervisado (SFT) sobre un conjunto de datos de instrucciones denominado `emergency_threat_triage`.

El modelo está orientado a tareas de triaje de amenazas de emergencia, aunque el conjunto de entrenamiento presenta una distribución de dominios amplia (medicina 29 %, geografía 23 %, noticias 11 %, gobernanza 8 %, ciencia 6 %, código 6 %, entre otros), lo que sugiere un adaptador de propósito general con sesgo hacia dominios sanitarios y de seguridad. El adaptador ocupa 0,3 GB en el repositorio y se distribuye en formato safetensors con pesos FP32.

Su relevancia es limitada: se trata de un adaptador experimental con cero descargas y cero likes en el momento de la consulta, licencia "other" no detallada y sin benchmarks públicos más allá de una tasa de victoria del 61 % frente al modelo base en un conjunto de evaluación general. Es útil como ejemplo reproducible de ajuste LoRA con AutoScientist, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: Gemma 3 4B) con adaptador LoRA |
| Parametros totales | 4B en el modelo base; rango LoRA r=32 con alpha=64 sobre 7 módulos lineales |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Gemma 3 4B) |
| Tipos de cuantizacion | Adaptador guardado en FP32; entrenado en BF16 mixto; cuantización posterior no documentada |
| Idiomas soportados | Inglés (en) |
| Licencia | other (términos no detallados en la model card) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Librería | peft |
| Modelo base | google/gemma-3-4b-pt |
| Tamaño del repositorio | 0,3 GB |
| Método de entrenamiento | SFT con LoRA |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-3-4b-pt`, un transformer decoder-only de 4.000 millones de parámetros. El ajuste emplea LoRA con rango 32, alpha 64, dropout 0 y módulos entrenables `k_proj`, `up_proj`, `o_proj`, `q_proj`, `down_proj`, `v_proj` y `gate_proj`, es decir, las proyecciones de atención y del bloque MLP. Los pesos entrenables se mantienen como máster en FP32 y el adaptador se guarda directamente en FP32 sin cuantizar.

El entrenamiento se realizó con SFT en precisión mixta BF16, 3 épocas, batch size máximo, learning rate 5e-5, scheduler coseno con 0,5 ciclos, warmup ratio 0,1, weight decay 0,01, max grad norm 1 y `train_on_inputs=false`. Se realizaron 5 evaluaciones intermedias. El conjunto de datos contiene 19.584 filas en formato instrucción con la distribución de dominios ya citada (medicina 29 %, geografía 23 %, noticias 11 %, gobernanza 8 %, ciencia 6 %, código 6 %, how-to 4 %, académico-educación 4 %, escritura-edición-comunicación 4 %, agricultura 2 %, crecimiento personal 2 %, corporativo-negocio 2 %, idioma 1 %). No se documenta el uso de RLHF, DPO ni datos sintéticos adicionales.

Como innovación técnica destacable, el adaptador se integra mediante `PeftModel.merge_and_unload()`, lo que permite fusionar los pesos LoRA en el modelo base para acelerar la inferencia. El modelo base no dispone de plantilla de chat, por lo que el autor recomienda usar un formato de prompt tipo `### Instruction:` / `### Response:`.

## Capacidades

- Generación de texto en inglés sobre el modelo base Gemma 3 4B.
- Ajuste específico para triaje de amenazas de emergencia, con datos de medicina y geografía como dominios dominantes.
- Razonamiento básico y respuesta a instrucciones en formato instruction-tuning.
- Capacidad de código y matemáticas heredada del modelo base, aunque no reforzada por el adaptador.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explícito de agentes o razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés según la model card.
- No se documenta modo de pensamiento (thinking), visión ni audio.

## Casos de uso

- Clasificación y priorización de incidentes de emergencia: el adaptador puede recibir descripciones textuales de incidentes y devolver una categoría de triaje, aprovechando el sesgo hacia dominios médicos y de gobernanza del conjunto de entrenamiento.
- Asistencia en centros de coordinación de emergencias: generación de resúmenes estructurados de informes de incidentes para operadores humanos, con el modelo base de 4B como motor de generación.
- Prototipado de pipelines de instruction tuning: sirve como ejemplo reproducible de ajuste LoRA con AutoScientist sobre Gemma 3 4B para experimentar con hiperparámetros y distribución de datos.
- Evaluación comparativa de adaptadores: la métrica de win rate del 61 % frente al base permite usar el adaptador como referencia en experimentos de evaluación de ajuste fino.
- Generación de respuestas en dominios sanitarios y de seguridad: el 29 % de datos médicos y el 8 % de gobernanza lo hacen adecuado para prototipos de consulta textual en esos ámbitos, siempre con supervisión humana.
- Investigación académica sobre LoRA en modelos de 4B: el adaptador documenta configuración completa de hiperparámetros y precisión, útil para reproducir experimentos de SFT.
- Integración en entornos con recursos limitados: al ser un adaptador de 0,3 GB sobre un base de 4B, puede desplegarse en GPU de consumo tras cuantización del modelo base.

## Benchmarks y rendimiento

| Dominio | Win rate vs. modelo base |
|---|---|
| general | 61 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única métrica reportada es la tasa de victoria del 61 % frente al modelo base en un conjunto de evaluación general, sin detalle del tamaño de la muestra ni del método de comparación.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-10 GB en FP16/BF16 para el modelo base de 4B más el adaptador; unos 3-4 GB si se cuantiza el base a 4 bits.
- GPU recomendadas: A100, H100 o L40S para inferencia en producción; RTX 4090, RTX 3090 o RTX 4080 para uso en consumer GPU en FP16.
- Cabe en consumer GPU: sí, en GPUs con 8 GB o más de VRAM usando cuantización de 4 bits del modelo base; en FP16 requiere al menos 10 GB.
- Opciones de despliegue: transformers + peft (recomendado por el autor con `merge_and_unload`), vLLM tras fusionar el adaptador, llama.cpp si se convierte el modelo fusionado a GGUF, Ollama con el modelo fusionado. No se documenta soporte directo de TGI con adaptadores PEFT.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| adaption_emergency_threat_triage (este) | 4B (base) + LoRA r=32 | No disponible | other | Hugging Face, 0 descargas |
| google/gemma-3-4b-pt | 4B | No disponible en esta ficha | Gemma terms | Hugging Face, ampliamente usado |
| Adaptadores LoRA comunitarios sobre Gemma 3 4B | 4B (base) + LoRA variable | No disponible | Variable | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas. El modelo base `google/gemma-3-4b-pt` es el principal punto de referencia, y el adaptador reporta un 61 % de win rate frente a él en el conjunto de evaluación general.

## Limitaciones y advertencias

- Sesgos conocidos: el conjunto de entrenamiento está sesgado hacia medicina (29 %) y geografía (23 %), lo que puede infrarepresentar otros dominios de emergencia.
- Riesgo de alucinación: el modelo base Gemma 3 4B puede generar contenido incorrecto en contextos de triaje de emergencias; no debe usarse sin supervisión humana en decisiones críticas.
- Limitaciones de contexto o idioma: el adaptador solo está entrenado en inglés; el contexto máximo no está documentado en la model card.
- Restricciones de licencia: la licencia "other" no detalla términos de uso comercial; debe consultarse la licencia del modelo base Gemma 3, que impone condiciones específicas.
- Caveats para producción: cero descargas y cero likes sugieren que el adaptador no ha sido validado por la comunidad; no hay benchmarks estándar ni evaluación de seguridad; el modelo base no tiene plantilla de chat, lo que requiere formato de prompt manual.
- El adaptador se guarda en FP32, lo que incrementa el tamaño del repositorio (0,3 GB) frente a adaptadores cuantizados.

## Enlaces

- Hugging Face: https://huggingface.co/Moi7/adaption_emergency_threat_triage
- Modelo base: https://huggingface.co/google/gemma-3-4b-pt
- Adaption Labs (plataforma de entrenamiento): https://adaptionlabs.ai
- Librería PEFT: https://huggingface.co/docs/peft
