# adubrou/Bird-S-4B-GGUF

## Resumen

Bird S 4B es un modelo de lenguaje pequeno (small language model) disenado en Francia por Bird Models, distribuido en este repositorio en formato GGUF para inferencia local. Con 4.205.751.296 parametros (aproximadamente 4,2 mil millones), esta pensado para ejecutarse en ordenadores personales con GPU modestas (4-8 GB de VRAM) o incluso solo con CPU, en Windows, macOS y Linux, sobre hardware NVIDIA, AMD, Intel o Apple Silicon. El repositorio incluye ademas un proyector de vision (`mmproj`) que habilita entrada de imagenes.

El modelo se posiciona como una alternativa "frugal" para usos empresariales reales: redaccion de correos, generacion de presentaciones y documentos, busquedas, llamadas a herramientas (tool calling) y salidas JSON estructuradas. Soporta conversacion multi-turno y se integra con llama.cpp, Ollama y LM Studio mediante una API compatible con OpenAI.

La relevancia actual radica en su combinacion de licencia Apache 2.0, tamano reducido, soporte multimodal de entrada (image-text-to-text) y cuantizaciones optimizadas con matrices de importancia (imatrix) calculadas sobre texto frances, lo que lo hace especialmente adecuado para despliegues en entornos con recursos limitados y para el mercado francoparlante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de lenguaje con proyector de vision; detalles no publicados) |
| Parametros totales | 4.205.751.296 (aproximadamente 4,2 mil millones) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 8192 tokens (valor usado en el ejemplo de `llama-server` con `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (Q4_K_M y Q5_K_M con imatrix sobre texto frances); proyector de vision en F16 |
| Idiomas soportados | frances (fr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (incluye `mmproj-bird-s-4b-f16.gguf` para vision) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la documentacion proporcionada. La model card indica que Bird S 4B esta construido a partir de un modelo abierto publicado bajo la misma licencia (Apache 2.0), cuya notice figura en el fichero `LICENSE`, pero no se especifica cual es el modelo base ni la configuracion de capas, atencion o normalizacion. Tampoco se detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado.

La innovacion tecnica destacable documentada es el proceso de cuantizacion: las variantes Q4_K_M y Q5_K_M se generaron con una matriz de importancia (imatrix) calculada sobre un texto frances distinto del usado para la evaluacion, lo que mejora la fidelidad en ese idioma. El repositorio incluye un proyector de vision independiente (`mmproj-bird-s-4b-f16.gguf`, 0,7 GB) que habilita la entrada de imagenes junto con las variantes cuantizadas del modelo de lenguaje.

## Capacidades

- Generacion de texto conversacional multi-turno en frances e ingles.
- Entrada de imagenes (image-text-to-text) mediante el fichero de vision `mmproj-bird-s-4b-f16.gguf`.
- Tool calling / function calling: la model card confirma la verificacion de "appel d'outil correct" con `llama-server`.
- Salidas JSON estructuradas conformes a esquema (verificado con `llama-server`).
- Redaccion de correos, presentaciones, documentos y tareas de busqueda.
- Integracion con API compatible con OpenAI en `http://127.0.0.1:8080/v1`.
- Compatibilidad con llama.cpp, Ollama y LM Studio.
- No se documentan capacidades de audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Redaccion de correos profesionales en frances: el modelo puede generar borradores y respuestas contextualizadas en conversaciones multi-turno, aprovechando su ventana de 8192 tokens y su ajuste especifico al frances verificado en la model card.
- Extraccion de datos estructurados: genera salidas JSON conformes a un esquema, adecuado para pipelines de procesamiento documental y automatizacion de formularios en entornos empresariales.
- Agentes con tool calling: la confirmacion de llamadas a herramientas correctas permite integrarlo en flujos de automatizacion que consultan APIs o bases de datos, con la API compatible con OpenAI de `llama-server`.
- Asistente de escritorio local: con la cuantizacion Q4_K_M (2,7 GB) se ejecuta en portatiles con GPU de 4-8 GB o solo CPU, ideal para asistentes personales de productividad (documentos, presentaciones, busquedas) sin enviar datos a la nube.
- Atencion al cliente en frances: el soporte conversacional multi-turno y el contexto de 8192 tokens permiten gestionar dialogos con historial amplio en un despliegue local de bajo coste.
- Procesamiento de imagenes con texto: gracias al proyector de vision, puede describir o extraer informacion de imagenes combinadas con instrucciones textuales, por ejemplo en digitalizacion de documentos escaneados.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse integramente en local con licencia Apache 2.0, es apto para organizaciones que no pueden enviar datos a servicios externos.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Si incluye una evaluacion de calidad de cuantizacion frente al modelo en plena precision, con el mismo motor (llama.cpp), sobre 24 bloques de un texto frances fijo:

| Fichero | Tamano | Mismo siguiente token | Divergencia (KL) | Perplejidad |
|---|---|---|---|---|
| Q8_0 | 4,5 GB | 97,6 % | 0,0013 | +0,08 % |
| Q5_K_M | 3,1 GB | 93,5 % | 0,012 | +0,8 % |
| Q4_K_M | 2,7 GB | 88,7 % | 0,029 | +1,4 % |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,7 GB para Q4_K_M, 3,1 GB para Q5_K_M y 4,5 GB para Q8_0, mas 0,7 GB adicionales si se usa el proyector de vision.
- GPU recomendadas: tarjetas de 4-8 GB de VRAM para Q4_K_M (la model card lo indica como el fichero recomendado para "cartes de 4 a 8 Go, portables, Mac"); GPU de mayor capacidad para Q8_0.
- Cabe en GPU de consumo: si, en tarjetas de 4-8 GB; tambien funciona sin GPU, solo con CPU (Windows, Mac, Linux; NVIDIA, AMD, Intel, Apple Silicon).
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama (`ollama run hf.co/adubrou/Bird-S-4B-GGUF:Q4_K_M`), LM Studio, y el cliente Bird local (instalador `https://bird-s.vercel.app/install.ps1` en Windows).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada que permitan una comparacion rigurosa. Como referencia de categoria, Bird S 4B compite en el segmento de modelos de aproximadamente 4 mil millones de parametros con licencia permisiva y despliegue local; sin embargo, no se han facilitado cifras de rendimiento de alternativas para contrastar.

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| Bird S 4B (GGUF) | 4,2 B | 8192 | Apache 2.0 | GGUF | no disponible (benchmarks estandar) |
| Alternativas de ~4 B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas limitados a frances e ingles; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- No se han publicado resultados en benchmarks estandar, por lo que el rendimiento objetivo en tareas como razonamiento, codigo o matematicas no esta cuantificado.
- Riesgo de alucinacion inherente a los modelos de lenguaje de este tamano; la model card no documenta mitigaciones especificas.
- No se detalla la composicion del dataset de entrenamiento ni los sesgos conocidos; se recomienda evaluacion propia antes de uso en produccion.
- La ventana de contexto documentada en el ejemplo de uso es de 8192 tokens; no se especifica si el modelo soporta longitudes mayores.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de un modelo abierto cuya notice debe conservarse segun el fichero `LICENSE`.
- El proyector de vision es un fichero separado (F16, 0,7 GB); sin el, el modelo solo procesa texto.
- Las cifras de calidad de cuantizacion se midieron sobre un unico texto frances fijo de 24 bloques, por lo que no son extrapolables a todos los dominios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/adubrou/Bird-S-4B-GGUF
- Instalador del cliente Bird local (Windows): https://bird-s.vercel.app/install.ps1
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, repositorios de codigo o demos adicionales.
