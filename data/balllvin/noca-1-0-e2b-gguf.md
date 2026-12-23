# balllvin/NOCA-1.0-E2B-GGUF

## Resumen

NOCA 1.0 E2B es un modelo multimodal ligero orientado a "computer use" y "browser use", es decir, agentes capaces de operar interfaces graficas y navegadores web mediante tool calling. Lo publica el usuario `balllvin` en Hugging Face y se presenta como un fine-tuning de `google/gemma-4-E2B-it` para el proyecto `NVIDIA/NOCA`. La ficha corresponde a la variante cuantizada en GGUF, pensada para ejecutarse con llama.cpp en hardware de consumo.

El modelo combina entrada de imagen y texto (`image-text-to-text`) con capacidad de invocar herramientas, lo que permite construir agentes que capturan pantalla, interpretan el estado de una interfaz y ejecutan acciones sobre ella. Su interes radica en que ofrece ese perfil de agente en un tamano reducido (en torno a 4.600 millones de parametros segun los metadatos del Hub) y con licencia Apache 2.0, lo que facilita el despliegue local y la experimentacion sin depender de APIs externas.

La informacion disponible es limitada: la model card se centra en demostraciones de ejecucion (una ejecucion de un solo hilo y una ejecucion paralela de 64 agentes) y no detalla datos de entrenamiento, benchmarks academicos ni la longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: `google/gemma-4-E2B-it`; familia Gemma) |
| Parametros totales | 4.628.569.635 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF; se menciona explicitamente `UD-Q4_K_XL` en la demo (no se enumeran el resto) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo cuantizado); BF16 y adaptadores LoRA en `balllvin/NOCA-1.0-E2B` |

## Arquitectura y entrenamiento

No se ha publicado en la informacion disponible la arquitectura detallada del modelo base ni del fine-tuning. La model card indica que NOCA 1.0 E2B deriva de `google/gemma-4-E2B-it` mediante fine-tuning para el proyecto `NVIDIA/NOCA`, y que los pesos completos en BF16 junto con los adaptadores LoRA se distribuyen en el repositorio `balllvin/NOCA-1.0-E2B`. Los tags del repositorio apuntan a un modelo multimodal de tipo transformer con soporte de tool calling, aunque no se especifican detalles de atencion, capas ni composicion del dataset de entrenamiento.

Tampoco se documentan el numero de tokens de entrenamiento, el uso de RLHF o DPO, ni innovaciones tecnicas concretas. La unica evidencia empirica publicada son las demos de ejecucion con `noca-e2b-infer v1.9.2` sobre un Apple M5 Pro: en un flujo de un solo hilo con `C=1` se reportan 5 GB de RAM, 112,3 tok/s, 25,92 s, 5 llamadas a herramientas y 0 errores; en una ejecucion paralela de 64 agentes (`C=64`) se reportan 25 GB de RAM, 872 tok/s sostenidos (pico de 1.368 tok/s), 64/64 completados en 164,77 s, 218 llamadas a herramientas y 0 fallos.

## Capacidades

- Generacion de texto conversacional en ingles (`conversational`).
- Entrada multimodal de imagen y texto (`image-text-to-text`), necesaria para interpretar capturas de pantalla.
- Tool calling y function calling, con ejecucion de acciones sobre herramientas externas.
- Comportamiento de agente multi-paso: las demos muestran cadenas de varias llamadas a herramientas (5 en el caso de un hilo, 218 en el caso de 64 agentes).
- Orientacion especifica a computer use y browser use (tags `computer-use`, `browser-use`, `gui-agent`).
- Capacidad de ejecucion concurrente: la demo reporta 64 agentes en paralelo sobre una sola maquina.
- No se documentan capacidades de audio, modo de razonamiento explicito ni otros idiomas distintos del ingles.

## Casos de uso

- Automatizacion de navegacion web: el modelo puede abrir paginas, leer su contenido y verificar datos en vivo, como muestran las demos con GitHub, arXiv y MDN. Es adecuado porque combina vision de la interfaz con tool calling en un modelo ejecutable en local.
- Agentes de computer use sobre escritorio: captura de pantalla, identificacion de elementos de la GUI y ejecucion de clics o entradas de texto mediante herramientas. Su tamano reducido permite ejecutarlo junto a otras tareas en la misma maquina.
- Extraccion y verificacion de informacion en documentacion tecnica: las demos incluyen comprobaciones sobre la documentacion de Python, Rust y MDN, lo que encaja con tareas de validacion de contenido en tiempo real.
- Scraping asistido por agente: navegacion a paginas concretas y recuperacion de campos especificos (por ejemplo, numero de estrellas, issues abiertos o autores de un paper) usando la representacion visual y el arbol de accesibilidad.
- Ejecucion masiva de tareas de navegador en paralelo: la demo con 64 agentes concurrentes sugiere su uso para auditorias o comprobaciones repetitivas sobre muchos sitios o paginas.
- Integracion en pipelines de CI/CD o entornos de pruebas: el modelo puede actuar como agente que verifica el estado de una aplicacion web tras un despliegue, con los pesos GGUF cargados via llama.cpp.
- Prototipado de asistentes de escritorio en local: al ser Apache 2.0 y ejecutarse en un portatil Apple con 5 GB de RAM en un hilo, sirve para desarrollar y depurar agentes sin coste de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son los de las demos de ejecucion:

| Escenario | Hardware | RAM | Throughput | Duracion | Llamadas a herramientas | Errores |
|---|---|---|---|---|---|---|
| 1 hilo (`C=1`) | Apple M5 Pro, `UD-Q4_K_XL` | 5 GB | 112,3 tok/s | 25,92 s | 5 | 0 |
| 64 agentes (`C=64`) | Apple M5 Pro, `UD-Q4_K_XL` | 25 GB | 872 tok/s sostenido / 1.368 tok/s pico | 164,77 s | 218 | 0 |

## Requisitos de hardware

- VRAM/RAM estimada: la demo con cuantizacion `UD-Q4_K_XL` usa 5 GB de RAM en un hilo y 25 GB para 64 agentes concurrentes. Con 4.628 millones de parametros, las cuantizaciones de 4 bits rondan los 3-4 GB de pesos, mas overhead de contexto y vision.
- GPU recomendadas: no se especifican. Por tamano, el modelo cabe en GPU de consumo (por ejemplo, RTX 3090, RTX 4090 o superiores) y en Apple Silicon; la demo se ejecuto en un Apple M5 Pro.
- Cabe en GPU de consumo: si, en tarjetas con al menos 6-8 GB de VRAM para cuantizaciones de 4 bits.
- Opciones de despliegue: llama.cpp (formato GGUF, tag `llama.cpp`), y por extension cualquier runtime compatible con GGUF como Ollama o LM Studio. El repositorio esta marcado como `endpoints_compatible`.
- Latencia y throughput: 112,3 tok/s en un hilo y 872 tok/s sostenidos con 64 agentes en un Apple M5 Pro, segun la model card.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, el modelo deriva de `google/gemma-4-E2B-it`, pero no se han publicado metricas que permitan compararlos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NOCA 1.0 E2B (GGUF) | 4.628.569.635 | no disponible | apache-2.0 | GGUF en Hugging Face; BF16 y LoRA en `balllvin/NOCA-1.0-E2B` |
| `google/gemma-4-E2B-it` (base) | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de agentes de computer use | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles (`en`); no hay evidencia de capacidades multilingues.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- Riesgo de alucinacion: no hay datos publicados sobre tasas de error en tareas abiertas; las demos solo reportan 0 errores en llamadas a herramientas, no en el contenido generado.
- Longitud de contexto no disponible, lo que dificulta planificar tareas de agente con historiales largos.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de Gemma conviene revisar las condiciones del modelo base.
- El modelo es un fine-tuning de terceros (`balllvin`) sobre un proyecto de NVIDIA; no hay publicacion revisada por pares ni benchmarks independientes.
- Las cifras de rendimiento provienen de una unica maquina (Apple M5 Pro) y de una version concreta del runner (`noca-e2b-infer v1.9.2`); no son extrapolables sin verificacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/balllvin/NOCA-1.0-E2B-GGUF
- Hugging Face (BF16 y LoRA): https://huggingface.co/balllvin/NOCA-1.0-E2B
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Proyecto NVIDIA/NOCA: https://github.com/NVIDIA/NOCA
- Demo (video): https://huggingface.co/balllvin/NOCA-1.0-E2B-GGUF/resolve/main/media/noca_e2b_demo.mp4
- Poster de la demo: https://huggingface.co/balllvin/NOCA-1.0-E2B-GGUF/resolve/main/media/noca_e2b_poster.png
