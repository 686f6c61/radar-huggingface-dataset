# JonaszPotoniec/dowcipnis

## Resumen

Dowcipniś es un ajuste fino (fine-tuning) de google/gemma-4-12B orientado a la generacion de chistes en polaco a partir de un tema, un estilo y un formato opcionales. Lo desarrolla el usuario de Hugging Face JonaszPotoniec y se publica con licencia Apache 2.0 heredada del modelo base. El modelo escribe primero un plan breve entre etiquetas think y a continuacion el chiste, lo que permite controlar la estructura de la respuesta.

El modelo parte de los 11.959.730.224 parametros del Gemma 4 12B base y se ha entrenado en dos fases: preentrenamiento continuado sobre historias y memes polacos (13,2 millones de tokens) y ajuste fino supervisado sobre 9.282 chistes etiquetados con tema, estilo, formato y un plan generado por Gemini. El modelo es un experimento abierto: el propio autor advierte de que los datos no estan curados y de que el remate funciona aproximadamente una de cada ocho veces.

Su relevancia radica en que demuestra un flujo completo de especializacion linguistica y estilistica sobre un modelo grande con LoRA fusionado, ademas de exponer un formato de prompt sin plantilla de chat que combina campos opcionales con un modo de planificacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (gemma4_unified), ajuste LoRA fusionado sobre google/gemma-4-12B |
| Parametros totales | 11.959.730.224 (aproximadamente 12B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones GGUF ni otras) |
| Idiomas soportados | polaco (pl) |
| Licencia | apache-2.0 (siguiendo la licencia de Gemma 4) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de aproximadamente 12B parametros heredado de Gemma 4 12B, con la arquitectura interna identificada como gemma4_unified. Sobre el modelo base se aplico un LoRA de rango 128 en todas las capas lineales del modelo de texto, que posteriormente se fusiono en los pesos finales. El entrenamiento se ejecuto en 4× RTX 5090 con FSDP.

El proceso tuvo dos fases. La primera fue un preentrenamiento continuado sobre los conjuntos anonimowe-polish-stories y polskie-pasty (este ultimo con peso ×2), con 13,2 millones de tokens y detencion al 75 % de la epoca; la perdida de evaluacion en historias bajo de 2,09 a 1,91. La segunda fase fue un ajuste supervisado sobre 9.282 chistes tras deduplicacion del conjunto dowcipy-polish-jokes-tagged. Para cada chiste, Gemini genero el tema, el estilo, el formato y el plan previo entre etiquetas think. Cada campo se elimina aleatoriamente con probabilidad 0,3 para que cualquier combinacion sea valida. La perdida se pondera segun la valoracion del chiste en jeja.pl (rango 0,25-1,75) y se entrenaron 2 epocas hasta una perdida de evaluacion de 1,54.

## Capacidades

- Generacion de texto en polaco con control de tema, estilo y formato mediante un prompt de campos separados por barras verticales.
- Planificacion previa: el modelo genera un plan breve entre etiquetas think antes de escribir el chiste.
- Estilos disponibles: humor situacional, juego de palabras, humor negro, absurdo, chiste malo (suchar), vulgar, estereotipo e ironia.
- Formatos disponibles: dialogo corto, historieta, frase unica, pregunta y respuesta, dialogo, "llega X a Y", lista y knock-knock.
- Campos opcionales: si no se especifica ninguno, el modelo usa "dowolny dowcip" (chiste cualquiera).
- No dispone de plantilla de chat: el prompt se construye manualmente tras el token de inicio de secuencia.
- No se documentan capacidades de tool calling, agentes, vision ni audio, pese a que el pipeline del Hub aparece como image-text-to-text en los metadatos.

## Casos de uso

- Generacion de contenido humoristico para redes sociales: el modelo permite fijar tema, estilo y formato, de modo que un sistema editorial puede solicitar chistes sobre un evento concreto en formato de frase unica o dialogo corto sin reescribir el prompt.
- Prototipado de asistentes conversacionales en polaco con tono humoristico: el formato de prompt con campos opcionales facilita que un orquestador inyecte el tema detectado en la conversacion y deje el estilo y el formato libres.
- Investigacion sobre planificacion previa en modelos de lenguaje: al emitir un plan entre etiquetas think antes de la respuesta, el modelo sirve como banco de pruebas para estudiar si la planificacion explicita mejora la coherencia del remate.
- Estudio de especializacion linguistica con LoRA: el repositorio documenta el rango, las capas afectadas, las fases de entrenamiento y las perdidas, lo que lo convierte en una referencia reproducible para ajustar modelos grandes a un dominio estilistico concreto.
- Filtrado y etiquetado de chistes: el modelo puede generar variantes de un chiste dado cambiando solo el estilo o el formato, util para aumentar conjuntos de datos de humor polaco.
- Demostraciones educativas de fine-tuning: el flujo completo (preentrenamiento continuado, ajuste supervisado con ponderacion por valoracion, fusion de LoRA) es un ejemplo didactico de pipeline de especializacion sobre un modelo de 12B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta perdidas de evaluacion durante el entrenamiento (2,09 a 1,91 en la fase de historias y 1,54 en la fase de chistes) y una observacion cualitativa: el remate funciona aproximadamente una de cada ocho veces en una muestra de 28 generaciones a temperatura 0,8.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 24 GB de pesos, mas la memoria de activaciones y la cache KV; el tamano del repositorio es de 24,0 GB.
- GPU recomendadas para bfloat16 completo: A100 40/80 GB, H100 o varias RTX 5090 (el autor uso 4× RTX 5090 para el entrenamiento con FSDP).
- En GPU de consumo: una RTX 4090 de 24 GB queda muy justa para bfloat16 y requeriria cuantizacion o descarga parcial; el autor no publica pesos cuantizados, por lo que no hay una ruta documentada para GPU de gama media.
- Opciones de despliegue: transformers con device_map="auto" (unico metodo documentado por el autor); no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dowcipniś (JonaszPotoniec) | 11,96B | no disponible | Chistes en polaco con plan previo | apache-2.0 | Hugging Face, 0 descargas |
| google/gemma-4-12B | aproximadamente 12B | no disponible | Modelo base generalista | Gemma 4 license | Hugging Face |
| gemma-4-E2B-dowcipy-pl (JonaszPotoniec) | no disponible | no disponible | Predecesor del modelo, chistes en polaco | no disponible | Hugging Face |

El modelo base google/gemma-4-12B es la alternativa natural para tareas generales en polaco, pero no esta especializado en humor ni ofrece el control por tema, estilo y formato. El predecesor gemma-4-E2B-dowcipy-pl cubre el mismo nicho con un modelo de menor tamano, aunque no se dispone de sus especificaciones completas en la informacion proporcionada.

## Limitaciones y advertencias

- Los datos de entrenamiento no estan curados: el autor advierte explicitamente de que la salida puede ser vulgar, ofensiva o simplemente no tener gracia.
- Calidad del remate baja: segun el autor, el chiste funciona aproximadamente una de cada ocho veces, aunque la forma sea correcta.
- Sesgos y contenido sensible: al entrenarse con chistes de fuentes como jeja.pl, el modelo puede reproducir estereotipos y humor negro; no se documenta ningun filtro de seguridad.
- Cobertura linguistica limitada al polaco; no se documenta rendimiento en otros idiomas.
- No hay plantilla de chat: el uso incorrecto del formato de prompt (campos separados por barras verticales y etiquetas think) degrada la salida.
- Longitud de contexto no documentada, lo que impide planificar aplicaciones que requieran ventanas largas.
- Licencia: apache-2.0 en el repositorio, pero el autor remite a la licencia de Gemma 4 del modelo base; conviene revisar ambas antes de un uso comercial.
- Es un experimento con 0 descargas y 0 likes en el momento de la consulta, sin validacion externa ni benchmarks publicados.
- No se publican pesos cuantizados, lo que limita el despliegue en hardware de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JonaszPotoniec/dowcipnis
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Predecesor: https://huggingface.co/JonaszPotoniec/gemma-4-E2B-dowcipy-pl
- Dataset anonimowe-polish-stories: https://huggingface.co/datasets/JonaszPotoniec/anonimowe-polish-stories
- Dataset polskie-pasty: https://huggingface.co/datasets/JonaszPotoniec/polskie-pasty
- Dataset dowcipy-polish-jokes-tagged: https://huggingface.co/datasets/JonaszPotoniec/dowcipy-polish-jokes-tagged
