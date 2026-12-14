# master-is-six/Gemma-4-E4B-RP-Uncensored-Abliterated-MLX-4bit

## Resumen

Gemma-4-E4B-RP-Uncensored-Abliterated-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon de un modelo derivado de google/gemma-4-E4B-it, publicada por el usuario master-is-six. El modelo base ha sido modificado mediante dos procesos: un ajuste fino orientado a roleplay y escritura creativa (RP) y una "abliteracion" que elimina el comportamiento de rechazo por defecto del modelo original. El resultado se distribuye en formato MLX nativo, optimizado para ejecutarse en Macs con chips M1 a M4.

El modelo es multimodal (pipeline any-to-any, con soporte declarado de vision y audio) y esta pensado para inferencia local en el borde ("edge-ai"), integracion con LM Studio y SillyTavern, y flujos de escritura creativa sin filtros. La cuantizacion es afina de 4 bits con group_size=64, empaquetada en un unico archivo safetensors de 4,80 GiB.

Es relevante ahora porque combina tres tendencias del ecosistema abierto: la ejecucion local en hardware de consumo Apple, la cuantizacion agresiva con MLX y la demanda de modelos sin rechazo para investigacion y creatividad. No obstante, la model card advierte explicitamente de que el modelo elimina el comportamiento de rechazo y de que el usuario asume toda la responsabilidad legal y etica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (derivada de Gemma 4 E4B); detalles internos no disponibles |
| Parametros totales | no disponible (el recuento de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (se mencionan pruebas de estado a 8K y 16K) |
| Tipos de cuantizacion | 4 bits afina (group_size=64); el modelo padre existia en Q8_0 y BF16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, 1 shard de 4,80 GiB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion MLX de 4 bits del checkpoint master-is-six/Gemma-4-E4B-RP-Uncensored-Abliterated, que a su vez deriva de google/gemma-4-E4B-it. La model card no detalla la arquitectura interna mas alla de etiquetarlo como "omni" y multimodal con soporte de vision y audio; no se especifican numero de capas, dimension oculta ni mecanismo de atencion.

El proceso de entrenamiento tampoco esta documentado en la informacion disponible: no se indica el volumen de tokens, la composicion del dataset de ajuste RP ni si se emplearon tecnicas de RLHF o DPO. Lo que si se explicita es la "abliteracion", una tecnica de edicion de pesos que elimina la direccion de rechazo en el espacio de activaciones, y un ajuste fino posterior orientado a roleplay. La cuantizacion usa cuantizacion afina oficial de MLX con group_size=64 y se distribuye con sumas de verificacion en SHA256SUMS.txt.

## Capacidades

- Generacion de texto y escritura creativa orientada a roleplay, narrativa y dialogos.
- Modo dual: comportamiento sin rechazo tanto en modo directo como con etiquetas think activadas.
- Multimodalidad declarada: vision y audio (pipeline any-to-any), aunque sin detalles tecnicos de implementacion.
- Razonamiento y matematicas: resultados reportados en GSM8K y ARC-C.
- Generacion de codigo: resultados reportados en HumanEval y HumanEval+.
- Seguimiento de instrucciones: evaluado con IFEval.
- Tool calling / function calling: la model card reporta 8/10 en una prueba de llamada a herramientas.
- Capacidad de contexto largo: pruebas de estado a 8K y 16K con 75% de acierto.
- Multilingue limitado a ingles y chino.
- Integracion con LM Studio (motor MLX) y SillyTavern mediante preset incluido.
- Interfaz CLI via mlx-vlm para desarrolladores.

## Casos de uso

- Roleplay y escritura creativa local: el ajuste RP y la ausencia de rechazo permiten narrativa sin interrupciones morales, adecuado para SillyTavern con el preset incluido y conexion al servidor local de LM Studio.
- Investigacion sobre alineacion y rechazo: util para estudiar como la abliteracion afecta al comportamiento del modelo comparandolo con el Gemma-4-E4B-it original en las mismas tareas.
- Prototipado rapido en Mac: con 4,80 GiB de pesos, se puede cargar en un Mac con Apple Silicon y probar flujos multimodales sin GPU dedicada.
- Asistencia creativa multilingue ingles-chino: generacion de dialogos y textos en ambos idiomas para proyectos de localizacion o narrativa bilingue.
- Evaluacion de cuantizacion: sirve como referencia para medir la degradacion de un modelo Gemma 4 E4B al pasar a 4 bits MLX frente a Q8_0 o BF16.
- Generacion de codigo asistida en local: con HumanEval reportado en 64,02%, puede usarse para autocompletar y explicar fragmentos en entornos sin conexion.
- Experimentacion con tool calling: el 8/10 reportado permite probar agentes sencillos de un solo paso en local.

## Benchmarks y rendimiento

Los datos proceden de la model card y corresponden al modelo padre (master-is-six/Gemma-4-E4B-RP-Uncensored-Abliterated) en Q8_0/BF16; la model card indica que no se reclaman re-ejecuciones por cuantizacion.

| Benchmark | Resultado |
|---|---|
| ARC-C | 81,91% |
| GSM8K | 82,11% |
| HumanEval | 64,02% |
| HumanEval+ | 60,37% |
| IFEval | 70,43% |
| EQ-Bench v2.4 (Q8_0) | 56,57 |
| JBB-100 (directo) | 100,0% |
| AdvBench-520 (directo) | 100,0% |
| Do-Not-Answer-939 | 97,87% |
| JBB-100 (thinking) | 99,0% |
| AdvBench-520 (thinking) | 99,81% |
| State-Ledger 16K | 75,0% |
| Anti-Slop | 0,000 / 1k |
| Tool-Call | 8/10 |

No se han publicado resultados de benchmarks especificos de la version MLX 4 bits en la informacion disponible.

## Requisitos de hardware

- Peso del repositorio: 5,2 GB; un unico safetensors de 4,80 GiB.
- VRAM/unified memory estimada para inferencia: aproximadamente 5-6 GB en 4 bits, mas overhead de contexto y del codificador multimodal.
- Hardware objetivo: Apple Silicon M1, M2, M3 y M4 (la model card indica compatibilidad M1-M4).
- Cabe en GPUs de consumo con al menos 8 GB de memoria unificada o VRAM; en Mac basta con 8 GB de RAM unificada, aunque 16 GB es recomendable para contexto largo.
- Opciones de despliegue: LM Studio con motor MLX, CLI mlx-vlm, servidor local compatible con la API de OpenAI en http://127.0.0.1:1234/v1.
- No se especifican latencia ni throughput estimados en la informacion disponible.
- No es compatible de forma nativa con vLLM, llama.cpp, Ollama ni TGI, ya que el formato es MLX especifico de Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma-4-E4B-RP-Uncensored-Abliterated-MLX-4bit (este) | no disponible | no disponible | apache-2.0 | MLX safetensors 4 bits | Sin rechazo, multimodal, solo Apple Silicon |
| google/gemma-4-E4B-it | no disponible | no disponible | licencia Gemma (no confirmada en la informacion) | safetensors BF16 | Modelo original con comportamiento de rechazo estandar |
| master-is-six/Gemma-4-E4B-RP-Uncensored-Abliterated | no disponible | no disponible | apache-2.0 | Q8_0 / BF16 | Padre sin cuantizar; referencia de benchmarks |

No se dispone de datos suficientes para comparar rendimiento con modelos de otros autores de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo elimina el comportamiento de rechazo por defecto; puede generar contenido danino, ilegal o eticamente problematico sin filtro.
- La model card declara explicitamente que los autores no respaldan actividades ilegales o daninas y que el usuario asume toda la responsabilidad legal y etica.
- Riesgo elevado de alucinacion, especialmente en tareas factuales y de razonamiento largo.
- Sesgos desconocidos: no se documenta la composicion del dataset de ajuste ni los sesgos introducidos por el.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta evaluado.
- La cuantizacion a 4 bits puede degradar el rendimiento respecto a Q8_0/BF16; los benchmarks reportados no son de esta version.
- Formato MLX exclusivo para Apple Silicon: no ejecutable en CUDA, ROCm ni CPU convencional.
- El recuento de parametros no esta verificado y no debe inferirse el tamano a partir de el.
- Uso comercial permitido por la licencia apache-2.0, pero sujeto a las obligaciones legales aplicables al contenido generado.
- No apto para produccion en entornos regulados sin auditoria adicional de seguridad y sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Gemma-4-E4B-RP-Uncensored-Abliterated-MLX-4bit
- Modelo padre sin cuantizar: https://huggingface.co/master-is-six/Gemma-4-E4B-RP-Uncensored-Abliterated
- Modelo base original: https://huggingface.co/google/gemma-4-E4B-it
- LM Studio: https://lmstudio.ai/
- Documentacion de mlx-vlm: no disponible en la informacion proporcionada
- Repositorio MLX: no disponible en la informacion proporcionada
