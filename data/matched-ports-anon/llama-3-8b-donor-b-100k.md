# matched-ports-anon/Llama-3-8B-donor-B-100k

## Resumen

Llama-3-8B-donor-B-100k es un checkpoint de referencia publicado por el usuario anónimo matched-ports-anon como parte del banco de pruebas del artículo «Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models». Se trata de un ajuste fino completo (full fine-tune) del modelo base NousResearch/Meta-Llama-3-8B, de 8.030.261.248 parámetros y arquitectura Llama 3 (transformer decoder-only denso), entrenado con una receta fija de ajuste supervisado sobre la mezcla Tulu 3 SFT de OLMo 2.

El propósito del modelo no es funcionar como asistente, sino servir como referencia emparejada («donor») para medir y comparar métodos de portado de vectores de chat entre modelos emparentados: todos los modelos objetivo del benchmark se entrenan con exactamente los mismos lotes y en el mismo orden. Su diferencia respecto al modelo base constituye precisamente el vector de chat que los métodos de portado intentan transferir a cada modelo objetivo.

Es relevante ahora porque permite reproducir las puntuaciones canónicas del benchmark y dispone de configuraciones compatibles con transformers 5.x y vLLM, además de plantilla de chat y sumas SHA256 de todos los ficheros. Se distribuye con licencia Meta Llama 3 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama 3, transformer decoder-only denso |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 8.192 tokens en el modelo base; el entrenamiento truncó las secuencias a 1.024 tokens (el valor del registro no se detalla) |
| Tipos de cuantizacion | no disponible (los pesos se publican en bfloat16; compatibles con cuantizaciones de llama.cpp/vLLM no verificadas en la ficha) |
| Idiomas soportados | no disponible (los datos de entrenamiento son mayoritariamente en inglés, según la model card) |
| Licencia | llama3 (Meta Llama 3 Community License) |
| Formato de pesos | safetensors en fragmentos (sharded), con `config.json`, `generation_config.json`, tokenizador, `chat_template.jinja` y `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo parte de NousResearch/Meta-Llama-3-8B en el commit `315b20096dc791d381d514deb5f8bd9c8d6d3061`. El entrenamiento consiste en un ajuste fino supervisado de todos los parámetros con TRL `SFTTrainer` (transformers 5.17.0): una época, 3.125 pasos de optimizador, lotes efectivos de 32 (4 por dispositivo con 8 pasos de acumulación), AdamW con valores por defecto (betas 0,9/0,999, épsilon 1e-8, sin weight decay, recorte de gradiente a 1,0), tasa de aprendizaje máxima de 5e-6, 10 pasos de calentamiento y decaimiento lineal hasta cero. Se usaron pesos en float32 con autocast en bfloat16, gradient checkpointing, semilla de entrenamiento 0 y semilla de datos 0. El coste total fue de unas 3,6 GPU-horas en una NVIDIA H200.

Los datos provienen de la mezcla Tulu 3 SFT liberada junto a OLMo 2 (allenai/tulu-3-sft-olmo-2-mixture-0225, partición train), mezclada con semilla 0, tomando las primeras 100.000 conversaciones que terminan en turno de asistente y no superan los 6.000 caracteres. Se aplicó la plantilla de chat de NousResearch/Meta-Llama-3-8B-Instruct y la pérdida se calculó sobre los tokens de prompt y de respuesta. No hubo optimización por preferencias (RLHF/DPO) ni ajuste de seguridad. Los pesos liberados son una copia en bfloat16 de los pesos de entrenamiento en float32 (redondeo al par más cercano, igual que el que aplica vLLM); los float32 no se publican.

## Capacidades

- Generación de texto y conversación multi-turno siguiendo la plantilla de chat de Llama 3 Instruct.
- Sigue instrucciones mediante ajuste supervisado sobre conversaciones de Tulu 3; la receta incluye Persona-IF, orientada a los tipos de restricción que evalúa IFEval.
- Razonamiento y tareas de instrucción general de la familia Llama 3 (capacidades heredadas del modelo base).
- Multilingüe: no disponible; los datos son mayoritariamente en inglés y no se midió calidad en otros idiomas.
- Tool calling, uso en agentes y modo de razonamiento explícito: no documentados en la información disponible.
- Compatibilidad con text-generation-inference y endpoints compatibles según los metadatos del Hub.

## Casos de uso

- Reproducción de las puntuaciones de referencia del benchmark: el modelo se usa como referencia canónica para comparar métodos de portado de vectores de chat, puntuando con los scorers del benchmark y vLLM 0.31.0 más lm-evaluation-harness 0.4.13 en modo greedy y bfloat16.
- Línea base trivial («donor alone»): configura `examples/donor_alone` del benchmark para contrastar cuánto gana un método de portado frente a no portar nada.
- Referencia «own-first-5 %»: el mismo checkpoint sirve como referencia parcial cuando se compara el coste de entrenar solo el primer 5 % de los pasos frente al entrenamiento completo.
- Análisis de diferencias de pesos: al estar entrenado con los mismos lotes y semilla, permite calcular el delta exacto respecto al modelo base y estudiar la estructura de los vectores de chat.
- Estudio de estabilidad de recetas: con una sola semilla y una sola receta, es la pieza de partida para medir la varianza de IFEval entre semillas (hasta 3,2 puntos según el artículo) o entre trabajos de evaluación (1,7 a 2,2 puntos en el mismo tipo de GPU y hasta 3,0 entre tipos).
- Investigación sobre transferencia de instrucciones y continual pretraining: los 36 modelos objetivo del artículo se evalúan con la misma receta aplicada aquí, de modo que este checkpoint fija el techo «nativo» de comparación dentro de la familia Llama 3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente menciona la evaluación canónica del benchmark (puntuaciones de IFEval y tareas asociadas con vLLM 0.31.0 y lm-evaluation-harness 0.4.13, modo greedy, bfloat16) y valores de variabilidad: hasta 3,2 puntos en IFEval entre semillas de entrenamiento y entre 1,7 y 3,0 puntos al repetir la evaluación en otro trabajo, sin cifras absolutas.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: unos 16 GB de pesos, más caché KV; alrededor de 17-19 GB con contexto corto. En cuantización de 8 bits, aproximadamente 8-9 GB; en 4 bits, alrededor de 5-6 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: NVIDIA H200 (la usada para entrenar, unas 3,6 GPU-horas por ejecución) o A100/H100 para evaluación canónica; RTX 4090 (24 GB) cabe en bfloat16 con margen para contexto moderado.
- GPU de consumo: cabe en RTX 4090 y RTX 3090 a 24 GB en bfloat16; en tarjetas de 8-12 GB requeriría cuantización de 4 u 8 bits, no verificada en la ficha.
- Despliegue: la ficha indica transformers 5.x (el `config.json` usa `rope_parameters` y `dtype`) y vLLM 0.31.0 para la evaluación canónica; los pesos sharded en safetensors son compatibles con TGI por los metadatos del Hub. Opciones como llama.cpp, Ollama o conversión a GGUF no vienen acreditadas en la documentación del modelo.
- Latencia y throughput: no disponibles.
- Tamaño del repositorio: 16,1 GB (safetensors en bfloat16).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3-8B-donor-B-100k | 8,03 B | 8.192 (base); entrenado a 1.024 | Full fine-tune de referencia de benchmark | Meta Llama 3 Community License | Hugging Face, 65 descargas, 0 likes |
| NousResearch/Meta-Llama-3-8B | 8,03 B | 8.192 | Base preentrenado sin ajuste de chat | Meta Llama 3 Community License | Hugging Face (modelo base de este checkpoint) |
| NousResearch/Meta-Llama-3-8B-Instruct | 8,03 B | 8.192 | Ajuste de instrucciones | Meta Llama 3 Community License | Hugging Face; su plantilla de chat se usó aquí para entrenar |

El propio artículo menciona otros 36 modelos objetivo emparentados, pero sus identificadores y métricas no aparecen en la información proporcionada; no disponible.

## Limitaciones y advertencias

- Uso previsto restringido: referencia de benchmark y análisis de diferencias de pesos; fuera de alcance como asistente o en cualquier producto, y también usos médicos, legales o financieros.
- Solo ajuste supervisado: sin optimización por preferencias, sin ajuste de seguridad y sin evaluación de seguridad; puede generar texto falso, dañino u ofensivo.
- Sesgos y datos: la mezcla Tulu 3 SFT contiene subconjuntos generados por modelos de terceros cuyos términos aplican a sus salidas; hay que verificar esas licencias antes de cualquier uso más allá de la investigación. La mezcla no declara una licencia única en su tarjeta (partes ODC-BY).
- Varianza: una única receta y una única semilla; IFEval puede variar hasta 3,2 puntos entre semillas y entre 1,7 y 3,0 puntos al re-evaluar en otro trabajo, por lo que solo deben compararse métodos dentro de un mismo trabajo de evaluación.
- Sesgo de la receta: incluye Persona-IF, escrito para los tipos de restricción que evalúa IFEval, así que parte de la mejora en IFEval es esperable; se desconoce el solapamiento entre los datos de preentrenamiento de los objetivos e IFEval.
- Idioma: datos mayoritariamente en inglés; calidad en otros idiomas o dominios no medida.
- Redondeo: se publica una copia en bfloat16; los pesos float32 no están disponibles y las diferencias respecto a ellos son de redondeo bfloat16.
- Plantilla de chat: `chat_template.jinja` corresponde a la guardada con el tokenizador en entrenamiento; el benchmark evaluó con la plantilla de NousResearch/Meta-Llama-3-8B-Instruct fijada a un commit concreto.
- Licencia: Meta Llama 3 Community License y Acceptable Use Policy; el modelo es derivado de Meta Llama 3 y hereda sus restricciones de uso comercial.
- Longitud de contexto: el entrenamiento truncó secuencias a 1.024 tokens, muy por debajo del contexto del modelo base, lo que limita el rendimiento efectivo en entradas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Llama-3-8B-donor-B-100k
- Modelo base: https://huggingface.co/NousResearch/Meta-Llama-3-8B (commit `315b20096dc791d381d514deb5f8bd9c8d6d3061`)
- Plantilla y tokenizador de referencia: NousResearch/Meta-Llama-3-8B-Instruct (commit fijado en el `targets.json` del benchmark; no disponible en la información proporcionada)
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Artículo: «Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models» (anónimo para revisión; sin enlace disponible)
- Ficheros de licencia del repositorio: `LICENSE` y `USE_POLICY.md` en el propio repositorio de Hugging Face
