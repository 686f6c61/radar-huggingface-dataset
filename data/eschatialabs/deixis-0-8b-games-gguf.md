# eschatialabs/Deixis-0.8B-Games-GGUF

## Resumen

Deixis-0.8B-Games-GGUF es la distribucion en formato GGUF del modelo vision-lenguaje Deixis-0.8B-Games, desarrollado por Eschatia Labs. Se trata de un modelo especializado en GUI grounding: recibe una captura de pantalla y una instruccion en lenguaje natural, y devuelve coordenadas de clic, cajas delimitadoras o acciones de arrastre sobre el elemento objetivo. Ademas de interfaces de aplicaciones, el modelo esta afinado para senalar casillas, fichas, columnas y cuadrados en tableros de juegos de mesa digitales.

El modelo base cuenta con 752.393.024 parametros (aproximadamente 0,8B) y un pipeline image-text-to-text. Esta version GGUF esta pensada para su ejecucion con llama.cpp, lo que permite desplegarlo en dispositivos de borde y equipos de consumo sin GPU dedicada de gran tamano. Soporta seis idiomas: ingles, turco, aleman, japones, coreano y chino simplificado.

Su relevancia actual radica en la combinacion de tres factores: un tamano muy reducido, capacidad de grounding visual multilingue y una licencia Apache-2.0 permisiva. Esto lo hace adecuado para agentes de automatizacion de interfaz, pruebas automatizadas de UI y asistentes locales que necesitan localizar elementos en pantalla con baja latencia y sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 752.393.024 (aprox. 0,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, Q2_K; proyectores de vision en F16 y Q8_0 |
| Idiomas soportados | Ingles, turco, aleman, japones, coreano, chino simplificado |
| Licencia | Apache-2.0 (modelo de texto) |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (composicion del encoder de vision, del decoder de lenguaje ni el numero de capas). Se sabe que es un modelo image-text-to-text de aproximadamente 0,8B de parametros, disenado especificamente para tareas de grounding: localizacion de elementos en imagenes de interfaz mediante coordenadas o cajas delimitadoras, y respuesta explicita de no encontrado cuando el objetivo no esta visible.

El modelo esta afinado para dos dominios: tableros de juegos (casillas, fichas, columnas, cuadrados) y pantallas de aplicaciones (botones, controles, sliders). No se han publicado en la informacion proporcionada datos sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- GUI grounding: localizacion de elementos en capturas de pantalla mediante coordenadas de clic (x, y) en formato JSON.
- Dibujo de cajas delimitadoras sobre elementos de interfaz.
- Acciones de arrastre sobre controles, como sliders en paneles de configuracion.
- Deteccion de objetivos ausentes: devuelve `{"not_found": true}` cuando el elemento solicitado no esta en pantalla.
- Grounding en tableros de juegos: senala casillas, fichas, columnas y cuadrados.
- Soporte multilingue en seis idiomas: ingles, turco, aleman, japones, coreano y chino simplificado.
- Salida estructurada en JSON compatible con esquemas anyOf (coordenadas o not_found).
- Integracion con llama.cpp, Ollama, LM Studio y Docker.
- No se documenta soporte de tool calling generico, razonamiento multi-paso ni modo de pensamiento explicito (las etiquetas think se desactivan en los ejemplos con `"think": False`).

## Casos de uso

- Automatizacion de pruebas de interfaz: el modelo localiza botones y controles en capturas de pantalla para que un framework de testing genere clics y validaciones sin selectores fragiles de DOM.
- Agentes de computer-use locales: un agente que opera aplicaciones de escritorio puede delegar la localizacion de elementos a este modelo de 0,8B, manteniendo la latencia baja y la ejecucion en el dispositivo.
- Asistentes de accesibilidad: localizacion de controles en pantalla a partir de instrucciones en lenguaje natural para usuarios que navegan por voz o con lectores de pantalla.
- Automatizacion de juegos de mesa digitales: bots que interpretan el tablero desde capturas y seleccionan casillas o fichas, como demuestra el ejemplo de Fourfall en la model card.
- Rellenado de formularios y flujos web: deteccion de campos, botones de guardado y sliders en paneles de configuracion multilingues (el ejemplo de la model card incluye un slider en aleman y una hoja de calculo en japones).
- Despliegue en dispositivos de borde: al caber en cuantizaciones Q4_K_M o inferiores, puede ejecutarse en portatiles y equipos sin GPU dedicada para tareas de grounding en tiempo real.
- Verificacion de presencia de elementos: uso del modo `not_found` para validar que un control esperado aparece en pantalla antes de continuar un flujo automatizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de estas builds GGUF en la informacion disponible. La model card indica explicitamente que no se ha ejecutado ningun benchmark de cuantizacion para las builds Games y que las puntuaciones por cuantizacion no estan disponibles todavia. Existe un dataset de evaluacion, DeixisBench, enlazado desde la model card, pero no se incluyen cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo de aproximadamente 0,8B de parametros, las cuantizaciones Q4_K_M e inferiores ocupan del orden de cientos de MB; la F16 se situa en torno a 1,5 GB. La VRAM adicional depende del proyector de vision (mmproj) y del contexto.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer actuales, e incluso en CPU y dispositivos de borde.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli`, `llama-server`), Ollama (`mertkayacs/deixis-0.8b-games`), LM Studio, Docker Hub y ModelScope.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota de integracion: cada build de texto requiere un fichero proyector de vision (`mmproj-*.gguf`); el repositorio incluye versiones F16 y Q8_0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Deixis-0.8B-Games-GGUF | 752.393.024 | No disponible | GUI grounding y juegos, 6 idiomas | Apache-2.0 | GGUF, Ollama, LM Studio, Docker |
| Deixis-4B-Games | No disponible | No disponible | GUI grounding y juegos, 6 idiomas | No disponible | Hugging Face, Ollama |
| Deixis-4B | No disponible | No disponible | Grounding de capturas en 6 idiomas | No disponible | Hugging Face, Ollama |
| Tholos-2B | No disponible | No disponible | Tool calling estructurado para agentes locales | No disponible | Hugging Face, Ollama |

Las alternativas de la misma familia (Deixis-4B y Deixis-4B-Games) ofrecen presumiblemente mayor capacidad a costa de mas recursos, pero no se dispone de cifras de rendimiento comparativas en la informacion proporcionada. Tholos-2B cubre una tarea distinta (tool calling) dentro del mismo ecosistema de Eschatia Labs.

## Limitaciones y advertencias

- No se han publicado benchmarks de cuantizacion para estas builds; el rendimiento real de cada nivel de cuantizacion es desconocido.
- El modelo esta especializado en grounding; no es un modelo de proposito general para generacion de texto, razonamiento o codigo.
- Riesgo de alucinacion de coordenadas: puede devolver posiciones plausibles para elementos que no estan en pantalla si el prompt no esta bien construido; el modo `not_found` mitiga parcialmente este riesgo.
- El orden de los elementos en el prompt importa: en Ollama, la imagen debe enviarse en su propio mensaje antes del texto, ya que el orden inverso degrada el grounding.
- Idiomas limitados a seis; no se documenta soporte de castellano.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache-2.0 para el modelo de texto, permisiva para uso comercial; conviene verificar las condiciones de los ficheros de vision y de los assets asociados.
- Al ser un modelo de 0,8B, su precision en interfaces densas o con elementos muy pequenos puede ser inferior a la de modelos mayores de la misma familia.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/eschatialabs/Deixis-0.8B-Games-GGUF
- Modelo base: https://huggingface.co/eschatialabs/Deixis-0.8B-Games
- Ollama: https://ollama.com/mertkayacs/deixis-0.8b-games
- LM Studio: https://lmstudio.ai/mertkayaai/deixis-0.8b-games
- Docker Hub: https://hub.docker.com/r/mertkayacs/deixis-0.8b-games
- ModelScope: https://www.modelscope.ai/models/mertkayaai/Deixis-0.8B-Games-GGUF
- Sitio web: https://deixisai.com
- Codigo: https://github.com/EschatiaLabs/Deixis
- Benchmark DeixisBench: https://huggingface.co/datasets/eschatialabs/DeixisBench
- Coleccion de modelos: https://huggingface.co/collections/eschatialabs/deixis-6b179a00cb06ec3bde1181fc
