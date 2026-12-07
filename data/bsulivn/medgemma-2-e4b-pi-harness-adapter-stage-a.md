# bsulivn/medgemma-2-E4B-pi-harness-adapter-stage-a

## Resumen

El adaptador `medgemma-2-E4B-pi-harness-adapter-stage-a` es un LoRA de tipo PEFT publicado por el usuario bsulivn que adapta el modelo medico `google/medgemma-2-E4B-it` para operar como agente de codificacion dentro del arnes Pi (`@earendil-works/pi-coding-agent` v1.5.2), con herramientas integradas de lectura, escritura, edicion y ejecucion de comandos. El objetivo no es mejorar el conocimiento clinico del modelo base, sino ensenarle a emitir llamadas de herramienta y secuencias de acciones estructuradas sobre tareas FHIR y calculos medicos, reduciendo errores de formato y ordenes clinicas innecesarias. El adaptador se entrena y evalua integramente en local sobre hardware Apple Silicon.

Tecnicamente es un LoRA de rango 32 y alpha 64 aplicado exclusivamente a las 42 capas del decodificador de texto del modelo base, con las torres de vision y audio congeladas. Supone 69,76 millones de parametros entrenables, un 0,94 por ciento del total, y se distribuye tanto en formato PEFT de Hugging Face como en pesos nativos MLX. El entrenamiento se hizo con `mlx-lm` sobre 328 trayectorias verificadas y sin fuga de datos de test.

Su relevancia es doble: por un lado documenta un experimento reproducible de adaptacion de un modelo medico a un arnes agentico concreto; por otro, sus resultados son honestos sobre los limites del SFT estatico, mostrando mejora en tareas FHIR estructuradas pero degradacion en calculo clinico. Es material de investigacion, no un modelo listo para produccion clinica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer multimodal (texto, vision y audio) `google/medgemma-2-E4B-it`; solo se adaptan las 42 capas del decodificador de texto |
| Parametros totales | No disponible para el adaptador; 69,76 M de parametros entrenables (0,94 % del modelo base) |
| Parametros activos | No disponible (el modelo base se denomina E4B; no se detalla en la informacion proporcionada si es MoE) |
| Longitud de contexto | 4096 tokens durante el entrenamiento (`max_seq_length=4096`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Pesos base entrenados sobre cuantizacion MLX de 8 bits; el adaptador se distribuye en safetensors PEFT y en pesos MLX |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `health-ai-developer-foundations` (Health AI Developer Foundations Terms of Use de Google) |
| Formato de pesos | Safetensors (PEFT, raiz del repo) y MLX (`mlx/`) |
| Rango LoRA / alpha | r=32, lora_alpha=64 (scale=2.0), dropout=0.05 |
| Modulos objetivo | `q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj` |
| Tamano del repo | 0,6 GB |
| Libreria | peft |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 con dropout 0,05 aplicado a las proyecciones de atencion y MLP de las 42 capas del decodificador de texto del modelo base. Las torres de vision y audio permanecen congeladas, de modo que el adaptador solo modifica el comportamiento textual y de llamada a herramientas. El modelo base se cargo en una cuantizacion MLX de 8 bits verificada bit a bit contra el original, comprobando la coincidencia exacta de `text_config` y `chat_template.jinja`.

El entrenamiento se realizo con `mlx_lm.lora` durante 180 iteraciones, batch efectivo de 4, learning rate coseno de 1,5e-5 a 1,5e-6 con 15 pasos de calentamiento, `weight_decay=0.01` y longitud de secuencia maxima de 4096. El dataset consta de 328 ejemplos de entrenamiento y 37 de validacion, agrupados por tarea y sin fuga hacia el split de test: 108 trayectorias Pi verificadas del split de train de MedCalc-Bench Verified (muestreo por rechazo, con dos notas PMC solapadas con el test oficial detectadas y excluidas), 76 tareas FHIR sinteticas disjuntas que cubren los 10 arquetipos de MedAgentBench, y 35 ejemplos de preservacion de MedQA generados on-policy por el propio E4B. El enmascaramiento de perdida se verifico token a token sobre las etiquetas think de Gemma 4 y las llamadas de herramienta, sin discrepancias. La perdida de validacion bajo de 0,816 a 0,440 y la de entrenamiento final fue 0,453, en 1 hora y 38 minutos sobre un Apple M4 Pro con 48 GB de memoria unificada.

## Capacidades

- Generacion de texto y razonamiento clinico en ingles sobre el modelo base MedGemma 2 E4B.
- Llamada estructurada a herramientas del arnes Pi: `read`, `bash`, `edit` y `write`.
- Ejecucion de flujos agenticos multi-paso sobre tareas FHIR (ventanas de laboratorio de 24 horas, guardrails condicionales de magnesio, tendencias de glucosa).
- Uso de calculadoras clinicas mediante ejecucion de codigo Python dentro del arnes (enfoque Python-first).
- Preservacion de conocimiento clinico cerrado (MedQA) tras el ajuste.
- Etiquetas think de Gemma 4 para razonamiento explicito antes de la accion.
- Capacidades multimodales del modelo base (vision y audio) teoricamente presentes pero no adaptadas ni evaluadas en este adaptador.

## Casos de uso

- Investigacion en arneses agenticos medicos: sirve como punto de partida reproducible para estudiar como un LoRA de bajo rango modifica el comportamiento de llamada a herramientas de un modelo medico, con trayectorias y benchmarks publicados.
- Automatizacion de consultas FHIR: el adaptador aprende a emitir peticiones `curl -sfS` y a interpretar respuestas JSON de un servidor FHIR, util para prototipos de integracion con registros clinicos sinteticos.
- Evaluacion de guardrails clinicos: los ejemplos de magnesio condicional y ventanas de laboratorio permiten probar si un agente evita ordenes innecesarias antes de solicitarlas.
- Banco de pruebas de calculo clinico: integrado con MedCalc-Bench Verified para medir si el agente selecciona la calculadora correcta y ejecuta el calculo en Python.
- Estudio de olvido catastrofico: los guards de MedQA y PubMedQA permiten cuantificar cuanto conocimiento cerrado se pierde al adaptar a tareas agenticas.
- Desarrollo local en Apple Silicon: al incluir pesos MLX y haberse entrenado en un M4 Pro, es adecuado para flujos de prototipado sin GPU dedicada.
- Comparacion de estrategias de entrenamiento: sirve de referencia para contrastar SFT estatico frente a RL online (AsyncGRPO) en la misma tarea, tal como documenta el autor.

## Benchmarks y rendimiento

| Benchmark / guard | Google publicado (test completo) | E4B 4K baseline | E4B 12K techo | E4B Stage A LoRA (12K) | Delta vs techo 12K (McNemar p) | Referencia 26B-A4B 12K |
|---|---|---|---|---|---|---|
| MedAgentBench (30 tareas FHIR) | 53,3 % / 86,3 % | 16/30 (53,3 %) | 19/30 (63,3 %) | 21/30 (70,0 %) (77,8 % sin timeouts) | +6,7 pp (p = 0,75; +6 / −4) | 27/30 (90,0 %) |
| MedCalc-Bench Verified (50 tareas) | 59,1 % / 72,8 % | 23/50 (46,0 %) | 27/50 (54,0 %) | 24/50 (48,0 %) | −6,0 pp (p = 0,45; +2 / −5) | 32/50 (64,0 %) |
| Agentico combinado (80 tareas) | — | 39/80 (48,8 %) | 46/80 (57,5 %) | 45/80 (56,3 %) | −1,3 pp (p = 1,00; +8 / −9) | 59/80 (73,8 %) |
| Guard de olvido: MedQA (200) | — | — | 121/200 (60,5 %) | 122/200 (61,0 %) | +0,5 pp | — |
| Guard de olvido: PubMedQA (200) | — | — | 84/200 (42,0 %) | 79/200 (39,5 %) | −2,5 pp | — |
| Alucinaciones de herramienta en chat plano (20) | — | — | 0/20 | 0/20 | 0 | — |

Las evaluaciones se ejecutaron dentro de Pi v1.5.2 mediante `mlx_lm.server` (mlx-lm 0.32.2, parser de tool-calls `gemma4`), con muestreo recomendado por Google (temp=1.0, top_p=0.95, top_k=64, timeout de 300 s). En MedAgentBench, el adaptador subio de 3/9 a 8/9 en las tareas con cobertura FHIR densa, con 0 errores de parseo JSON o de herramienta. En MedCalc no redujo la mediana de tokens de salida (1.776,5 frente a 1.657,0), lo que el autor atribuye a la insuficiencia del SFT estatico frente a RL online.

## Requisitos de hardware

- VRAM/unified memory estimada: el entrenamiento completo cupo en 48 GB de memoria unificada en un Apple M4 Pro; la inferencia del modelo base E4B cuantizado en 8 bits requiere bastante menos, aunque la cifra exacta no esta disponible.
- GPU recomendadas: no se especifican; el autor entreno y evaluo en Apple Silicon. Para despliegue en GPU NVIDIA seria necesario convertir los pesos PEFT al runtime correspondiente.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano E4B y la cuantizacion de 8 bits, aunque no hay mediciones publicadas en la informacion disponible.
- Opciones de despliegue: `mlx_lm.server` (probado por el autor), `transformers` + `peft` (soportado por el formato), y conversiones a otros runtimes no documentadas.
- Latencia y throughput: no disponibles; el unico dato temporal es el entrenamiento (1 h 38 min para 180 iteraciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MedAgentBench | MedCalc Verified | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MedGemma 2 E4B + Stage A LoRA (este) | 69,76 M entrenables sobre E4B | 4096 (entrenamiento) | 70,0 % (21/30) | 48,0 % (24/50) | HAI-DEF | Hugging Face (PEFT + MLX) |
| MedGemma 2 E4B sin adaptar (12K techo) | E4B | No disponible | 63,3 % (19/30) | 54,0 % (27/50) | HAI-DEF | Hugging Face |
| 26B-A4B 4-bit (profesor, 12K) | 26B (A4B) | No disponible | 90,0 % (27/30) | 64,0 % (32/50) | No disponible | Uso interno del autor |

El adaptador mejora al E4B sin adaptar en tareas FHIR estructuradas pero rinde peor en calculo clinico, y queda claramente por debajo del profesor 26B-A4B en ambas. No se dispone de datos de otros adaptadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No validado para diagnostico, tratamiento ni atencion clinica; es exclusivamente material de investigacion.
- Solo soporta ingles.
- La licencia HAI-DEF impone terminos de uso especificos de Google para IA sanitaria; es necesario revisarlos antes de cualquier uso comercial o derivado.
- El SFT estatico no corrigio el calculo clinico ni la inflacion de tokens de razonamiento en MedCalc-Bench; el propio autor recomienda RL online para ese objetivo.
- Ligera degradacion en PubMedQA (−2,5 pp) y en el agregado agentico (−1,3 pp frente al techo 12K), con tamanos de muestra pequenos y valores p no significativos.
- El adaptador esta acoplado al arnes Pi v1.5.2 y a su conjunto de herramientas; fuera de ese entorno su comportamiento no esta caracterizado.
- Riesgo de alucinacion en contenido clinico inherente al modelo base, no medido de forma exhaustiva.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion externa por parte de la comunidad.
- Las torres de vision y audio no se adaptaron, por lo que su comportamiento agentico multimodal no esta evaluado.

## Enlaces

- Hugging Face: https://huggingface.co/bsulivn/medgemma-2-E4B-pi-harness-adapter-stage-a
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Terminos HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Dataset MedCalc-Bench Verified: https://huggingface.co/datasets/nsk7153/MedCalc-Bench-Verified
- Dataset MedQA-USMLE-4-options: https://huggingface.co/datasets/GBaker/MedQA-USMLE-4-options
- Informe completo del autor: `STAGE_A_REPORT.md` en el repositorio de Hugging Face
