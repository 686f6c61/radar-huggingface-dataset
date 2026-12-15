# Gagan-453/Llama-3.2-3B-hinglish-expense-GGUF

## Resumen

Llama-3.2-3B-hinglish-expense-GGUF es un ajuste fino del modelo base meta-llama/Llama-3.2-3B-Instruct, desarrollado por el usuario Gagan-453, orientado a la extraccion de informacion de gastos a partir de mensajes en hinglish (mezcla de hindi y ingles en script latino). El modelo recibe texto informal, como "kal raat dinner 1.2k, 4 logo mein split", y devuelve un JSON con los tramos de gasto detectados, que despues se resuelven mediante codigo determinista para cantidades, fechas y divisiones.

El ajuste se realizo con un adaptador LoRA de rango 16 fusionado en los pesos, entrenado sobre aproximadamente 11.900 ejemplos completamente sinteticos. Se distribuye en formato GGUF cuantizado Q4_0 (2,0 GB) para su uso con llama.cpp, y tambien incluye el adaptador LoRA original en formato MLX. Es relevante porque aborda un caso de uso muy concreto y poco cubierto: la extraccion estructurada de gastos en lenguaje code-mixed, con un rendimiento medido del 84% de coincidencia exacta sobre 89 mensajes reales de WhatsApp.

El modelo esta pensado para integraciones ligeras en local (portatil con GPU Apple M5 o CPU), no como un asistente generalista. Su utilidad depende de usar exactamente el prompt de sistema y el esquema JSON con los que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino con LoRA fusionado |
| Parametros totales | 3B (modelo base Llama-3.2-3B-Instruct; el recuento de parametros del repo no esta verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_0 (pesos) con embeddings de tokens q8_0, generado con `llama-quantize --pure` |
| Idiomas soportados | Hindi (hi) e ingles (en), en mensajes hinglish con script latino |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | GGUF (`model-Q4_0.gguf`, 2,0 GB) y adaptador LoRA MLX en `adapter/` |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only denso de 3.000 millones de parametros. Sobre el se aplico un adaptador LoRA de rango 16, alpha 32, dropout 0,05, en todas las proyecciones lineales, entrenado durante 2 epocas con tasa de aprendizaje 2e-4 con decaimiento coseno, 3% de warmup y tamano de batch efectivo 16. La perdida se calculo unicamente sobre la respuesta. El entrenamiento se realizo con MLX en un Apple M5 y el adaptador se fusiono posteriormente en los pesos antes de cuantizar a GGUF.

Los datos de entrenamiento (version v3a) son aproximadamente 11.900 ejemplos completamente sinteticos: mensajes generados a partir de plantillas con lexicos hinglish y negativos dificiles, mas mensajes redactados por un Qwen2.5-14B local a partir de etiquetas fijadas de antemano y filtrados por validacion. Una cuarta parte de los mensajes con varios elementos contiene un elemento con division en una posicion aleatoria. Se realizo una comprobacion de fuga de n-gramas contra el conjunto de test, con solapamiento exacto cero (se descarto una coincidencia cercana).

La innovacion principal no es arquitectonica sino de diseno del pipeline: el modelo extrae los tramos textuales de gasto y un codigo determinista resuelve cantidades, fechas y divisiones, lo que reduce el riesgo de errores numericos del LLM. El prompt de sistema y el esquema JSON de salida deben coincidir exactamente con los usados en entrenamiento.

## Capacidades

- Extraccion de informacion: identifica si un mensaje contiene un gasto del autor y devuelve los elementos con importe, concepto, categoria, fecha y division.
- Salida estructurada en JSON con campos `is_expense` e `items` (amount, item, category, date, split).
- Manejo de mensajes hinglish con script latino, incluyendo expresiones informales como "kal raat" o "1.2k".
- Deteccion de division de gastos entre varias personas ("4 logo mein split").
- Clasificacion de negativos: mensajes que mencionan dinero pero no son un gasto del autor.
- Generacion de texto conversacional heredada del modelo base Llama-3.2-3B-Instruct, aunque no es el proposito principal.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Registro automatico de gastos personales desde WhatsApp: el modelo procesa mensajes de chat y devuelve JSON con los gastos detectados, que una aplicacion persiste en una hoja de calculo o base de datos. Es adecuado porque esta entrenado especificamente sobre mensajes reales de este tipo y funciona en local con baja latencia (250 ms p50 en GPU de portatil M5).
- Aplicaciones de finanzas personales para usuarios hispanohablantes de la India: integracion en una app movil o web que envia el texto del usuario a un servidor local con llama.cpp y muestra el gasto estructurado antes de confirmarlo.
- Clasificacion de gastos compartidos: el campo `split` con `people` e `includes_me` permite dividir automaticamente gastos entre amigos o companeros de piso, algo habitual en mensajes de grupo.
- Filtrado de ruido en chats financieros: el modelo distingue entre gastos propios y menciones de dinero ajenas (precios, planes, pagos de otros), lo que permite descartar mensajes irrelevantes antes de procesarlos.
- Prototipado rapido de pipelines de extraccion de informacion: al ser un modelo de 3B en GGUF Q4_0, se puede desplegar en un portatil para validar el enfoque antes de escalar a un modelo mayor o a un servicio en la nube.
- Investigacion sobre modelos code-mixed: sirve como referencia reproducible (datos sinteticos, receta LoRA y evaluacion con intervalos de confianza) para estudiar extraccion de informacion en hinglish.
- Automatizacion de notas de voz transcritas: si el texto proviene de una transcripcion de audio en hinglish, el modelo puede extraer los gastos igualmente, siempre que el texto resultante mantenga el formato esperado.

## Benchmarks y rendimiento

Evaluacion sobre 89 mensajes reales de WhatsApp que mencionan dinero (privados, nunca usados en entrenamiento). La metrica es coincidencia exacta: todos los campos de cada registro correctos, incluida la clasificacion "no es un gasto".

| Modelo | Coincidencia exacta [IC 95%] | Latencia p50 (GPU portatil M5) |
|---|---|---|
| Llama-3.2-3B-Instruct, prompt 6-shot | 0,56 [0,46-0,67] | 479 ms |
| Llama-3.1-8B-Instruct, prompt 6-shot | 0,80 [0,71-0,88] | 624 ms |
| Version anterior (datos v2) | 0,82 [0,74-0,90] | 245 ms |
| Este modelo (datos v3a) | 0,84 [0,76-0,91] | 250 ms |

Datos adicionales: en un conjunto de desafio de 65 mensajes, los elementos con division junto a otros elementos pasaron de 0/10 a 10/10 correctos. La mejora sobre v2 en el conjunto real queda dentro del ruido. El modelo v2 obtuvo la misma puntuacion (0,82) en Q8_0, y en CPU con 4 hilos su p50 fue de 419 ms.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,0 GB para los pesos Q4_0, mas overhead de contexto KV; en la practica cabe en torno a 2,5-3 GB segun longitud de contexto.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3050, RTX 4060, etc.); el autor lo evaluo en GPU de portatil Apple M5 (250 ms p50).
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB de VRAM; tambien funciona en CPU con 4 hilos (419 ms p50).
- Opciones de despliegue: llama.cpp (`llama-server -m model-Q4_0.gguf --jinja --port 8088`), llama-cpp-python, Ollama (importando el GGUF), y cualquier runtime compatible con GGUF. El adaptador MLX requiere el ecosistema MLX en Apple Silicon.
- Latencia y throughput: p50 de 250 ms en GPU de portatil M5 y 419 ms en CPU con 4 hilos para el caso de uso documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (tarea) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Llama-3.2-3B hinglish-expense) | 3B | No disponible | 0,84 exact match (89 mensajes) | Llama 3.2 Community License | GGUF en HF, adaptador MLX |
| Llama-3.2-3B-Instruct (6-shot) | 3B | No disponible | 0,56 exact match | Llama 3.2 Community License | HF, ampliamente disponible |
| Llama-3.1-8B-Instruct (6-shot) | 8B | No disponible | 0,80 exact match | Llama 3.1 Community License | HF, ampliamente disponible |

El ajuste fino supera al modelo base con prompt few-shot en 28 puntos porcentuales de coincidencia exacta, con una latencia menor (250 ms frente a 479 ms) y con menos de la mitad de parametros que el 8B, que obtiene 0,80. No se dispone de otros modelos especializados en extraccion de gastos en hinglish para comparar.

## Limitaciones y advertencias

- Error principal: falsos positivos en conversaciones sobre dinero que no son gasto del autor (planes, precios, pagos de terceros).
- Mensajes que mezclan gastos propios y dinero ajeno en la misma linea suelen registrarse completos o ignorarse completos; una version de datos que lo corregia en el conjunto de desafio perdio precision en mensajes reales y no se publico.
- Evaluacion sobre los mensajes de una sola persona (n = 89), con intervalos de confianza amplios; el rendimiento en otros usuarios puede variar.
- Solo cubre hinglish en script latino; no soporta devanagari ni otros idiomas.
- Requiere usar exactamente el prompt de sistema y el esquema JSON de entrenamiento; con prompts distintos el rendimiento no esta garantizado.
- Licencia Llama 3.2 Community License: uso comercial permitido con condiciones (atribucion, politica de uso aceptable); revisar `LICENSE` y `USE_POLICY.md` antes de desplegar en produccion.
- El modelo base puede heredar sesgos de Llama 3.2; no se han documentado evaluaciones de sesgo especificas para este ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gagan-453/Llama-3.2-3B-hinglish-expense-GGUF
- Repositorio del proyecto: https://github.com/Gagan-453/hinglish-expense-extractor
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
