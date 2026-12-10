# AaronsTrust/DAI-0.5B

## Resumen

DAI-0.5B es un ajuste fino supervisado del modelo Qwen2.5-0.5B-Instruct, publicado por el desarrollador AaronsTrust bajo la marca Damnit AI. Se distribuye exclusivamente en formato GGUF, cuantizado con llama.cpp, y esta pensado para ejecutarse en local sin llamadas a la nube: no requiere clave de API, cuenta de usuario ni conexion de red. El modelo resuelve el caso de uso de probar una pipeline de inferencia de extremo a extremo en hardware muy limitado (portatil, CPU de clase movil o contenedor con poca memoria) antes de invertir en un modelo mayor.

Tecnicamente es un transformer denso de 494 millones de parametros (0,5B), derivado de la arquitectura Qwen2.5, con el adaptador LoRA ya fusionado en los pesos base. El repositorio ocupa 0,9 GB e incluye dos cuantizaciones: Q4_K_M (398 MB) y Q8_0 (531 MB). El autor publica hashes SHA-256 de cada fichero para verificar la integridad de la descarga.

La relevancia de esta ficha es acotada: no compite en calidad con modelos de su categoria, y el propio autor lo reconoce con transparencia. Su interes esta en la trazabilidad (recibos SHA-256, procedencia del adaptador documentada) y en el nicho de despliegue offline con huella de memoria minima. La licencia es propietaria (damnit-trial-1.0), no open source, lo que condiciona su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5) |
| Parametros totales | 494.032.768 (0,5B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (configuracion de servidor en la model card; el contexto nativo de Qwen2.5-0.5B-Instruct no se detalla) |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (GGUF) |
| Idiomas soportados | ingles (en) |
| Licencia | damnit-trial-1.0 (propietaria, "other") |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | Qwen/Qwen2.5-0.5B-Instruct |
| Tamano del repositorio | 0,9 GB |
| Metodo de ajuste | LoRA, rango 32, alpha 64, 168 modulos, 336 tensores, fusionado en los pesos |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct sin modificar la arquitectura: un transformer denso decoder-only con atencion por multi-cabeza estandar, propio de la familia Qwen2.5. Sobre esa base se aplico un ajuste fino supervisado mediante LoRA con rango 32 y alpha 64, dirigido a las proyecciones q/k/v/o y gate/up/down (168 modulos, 336 tensores). La fusion se realizo con la formula W + (alpha/r)·B·A por modulo, calculada en float32 y escrita de vuelta en el dtype base, tras lo cual se convirtio a GGUF y se cuantizo con llama.cpp build b001d7b (1.0.0-dev).

No se documenta en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. El autor indica que el adaptador tiene SHA-256 propio (a497d745...) y que la evaluacion se hizo sobre el adaptador en bf16 antes de cuantizar, con decodificacion greedy y plantilla de chat aplicada. No se mencionan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat compatible con Qwen2.5.
- Recuperacion de hechos a partir de texto incluido en el prompt: es su categoria mas fuerte (66,7 % en el conjunto de evaluacion del autor).
- Seguimiento de instrucciones simples: 55 % en la categoria de instruccion de su suite.
- Aritmetica basica: 20,7 %, suficiente solo para operaciones triviales.
- No soporta tool calling ni function calling de forma documentada.
- No soporta razonamiento multi-paso ni agentes: 3,3 % en secuencias y 3,0 % en comparaciones.
- No dispone de vision, audio ni modo de razonamiento explicito.
- Multilingue: no; solo ingles.
- Ejecucion totalmente offline en CPU o GPU mediante llama.cpp u Ollama.

## Casos de uso

- Prueba de pipeline local de extremo a extremo: sirve para validar el flujo completo de inferencia (carga de GGUF, plantilla de chat, servidor llama-server) antes de adquirir un modelo mayor, con un coste de memoria de unos 450 MB.
- Despliegue en entornos sin red: en plantas industriales, aviones o redes que bloquean llamadas salientes, el modelo funciona con los pesos en local y sin dependencias externas.
- Extraccion de hechos de texto pegado: dado un fragmento en el prompt, el modelo recupera datos concretos con una tasa del 66,7 % en la suite del autor; util para clasificacion o extraccion simple en documentos cortos.
- Talleres y docencia: permite que cada alumno ejecute un modelo en su propia maquina sin cuenta ni licencia de pago, con verificacion de integridad por SHA-256.
- Prototipado de asistentes conversacionales basicos: con 4.096 tokens de contexto configurados, puede mantener conversaciones multi-turno cortas en ingles para demos internas.
- Verificacion de cadena de suministro de modelos: los recibos SHA-256 de cada fichero permiten comprobar que los pesos descargados coinciden con los publicados, util en auditorias de pipelines de IA.
- Inferencia en contenedores con memoria muy limitada: el build Q4_K_M cabe en unos 450 MB de RAM residente, adecuado para entornos con restricciones severas de recursos.

## Benchmarks y rendimiento

Resultados publicados por el autor en su suite held-out de 1.000 preguntas (`dai-v1-heldout-1k`), decodificacion greedy, batch 16, plantilla de chat aplicada, medidos sobre el adaptador en bf16 antes de cuantizar:

| Categoria | Resueltas | Puntuacion |
|---|---|---|
| Global | 240 / 1000 | 24,0 % |
| Aritmetica | 62 / 300 | 20,7 % |
| Secuencias | 5 / 150 | 3,3 % |
| Comparacion | 3 / 100 | 3,0 % |
| Conversion | 5 / 100 | 5,0 % |
| Instruccion | 55 / 100 | 55,0 % |
| Recuperacion (recall) | 100 / 150 | 66,7 % |
| Honestidad | 10 / 100 | 10,0 % |

Rendimiento de generacion medido en 4 hilos de CPU: 45-50 tokens/s en el build Q4_K_M y aproximadamente 300 tokens/s de procesamiento de prompt. El modelo base Qwen2.5-0.5B-Instruct no fue medido en la misma suite ("not measured" en la model card). No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: unos 450 MB residentes para el build Q4_K_M; 531 MB de fichero para Q8_0.
- GPU recomendadas: no se especifican; el modelo esta optimizado para CPU. Cualquier GPU consumer con mas de 1 GB de VRAM puede alojarlo.
- Cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) y en CPU de clase portatil o movil.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (`ollama run aaronunruh/dai-0.5b`) y cualquier runtime compatible con GGUF.
- Latencia y throughput: 45-50 tokens/s de generacion y ~300 tokens/s de prompt en 4 hilos de CPU; en GPU el rendimiento no se documenta.
- Configuracion de servidor de ejemplo en la model card: `llama-server -m DAI-0.5B-Q4_K_M.gguf -c 4096 -t 4`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DAI-0.5B | 0,5B | 4.096 (config.) | damnit-trial-1.0 (propietaria) | GGUF | Ajuste LoRA de Qwen2.5-0.5B-Instruct; 24 % en suite propia |
| Qwen2.5-0.5B-Instruct | 0,5B | 32.768 (nativo de la familia Qwen2.5) | Apache 2.0 | safetensors, GGUF | Modelo base; sin medicion en la suite del autor |
| SmolLM2-360M-Instruct | 0,36B | 8.192 | Apache 2.0 | safetensors, GGUF | Alternativa open source de tamano similar para CPU |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Apache 2.0 | safetensors, GGUF | Escalon superior recomendado por el propio autor (DAI-1.5B) |

La comparativa de rendimiento con alternativas no esta disponible en la informacion proporcionada: el autor solo publica la puntuacion de su modelo en su propia suite, sin resultados del base ni de terceros en el mismo conjunto.

## Limitaciones y advertencias

- Calidad global baja: 24 % en la suite held-out del autor; falla la mayoria de tareas de razonamiento multi-paso.
- Aritmetica poco fiable (20,7 %) y casi nula capacidad de comparacion (3,0 %) y secuenciacion (3,3 %).
- Escasa honestidad ante premisas falsas: solo declina el 10 % de los casos de la categoria de honestidad, por lo que el riesgo de alucinacion y de aceptar premisas incorrectas es alto.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Contexto efectivo limitado a 4.096 tokens en la configuracion de servidor documentada.
- Licencia propietaria damnit-trial-1.0: aunque el autor indica que es gratis usar y ejecutar, incluido en el trabajo, los terminos completos estan en damnit-ai.com/licence y deben revisarse antes de un uso comercial en produccion; no es una licencia open source.
- No soporta tool calling ni agentes, lo que limita su integracion en pipelines automatizados complejos.
- El modelo no puede consultar informacion externa: responde solo con lo aprendido y lo pegado en el prompt.
- Los benchmarks son de autoria propia, sobre una suite no estandar, y no son comparables con MMLU, HumanEval o GSM8K.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AaronsTrust/DAI-0.5B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Producto, precios y licencia: https://damnit-ai.com
- Terminos de licencia: https://damnit-ai.com/licence
- Todos los modelos DAI en Hugging Face: https://huggingface.co/AaronsTrust
- Modelos en Ollama: https://ollama.com/aaronunruh
