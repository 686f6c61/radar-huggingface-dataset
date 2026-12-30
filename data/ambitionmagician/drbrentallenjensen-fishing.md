# ambitionmagician/drbrentallenjensen-fishing

## Resumen
drbrentallenjensen-fishing es un ajuste fino (fine-tune) del modelo SmolLM2-1.7B de HuggingFaceTB, publicado por el investigador independiente Dr. Brent Allen Jensen bajo el sello Radical Blueprinting Research, dentro de su linea "Deep Archives". El modelo se ha especializado en conocimiento historico de pesca (pesca con mosca, black bass, cebos y catalogo estadounidense de moscas) a partir de textos de dominio publico de los siglos XVII a XX.

El problema que resuelve es acotado: ofrecer respuestas sobre pesca historica en un modelo pequeno (1.711 millones de parametros) y cuantizado en GGUF, ejecutable en consumer GPU. Su relevancia actual es limitada y de nicho: el propio autor lo presenta como el primer modelo de lenguaje publicado sobre la materia, con 182 descargas y 0 likes en el momento de la consulta.

La arquitectura subyacente es la de SmolLM2-1.7B (transformer decoder-only), aunque la model card no detalla configuracion interna. El modelo se distribuye en formato GGUF y se entrena en formato instruccion/respuesta, no en formato chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en SmolLM2-1.7B (transformer decoder-only; detalles internos no disponibles) |
| Parametros totales | 1.711.376.384 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de SmolLM2-1.7B, no confirmada aqui) |
| Tipos de cuantizacion | No especificado en la model card; el repo contiene GGUF (tamano total 1,1 GB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 (pesos), textos fuente de dominio publico |
| Formato de pesos | GGUF (libreria `gguf`) |

## Arquitectura y entrenamiento
El modelo parte de HuggingFaceTB/SmolLM2-1.7B, al que se aplica un ajuste fino supervisado sobre un conjunto de pares pregunta-respuesta extraidos de obras de dominio publico sobre pesca: *The Complete Angler* de Izaak Walton (1653), *Salmonia* de Humphry Davy (1828), *Fishing and Shooting Sketches* de Grover Cleveland (1906), *Favorite Fish and Fishing* (1908) y *Bass, Pike, Perch, and Others* (1903) de James A. Henshall, *Fishing with Floating Flies* de Samuel G. Camp (1913), *Fly Fishing in Wonderland* de Klahowya (1910) y *Favorite Flies and Their Histories* de Mary Orvis Marbury (1892).

El corpus de entrenamiento consta de 911 pares de entrenamiento y 166 de validacion, minados con un pipeline propio ("QA Miner") y sometidos a una auditoria de fuga contra un examen sellado (sin solapamiento). No se menciona uso de RLHF, DPO u otras tecnicas de alineacion. No hay innovaciones tecnicas destacadas mas alla del propio ajuste fino especializado.

## Capacidades
- Generacion de texto en ingles sobre pesca historica: tecnicas de pesca con mosca, especies (black bass, lucio, perca), cebos, moscas y su historia.
- Respuestas a preguntas factuales extraidas de las obras fuente citadas.
- Formato de prompt de instruccion/respuesta (`Instruction: <question>` / `Response:`), no de chat.
- No se documenta soporte de tool calling / function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta vision, audio ni modo de razonamiento ("thinking mode").
- Capacidad multilingue limitada al ingles segun la metadata.

## Casos de uso
- Consulta educativa sobre tecnicas historicas de pesca con mosca: un aficionado o historiador pregunta por metodos descritos en Walton o Davy y el modelo responde con base en esas obras.
- Generacion de fichas divulgativas sobre especies y aparejos historicos para blogs o revistas de pesca, usando el modelo como redactor asistido en ingles.
- Museo o archivo historico digital: apoyo a la catalogacion y explicacion de piezas relacionadas con la pesca del siglo XIX y principios del XX.
- Demo de investigacion sobre fine-tuning especializado de modelos pequenos: sirve como caso de estudio reproducible de ajuste fino con pocos datos (911 pares).
- Prototipo de asistente para tiendas especializadas en articulos de pesca vintage, que responda preguntas sobre moscas historicas del catalogo de Marbury.
- Ejecucion local en portatil o equipo con poca VRAM para pruebas de inferencia GGUF en entornos sin GPU dedicada, dado el tamano reducido del modelo.

## Benchmarks y rendimiento
Los unicos datos publicados son de un "examen sellado" de 50 preguntas propias, con metrica token-set F1:

| Modelo | Puntuacion (token-set F1) |
|---|---|
| SmolLM2-1.7B (base) | 0,2602 |
| ckpt-250 (modelo publicado) | 0,3262 |
| ckpt-275 (descartado) | 0,3183 |

El criterio de seleccion era superar al base en al menos 0,05 (umbral 0,3102) sin que ningun libro fuente puntuara por debajo del base; ckpt-250 lo cumplio y ckpt-275 no. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; con 1.711 millones de parametros y formato GGUF, cabria en GPUs consumer de 4-8 GB segun cuantizacion (estimacion orientativa no confirmada por el autor).
- GPU recomendadas: no especificadas por el autor; por tamano, seria apto para RTX 3060, RTX 4060, RTX 4090 o superiores, asi como A100/H100 sin necesidad.
- Cabe en consumer GPU: si, previsiblemente en cualquier GPU con 4 GB o mas de VRAM, aunque el autor no publica requisitos.
- Opciones de despliegue: llama.cpp y Ollama (el autor menciona publicacion en Ollama), cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con Inference Endpoints del Hub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se conocen alternativas publicadas de la misma categoria (modelos especializados en pesca historica); el autor afirma que es el primero de su tipo.

| Modelo | Parametros | Contexto | Rendimiento (examen propio) | Licencia |
|---|---|---|---|---|
| drbrentallenjensen-fishing | 1,711 B | no disponible | 0,3262 F1 | Apache 2.0 |
| SmolLM2-1.7B (base) | 1,711 B | no disponible | 0,2602 F1 | Apache 2.0 |
| ckpt-275 (mismo autor, descartado) | 1,711 B | no disponible | 0,3183 F1 | Apache 2.0 |

## Limitaciones y advertencias
- Sesgos: los textos fuente son de dominio publico de los siglos XVII a XX y reflejan perspectivas historicas, posiblemente desactualizadas o sesgadas en cuanto a practicas, terminologia y vision del mundo.
- Riesgo de alucinacion: al ser un modelo pequeno (1,7 B) ajustado con solo 911 pares, la probabilidad de generar contenido inventado fuera del dominio es alta; conviene verificar las respuestas contra las fuentes.
- Contexto e idioma: solo ingles; longitud de contexto no confirmada en la model card.
- Formato: no es un modelo de chat; usar el formato `Instruction:`/`Response:` o las respuestas degradaran.
- Licencia: pesos Apache 2.0 (compatible con uso comercial), pero la compilacion, el paquete de entrenamiento y el entrenamiento son propiedad de Dr. Brent Allen Jensen / Radical Blueprinting Research; revisar terminos si se reutilizan esos artefactos.
- Metricas: el unico benchmark es un examen interno de 50 preguntas del propio autor, sin validacion externa ni comparacion con benchmarks estandar.
- Madurez: 0 likes y 182 descargas; proyecto de investigador individual, sin soporte ni mantenimiento garantizado.

## Enlaces
- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-fishing
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
- Tienda del autor (kits Pro): https://drbrentallenjensen.gumroad.com
- Fuentes: Project Gutenberg y archive.org (obras citadas en la model card; sin enlaces directos proporcionados)
