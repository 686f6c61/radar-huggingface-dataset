# eschatialabs/Deixis-0.8B-GGUF

## Resumen

Deixis-0.8B-GGUF es la distribucion en formato GGUF del modelo Deixis-0.8B, desarrollado por Eschatia Labs, un modelo multimodal de vision-lenguaje especializado en grounding de interfaces graficas (GUI grounding). El modelo recibe una captura de pantalla y una instruccion en lenguaje natural, y responde con una accion concreta: una coordenada de clic, una caja delimitadora, un arrastre o la indicacion de que el elemento no esta presente. Con 752.393.024 parametros, esta disenado para ejecutarse en local y en dispositivos de borde.

Su relevancia actual radica en que cubre una tarea muy concreta dentro de los agentes de automatizacion de interfaces (computer-use): localizar controles en pantallas cuando el arbol de accesibilidad no proporciona el objetivo. Al ser un modelo pequeno y cuantizable, permite construir agentes de escritorio y navegador completamente locales, sin depender de APIs externas. Ademas, soporta seis idiomas (ingles, turco, aleman, japones, coreano y chino simplificado) y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 752.393.024 (~0.8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS (Q3_K_M y Q2_K descartadas por el autor) |
| Idiomas soportados | en, tr, de, ja, ko, zh (chino simplificado) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con proyector de vision mmproj-*.gguf separado |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (tipo de transformer, composicion del encoder de vision ni datos de entrenamiento). Se trata de un modelo image-text-to-text con un modulo de proyeccion de vision separado, distribuido como archivo `mmproj-*.gguf`, lo que indica un diseno estandar de modelo multimodal compatible con llama.cpp (mtmd). Los pesos completos suman 752.393.024 parametros.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El autor publica un conjunto de evaluacion propio, DeixisBench, con un subconjunto fijo de 280 elementos (100 de clic, 100 de caja, 40 de objetivo ausente y 40 de arrastre), que se usa para medir el rendimiento tanto del modelo base en bf16 como de cada cuantizacion.

## Capacidades

- Grounding de GUI: localiza elementos en capturas de pantalla y devuelve coordenadas de clic, cajas delimitadoras o acciones de arrastre en JSON.
- Deteccion de objetivo ausente: responde `{"not_found": true}` cuando el elemento solicitado no aparece en la pantalla.
- Soporte multilingue de instrucciones en ingles, turco, aleman, japones, coreano y chino simplificado.
- Salida estructurada: el formato de respuesta es JSON valido con esquema definido (x/y, not_found o caja/arrastre).
- Ejecucion local y en borde: pensado para llama.cpp, Ollama, LM Studio y Docker Hub.
- Integracion con agentes: usado por localdive, una alternativa local y open source a OpenAI Skydive, para apuntar o hacer clic en controles cuando el arbol de accesibilidad falla.
- No se documentan capacidades de generacion de texto abierta, codigo, matematicas ni tool calling generico mas alla del formato JSON de salida.

## Casos de uso

- Automatizacion de escritorio local: un agente recibe una instruccion ("pulsa Guardar") y una captura de pantalla; Deixis devuelve la coordenada de clic para que el sistema operativo ejecute la accion, sin enviar datos a la nube.
- Agentes de navegador web: integrado en pipelines de automatizacion de pruebas o RPA, localiza botones, enlaces y campos de formulario en capturas renderizadas cuando el DOM o el arbol de accesibilidad no exponen el elemento.
- Asistencia a usuarios con discapacidad motriz: el modelo traduce ordenes en lenguaje natural a coordenadas de interaccion sobre la pantalla, permitiendo control por voz o texto.
- RPA en entornos de escritorio empresarial: sustituye selectores fragiles por grounding visual, con la ventaja de ejecutarse en local y mantener los datos dentro de la organizacion.
- Automatizacion de juegos y aplicaciones: la variante Deixis-0.8B-Games amplia el enfoque a tableros de juegos y pantallas de aplicaciones, y el modelo base puede usarse para localizar controles en interfaces no estandar.
- Despliegue en dispositivos de borde: con cuantizaciones de 512-812 MB, cabe en equipos sin GPU dedicada y permite agentes de interfaz en portatiles, mini-PC o entornos con recursos limitados.
- Clasificacion de presencia de elementos: el modo "absent refused" permite verificar si un control esperado esta visible antes de intentar interactuar con el, util en validacion de estados de interfaz.

## Benchmarks y rendimiento

Resultados del autor sobre el subconjunto fijo de 280 elementos de DeixisBench (porcentajes; el tamano es el del modelo de texto):

| Cuantizacion | Tamano | Parse | Click | Box IoU50 | Drag | Ausente rechazado | Falsos rechazos | Decision |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| F16 | 1.52 GB | 100.0 | 44.0 | 29.0 | 30.0 | 72.5 | 4.0 | Keep |
| Q8_0 | 812 MB | 100.0 | 43.0 | 29.0 | 30.0 | 72.5 | 4.0 | Keep |
| Q6_K | 630 MB | 100.0 | 45.0 | 26.0 | 30.0 | 75.0 | 4.0 | Keep |
| Q5_K_M | 581 MB | 100.0 | 44.0 | 28.0 | 30.0 | 70.0 | 2.0 | Keep |
| Q4_K_M | 535 MB | 100.0 | 42.0 | 34.0 | 27.5 | 62.5 | 0.0 | Keep |
| IQ4_XS | 512 MB | 100.0 | 42.0 | 27.0 | 25.0 | 65.0 | 2.0 | Keep |
| Q3_K_M | 472 MB | 86.4 | 36.0 | 25.0 | 0.0 | 0.0 | 0.0 | Dropped |
| Q2_K | 431 MB | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | Dropped |

Referencia bf16 en Transformers: parse 100.0, click 43.0, box IoU50 28.0, drag 30.0, ausente rechazado 72.5, falsos rechazos 3.0. El resultado F16 en llama.cpp queda a menos de 1 punto del bf16 en todas las metricas.

Mediciones via Ollama (subconjunto de 280 elementos): Q8_0 obtiene click 45.0, box 29.0, drag 30.0 y ausente rechazado 72.5; Q4_K_M obtiene click 44.0, box 32.0, drag 27.5 y ausente rechazado 62.5, dentro de 2 puntos de las cifras de llama.cpp.

## Requisitos de hardware

- VRAM estimada: entre 431 MB (Q2_K, descartada) y 1.52 GB (F16) para el modelo de texto, mas el proyector de vision mmproj (F16 o Q8_0).
- Cabe en GPU de consumo: si, en cualquier GPU con 2-4 GB de VRAM libres (por ejemplo, GTX 1650, RTX 3050, RTX 4060) usando Q4_K_M o Q5_K_M.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU. Para mayor throughput, cualquier GPU moderna con al menos 4 GB de VRAM.
- Opciones de despliegue: llama-mtmd-cli, llama-server, Ollama (`mertkayacs/deixis-0.8b`), LM Studio, Docker Hub y ModelScope.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota de integracion: en Ollama, la imagen debe enviarse en un mensaje separado antes del prompt; en `/api/chat`, el texto se coloca antes de la imagen y el modelo falla en la mayoria de objetivos (1 de 40 aciertos frente a 19 de 40 con imagen primero). En `/v1/chat/completions` debe colocarse `image_url` antes del texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Deixis-0.8B-GGUF | ~0.8B | no disponible | GUI grounding multimodal, 6 idiomas | Apache-2.0 | Hugging Face, Ollama, LM Studio, Docker Hub, ModelScope |
| Deixis-4B | no disponible | no disponible | GUI grounding multimodal, 6 idiomas | no disponible | Hugging Face, Ollama, ModelScope |
| Deixis-0.8B-Games | ~0.8B | no disponible | Grounding de tableros de juegos y pantallas de apps | no disponible | Hugging Face, ModelScope |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparativa cuantitativa con alternativas de otros autores.

## Limitaciones y advertencias

- Precision moderada: incluso en F16, el acierto de clic es del 44.0% y el de caja (IoU50) del 29.0%, lo que limita su uso en flujos donde se exige alta fiabilidad sin verificacion adicional.
- Cuantizaciones agresivas inservibles: Q3_K_M y Q2_K estan descartadas por el autor (parse 0% en Q2_K; drag y ausente rechazado 0% en Q3_K_M). No deben usarse en produccion.
- Dependencia del orden de entrada: el rendimiento cae drasticamente si la imagen no precede al texto en la peticion, segun las mediciones del autor en Ollama.
- Tarea acotada: el modelo esta entrenado para grounding de GUI; no es un modelo generalista de texto, codigo ni razonamiento abierto.
- Idiomas: solo se garantizan seis idiomas; no hay datos de rendimiento en castellano.
- Riesgo de alucinacion de coordenadas: el modelo puede devolver una posicion plausible aunque el elemento no exista; los falsos rechazos y la tasa de rechazo de objetivos ausentes (62.5-75.0%) deben tenerse en cuenta en el diseno del agente.
- Licencia: el modelo de texto se publica bajo Apache-2.0; no se detalla la licencia del proyector de vision en la informacion disponible.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/eschatialabs/Deixis-0.8B-GGUF
- Modelo base: https://huggingface.co/eschatialabs/Deixis-0.8B
- Deixis-4B: https://huggingface.co/eschatialabs/Deixis-4B
- Deixis-0.8B-Games: https://huggingface.co/eschatialabs/Deixis-0.8B-Games
- Coleccion de modelos: https://huggingface.co/collections/eschatialabs/deixis-6b179a00cb06ec3bde1181fc
- Dataset DeixisBench: https://huggingface.co/datasets/eschatialabs/DeixisBench
- Codigo: https://github.com/EschatiaLabs/Deixis
- localdive: https://github.com/EschatiaLabs/localdive
- Sitio de localdive: https://localdive.info
- Sitio del proyecto: https://deixisai.com
- Ollama: https://ollama.com/mertkayacs/deixis-0.8b
- LM Studio: https://lmstudio.ai/mertkayaai/deixis-0.8b
- Docker Hub: https://hub.docker.com/r/mertkayacs/deixis-0.8b
- ModelScope: https://www.modelscope.ai/models/mertkayaai/Deixis-0.8B-GGUF
