# atse-ai/qwen3.5-2b-atse

## Resumen
Qwen3.5 2B ATSE (Atomus) es una version cuantizada del modelo Qwen/Qwen3.5-2B, publicada por el usuario atse-ai. El modelo original procede de Qwen (el mismo nombre "ATSE" aparece en el repositorio `atse-ai/ATSE`, junto con la etiqueta "Atomus, for small cards"). La ficha describe una conversion en el formato propietario del motor ATSE, pensada para ejecutar modelos de lenguaje densos de 2.000 millones de parametros en tarjetas graficas NVIDIA de 4 GB o mas.

El peso principal es `qwen3.5-2b-atomus.atse` (1,93 GB), acompanado de un fichero `atse.json` con metadatos de tamano, SHA-256 y memoria requerida. El autor incluye ademas copias sin modificar de los ficheros originales del modelo base (tokenizer, config, licencia) salvo los de pesos y configuracion de imagen/video, porque el motor ATSE solo ejecuta el modelo de texto.

La relevancia practica actual es doble: demuestra una cuantizacion de 2B que ocupa unos 1,7 GB de VRAM en contexto de 4.096 tokens, y lo hace introduciendo una "draft layer" para decodificacion especulativa integrada en el propio motor. Segun las mediciones del autor, el modelo obtiene un 96 % de coincidencia de siguiente token con el modelo sin cuantizar y resuelve 28 de 30 tareas cortas de Python frente a 30 del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen/Qwen3.5-2B); no disponible el detalle interno tras la cuantizacion |
| Parametros totales | 2.000 millones (según nombre del modelo base; el model card no aporta cifra exacta) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens en las mediciones publicadas (soporte maximo nativo no disponible) |
| Tipos de cuantizacion | Formato propietario ATSE con "draft layer" para decodificacion especulativa; no disponible la precision efectiva (p. ej. INT4/INT8) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Propietario `.atse` (fichero `qwen3.5-2b-atomus.atse`, 1,93 GB) |

## Arquitectura y entrenamiento
El modelo base Qwen/Qwen3.5-2B es un transformer denso de 2.000 millones de parametros. Sobre el, atse-ai aplica una cuantizacion en formato propio para el motor ATSE 0.1.10 o superior. El fichero `qwen3.5-2b-atomus.atse` incluye tanto los pesos cuantizados como la capa de borrador ("draft layer") utilizada por la decodificacion especulativa del motor. No se han publicado datos detallados del proceso de cuantizacion (tipo de precision, calendario de calibracion, tamano del set de calibracion).

No hay informacion publicada en la ficha sobre los datos de entrenamiento del modelo original, numero de tokens, composicion del dataset ni si paso por fases de RLHF/DPO. Tampoco se documentan innovaciones de atencion (linear attention, GQA, etc.). La unica innovacion explicitada por el autor es la integracion de la draft layer en el propio fichero del modelo, lo que evita cargar un segundo modelo aparte; el autor indica un matiz: con drafts la velocidad de respuestas baja de 432 a 378 tokens/s, aunque no detalla como se compensa con aceptacion de tokens.

## Capacidades
- Generacion de texto conversacional (pipeline_tag `text-generation`).
- Modo chat con plantilla de conversacion incluida (`chat_template.jinja`).
- Generacion de codigo: el autor reporta 28 de 30 tareas cortas de Python resueltas por el modelo cuantizado, frente a 30 de 30 del modelo sin cuantizar.
- Servidor compatible con OpenAI en `http://127.0.0.1:8080/v1` mediante `atse serve`, lo que permite integrarlo en clientes de la API de OpenAI.
- Modo terminal (`atse run`) para interaccion directa.
- No hay evidencia en la ficha de soporte de tool calling, vision, audio ni capacidades multimodales; de hecho, el autor elimina explicitamente los ficheros de configuracion de imagen/video del original.
- No se documenta modo de razonamiento ni "thinking mode" en la ficha.
- No se documentan las capacidades multilingues del modelo base (idiomas: no disponible).

## Casos de uso
- Asistentes de chat en equipos de escritorio con GPU de 4 GB: el modelo cabe en unos 1,7 GB de VRAM a 4.096 tokens, por lo que puede convivir con la interfaz grafica en tarjetas modestas (GTX 1650, RTX 3050, RTX 4060 portatiles). Se usa con `atse run` como chat local sin depender de la nube.
- Generacion de codigo en local para edicion Asistida: dado que 28 de 30 tareas cortas de Python se resuelven correctamente, es adecuado para completar funciones cortas, doctests y scripts de un solo fichero; no para repositorios grandes ni refactors.
- Prototipado rapido de APIs: `atse serve` expone un endpoint compatible con OpenAI, de modo que un desarrollador puede sustituir un cliente GPT por el modelo local sin cambiar codigo y medir latencias reales antes de invertir en hardware.
- Aplicaciones educativas o de demostracion en aulas: un portatil con una tarjeta de 4 GB puede ofrecer un chatbot local para ensenar tecnicas de cuantizacion (KL 0,019 respecto al no cuantizado, 96 % de coincidencia de siguiente token).
- Inferencia offline o en entornos sin red: el modelo es un unico fichero de 1,93 GB con SHA-256 publicado, apto para distribuir en USB o imagenes internas de empresa, con licencia Apache-2.0 que no restringe el uso comercial.
- Evaluar cuantizaciones especulativas: la draft layer integrada permite a investigadores comparar la perdida de calidad (28/30 vs 30/30) frente a la ganancia estructural del servidor sin cargar dos ficheros.
- Generacion masiva de texto corto: la tasa de 432 tokens/s en respuestas (378 con drafts) permite generar, por ejemplo, descripciones breves de producto o baterias de datos sinteticos de baja longitud en escenarios con presupuesto de GPU limitado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor entrega unicamente mediciones internas en una RTX 5070 Ti, Ryzen 9 7900 y 32 GB de RAM, limitando la memoria del motor para simular una tarjeta de 4 GB:

| Metrica | Valor | Nota |
|---|---|---|
| Tamano del fichero | 1,93 GB | `qwen3.5-2b-atomus.atse` |
| Memoria GPU | ~1,7 GB | A contexto de 4.096 tokens |
| Divergencia KL | 0,019 | 400 posiciones; menor es mejor |
| Coincidencia de siguiente token | 96 % | Frente al modelo sin cuantizar |
| Tareas cortas de Python | 28/30 | El original logra 30/30; prueba rapida, no benchmark |
| Velocidad de respuestas | 432 tokens/s | 378 tokens/s con drafts |
| Velocidad de prompts | ~20.000 tokens/s | — |

El propio autor advierte de que una tarjeta real de 4 GB tiene un chip mas lento y que las cifras no son trasladables directamente.

## Requisitos de hardware
- VRAM estimada para inferencia: ~1,7 GB a contexto de 4.096 tokens segun el autor (fihero de 1,93 GB; el sobrante se carga del disco/RAM).
- GPU recomendadas: el autor indica "NVIDIA GPU de 4 GB o mas". En la practica, encajan RTX 3050 8 GB, RTX 4060, RTX 3060 12 GB, GTX 1650 4 GB y similares; con operadores que aprovechen tensor cores, las RTX 20xx en adelante son preferibles.
- Cabe en GPU de consumo: si, en cualquier NVIDIA con 4 GB o mas de VRAM, con la precaucion de que una tarjeta de 4 GB fisica rinde por debajo de las cifras publicadas (medidas en una RTX 5070 Ti).
- Opciones de despliegue: unicamente el motor ATSE (`atse run` para terminal, `atse serve` para API OpenAI-compatible). No hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI, porque el fichero de pesos es propietario (`.atse`). Requiere ATSE 0.1.10 o superior, Windows o Linux, y driver NVIDIA 580 o superior.
- Latencia y throughput estimados: 432 tokens/s en generacion y ~20.000 tokens/s en prompt sobre RTX 5070 Ti; con drafts, 378 tokens/s. Por tanto el uso con cuantizacion nativa del motor no compensa en velocidad frente a no usar el borrador, al menos en la configuracion medida.
- `atse pull atse-ai/qwen3.5-2b-atse` no funciona aun con ATSE 0.1.10; hay que descargar el fichero manualmente con `curl -L` hasta la siguiente version.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5 2B ATSE (Atomus) | ~2.000 M | 4.096 en mediciones | `.atse` | Apache-2.0 | Cuantizado para ATSE; draft layer integrada; solo NVIDIA |
| Qwen/Qwen3.5-2B (original) | ~2.000 M | No disponible | safetensors (habitualmente) | Apache-2.0 | Referencia sin cuantizar; no se incluye aqui la cuantizacion ni la draft layer |
| Otras cuantizaciones GGUF del mismo base (Q4_K_M, Q5_K_M) | ~2.000 M | Depende del runtime | GGUF | Apache-2.0 | Compatibles con llama.cpp, Ollama, KoboldCpp; el model card no las cita, por lo que serian alternativas externas no documentadas en esta ficha |

No se dispone de datos suficientes en la informacion proporcionada para comparar el rendimiento del modelo frente a otras cuantizaciones del mismo base ni frente a otros modelos de 2B. El autor solo compara contra su propio modelo sin cuantizar: KL 0,019, 96 % de coincidencia y 28/30 tareas de Python frente a 30/30.

## Limitaciones y advertencias
- Riesgo de alucinacion: no hay estudios de seguridad ni de hecho en el model card. Al tratarse de un 2B sin datos de RLHF documentados, el riesgo de invenciones en codigo y contexto es elevado.
- Sesgos: no disponibles. No se publican evaluaciones de sesgo, seguridad o toxicidad.
- Contexto limitado: las mediciones se hacen a 4.096 tokens; superar esta ventana puede romper el cupo de memoria documentado.
- Idiomas: no disponible. No seria prudente asumir buen rendimiento en castellano sin evaluarlo.
- Confirmacion exacta de la cuantizacion: no se especifica si el formato es INT4, INT8 o mixto, ni el esquema de calibracion; la reproducibilidad de las cifras del autor es baja desde fuera.
- Licencia: Apache-2.0, igual que el original, con uso comercial permitido y sin clausulas especificas; el aviso NOTICE cumple la seccion 4 de Apache-2.0. Aun asi, conviene revisar el NOTICE del repo para conocer los cambios exactos.
- Dependencia cerrada de un motor: sin ATSE no se puede cargar el fichero; la salida al ecosistema (llama.cpp, vLLM) no esta soportada.
- Plataforma: solo Windows/Linux con GPU NVIDIA, driver 580 o superior; no hay soporte documentado para macOS, Apple Silicon ni CPU.
- `atse pull` no funciona todavia en ATSE 0.1.10; obliga a descarga manual.
- El autor admite que la "prueba rapida, no benchmark" de 30 tareas cortas no es representativa de tareas reales de programacion.
- Las tasas de 432 y 378 tokens/s provienen de una RTX 5070 Ti; en tarjetas de 4 GB reales las cifras seran sensiblemente inferiores.
- Estado del modelo en el momento de la ficha: 0 descargas y 0 likes, creado el 2026-12-30; no hay evidencia de uso en produccion ni comunidad que lo respalde.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/atse-ai/qwen3.5-2b-atse
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Fichero de pesos: https://huggingface.co/atse-ai/qwen3.5-2b-atse/resolve/main/qwen3.5-2b-atomus.atse
- Motor ATSE: https://github.com/atse-ai/ATSE
- Instalador Windows: https://raw.githubusercontent.com/atse-ai/ATSE/main/install.ps1
- Instalador Linux: https://raw.githubusercontent.com/atse-ai/ATSE/main/install.sh
