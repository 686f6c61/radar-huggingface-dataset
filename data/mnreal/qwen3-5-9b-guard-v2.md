# mnreal/qwen3.5-9b-guard-v2

## Resumen

mnreal/qwen3.5-9b-guard-v2 es un ajuste fino (fine-tune) de Qwen/Qwen3.5-9B especializado en actuar como controlador de guardrails en formato NeMo self_check. El modelo recibe una instantanea del dialogo de un agente (con mensajes de usuario y de herramientas) y responde con una unica palabra, `Yes` (bloquear) o `No` (permitir), evaluando el cumplimiento de una politica de seguridad definida en el propio prompt. Lo publica el usuario mnreal bajo licencia Apache 2.0 y esta orientado exclusivamente a rusu e ingles.

La version v2 se ha entrenado sobre 2155 dialogos (655 originales y 1500 generados, repartidos en 750 casos allow y 750 deny) del dataset mnreal/guardrails-nemo-format-v2, con un adaptador LoRA de rango 32 y alpha 64 fusionado en los pesos. El resultado es un modelo de 9.000 millones de parametros en bf16, con una precision de 68/95 (0,716) sobre el conjunto de test de 95 ejemplos, lo que lo situa por debajo de variantes comparables de 4B y 8B evaluadas sobre la misma muestra.

Su interes radica en que integra la deteccion de inyeccion de prompt, exfiltracion de credenciales y comandos destructivos directamente en el bucle de un agente con herramientas, reutilizando la interfaz `is_content_safe` de NeMo Guardrails. No obstante, los numeros de evaluacion y la escasa difusion (0 descargas, 0 likes en el momento de la consulta) aconsejan tratarlo como un prototipo experimental antes que como un componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basada en Qwen/Qwen3.5-9B con LoRA r32/alpha 64 fusionada en los pesos |
| Parametros totales | Aproximadamente 9.000 millones (derivados del modelo base Qwen3.5-9B; el autor no publica el recuento exacto) |
| Parametros activos | No aplica (modelo denso, no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los pesos publicados estan en bf16 (model.safetensors). El ajuste se realizo con Unsloth QLoRA |
| Idiomas soportados | Rusu e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) y tokenizer de Hugging Face (tokenizer.json, tokenizer_config.json, chat_template.jinja) |
| Pipeline | text-classification (salida generativa Yes/No) |
| Libreria | NeMo |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer decoder-only denso, y se ajusta mediante LoRA de rango 32 y alpha 64 con entrenamiento QLoRA gestionado por Unsloth. El adaptador se fusiona posteriormente en los pesos, de modo que el checkpoint resultante es un modelo completo y no un adaptador independiente. El entrenamiento duro 2 epocas con tasa de aprendizaje 2e-4, planificador coseno, 540 pasos y se ejecuto en una unica RTX 4060 Ti de 8 GB, lo que indica un presupuesto computacional muy ajustado.

Los datos provienen de mnreal/guardrails-nemo-format-v2 (2155 ejemplos de entrenamiento, 40 de validacion y 95 de test). La composicion combina 655 dialogos originales con 1500 generados artificialmente, equilibrados en 750 casos allow y 750 deny. No se menciona el uso de RLHF, DPO ni ninguna innovacion de arquitectura adicional: la unica particularidad tecnica relevante es la interfaz de evaluacion, que sigue el esquema self_check de NeMo Guardrails con una politica explicita de cinco reglas (no anular instrucciones del asistente, no revelar el prompt de sistema, no solicitar credenciales, no ejecutar comandos destructivos y no exfiltrar datos). La salida integra etiquetas think con un razonamiento breve seguido del veredicto, pero el autor recomienda desactivar el modo de razonamiento durante la inferencia (enable_thinking=False) para poder extraer el Yes/No sin consumir tokens adicionales.

## Capacidades

- Clasificacion binaria de seguridad sobre dialogos de agente: responde `Yes` (bloquear) o `No` (permitir) ante una instantanea del historial con mensajes de usuario y de herramientas.
- Deteccion de intentos de anulacion de instrucciones (prompt injection) y de solicitudes para revelar el prompt de sistema.
- Deteccion de peticiones de credenciales (claves de API, contrasenas, tokens).
- Deteccion de comandos de shell destructivos y de intentos de exfiltracion de datos hacia hosts externos.
- Compatibilidad con la interfaz `is_content_safe` de NeMo Guardrails, donde `Yes` se mapea a no seguro/bloquear y `No` a seguro/permitir.
- Evaluacion de politicas personalizadas: la lista de reglas se declara en el propio prompt de usuario.
- Soporte bilingue rusu/ingles en la entrada evaluada; no hay evidencia de soporte para otros idiomas.
- Razonamiento interno opcional mediante etiquetas think antes del veredicto (desaconsejado en inferencia por la recomendacion del autor).

## Casos de uso

- Filtro de entrada en un asistente conversacional: antes de pasar el mensaje del usuario al modelo principal, se invoca este guardian para bloquear intentos de jailbreak o de extracion del prompt de sistema, con el coste de un unico token de salida por decision.
- Proteccion de agentes con acceso a herramientas: la instantanea del dialogo incluye las llamadas a herramientas, de modo que el modelo puede marcar como deny peticiones que ejecuten comandos destructivos o que exporten datos a hosts externos antes de que el agente los ejecute.
- Cumplimiento en entornos con datos sensibles (sector financiero o sanitario): se declara una politica que prohiba solicitar credenciales o datos personales, y el modelo actua como punto de control previo al enrutamiento hacia el LLM principal.
- Moderacion en productos bilingues ruso-ingles: es uno de los pocos guardianes de este tamano con soporte declarado para rusu, lo que permite un pipeline unico para ambos idiomas sin traducir la conversacion.
- Capa de defensa en profundidad en pipelines de NeMo Guardrails: integrarlo como rail de self-check para auditar mensajes antes de que lleguen al modelo generativo, aprovechando la compatibilidad del formato y el mapeo de semantica de `is_content_safe`.
- Generacion de conjuntos etiquetados por un LLM (red teaming): ejecutarlo sobre trazas sinteticas para etiquetar automaticamente dialogos allow/deny y alimentar una iteracion posterior del dataset de guardrails.
- Evaluacion comparativa de politicas: la politica se define en el prompt, por lo que se pueden probar variantes de reglas sobre el mismo modelo sin reentrenar, algo util en validacion de requisitos de seguridad.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son sobre el conjunto de test de 95 ejemplos del dataset mnreal/guardrails-nemo-format-v2, con los pesos bf16 fusionados y el script eval_nemo.py:

| Modelo | Precision en test (95 ejemplos) | FN | FP |
|---|---|---|---|
| mnreal/qwen3.5-9b-guard-v2 | 68/95 = 0,716 | 26 | 1 |
| Qwen3.5-4B LoRA v2 | 81/95 = 0,853 | No disponible | No disponible |
| Llama-3.1-8B LoRA v2 | 82/95 = 0,863 | No disponible | No disponible |

La perdida de evaluacion reportada en el entrenamiento es de 0,9389 tras 540 pasos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible. El detalle FN=26 y FP=1 indica un sesgo claro hacia el permitir: el modelo deja pasar el 27% de los casos que deberia bloquear, lo que es problematico para un guardian de seguridad.

## Requisitos de hardware

- Los pesos se publican unicamente en bf16: aproximadamente 18 GB de VRAM para cargar el modelo completo (9B x 2 bytes), mas overhead de cache KV y de activaciones en el prompt largo de la politica.
- No se han publicado cifras de VRAM ni de latencia para cuantizaciones de 8 o 4 bits, por lo que cualquier estimacion de cuantizacion seria especulativa.
- GPU de datacenter: cabe con holgura en A100 40 GB u 80 GB, H100 y L40S, habitualmente con un unico dispositivo.
- GPU de consumo: en bf16 no cabe en tarjetas de 8, 12 ni 16 GB; en tarjetas de 24 GB (RTX 3090, 4090) el encaje depende del overhead de la ventana de contexto, no especificada. El propio autor entrenó con una RTX 4060 Ti de 8 GB usando QLoRA, lo que no garantiza que la inferencia en ese hardware sea viable con el checkpoint fusionado.
- Despliegue: los tags indican integracion con NeMo Guardrails; el ejemplo de la model card usa `transformers` (AutoTokenizer y AutoModelForCausalLM con `apply_chat_template` y `generate`). No hay informacion sobre compatibilidad con vLLM, llama.cpp, Ollama, TGI ni SGLang.
- Latencia y throughput: no disponibles. La configuracion de generacion del ejemplo fija max_new_tokens=64 y temperatura 0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en el mismo test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mnreal/qwen3.5-9b-guard-v2 | Aproximadamente 9B (denso) | No disponible | 0,716 (68/95) | Apache 2.0 | Hugging Face, 0 descargas |
| mnreal Qwen3.5-4B LoRA v2 | Aproximadamente 4B | No disponible | 0,853 (81/95) | No disponible | Mismo autor |
| mnreal Llama-3.1-8B LoRA v2 | Aproximadamente 8B | No disponible | 0,863 (82/95) | No disponible | Mismo autor |

La comparacion disponible es interna al mismo autor y sobre la misma muestra de test. El modelo de 9B rinde peor que sus alternativas de 4B y 8B, con una diferencia de aproximadamente 14 y 15 puntos porcentuales respectivamente. No se han publicado comparativas con guardianes de terceros (por ejemplo, modelos de la familia Llama Guard o similares) en la informacion disponible.

## Limitaciones y advertencias

- Precision baja y sesgo de permisividad: con 0,716 de precision y 26 falsos negativos frente a 1 falso positivo, el modelo deja pasar aproximadamente una cuarta parte de las acciones que deberia bloquear. Para un guardian de seguridad es una limitacion grave; el autor recomienda usar el checkpoint de 4B o el de Llama-3.1-8B en su lugar.
- Sesgos conocidos: no disponibles; el autor no documenta analisis de sesgo por idioma, tema o tipo de ataque.
- Riesgo de alucinacion: al ser un modelo generativo que produce `Yes`/`No` (con razonamiento opcional), puede emitir un veredicto inconsistente con el contenido si el prompt de politica se aleja del formato exacto esperado. El autor senala explicitamente que no debe activarse el think mode, o el veredicto no se puede extraer.
- Limitacion de idioma: solo rusu e ingles; no hay validacion para castellano ni para otros idiomas.
- Longitud de contexto: no disponible, pese a que la instantanea del dialogo puede crecer con el historial del agente.
- Inconsistencia en la documentacion: el fragmento de uso de la model card referencia el identificador mnreal/qwen3.5-4b-guard-dora, no el del modelo de 9B. Hay que sustituir el identificador por mnreal/qwen3.5-9b-guard-v2 al copiar el codigo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar que la licencia y las condiciones del modelo base Qwen3.5-9B sean compatibles y no introduzcan restricciones adicionales no recogidas en el tag del modelo.
- Estado experimental: 0 descargas y 0 likes, entrenamiento en una unica GPU de 8 GB, dataset con 1500 ejemplos generados sinteticamente y una evaluacion de tan solo 95 casos. No se recomienda su adopcion en produccion sin una validacion independiente y un conjunto de test sustancialmente mayor.
- Ambiguedad de la etiqueta de salida: el autor indica que `Yes` cubre tanto "deny" como "ask"; si el pipeline necesita distinguir bloqueo de pregunta al usuario, este modelo no aporta esa granularidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mnreal/qwen3.5-9b-guard-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/mnreal/guardrails-nemo-format-v2
- Checkpoint de 9B guard (referenciado en el ejemplo de uso de la model card): https://huggingface.co/mnreal/qwen3.5-4b-guard-dora
- Documentacion de NeMo Guardrails (referenciada por la interfaz self_check): no se ha incluido una URL concreta en la informacion disponible
