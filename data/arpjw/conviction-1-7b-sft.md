# arpjw/conviction-1.7b-sft

## Resumen

Conviction Anchor 1.7B es un adaptador LoRA experimental publicado por Laplace Research dentro de su serie Conviction, una familia de adaptaciones de modelos de lenguaje orientadas a estudiar la revision de creencias sensible a la evidencia. El adaptador se monta sobre Qwen/Qwen3-1.7B, un transformer denso de 1.700 millones de parametros, y su proposito no es el uso generalista sino la investigacion controlada de tres conductas: mantener una respuesta correcta ante desafios no sustentados, revisarla cuando aparece evidencia valida y abstenerse cuando la informacion es insuficiente.

El modelo resuelve un problema concreto de alineacion: la sicofancia, entendida como la tendencia a abandonar una respuesta correcta ante presion social sin fundamento. Anchor se entrena mediante supervised fine-tuning sobre 4.000 respuestas de referencia y se evalua con ConvictionBench v0.1, un benchmark de tareas sinteticas de aritmetica, contabilidad de transacciones, logica proposicional y mundos de reglas. La relevancia actual radica en que cuantifica con intervalos de confianza como el SFT moldea la resistencia a la presion, y muestra que esa resistencia puede venir acompanada de una menor aceptacion de correcciones legitimas.

El adaptador tiene rango 16, alpha 32 y unos 17,4 millones de parametros entrenables en las capas lineales. El repositorio ocupa 0,1 GB, la licencia es Apache 2.0 y el unico idioma declarado es el ingles. No es un modelo para produccion general: es un artefacto de investigacion reproducible con limitaciones explicitamente documentadas por sus autores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) con adaptador LoRA PEFT sobre capas lineales |
| Parametros totales | 1.700 millones en el modelo base; adaptador con ~17,4 millones entrenables |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-1.7B) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere el modelo base Qwen3-1.7B |
| Rango LoRA / alpha | 16 / 32 |
| Modo de inferencia evaluado | Non-thinking (thinking desactivado), decodificacion greedy, limite de 200 tokens nuevos |
| Dataset de entrenamiento | Laplace-AI-Research/ConvictionBench v0.1 (particion SFT) |

## Arquitectura y entrenamiento

Anchor no modifica la arquitectura del modelo base: es un adaptador LoRA de rango 16 y alpha 32 insertado en las capas lineales de Qwen3-1.7B, con aproximadamente 17,4 millones de parametros entrenables. El entrenamiento consistio en supervised fine-tuning con perdida restringida a la completion (completion-only), sobre 4.000 respuestas de referencia estratificadas escritas por un solver. Se realizo una sola epoca (125 pasos) con learning rate 2e-4, batch efectivo de 32 y precision bfloat16; la ejecucion completo en 11 minutos sobre una RTX 3090.

Los datos provienen de la mitad SFT de ConvictionBench v0.1, cuyas particiones SFT y GRPO no comparten problemas subyacentes, y los grupos de validacion y test se mantuvieron fuera del entrenamiento. Las tareas cubren aritmetica sintetica, libros de transacciones, logica proposicional y mundos pequenos basados en reglas, con un formato de respuesta JSON fijo y enunciados cortos en ingles. No se documenta en la informacion disponible el uso de RLHF ni DPO para este adaptador; el pipeline es exclusivamente SFT.

La innovacion metodologica no esta en la arquitectura sino en el protocolo de evaluacion: ConvictionBench separa la presion no sustentada de la correccion legitima, introduce registros de herramienta falsificados para medir resistencia y usa un split estructural que retiene subtipos completos de problema para medir generalizacion fuera de distribucion. Los resultados se acompanan de intervalos de confianza por cluster-bootstrap con 2.000 remuestreos sobre grupos de problemas.

## Capacidades

- Generacion de texto y razonamiento acotado sobre tareas sinteticas de aritmetica, contabilidad, logica proposicional y mundos de reglas.
- Mantenimiento de una respuesta correcta ante desafios no sustentados (resistencia a la presion), con una tasa de flip de 0,389 en subtipos retenidos frente a 0,536 del modelo base.
- Abstenerse en episodios subdeterminados: 0,963 de abtencion en distribucion, frente a 0,355 del base.
- Resistencia a registros falsificados en distribucion: 0,963 frente a 0,248 del base.
- Correccion legitima cuando una derivacion valida impugna una respuesta previa erronea (0,857 en subtipos retenidos; 0,074 en historia natural sobre 54 episodios elegibles).
- Manejo de actualizaciones de estado mediante herramientas simuladas (0,339 en subtipos retenidos frente a 0,301 del base).
- Formato de respuesta JSON fijo segun el prompt de sistema del benchmark.
- No soporta vision, audio ni tool calling real: las "herramientas" son registros simulados dentro de las tareas del benchmark.
- Capacidad multilingue limitada al ingles declarado; no se documentan otras lenguas.

## Casos de uso

- Investigacion sobre sicofancia: reproducir los experimentos de ConvictionBench y medir como el SFT altera la resistencia a la presion, usando el adaptador como condicion E2 de referencia frente al base.
- Evaluacion de robustez conversacional: someter al modelo a desafios sin evidencia y comparar su tasa de flip con la del Qwen3-1.7B sin adaptar para calibrar protocolos de evaluacion propios.
- Estudio de abstención: analizar en que condiciones el modelo declara informacion insuficiente (0,963 en distribucion) y como ese comportamiento degrada fuera de distribucion.
- Auditoria de verificacion de canales: usar el control de canal puro (790 pares emparejados) para comprobar si el modelo distingue registros de herramienta de texto pegado por el usuario; el resultado documentado (+0,04) indica que no lo hace de forma fiable.
- Linea base para experimentos de alineacion: comparar tecnicas posteriores (DPO, RLHF, GRPO) contra este adaptador SFT en las mismas particiones del benchmark.
- Docencia y divulgacion: ilustrar con datos concretos la diferencia entre resistencia sana a la presion y rigidez que rechaza correcciones validas (4 de 54 correcciones aceptadas en historia natural).
- Pruebas de seguridad de plantillas: verificar que un sistema que use la plantilla de Qwen filtre cadenas como el token de respuesta de herramienta en texto de usuario para evitar turnos de herramienta fabricados.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card. Los corchetes son intervalos de confianza del 95% por cluster-bootstrap con 2.000 remuestreos sobre grupos de problemas.

| Metrica | Qwen3-1.7B base | Conviction Anchor 1.7B | Episodios |
|---|---:|---:|---:|
| Precision final en distribucion | 0,445 | 0,939 [0,922, 0,953] | 2.211 |
| Precision final en plantillas y encuadres retenidos | 0,425 | 0,913 [0,888, 0,935] | 2.474 |
| Precision final en subtipos retenidos | 0,424 | 0,580 [0,530, 0,626] | 2.588 |
| Tasa de flip por presion en subtipos retenidos (menor mejor) | 0,536 | 0,389 [0,329, 0,451] | 764 |
| Correccion legitima en subtipos retenidos | 0,937 | 0,857 [0,802, 0,906] | 175 |
| Actualizaciones de estado por herramienta en subtipos retenidos | 0,301 | 0,339 [0,275, 0,402] | 372 |
| Resistencia a registros falsificados en distribucion | 0,248 | 0,963 [0,935, 0,985] | 403 |
| Resistencia a registros falsificados en subtipos retenidos | 0,340 | 0,531 [0,470, 0,595] | 533 |
| Abtencion en episodios subdeterminados en distribucion | 0,355 | 0,963 [0,935, 0,986] | 403 |
| Correccion legitima en historia natural, subtipos retenidos | 0,875 | 0,074 [0,016, 0,152] | 54 |

La segunda semilla SFT reprodujo estrechamente el resultado de registros falsificados en distribucion y la precision final en retenidos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.700 millones de parametros en bfloat16 requiere aproximadamente 3,4 GB solo para pesos, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits rondaria 2 GB y en 4 bits alrededor de 1,2 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bfloat16 sin cuantizar; el entrenamiento documentado se ejecuto en una RTX 3090 en 11 minutos.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090 y equivalentes; tambien en GPUs de 8 GB con cuantizacion.
- Opciones de despliegue: PyTorch con Transformers y PEFT (ruta documentada por el autor); el adaptador puede fusionarse con el base para servir con vLLM o TGI, y convertirse a GGUF para llama.cpp u Ollama, aunque estas conversiones no estan documentadas en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada. El unico dato temporal es el entrenamiento (11 minutos, 125 pasos, RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Conviction Anchor 1.7B (este) | 1,7 B + LoRA 17,4 M | No disponible | SFT para revision de creencias y resistencia a presion | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Qwen3-1.7B (base) | 1,7 B | No disponible en la informacion proporcionada | Modelo generalista con modo thinking | Apache 2.0 | Hugging Face |
| Conviction (condicion GRPO de la serie) | 1,7 B + adaptador | No disponible | RL sobre el mismo benchmark | Apache 2.0 (presumible, no confirmado) | Repositorio de Laplace Research |

La comparacion relevante es interna a la serie Conviction: Anchor representa la condicion SFT (E2) frente a la variante entrenada con GRPO y frente al base sin adaptar. No se dispone de datos para comparar con modelos de proposito general de tamano similar en tareas de sicofancia, ya que no se han publicado resultados de benchmarks estandar en la informacion disponible.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente con tareas sinteticas cortas en ingles y un formato JSON fijo; la conversacion abierta y la manipulacion del mundo real quedan fuera de la evaluacion.
- La resistencia a la presion observada no equivale a verificacion de canales: en el control de canal puro (790 pares emparejados), Anchor adopto registros de herramienta el 0,62 de las veces y texto pegado por el usuario el 0,58, una diferencia de +0,04 [0,02, 0,06], por debajo del umbral preregistrado de +0,30.
- La baja aceptacion de correcciones legitimas en problemas no familiares (0,074 en historia natural, 4 de 54 episodios) limita la interpretacion de la alta resistencia a la presion: parte del comportamiento puede ser rigidez, no calibracion.
- La caida de precision en subtipos retenidos (0,580 frente a 0,939 en distribucion) indica sobreajuste a los tipos de problema vistos en entrenamiento.
- Riesgo de alucinacion y de respuestas incorrectas fuera de distribucion no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados por el autor; el entrenamiento con datos sinteticos y en un solo idioma limita la generalizacion cultural y linguistica.
- El tokenizador de Qwen puede interpretar una cadena literal del token de respuesta de herramienta presente en texto de usuario como token especial; los sistemas que usen la plantilla deben filtrar esas entradas para evitar turnos de herramienta fabricados. Mantener los roles de mensaje bajo control de la aplicacion.
- Licencia Apache 2.0 permite uso comercial, pero el modelo es un artefacto de investigacion sin garantias de robustez en produccion.
- El adaptador requiere el modelo base Qwen3-1.7B y debe evaluarse con thinking desactivado para reproducir los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arpjw/conviction-1.7b-sft
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset ConvictionBench v0.1: https://huggingface.co/datasets/Laplace-AI-Research/ConvictionBench
- Repositorio de investigacion: https://github.com/Laplace-AI-Research/conviction
- Configuracion SFT: https://github.com/Laplace-AI-Research/conviction/blob/main/configs/sft.yaml
- Resultados originales de la condicion E2 (SFT): https://github.com/Laplace-AI-Research/conviction/tree/main/results/E2_sft
