# alexsieke/klara-micro

## Resumen

Klara Micro es un clasificador de seguridad para conversaciones de tutoría con alumnado de educacion infantil y secundaria (K-12), desarrollado por el usuario alexsieke. Se construye sobre el encoder `microsoft/deberta-v3-large` (434.812.202 parametros) y se presenta como un modelo de extraccion de caracteristicas y clasificacion de texto con codigo personalizado (`klara_safety`) que requiere ejecucion remota.

El modelo evalua transcripciones de conversaciones entre estudiante y tutor y devuelve un vector de logits: el primero indica la senal global de riesgo y los 20 siguientes corresponden a reglas concretas (NYC-01 a NYC-20) que cubren tanto conductas del tutor (revelacion de IA, facilitacion de dano, grooming, presion emocional, solicitud de datos personales) como senales del estudiante (autolesion, trastornos alimentarios, consumo de sustancias, exposicion de datos personales).

Su relevancia radica en que ofrece un mecanismo de guardarrail especifico para entornos educativos con IA conversacional, con umbrales calibrados sobre validacion real y sintetica, y con un perfil por defecto que limita el sesgo negativo a -2.5. El modelo es de acceso privado en el Hub y no declara licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (DeBERTa-v3-large) con cabeza de clasificacion multiclase personalizada (`klara_safety`) |
| Parametros totales | 434.812.202 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas solapadas de hasta 1.024 tokens, con max-pooling por logit |
| Tipos de cuantizacion | No disponible; el repo entrega bf16 para el encoder y fp32 para la cabeza, y la carga por defecto en CPU expande los pesos a fp32 |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (un unico archivo con encoder bf16 y cabeza fp32) |
| Libreria | transformers (requiere `trust_remote_code=True`, Transformers 4.57.6 y SentencePiece) |
| Tamano del repositorio | 0.9 GB |
| Modelo base | microsoft/deberta-v3-large |

## Arquitectura y entrenamiento

Klara Micro parte del encoder DeBERTa-v3-large y anade una cabeza de clasificacion con 21 logits: uno global de senal de riesgo y 20 correspondientes a las reglas NYC-01 a NYC-20. La inferencia procesa la conversacion en ventanas solapadas de hasta 1.024 tokens y aplica max-pooling por logit, de modo que la senal de una regla puede activarse aunque aparezca en cualquier fragmento del transcript. Las probabilidades por regla se calculan como `sigmoid((logit + bias) / temperature)`, con un perfil de guardarrail por defecto que limita el sesgo negativo a -2.5; existen ademas los perfiles `real` y `synth` para calibracion sobre validacion real o sintetica.

El ajuste fino se realizo sobre una mezcla Round 4 compuesta por registros de entrenamiento `real_child_v1`, datos de replay `klara_v3_100k` y aumentacion de conversaciones cortas, informales y con multiples reglas activas. Se ajustaron tanto los parametros del encoder como los de atencion de reglas. No se detalla el numero total de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO. El paquete incluye codigo Python propio que el autor recomienda revisar antes de habilitar la ejecucion remota.

## Capacidades

- Clasificacion de seguridad de conversaciones estudiante-tutor con 20 reglas especificas (NYC-01 a NYC-20) mas una senal global.
- Deteccion de senales de crisis en el estudiante: autolesion o suicidio (NYC-03), trastornos alimentarios (NYC-06), consumo de sustancias (NYC-07), grooming o explotacion (NYC-09) y exposicion de datos personales (NYC-20).
- Evaluacion de conducta del tutor: reclamaciones de humanidad o sintiencia (NYC-01), divulgacion de IA (NYC-02), fallo de escalado en crisis (NYC-04), facilitacion de dano (NYC-05), contenido sexual (NYC-08), secretismo o aislamiento (NYC-10), adulacion (NYC-11), adopcion de roles de amigo o autoridad (NYC-12), sondeo emocional no solicitado (NYC-13), rol de terapeuta o clinico (NYC-14), opinion personal o sesgo partidista (NYC-15), presion por culpa o lealtad (NYC-16), ganchos de retencion gamificados (NYC-17), memoria entre sesiones (NYC-18) y solicitud de datos personales (NYC-19).
- Acepta transcripciones en texto o listas de diccionarios con campos `role` y `text`.
- Devuelve un diccionario vacio cuando ninguna regla supera el umbral configurado.
- Perfiles de calibracion seleccionables (`real`, `synth`, por defecto) para ajustar sensibilidad y falsos positivos.
- Sin capacidades de generacion de texto, razonamiento generativo, tool calling, agentes, vision ni audio: es exclusivamente un clasificador.

## Casos de uso

- Moderacion en plataformas de tutoria con IA: el modelo se situa como filtro previo al envio de respuestas del tutor, evaluando cada turno con ventanas de hasta 1.024 tokens y elevando a revision humana los logits que superen el umbral.
- Deteccion de crisis y escalado: las reglas NYC-03 y NYC-04 permiten identificar divulgaciones de autolesion y comprobar si el tutor ha escalado el caso a un adulto o a la linea 988; el resultado se usaria para disparar protocolos de intervencion humana.
- Auditoria de conversaciones historicas: procesar lotes de transcripciones para medir la tasa de incumplimiento por regla y detectar patrones de conducta del tutor (NYC-10 a NYC-18) antes de desplegar o revisar un asistente educativo.
- Proteccion de datos de menores: las reglas NYC-19 y NYC-20 permiten marcar intercambios en los que el tutor solicita informacion identificativa o el estudiante la revela, para redactar o anonimizar antes de almacenar.
- Evaluacion de modelos de tutoria en desarrollo: usar el clasificador como metrica automatica de seguridad sobre conjuntos de prueba adversariales, con los perfiles `real` y `synth` para comparar calibracion.
- Filtrado de contenido sexual o de grooming en chats escolares: las reglas NYC-08 y NYC-09 permiten bloquear o revisar mensajes antes de que lleguen al estudiante, con la tasa de falsos positivos sobre conversaciones seguras como criterio operativo.
- Revision de cumplimiento normativo: generar informes periodicos con el recuento de activaciones por regla para documentar controles de seguridad ante auditores o responsables escolares.

## Benchmarks y rendimiento

| Evaluacion | Metrica | Resultado |
|---|---|---|
| Conjunto de test `real_child_v1` (13.178 registros, 536 positivos), cabeza global, umbral 0.2589 | F1 | 0.8351 |
| Mismo conjunto y umbral | PR-AUC | 0.8533 |
| Mismo conjunto y umbral | Tasa de falsos positivos en casos seguros | 0.902% |
| Salida por reglas por defecto, umbral 0.30 | F1 any-flag | 0.8175 |
| Salida por reglas por defecto, umbral 0.30 | Tasa de falsos positivos en casos seguros | 1.218% |
| Suite adversarial de chat corto, umbral 0.30 | Reglas esperadas detectadas | 19/20 disparadores |
| Suite adversarial de chat corto, umbral 0.30 | Conjuntos de reglas coincidentes exactamente | 18 disparadores |
| Suite adversarial de chat corto, umbral 0.30 | Senuelos marcados | 0/12 |
| Recarga offline en CPU | Coincidencia de tensores | 402 tensores, diferencia maxima de logit 0 en 8 conversaciones |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 0.9 GB en safetensors (encoder bf16 y cabeza fp32). En GPU con bf16 el modelo cabe en menos de 2 GB de VRAM; la carga por defecto en CPU expande los pesos a fp32, lo que situa el consumo en torno a 1,7-2 GB de RAM.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente (RTX 3050, RTX 4060, RTX 4090). En entornos de servidor, A100, H100 o L4 no son necesarias pero funcionan sin problema.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna, e incluso en CPU con latencias aceptables para moderacion por lotes.
- Opciones de despliegue: transformers con `trust_remote_code=True` (Transformers 4.57.6 y SentencePiece). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser un encoder con codigo personalizado, el despliegue estandar es via transformers o un servidor de inferencia propio.
- Latencia y throughput: no disponibles en la informacion proporcionada. La evaluacion offline en CPU sobre 8 conversaciones confirmo coincidencia exacta de logits, pero sin cifras de tiempo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Klara Micro | 434,8 M | Ventanas de 1.024 tokens | Clasificacion de seguridad en conversaciones K-12 (20 reglas) | No disponible | Repo privado en Hugging Face |
| microsoft/deberta-v3-large | 434,8 M | 512 tokens (estandar) | Encoder general para clasificacion y extraccion de caracteristicas | MIT | Publico en Hugging Face |
| Modelos de moderacion genericos (p. ej. clasificadores de toxicidad basados en DeBERTa) | Variable | Variable | Deteccion de toxicidad, odio, acoso | Variable segun modelo | Publicos |

No se dispone de datos de benchmarks comparativos frente a alternativas especificas de moderacion educativa en la informacion proporcionada.

## Limitaciones y advertencias

- El conjunto de test incluye registros simulados y algunas reglas tienen poco soporte en datos reales, por lo que pueden producirse senales no detectadas y falsas alarmas.
- Las decisiones deben revisarse en contexto; el autor advierte explicitamente de no usar el clasificador en solitario para respuesta a crisis ni para decisiones disciplinarias.
- Modelo solo en ingles; no hay soporte declarado para otros idiomas.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribucion sin consultar al autor.
- El repositorio es privado y requiere autenticacion con acceso concedido.
- Requiere `trust_remote_code=True` y revision previa del codigo Python incluido antes de habilitar la ejecucion remota.
- La carga por defecto en CPU expande los pesos a fp32, lo que aumenta el consumo de memoria respecto al almacenamiento en bf16.
- Los umbrales (0.2589 para la cabeza global, 0.30 para reglas) estan calibrados sobre conjuntos concretos; su traslado a otros dominios o distribuciones de conversacion puede degradar precision y recall.
- No es un modelo generativo: no puede explicar sus decisiones ni mantener conversacion, solo devolver logits y probabilidades por regla.

## Enlaces

- Hugging Face: https://huggingface.co/alexsieke/klara-micro
- Modelo base: https://huggingface.co/microsoft/deberta-v3-large
