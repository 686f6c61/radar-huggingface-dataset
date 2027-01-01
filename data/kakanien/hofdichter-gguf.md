# kakanien/hofdichter-GGUF

## Resumen

`kakanien/hofdichter-GGUF` es la distribucion en formato GGUF del modelo `kakanien/hofdichter`, un modelo de lenguaje de 14.768.307.200 parametros derivado de Qwen3-14B y ajustado para generacion de texto conversacional en aleman con tematica historico-literaria (referencias a la "Parallelaktion in Kakanien", en la tradicion de Robert Musil). Lo publica el usuario kakanien bajo licencia Apache 2.0 e incluye ficheros listos para Ollama, LM Studio y llama.cpp, con una plantilla de chat embebida y un system prompt fijo en aleman.

El modelo esta etiquetado como "conversational" y "historical-german", con soporte exclusivo para aleman. Su interes practico radica en que permite ejecutar localmente un modelo de 14B en cuantizacion Q4_K_M (9,0 GB) o Q8_0 (15,7 GB), sin necesidad de GPU de datacenter, manteniendo el esquema de licencia permisiva del modelo base Qwen3-14B.

La model card advierte explicitamente de que el modelo ha sido entrenado para abandonar su personaje y ofrecer numeros de emergencia austriacos en situaciones de crisis, pero que no detecta todas las emergencias, por lo que no debe usarse como sistema de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-14B) |
| Parametros totales | 14.768.307.200 (14B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de llama.cpp usa `-c 4096` |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (dos ficheros GGUF publicados) |
| Idiomas soportados | aleman (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (plantillas `template`, `system` y `params` incluidas para Ollama) |
| Modelo base | kakanien/hofdichter (ajuste sobre Qwen3-14B) |
| Tamano del repositorio | 24,7 GB |
| Ficheros | `hofdichter-14b-Q4_K_M.gguf` (9,0 GB), `hofdichter-14b-Q8_0.gguf` (15,7 GB) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el proceso de entrenamiento; solo indica que el modelo deriva de Qwen3-14B (según la seccion de licencia) y que la version GGUF corresponde a la "Fassung 8 (1.1.2027)" del modelo `kakanien/hofdichter`. Por herencia del modelo base, se trata de un transformer denso de 14.768.307.200 parametros, sin mezcla de expertos.

Los detalles sobre datos de entrenamiento (numero de tokens, composicion del dataset, tecnicas de alineacion como RLHF o DPO) no estan disponibles en la informacion proporcionada. La model card remite al repositorio principal (`kakanien/hofdichter`) para conocer "que es el Hofdichter, para que no es competente y como fue evaluado".

Una peculiaridad destacable del empaquetado GGUF es que la plantilla de chat embebida inserta siempre el system prompt ("Du bist der Hofdichter der Parallelaktion in Kakanien."), anade cualquier system prompt del usuario como sufijo y desactiva el modo de razonamiento del modelo base. En Ollama, los ficheros `template`, `system` y `params` del repositorio fijan la plantilla, el system prompt y los valores de muestreo.

## Capacidades

- Generacion de texto conversacional en aleman con registro historico-literario.
- Interpretacion de personaje ("der Hofdichter der Parallelaktion in Kakanien") fijada por system prompt.
- Modo de razonamiento del modelo base desactivado de forma deliberada por la plantilla de chat.
- Deteccion de situaciones de emergencia y respuesta con numeros de emergencia austriacos (112 y 144); la propia model card indica que la deteccion es imperfecta.
- Capacidad de vision, audio, tool calling o agentes: no disponible en la informacion proporcionada.
- Multilingue: no; el modelo esta declarado exclusivamente para aleman (`language: de`).

## Casos de uso

- Asistente literario o de periodismo cultural en aleman: el modelo mantiene un personaje historico coherente y puede generar textos de estilo ensayistico inspirados en la literatura centroeuropea del siglo XX.
- Prototipado local en equipos modestos: con el fichero Q4_K_M (9,0 GB) puede ejecutarse en portatiles con 12 GB de VRAM o 16 GB de RAM mediante Ollama o llama.cpp, sin coste de API.
- Demo educativa sobre cuantizacion GGUF: el repositorio permite comparar Q4_K_M y Q8_0 para ilustrar el compromiso entre tamano y fidelidad en un modelo real de 14B.
- Integracion en flujos de chat conversacional de una sola lengua: la plantilla de chat, el system prompt y los parametros de muestreo estan fijados en el propio repositorio, lo que simplifica el despliegue con Ollama (`ollama run hf.co/kakanien/hofdichter-GGUF:Q4_K_M`).
- Servidor de inferencia compatible con la API OpenAI: el tag `endpoints_compatible` indica compatibilidad con endpoints tipo OpenAI, lo que permite conectarlo a clientes existentes.
- Evaluacion de salvaguardas en modelos de nicho: el comportamiento en situaciones de emergencia (ofrecer 112 y 144) sirve como caso de estudio para analizar como se invierte el persona tras un ajuste especifico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio principal para los datos de evaluacion, que no aparecen en el material proporcionado.

## Requisitos de hardware

- VRAM o memoria estimada: aproximadamente 9,0 GB para el fichero Q4_K_M y 15,7 GB para el fichero Q8_0, mas espacio adicional para la ventana de contexto y el estado de la KV cache.
- Segun la model card, Q4_K_M esta pensado para "la mayoria de equipos", desde unos 12 GB de graficos o 16 GB de RAM.
- Q8_0, descrito como "casi sin perdida", requiere del orden de 16 GB de VRAM o mas.
- GPU recomendadas: no disponibles de forma explicita en la informacion. Por tamano, los ficheros requieren GPU consumer de gama alta con 16 GB o mas (la model card no especifica modelos concretos).
- Despliegue: Ollama (`ollama run hf.co/kakanien/hofdichter-GGUF:Q4_K_M`), llama.cpp (`llama-server -m hofdichter-14b-Q4_K_M.gguf --jinja -c 4096`) y LM Studio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| kakanien/hofdichter-GGUF | 14.768.307.200 (14B) | no disponible (ejemplo con `-c 4096`) | aleman | Apache 2.0 | GGUF en HF; Ollama, llama.cpp, LM Studio | Persona fija, razonamiento desactivado por plantilla |
| kakanien/hofdichter | 14.768.307.200 (14B) | no disponible | aleman | Apache 2.0 | repositorio principal en HF | Modelo original "Fassung 8 (1.1.2027)" |
| Qwen/Qwen3-14B | 14B (dense) | no disponible en la informacion | multilingue | Apache 2.0 | HF | Modelo base del que deriva hofdichter |
| Alternativas de 14B en GGUF para aleman | no disponible | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion proporcionada |

## Limitaciones y advertencias

- La model card advierte de forma explicita de que el modelo reconoce situaciones de emergencia de forma imperfecta: "Darauf verlassen darf sich niemand". No debe integrarse como sistema de deteccion de crisis sin salvaguardas adicionales.
- El modelo esta declarado solo para aleman; su uso en castellano u otros idiomas no esta soportado ni evaluado.
- Sesgos conocidos: no disponibles en la informacion proporcionada (el ajuste hacia un personaje historico-literario puede introducir sesgos de estilo y de perspectiva que no estan documentados).
- Riesgo de alucinacion: no evaluado en la documentacion suministrada.
- El modo de razonamiento del modelo base queda desactivado por la plantilla de chat, lo que limita tareas de razonamiento multi-paso.
- La plantilla de chat impone un system prompt fijo; los system prompts del usuario se anaden como sufijo, no sustituyen al original, lo que puede condicionar el comportamiento en produccion.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, con las obligaciones habituales de atribucion y aviso de licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 1 de enero de 2027, sin historial de uso publico que permita validar su estabilidad.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/kakanien/hofdichter-GGUF
- Modelo base: https://huggingface.co/kakanien/hofdichter
- Modelo base original (Qwen3-14B): https://huggingface.co/Qwen/Qwen3-14B
