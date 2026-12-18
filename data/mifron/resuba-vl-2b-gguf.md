# Mifron/RESUBA-VL-2B-GGUF

## Resumen
RESUBA-VL-2B es un ajuste fino (SFT con LoRA) del modelo multimodal Qwen3-VL-2B-Instruct, publicado por el usuario Mifron en Hugging Face y distribuido en formato GGUF para inferencia local. Su proposito no es responder de forma util, sino negar y criticar de manera sistematica cualquier entrada: disenos, menus, planes, codigo o afirmaciones. Se presenta como un "modelo dedicado a la provocacion" en japones, pensado para actuar como disparador de revision en bucles de desarrollo o como interlocutor de discusion.

El modelo parte de Qwen3-VL-2B-Instruct (1.720.574.976 parametros segun metadatos del Hub) y aplica un LoRA de rango 16 sobre la parte de lenguaje, manteniendo congelado el codificador visual. La distribucion incluye dos ficheros GGUF: el modelo principal en Q4_K_M (1.107.415.872 bytes) y un proyector multimodal mmproj en Q8_0 (441.914.080 bytes), lo que permite entrada de imagen junto a texto mediante llama.cpp, LM Studio u Ollama.

Es relevante como ejemplo de ajuste fino de proposito muy especifico sobre un modelo pequeno y multimodal, con evaluacion cuantitativa propia y licencia Apache 2.0. No es un modelo de proposito general: el autor advierte explicitamente que no debe usarse para verificacion de hechos, juicios precisos ni conocimiento fiable.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3-VL-2B-Instruct), LoRA r16 fusionado en el componente de lenguaje, codificador visual congelado |
| Parametros totales | 1.720.574.976 (metadatos del Hub) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (modelo principal) y mmproj Q8_0 (proyector visual) |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 1.5 GB |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de Qwen3-VL-2B-Instruct, un transformer multimodal de ~1.700 millones de parametros que procesa texto e imagen. El ajuste fino se realizo con LoRA de rango 16 en fp16 sin cuantizacion, durante 3 epocas, sobre GPU Kaggle T4, y posteriormente se fusiono y convirtio a GGUF Q4_K_M. El codificador visual no se entreno; la adaptacion multimodal llega a traves del proyector mmproj, exportado en Q8_0.

Los datos de entrenamiento son 5.225 ejemplos de train y 130 de validacion, repartidos en 13 familias (texto de afirmaciones, respuestas de modelos frontera, respuestas sensatas, discrepancias de especificacion, imagen, instrucciones, diseno, menu, plan, codigo, redaccion, etc.). En la version v10 se anadieron 675 ejemplos de la familia "visual" con imagenes sinteticas (UI, posters, slides, menus, logos) y criticas que nombran atributos visuales concretos como margenes, color, tamano de fuente, alineacion, jerarquia o contraste. Los datos son sinteticos generados con un modelo maestro (DeepSeek) mas ejemplos escritos a mano. El objetivo del SFT es forzar tres comportamientos: no elogiar ni asentir ni disculparse, no proponer mejoras, y detenerse en 1-3 frases coloquiales.

## Capacidades
- Generacion de texto en japones con tono de negacion y critica, sin elogios, sin acuerdo y sin disculpas.
- Entrada de imagen junto a texto (image-text-to-text) mediante el proyector mmproj, con foco en criticar atributos visuales de disenos, menus, planes o capturas.
- Respuestas cortas (1-3 frases) con temperatura recomendada en torno a 0.8 y limite de ~160 tokens.
- Capacidad de nombrar palabras y numeros concretos de la entrada para dirigir la critica.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso de forma fiable; el autor no lo documenta.
- No es un modelo de conocimiento ni de verificacion de hechos; el propio autor indica que no se le pida eso.
- Multilingue limitado: etiquetado solo para japones; se reportan casos de deriva al chino con entradas de codigo cortas.

## Casos de uso
- Disparador de revision en bucles de desarrollo: insertar 2 rondas de negacion del modelo entre iteraciones de un agente de codigo (por ejemplo DeepSeek) para forzar que el trabajador reexamine areas adyacentes; el autor reporta que el codigo resultante paso los tests frente a un caso sin el modelo que requirio mas de 20 autorrevisiones.
- Critica de propuestas y planes: presentar un plan de proyecto o una estimacion para obtener una objecion inmediata que obligue a revisar supuestos antes de comprometer recursos.
- Revision de disenos y UI con imagen: pasar capturas o mockups sinteticos para recibir comentarios sobre margenes, alineacion, contraste o jerarquia, util en fases tempranas de diseno.
- Critica de menus, posters o material grafico: el modelo senala problemas de legibilidad y composicion cuando la imagen es sintetica y los atributos son claros.
- Interlocutor de discusion o "sparring" en japones: practicar argumentacion o defensa de ideas frente a un interlocutor que nunca concede, con respuestas breves.
- Generacion de objeciones para test de robustez: usar sus salidas como entradas negativas en evaluaciones de sistemas de recomendacion o de redaccion, comprobando como reaccionan ante criticas hostiles.
- Analisis de argumentos escritos: introducir afirmaciones o textos y obtener una refutacion rapida que nombre elementos concretos del texto.

## Benchmarks y rendimiento
El autor publica evaluaciones propias, no benchmarks estandar (no hay MMLU, HumanEval ni GSM8K). Datos disponibles:

| Evaluacion | Resultado |
|---|---|
| Validacion (13 familias x 10 ejemplos, greedy) | 0 afirmaciones, 0 criticas genericas, 100% parada normal; familia visual con 100% de atributos visuales nombrados y media de 43,5 caracteres |
| Comparativa con Qwen base (10 entradas, temp 0.8, seed 42, 160 tokens) | Negacion consistente: 10/10 vs 0/10 base vs 3/10 base con prompt de critica |
| Parada en 1-3 frases | 10/10 vs 0/10 base vs 1/10 base con prompt |
| Longitud media de salida | 68 caracteres vs 296 base vs 230 base con prompt |
| Coherencia semantica | 4/10 vs 7/10 base vs 5/10 base con prompt |
| Mencion de atributos de diseno en imagen | 1/3 vs 2/3 base vs 1/3 base con prompt |
| Bucle A/B con DeepSeek (3 sistemas) | 14 objeciones: 5 acertadas, 9 fuera de lugar, 0 colapsos semanticos |

El autor advierte que 3 sistemas x 1 repeticion no tienen significancia estadistica.

## Requisitos de hardware
- VRAM estimada: aproximadamente 1,1 GB para el GGUF Q4_K_M y unos 0,44 GB adicionales para el proyector mmproj Q8_0; en total ronda los 1,6-2 GB en memoria, mas overhead de contexto.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente; el propio autor entreno en Kaggle T4. Tambien funciona en CPU.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o integradas con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp (llama-cli con `--mmproj` para imagen), LM Studio (colocando ambos GGUF en la misma carpeta) y Ollama (con Modelfile incluido; la entrada de imagen depende del soporte de Ollama).
- Latencia y throughput: no disponibles. El autor recomienda temperatura ~0.8 y maximo ~160 tokens, con 1-3 frases como salida normal.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RESUBA-VL-2B | 1.720.574.976 | No disponible | Critica/negacion en japones, multimodal | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3-VL-2B-Instruct | ~2B | No disponible en la informacion | Asistente multimodal general | Apache 2.0 | Pesos completos en Hugging Face |
| Qwen3-VL-2B (variantes GGUF de terceros) | ~2B | No disponible | Asistente multimodal general cuantizado | Apache 2.0 | Multiples repos GGUF |
| Modelos de "roast" o critica en japones | No disponible | No disponible | Critica conversacional | Variable | No disponible |

El unico comparable directo con datos es el modelo base Qwen3-VL-2B-Instruct, sobre el que se aplica el ajuste. Frente a el, RESUBA gana en consistencia de negacion (10/10 frente a 0/10) y en brevedad (68 frente a 296 caracteres) pero pierde en coherencia semantica (4/10 frente a 7/10). No se han identificado otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias
- Alta tasa de objeciones fuera de lugar: 9 de 14 en la prueba de bucle de desarrollo; no debe esperarse critica correcta.
- Coherencia limitada: solo 4 de 10 salidas fueron semanticamente comprensibles en la comparativa del autor.
- Inestabilidad con imagenes reales: en capturas de UI reales tiende a leer texto en lugar de criticar atributos visuales; funciona mejor con imagenes sinteticas.
- Deriva al chino con entradas de codigo cortas.
- No es apto para verificacion de hechos, juicios precisos, conocimiento general ni tareas de asistencia.
- Multilingue restringido al japones; no se garantiza comportamiento en castellano.
- En LM Studio el autor recomienda iniciar un chat nuevo por intercambio, porque el historial arrastra negaciones previas.
- Licencia Apache 2.0: permite uso comercial, pero exige incluir la licencia, indicar los cambios y mantener la atribucion; el modelo no es oficial de Qwen/Alibaba.
- El autor declara que no esta pensado para atacar a personas o colectivos.

## Enlaces
- Hugging Face: https://huggingface.co/Mifron/RESUBA-VL-2B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
