# monomarukunn/oboro-gemma4-gguf-companions

## Resumen

`oboro-gemma4-gguf-companions` es un repositorio de artefactos GGUF complementarios para el modelo multimodal Gemma 4 (variante E4B), publicado por el usuario `monomarukunn` bajo licencia Apache 2.0. No contiene un modelo de lenguaje completo, sino ficheros auxiliares pensados para ejecucion local en dispositivos moviles mediante el runtime Metal de `llama.cpp`, en concreto el proyecto Oboro.

El artefacto principal es `mmproj-Gemma4_E4B-vision-only-Q4_K.gguf` (133,3 MB), un proyector multimodal SigLIP 2 de solo vision al que se han eliminado los pesos del codificador de audio y que se ha cuantizado a Q4_K conservando los embeddings posicionales en F16. El autor reporta una evaluacion de 15 sobre 16 (93,8 %) en un conjunto diverso de pruebas de OCR, interfaces de usuario y tablas en japones con `max_tokens=280`.

Su relevancia es acotada pero practica: permite desplegar la torre visual de Gemma 4 en hardware con memoria muy limitada reduciendo el peso del proyector a unos 133 MB, algo util para aplicaciones de vision en movil que no necesitan la modalidad de audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyector multimodal SigLIP 2 (solo vision) para Gemma 4 E4B; no incluye el modelo de lenguaje |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no debe inferirse a partir del tamano de los pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K para el proyector; embeddings posicionales conservados en F16 |
| Idiomas soportados | No disponibles (la evaluacion del autor se realizo sobre texto en japones) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`mmproj-Gemma4_E4B-vision-only-Q4_K.gguf`) |

## Arquitectura y entrenamiento

El repositorio no contiene el modelo base Gemma 4 ni documenta su entrenamiento. Lo que aporta es un componente de proyeccion multimodal derivado de SigLIP 2, la torre visual empleada habitualmente en la familia Gemma 3/4 para alinear caracteristicas de imagen con el espacio de embeddings del modelo de lenguaje. El fichero GGUF de tipo `mmproj` se carga junto al modelo de lenguaje en `llama.cpp` para habilitar la entrada de imagenes.

La modificacion realizada por el autor consiste en eliminar los tensores del codificador de audio del proyector original —dejando unicamente la parte de vision— y aplicar cuantizacion Q4_K, manteniendo los embeddings posicionales en F16 para preservar la precision de la rejilla de posiciones. El resultado pesa 133,3 MB, frente a un proyector multimodal completo con audio, lo que reduce la huella en memoria de un movil. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, uso de RLHF/DPO ni innovaciones adicionales distintas de este recorte y cuantizacion del proyector.

## Capacidades

- Procesamiento de imagenes como entrada para el modelo de lenguaje Gemma 4 E4B cuando se usa junto a los pesos del LLM en `llama.cpp`.
- Reconocimiento optico de caracteres (OCR) sobre texto en japones, segun la evaluacion declarada por el autor.
- Comprension de capturas de interfaces de usuario y de tablas, con 15/16 aciertos (93,8 %) en el conjunto de pruebas del autor con `max_tokens=280`.
- Integracion con el runtime Metal de `llama.cpp` para ejecucion local en dispositivos Apple.
- No incluye capacidades de audio: el codificador correspondiente ha sido eliminado del proyector.
- No dispone por si solo de generacion de texto, razonamiento, codigo, tool calling ni modo de pensamiento: esas capacidades dependen del modelo de lenguaje Gemma 4 con el que se combine.

## Casos de uso

- OCR de documentos en japones en aplicaciones moviles: el proyector reducido a 133,3 MB permite extraer texto de imagenes en un telefono con Metal y `llama.cpp`, escenario evaluado por el autor con buenos resultados en OCR.
- Digitalizacion de tablas y capturas de pantalla: el modelo puede describir o transcribir el contenido de tablas e interfaces, util en herramientas de accesibilidad que leen pantallas en tiempo real.
- Asistentes visuales offline en iOS/macOS: combinado con Gemma 4 E4B, habilita respuestas sobre imagenes sin conexion a red, gracias al bajo peso del artefacto.
- Automatizacion de extraccion de campos de formularios escaneados en un flujo local, evitando enviar datos sensibles a servicios en la nube.
- Clasificacion y descripcion rapida de imagenes en pipelines de catalogacion en dispositivo con memoria restringida, donde cargar un proyector con audio resultaria innecesario.
- Pruebas y prototipado de aplicaciones Oboro: el repositorio proporciona artefactos verificados para replicar la evaluacion del autor en el runtime Metal de `llama.cpp`.

## Benchmarks y rendimiento

| Prueba | Resultado | Condiciones |
|---|---|---|
| OCR/UI/tablas en japones | 15/16 (93,8 %) | `max_tokens=280`, runtime Metal de `llama.cpp`, proyecto Oboro |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Peso del artefacto: 133,3 MB (Q4_K con embeddings posicionales en F16). El requisito dominante de VRAM/RAM procede del modelo de lenguaje Gemma 4 E4B con el que se combine, cuyo tamano no se detalla en la informacion disponible.
- Pensado para ejecucion en dispositivos con runtime Metal de `llama.cpp` (Apple Silicon). No se indica la VRAM necesaria, aunque por el tamano del fichero es compatible con memoria unificada de moviles y portatiles Apple.
- Opciones de despliegue: `llama.cpp` (formato GGUF, con fichero `mmproj`), integrandose en el proyecto Oboro. No hay indicaciones sobre vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Contenido | Tamano | Formato | Licencia |
|---|---|---|---|---|
| `mmproj-Gemma4_E4B-vision-only-Q4_K.gguf` | Proyector SigLIP 2 solo vision, Q4_K | 133,3 MB | GGUF | Apache 2.0 |
| Proyector multimodal completo de Gemma 4 E4B | Vision + audio | No disponible | No disponible | No disponible |
| Otros proyectores `llama.cpp` (p. ej. para Gemma 3) | Vision | No disponible en esta informacion | GGUF | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- El repositorio recibe 0 descargas y 0 likes en el momento del registro, y el artefacto fue creado y actualizado en la misma fecha (2026-12-31), por lo que no hay validacion independiente de su calidad.
- No contiene el modelo de lenguaje Gemma 4 ni los pesos del LLM: es unicamente un complemento y no puede usarse de forma autonoma.
- El codificador de audio se ha eliminado; cualquier tarea de audio o video con sonido requerira un proyector distinto.
- La evaluacion reportada (15/16 en japones) proviene del propio autor, sobre un conjunto no descrito en detalle y con un solo ajuste de `max_tokens`; no debe generalizarse a otros idiomas ni dominios.
- Riesgo de alucinacion y sesgos: no hay datos especificos para este proyector; los sesgos del sistema final dependeran del modelo de lenguaje Gemma 4, que no se documenta aqui.
- La licencia Apache 2.0 figura en el repositorio; el uso comercial del modelo de lenguaje Gemma 4 debe verificarse contra su propia licencia, no detallada en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/monomarukunn/oboro-gemma4-gguf-companions
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
