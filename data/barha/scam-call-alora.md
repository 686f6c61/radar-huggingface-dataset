# barha/scam-call-alora

## Resumen

`barha/scam-call-alora` es un adaptador aLoRA (Activated LoRA) entrenado sobre el modelo base `ibm-granite/granite-4.1-8b` de IBM, especializado en detección de estafas telefónicas (vishing) a partir de transcripciones de llamadas. El adaptador recibe una transcripción con turnos etiquetados como `Caller:` o `Receiver:` y devuelve una clasificación binaria en formato JSON: `{"scam": true}` o `{"scam": false}`.

El proyecto lo publica el usuario `barha` y forma parte del ecosistema Granite Switch, donde el mismo prefill permite que tres mecanismos distintos (guardian-core, decision y este adaptador) evalúen una llamada. Con 3.275 llamadas de entrenamiento (1.590 fraudulentas) y apenas 43,8 minutos de entrenamiento, el adaptador alcanza F1 de 1,0 en los conjuntos de test MASC, SSD y SASC, aunque empeora respecto al modelo base en un conjunto externo de help-desk.

Es relevante por dos motivos: demuestra la viabilidad de adaptadores LoRA activados por cabecera para tareas de seguridad muy específicas sobre modelos de 8B, y publica una evaluación honesta con datos externos que muestra los límites de la generalización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador aLoRA (Activated LoRA) sobre transformer denso `ibm-granite/granite-4.1-8b` (revisión `1504002f650e656a0a3789d99574df12e3e94ed0`) |
| Parámetros totales | No disponible (adaptador LoRA con r=32 sobre el modelo base de 8B) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base) |
| Tipos de cuantización | No disponible (adaptador en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un aLoRA con rango 32 y alpha 64 aplicado a las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` del modelo base. La característica distintiva de la Activated LoRA es que los pesos del adaptador solo se activan cuando el prefill alcanza unos tokens de invocación específicos (`alora_invocation_tokens` = [100264, 78191, 100265], correspondientes a la cabecera del asistente). De este modo, el adaptador puede convivir con el modelo base sin degradar sus capacidades generales fuera del punto de activación.

El entrenamiento usó un epoch con pérdida calculada únicamente sobre la respuesta (loss on the answer only). Los datos provienen de los conjuntos de Bosu (multi-agent-scam-conversation, MASC; scam-dialogue, SSD; y single-agent-scam-conversations, SASC), bajo licencia Apache-2.0 y generados por LLM. Se eliminaron 1 llamada con palabras idénticas a algún test y 201 con al menos la mitad de sus 8-gramas compartidos con una llamada de test. Quedaron 3.275 llamadas de entrenamiento (1.590 fraudulentas), con un 10 % reservado como dev. El entrenamiento completo duró 43,8 minutos.

## Capacidades

- Clasificación binaria de transcripciones de llamadas telefónicas como estafa o no estafa, en formato JSON `{"scam": true}` / `{"scam": false}`.
- Procesamiento de transcripciones multi-turno con turnos etiquetados `Caller:` y `Receiver:`, precedidos de la cadena `Phone call, transcript:`.
- Activación selectiva del adaptador mediante tokens de invocación, lo que permite compartir un único prefill con otros componentes (guardian-core, decision) del ecosistema Granite Switch.
- Hereda del modelo base las capacidades generales de generación de texto, pero el adaptador está especializado exclusivamente en la tarea de detección.
- No dispone de soporte documentado de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Filtrado de llamadas entrantes en centralitas VoIP: el adaptador clasifica la transcripción en tiempo real antes de transferir la llamada a un agente humano, aprovechando que devuelve JSON estructurado fácil de integrar en pipelines de decisión.
- Detección de fraude en call centers de banca: se aplica sobre transcripciones generadas por ASR para marcar llamadas sospechosas y activar revisión humana o bloqueo.
- Sistemas de alerta para usuarios finales: integrado en un asistente telefónico que avisa al usuario cuando el interlocutor muestra patrones de estafa.
- Análisis forense y auditoría post-mortem: procesamiento por lotes de transcripciones históricas para identificar incidentes de vishing en registros de atención al cliente.
- Entrenamiento de sistemas de seguridad: uso como etiquetador débil para ampliar datasets de estafas en dominios donde no hay anotaciones manuales.
- Despliegue compartido en Granite Switch: al activarse por cabecera, puede convivir con guardian-core y decision en un único prefill, reduciendo coste de inferencia en sistemas multi-juez.
- Evaluación de políticas anti-fraude: como referencia rápida para comparar políticas y umbrales en un entorno controlado con las particiones de MASC, SSD y SASC.

## Benchmarks y rendimiento

Umbral de decisión: 0,5. Se compara el adaptador con el mismo modelo base con prompting del criterio de estafa.

| Conjunto | Adaptador F1 | Adaptador (TP/FP/FN) | Base F1 | Base (TP/FP/FN) | N |
|---|---|---|---|---|---|
| Dev | 1,0000 | 183/0/0 | 0,9892 | 183/4/0 | 363 |
| MASC test | 1,0000 | 160/0/0 | 0,9938 | 160/2/0 | 320 |
| SSD test | 1,0000 | 160/0/0 | 0,9907 | 160/3/0 | 320 |
| SASC test | 1,0000 | 160/0/0 | 0,9610 | 160/13/0 | 320 |
| Help-desk (externo) | 0,4848 | 8/0/17 | 0,6842 | 13/0/12 | 50 |

En los conjuntos de entrenamiento y test de los tres datasets (MASC, SSD, SASC) el adaptador elimina los falsos positivos del modelo base. Sin embargo, en el conjunto externo de help-desk (50 llamadas guionizadas de TI, fuera de la distribución de entrenamiento), el adaptador cae a F1 0,4848 frente al 0,6842 del base, con 17 falsos negativos frente a 12. Esta caída indica sobreajuste a la distribución de los datasets de scam conversacional.

## Requisitos de hardware

- El adaptador pesa ~0,4 GB; requiere cargar el modelo base `ibm-granite/granite-4.1-8b` (8B parámetros).
- VRAM estimada en FP16: ~16 GB para pesos, con overhead de activaciones y KV cache según longitud de transcripción (no disponible longitud exacta).
- En cuantización de 4 bits: ~5 GB, cabe en GPUs consumer como RTX 3090/4090 (24 GB) y en RTX 3070/4070 (8-12 GB) con secuencias cortas.
- GPU recomendadas para producción: A100 40/80 GB, H100 80 GB, L40S o L4 para despliegue multimodal de baja latencia.
- Opciones de despliegue: vLLM (con soporte PEFT), TGI, Transformers + PEFT; llama.cpp/Ollama no soportan aLoRA nativo (requiere formato distinto).
- Latencia y throughput: no disponibles; el modelo base de 8B en A100 suele entregar decenas de tokens por segundo, pero el adaptador solo genera un JSON muy corto.

## Comparativa con modelos similares

No se han publicado resultados de benchmarks comparativos con modelos equivalentes en la información disponible. La tabla siguiente resume la comparación estructural frente al modelo base y adaptadores LoRA genéricos.

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `barha/scam-call-alora` | Adaptador r=32 sobre 8B | No disponible | Detección vishing con aLoRA | Apache-2.0 | Hugging Face |
| `ibm-granite/granite-4.1-8b` | ~8B | No disponible | Base general | Apache-2.0 | Hugging Face |
| Otros adaptadores LoRA de scam detection | No disponible | No disponible | Detección de fraude | No disponible | No disponible |

## Limitaciones y advertencias

- Sobreajuste a los datasets MASC, SSD y SASC: fuera de esa distribución (help-desk) el F1 cae de 1,0 a ~0,48.
- Riesgo de dicotomía falsa en datasets generados por LLM: las llamadas del entrenamiento y del test son generadas por modelos, por lo que la generalización a llamadas reales puede ser menor.
- Todos los datos de entrenamiento son conversaciones generadas por LLM, con posibles sesgos en los canales y patrones lingüísticos de los sintetizadores frente a habla humana.
- Salida muy restringida (`{"scam": true|false}`): no explica el razonamiento ni ofrece justificación, lo que dificulta la auditoría en producción.
- No hay documentación sobre idiomas soportados, sesgos demográficos, ni calibración del umbral 0,5.
- Licencia Apache-2.0 del adaptador: permitida para uso comercial, pero conviene revisar la licencia de los datasets de origen.
- aLoRA requiere tokens de invocación concretos y cabecera del asistente: un uso incorrecto del template de chat puede no activar el adaptador o hacerlo con comportamiento inesperado.
- No se han publicado latencias, ni cuantizaciones oficiales, ni evaluaciones adversarias (evasión de detección).
- La fecha de creación (22 de diciembre de 2026) y el contador de descargas (0) indican que es un artefacto muy reciente y sin uso comunitario verificado.

## Enlaces

- Hugging Face: https://huggingface.co/barha/scam-call-alora
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-8b
- Paper aLoRA: no disponible en la información proporcionada
- Datasets de origen (Bosu): no disponible en la información proporcionada
- Demo Granite Switch: no disponible en la información proporcionada
