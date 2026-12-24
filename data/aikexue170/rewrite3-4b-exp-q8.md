# aikexue170/rewrite3-4b-exp-q8

## Resumen

rewrite3-exp-4B es un modelo de lenguaje de 4.326 millones de parametros (4B) especializado en reescritura de texto generado por IA para aproximarlo al estilo de escritura humana, orientado al ambito de la narrativa web (web novels). Lo desarrolla el usuario aikexue170 y forma parte de la serie rewrite, siendo la tercera generacion en fase experimental (exp) previa a la version estable rewrite3.

El modelo aborda un problema concreto del sector editorial de web novels: detectar y eliminar los patrones estilisticos tipicos de los textos generados por IA (estructuras repetitivas, frases explicativas innecesarias, paralelismos forzados, exceso emocional) manteniendo el significado original. Su innovacion principal es un razonamiento en cadena (CoT) entrenado, no inyectado via prompt, que analiza oracion por oracion la calidad del texto antes de reescribirlo.

Esta distribuido en formato GGUF con cuantizacion Q8_0 (4,6 GB de repositorio), incluye un head MTP integrado para decodificacion especulativa y esta pensado para integrarse con el backend open source bei-leng/rewrite, que facilita el despliegue en web, SillyTavern y como API.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5-4B con head MTP integrado (33 bloques, `nextn_predict_layers=1`) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | No especificada en la ficha; el ejemplo de despliegue usa `-c 8192` |
| Tipos de cuantizacion | Q8_0 (unica disponible en este repositorio) |
| Idiomas soportados | no disponible en metadatos; la documentacion y datos de entrenamiento son en chino |
| Licencia | Sujeta a la licencia del modelo base Qwen3.5 (no se explicita el identificador exacto) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte del base Qwen3.5-4B y se ha afinado mediante LoRA SFT con posterior fusion de pesos. Incorpora un head MTP (Multi-Token Prediction) entrenado de forma independiente e integrado en los propios pesos, lo que permite decodificacion especulativa sin archivo draft separado (teacher-forced top1 72,8 %, accept_proxy 83,7 %).

El entrenamiento se construyo con 20.000 textos de narrativa web humana de calidad (SFW y NSFW). A partir de ellos se catalogaron mas de 100 patrones de "frases hechas de IA", y con el modelo deepseek v4.1 flash 1017 se generaron versiones degradadas de los textos humanos para crear pares (bueno, degradado). El modelo jevnovel3 27B puntuo cada oracion degradada con la probabilidad de ser "texto malo" y gemini 4 argon ensamblo cadenas de analisis que explican por que una oracion suena artificial, que puntuacion tiene y como se reescribiria. Esas cadenas de pensamiento se usan junto con la reescritura final como datos de entrenamiento, de modo que el CoT resulta una capacidad aprendida.

El objetivo de esta variante exp es la "modalidad de reduccion": la salida se entrena para ser sistematicamente mas corta que la entrada, con un ratio objetivo entre 0,4 y 1,0 veces el texto original (mediana entorno a 0,7). El modelo tambien aprende a usar las puntuaciones jevnovel como senal para decidir con que agresividad reescribir cada oracion.

## Capacidades

- Reescritura de texto con preservacion del significado original y reorganizacion estilistica.
- Razonamiento en cadena (CoT) entrenado, con fase de analisis previa a la salida, separada mediante etiquetas think.
- Analisis por oraciones basado en puntuaciones externas (jevnovel) para decidir la intensidad de la reescritura.
- Reduccion controlada de longitud del texto (ratio 0,4-1,0, mediana 0,7).
- Capacidad multilingue: no documentada; los datos y la documentacion indican uso principal en chino.
- Decodificacion especulativa acelerada mediante head MTP integrado.
- Compatible con el backend open source bei-leng/rewrite para integracion en web, SillyTavern y API.
- El ejemplo de despliegue usa `--jinja`, lo que indica soporte de plantillas de chat estilo Qwen.

## Casos de uso

- Revision editorial para autores de web novels: el modelo se inserta en el flujo de trabajo del autor para producir una primera pasada que elimina los patrones mas evidentes de AIGC, con lo que el autor solo necesita ajustes ligeros. Es adecuado porque su entrenamiento se hizo especificamente con este tipo de textos.
- Plataformas de publicacion de web novels: como filtro de calidad previo a la publicacion, reduciendo la cantidad de textos con "sabor a IA" en la plataforma.
- Integracion en interfaz web con el backend bei-leng/rewrite: el backend incorpora la logica de localizacion de cuerpo (`locate`) y de puntuacion con jevnovel, de modo que el modelo se usa sin preprocesado manual.
- Integracion con SillyTavern: el backend ofrece conexion directa a esta interfaz conversacional, para reescritura interactiva de fragmentos durante la escritura.
- API de reescritura como servicio: el modelo puede exponerse mediante llama-server como endpoint HTTP compatible con OpenAI; el campo `reasoning_content` devuelve el analisis y `content` la reescritura.
- Limpieza de corpus de trayectorias: util para equipos que quieran procesar lotes de textos generados por IA y convertirlos en material mas natural antes de usarlos como datos de entrenamiento o para evaluacion.
- Prototipado de pipelines de edicion automatizada para terceros (editoriales digitales, agregadores): permite validar el enfoque antes de migrar al modelo rewrite3 estable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Existe un dato de rendimiento del head MTP (teacher-forced top1 72,8 %, accept_proxy 83,7 %) que corresponde al mecanismo de decodificacion especulativa, pero no a tareas de evaluacion estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: en Q8_0 con los 4,6 GB del repositorio, alrededor de 5-6 GB de VRAM para los pesos mas el KV cache. Con contexto de 8192 tokens y precision f16, el KV cache suma aproximadamente 1-2 GB.
- GPU recomendadas: tarjetas con 8-12 GB de VRAM o superior para caber holgadamente (RTX 3070/4060 Ti 16 GB, RTX 4070 en adelante). En A100, H100 o GPU de clase datacenter se puede cargar con `-ngl 99` y contexto amplio.
- Cabe en GPU de consumo: si, en cualquier tarjeta con 8 GB de VRAM o mas en cuantizacion Q8_0 (con margen holgado a partir de 10-12 GB para contexto 8192). En tarjetas de 6 GB seria necesaria una cuantizacion inferior, no disponible en este repo.
- Opciones de despliegue: llama.cpp / llama-server (requiere soporte de Qwen3.5 MTP, versiones b11946 o posteriores), backend bei-leng/rewrite como capa superior. No hay archivos para vLLM, TGI ni Ollama en este repositorio.
- Latencia y throughput estimados: no disponibles de forma cuantitativa. La documentacion llama a usar decodificacion especulativa con `--spec-type draft-mtp` para acelerar en GPU de gama baja, pero no aporta tasas de tokens por segundo.
- Nota: el modelo tiene un CoT que suele ocupar 3000-4000 tokens, por lo que el max_tokens recomendado es 6144 y el coste de inferencia es mayor que un modelo del mismo tamano sin CoT.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fortaleza principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite3-exp-4B (este) | 4,33B | no especificada (ejemplo 8192) | Reescritura de AIGC en web novels, CoT entrenado para detectar "sabor IA" | Derivada de Qwen3.5 | Hugging Face (GGUF Q8_0) + backend bei-leng/rewrite |
| rewrite2-4b | ~4B | no especificada | Reescritura de AIGC sin CoT; requiere trocear la entrada | no disponible | Hugging Face (beileng/rewrite2-4b-gguf) |
| Qwen3.5-4B (base) | 4B | no disponible aqui | Modelo generalista multilingue de Alibaba | Qwen3.5 | Hugging Face, vivo, disponible en varias cuantizaciones |
| jevnovel3 27B (profesor) | 27B | no disponible | Puntuacion por oraciones de "iqué tan mal suena" | no disponible | uso interno en la cadena de entrenamiento |

La comparacion mas cercana es con rewrite2-4b, que carece de CoT y de generalizacion de longitud; rewrite3-exp lo supera porque procesa entradas largas (miles de caracteres) directamente sin trocear. Frente al Qwen3.5-4B de base, rewrite3-exp esta muy especializado en la tarea editorial concreta y pierde capacidades generales.

## Limitaciones y advertencias

- Variante experimental (exp): el propio autor desaconseja su uso para produccion frente a la version estable rewrite3, que promete mejoras claras.
- Reduccion obligatoria de longitud: el modelo no puede preservar la longitud del original; los textos se acortan (0,4-1,0, mediana 0,7). Si el objetivo es mantener el mismo numero de palabras, esta variante no lo cubre.
- Requiere puntuaciones jevnovel: sin la senal por oraciones, el modelo reescribe con menos agresividad. Con todo en [NA], la calidad baja notablemente.
- El CoT consume 3000-4000 tokens antes de la reescritura: con `max_tokens` bajo puede devolver solo el analisis y ninguna salida.
- Dependencia del backend bei-leng/rewrite y su INSTRUCTION.txt: si se usa sin esa instruccion, hay que replicar el prompt del proyecto, porque los prompts de sistema cambian entre versiones.
- Sesgos y contenido: el conjunto de entrenamiento incluye material NSFW; en entornos corporativos conviene controlar la entrada y no exponerlo sin filtros.
- Lengua: documentacion y datos en chino; las capacidades multilingues no estan documentadas.
- Licencia: no se indica explicitamente en la ficha y solo se remite a la del base Qwen3.5. Para uso comercial es imprescindible verificar los terminos de Qwen3.5 antes de desplegarlo en producto.
- Alucinacion: como cualquier modelo generativo, puede introducir detalles nuevos durante la reescritura; no hay mecanismo de verificacion de fidelidad semantica integrado.
- Repositorio sin pipeline definido ni idiomas declarados en metadatos: los clientes que dependan de Hub inference API deben definirlos manualmente.
- Sin resultados de benchmarks publicados que permitan comparar de forma objetiva con alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/aikexue170/rewrite3-4b-exp-q8
- Backend companion: https://github.com/bei-leng/rewrite
- Version anterior: https://huggingface.co/beileng/rewrite2-4b-gguf
- Scorer jevnovel 0.8B: https://huggingface.co/beileng/jev-novel-3-0.8b-fp8
