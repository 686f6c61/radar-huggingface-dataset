# abduhifz/zikrify-gemma-4-E2B-islamic

## Resumen

Zikrify Islamic Assistant es un ajuste fino mediante LoRA del modelo google/gemma-4-E2B-it-qat-q4_0-unquantized, desarrollado por el usuario abduhifz para la aplicación movil Zikrify (Azkar-ul-Muslim). El modelo esta especializado en responder preguntas sobre el islam utilizando una estrategia de generacion aumentada por recuperacion (RAG): la aplicacion realiza la busqueda en su propia biblioteca de Coran, hadices y tafsir, inserta los pasajes relevantes como fuentes numeradas en el prompt y el modelo redacta la respuesta citando cada fuente por su numero, por ejemplo [1] o [2]. No almacena las escrituras en sus pesos.

El modelo se distribuye principalmente en formato LiteRT-LM (`.litertlm`), pensado para inferencia en dispositivo (on-device) en Android, iOS y escritorio, con cuantizacion de 4 bits y un tamano de 2,86 GB. Tambien se publica el adaptador LoRA (97 MB) para su uso con transformers y PEFT sobre el modelo base. Responde en ingles, urdu, roman urdu y arabe, y esta liberado bajo licencia Apache-2.0.

Su relevancia radica en el enfoque de despliegue sin conexion para asistentes religiosos con citacion obligatoria de fuentes, un caso de uso donde la trazabilidad y el control de alucinaciones son criticos. El propio autor advierte que no es un erudito y que puede cometer errores, incluso en dictamenes de fiqh.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4 E2B, ajuste LoRA) |
| Parametros totales | no disponible (modelo base Gemma 4 E2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (limite practico de fuentes: ~7.500 caracteres en ingles, ~6.000 en otros idiomas) |
| Tipos de cuantizacion | 4 bits (fichero LiteRT-LM); adaptador LoRA en precision completa |
| Idiomas soportados | ingles (en), urdu (ur), arabe (ar); roman urdu via prompt |
| Licencia | Apache-2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`), safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it-qat-q4_0-unquantized, una variante del Gemma 4 E2B con cuantizacion consciente del entrenamiento (QAT) a 4 bits, y se especializa mediante un adaptador LoRA de 97 MB. El ajuste se orienta a una tarea concreta: generar respuestas fundamentadas en fuentes proporcionadas en el prompt, con citacion numerada y un formato de prompt estrictamente definido (system prompt con ocho reglas y mensaje de usuario con lista de fuentes, pregunta e indicacion de idioma de respuesta).

El entrenamiento ensena al modelo a mantener el formato exacto de los prompts, incluyendo detalles como el guion antes de "graded" en las fuentes de hadiz y las lineas finales de idioma. Tambien se le entrena para una tarea auxiliar de recuperacion: devolver una lista JSON corta de palabras clave en ingles y arabe que probablemente aparezcan en los versiculos y hadices relevantes. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto con fundamentacion en fuentes: redacta respuestas a partir de pasajes de Coran, hadiz y tafsir incluidos en el prompt, citando cada afirmacion con numeros entre corchetes.
- Citacion numerada estricta: solo cita numeros presentes en la lista de fuentes y evita inventar versiculos, hadices, narradores o referencias.
- Modo de respaldo: si las fuentes no responden a la pregunta, lo indica honestamente y ofrece conocimiento general islamico marcado como tal.
- Tratamiento de fiqh multi-escuela: presenta las posturas de las cuatro escuelas sunies (hanafi, shafii, maliki y hanbali) de forma equilibrada cuando difieren, y remite a un mufti cualificado.
- Generacion de terminos de busqueda: devuelve una lista JSON de palabras clave en ingles y arabe para ayudar a la recuperacion.
- Multilingue: responde en ingles, urdu (escritura urdu), roman urdu y arabe, segun la linea de idioma del prompt.
- Control de alcance: rechaza educadamente preguntas ajenas al islam y a la vida del musulman.
- Identidad fija: se presenta como Zikrify Assistant y no nombra otras empresas, IA o modelos.
- Inferencia en dispositivo sin conexion mediante LiteRT-LM.

## Casos de uso

- Asistente islamico dentro de una aplicacion movil: integrado en la app Zikrify, responde consultas del usuario sin conexion a internet, usando la biblioteca local de la aplicacion para recuperar fuentes y el modelo para redactar la respuesta citada.
- Busqueda aumentada sobre Coran y hadiz: la aplicacion recupera pasajes y el modelo los sintetiza con citas [1], [2], lo que permite al usuario verificar cada afirmacion contra la fuente original mostrada junto a la respuesta.
- Generacion de palabras clave para recuperacion: el modelo produce listas JSON de terminos en ingles y arabe que alimentan el motor de busqueda de la aplicacion, mejorando la coincidencia con versiculos y hadices.
- Consultas de fiqh comparado: para preguntas sobre practicas de adoracion o vida diaria, el modelo expone brevemente las posturas de las cuatro escuelas sunies y remite a un especialista, adecuado para usuarios que quieren una vision general sin dictamen vinculante.
- Soporte multilingue para comunidades de la diaspora: responde en roman urdu (urdu escrito con letras latinas) e ingles, lo que cubre a usuarios que no leen la escritura urdu con fluidez.
- Despliegue en dispositivos de gama media sin GPU dedicada: el fichero LiteRT-LM de 4 bits y 2,86 GB permite ejecucion local en telefonos, sin costes de API ni dependencia de servidores.
- Prototipado de asistentes religiosos con RAG: el adaptador LoRA y los prompts de ejemplo permiten a desarrolladores reutilizar el formato y el comportamiento en sus propias aplicaciones bajo Apache-2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia principal mediante LiteRT-LM en Android, iOS y escritorio; el fichero `.litertlm` ocupa 2.859.748.688 bytes (2,86 GB) en cuantizacion de 4 bits.
- Al estar disenado para on-device, no requiere GPU de servidor; se ejecuta en telefonos moviles, aunque no se especifican los modelos de dispositivo ni los requisitos minimos de memoria.
- Para uso con transformers y PEFT (adaptador LoRA sobre el modelo base), se requiere cargar google/gemma-4-E2B-it-qat-q4_0-unquantized; no se detalla la VRAM necesaria.
- Opciones de despliegue documentadas: LiteRT-LM (ejemplo `examples/ask_litert_lm.py`) y transformers con PEFT (ejemplo `examples/lora_transformers.py`).
- No se proporcionan datos de latencia ni throughput.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (asistentes islamicos on-device con RAG) ni datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- El autor advierte explicitamente que el modelo no es un erudito y que comete errores, en ocasiones en dictamenes de fiqh; debe mostrarse siempre la fuente junto a cada respuesta.
- Riesgo de alucinacion: aunque se le entrena para no inventar versiculos, hadices ni referencias, no hay garantia de que lo cumpla en todos los casos; el modo de respaldo sin fuentes produce respuestas "mucho mas debiles" segun el autor.
- Dependencia del formato de prompt: el rendimiento optimo exige usar exactamente los prompts de entrenamiento, incluidos el guion antes de "graded" y las lineas de idioma; desviarse del formato puede degradar la calidad.
- Limite practico de contexto para fuentes: alrededor de 7.500 caracteres en ingles y 6.000 en los demas idiomas, repartidos a partes iguales entre las fuentes.
- No debe usarse para decidir casos reales de divorcio (talaq), herencias, juramentos ni para declarar a alguien incredulo; tampoco ofrece consejo medico ni legal.
- Idiomas limitados a ingles, urdu, arabe y roman urdu; no se documenta soporte para otras lenguas.
- El modelo no contiene las escrituras: sin un motor de recuperacion que aporte fuentes, su utilidad se reduce al conocimiento general.
- Licencia Apache-2.0, que permite uso comercial; aun asi, el autor pide que se recuerde en las plegarias y que se muestren las fuentes junto a cada respuesta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abduhifz/zikrify-gemma-4-E2B-islamic
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-unquantized
- Ficheros de ejemplo incluidos en el repositorio: `examples/prompts.py`, `examples/ask_litert_lm.py`, `examples/lora_transformers.py`
- No se han encontrado en la informacion disponible otros enlaces a papers, blogs, repositorios o demos.
