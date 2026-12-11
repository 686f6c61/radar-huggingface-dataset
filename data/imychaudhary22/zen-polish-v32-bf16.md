# imYChaudhary22/zen-polish-v32-bf16

## Resumen

Kanso Satori 1.0 (publicado originalmente como ZenPolish v3.2 4B) es un modelo de limpieza y formateo de dictado desarrollado por ZenVoice (BuilderHelm AI). Su funcion es tomar transcripciones crudas de voz a texto y devolver texto escrito pulido: corrige puntuacion y mayusculas, elimina muletillas y falsos arranques, y restaura las formas escritas de numeros, fechas, horas, importes, URL y correos electronicos.

Tecnicamente es un fine-tuning mediante LoRA del modelo Qwen3-4B-Instruct-2507, con el adaptador fusionado en los pesos bf16 originales. Cuenta con 4.022.468.096 parametros (aproximadamente 4B) y se distribuye en formato MLX para Apple Silicon, con un repositorio de 8,1 GB en dos shards safetensors. No es un modelo de proposito general: esta especializado en una unica tarea de postprocesado de STT.

La relevancia actual radica en que resuelve un problema muy concreto de los flujos de dictado en produccion (ruido verbal, puntuacion ausente, numeros mal transcritos) con un modelo pequeno que cabe en memoria unificada de equipos de consumo Apple. El autor publica tambien builds cuantizados de 4 y 3 bits derivados de este maestro bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), fine-tuning LoRA fusionado |
| Parametros totales | 4.022.468.096 (aproximadamente 4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (entrenamiento con max length 1.024) |
| Tipos de cuantizacion | bf16 (este repo); builds derivados de 4 bits DWQ (2,26 GB) y 3 bits (1,76 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, dos shards, 8,04 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only denso de unos 4B parametros. Sobre esa base se entreno un adaptador LoRA de rango 32, alpha 64 y escala 2,0, con dropout 0,05, aplicado a las 36 capas y a todos los modulos lineales. El entrenamiento uso `mlx-community/Qwen3-4B-Instruct-2507-4bit` en la revision `50d4277`, con decaimiento coseno de 1e-4 a 1e-6 durante 3.400 pasos, batch 2, 3.500 iteraciones, longitud maxima 1.024 y gradient checkpointing; el checkpoint final (paso 3500) se selecciono sobre un conjunto de validacion. Posteriormente el adaptador se fusiono en los pesos bf16 con `mlx_lm fuse`.

Los datos de entrenamiento son el corpus v2.2 de 10 fuentes con 86.524 pares de entrenamiento, restringido a fuentes con licencias MIT, Apache-2.0, CC-BY-4.0 y CC0. Una particularidad tecnica importante: el modelo se entreno con un bloque think vacio al inicio de cada respuesta, por lo que es obligatorio usar el `chat_template.jinja` incluido en el repositorio; la plantilla estandar de Qwen3-4B-Instruct-2507 no lo inserta y degrada el comportamiento. Los ficheros de tokenizer incluidos son los usados durante el entrenamiento del adaptador.

## Capacidades

- Limpieza de dictado: correccion de puntuacion y mayusculas en transcripciones crudas de STT.
- Eliminacion de muletillas, falsos arranques y repeticiones propias del habla espontanea.
- Restauracion de formas escritas de numeros, fechas, horas, importes monetarios, URL y direcciones de correo.
- Adaptacion de tono y mayusculas segun una linea de contexto `app:` incluida en el prompt.
- Generacion de texto conversacional (heredada de la base Qwen3-4B-Instruct).
- Soporte de plantilla de chat con etiquetas think (bloque vacio obligatorio en esta especializacion).
- No se documentan capacidades de vision, audio, tool calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Dictado en aplicaciones de notas: el modelo recibe la transcripcion STT y devuelve texto listo para publicar, eliminando muletillas y aplicando puntuacion, lo que reduce la edicion manual posterior.
- Correo electronico dictado: con una linea `app: mail` en el prompt, ajusta mayusculas y tono al contexto de correo y normaliza direcciones de correo y URL mencionadas oralmente.
- Mensajeria instantanea: con contexto `app: chat`, produce mensajes con puntuacion ligera y formato adecuado a conversaciones informales.
- Documentos y actas de reunion: convierte notas de voz de reuniones en parrafos con puntuacion y numeros correctos (horas, fechas, cifras), aprovechando la restauracion de formas escritas.
- Postprocesado en pipelines de STT: se puede insertar como etapa final tras un motor de reconocimiento de voz para normalizar la salida antes de almacenarla o indexarla.
- Uso local en Apple Silicon: al ejecutarse con MLX en un equipo Mac, permite dictado con procesamiento en el dispositivo sin enviar audio ni transcripciones a la nube.
- Generacion de datos de entrenamiento: al ser un maestro bf16, sirve como fuente para cuantizar variantes (4 bits, 3 bits) destinadas a despliegues con menos memoria.

## Benchmarks y rendimiento

Evaluacion sobre eval_v500 (500 dictados con control de fuga de datos), decodificacion greedy, maximo 200 tokens, Apple M5, MLX 0.32.2:

| Metrica | v3.2 bf16 (este modelo) | v3.2 4-bit DWQ | v3.2 forma entrenada (base 4-bit + adaptador) | v2.2 Lite (1,7B) |
|---|---|---|---|---|
| WER | 5,1% | 4,7% | 5,0% | 5,5% |
| Exact match | 65,6% | 67,2% | 65,2% | 65,8% |
| Punct F1 | 0,849 | 0,859 | 0,861 | 0,863 |
| Pesos | 8,04 GB | 2,26 GB | 2,40 GB | 1,05 GB |
| Velocidad de decodificacion | 15 tok/s | 47 tok/s | 36 tok/s | 73 tok/s |

Segun el autor, las cuatro variantes estan dentro del ruido en esta suite. La ventaja del 4B sobre Lite se observa en datos retenidos de v2.2: el build de 4 bits obtiene +3,6 puntos de exact match (IC 95% de +0,4 a +6,8).

## Requisitos de hardware

- Memoria necesaria para este maestro bf16: 8,2 GB (dato del autor), ejecutable en Mac con memoria unificada de 16 GB o superior.
- Velocidad de decodificacion medida: 15 tok/s en Apple M5.
- El build de 4 bits (2,26 GB) alcanza 47 tok/s en Apple M5 y es el recomendado para uso en dispositivo.
- El build de 3 bits ocupa 1,76 GB.
- Despliegue principal mediante MLX (`mlx_lm`); cuantizacion con `mlx_lm.convert` o `mlx_lm dwq`.
- No se documentan requisitos ni rendimiento para GPU NVIDIA (A100, H100, RTX 4090) ni opciones vLLM, llama.cpp, Ollama o TGI en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kanso Satori 1.0 bf16 (este) | 4B | no disponible | Limpieza de dictado | Apache-2.0 | MLX, 8,04 GB |
| Kanso Satori 1.0 (4 bits) | 4B | no disponible | Limpieza de dictado | Apache-2.0 | MLX, 2,26 GB |
| Kanso Koi 1.0 (v2.2 Lite) | 1,7B | no disponible | Limpieza de dictado | Apache-2.0 | MLX, 1,05 GB |
| Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | Proposito general | Apache-2.0 | Multiples formatos |

## Limitaciones y advertencias

- Modelo especializado: fuera de la tarea de limpieza de dictado su comportamiento no esta evaluado y puede degradarse respecto a la base Qwen3-4B-Instruct.
- Requiere obligatoriamente el `chat_template.jinja` incluido; con la plantilla estandar de Qwen no se inserta el bloque think vacio y empeora la calidad.
- Los ficheros de tokenizer incluidos difieren de los oficiales de Qwen y deben conservarse al cuantizar.
- Riesgo de alucinacion: al reescribir texto puede alterar el significado o el vocabulario del hablante; el prompt de sistema pide preservar el sentido, pero no hay garantia.
- No hay informacion sobre sesgos, cobertura idiomatica ni evaluacion multilingue; la suite de evaluacion es de dictado en ingles.
- El contexto de entrenamiento esta limitado a 1.024 tokens, lo que restringe dictados largos.
- Licencia Apache-2.0 permite uso comercial, pero los datos de entrenamiento solo cubren fuentes MIT, Apache-2.0, CC-BY-4.0 y CC0; la lista de atribuciones esta en el repositorio de ZenVoice.
- El rendimiento publicado se midio unicamente en Apple M5 con MLX; no hay datos para otros aceleradores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/imYChaudhary22/zen-polish-v32-bf16
- Repositorio del autor (BuilderHelm): https://huggingface.co/BuilderHelm
- Build de 4 bits: https://huggingface.co/BuilderHelm/Kanso-Satori-1.0
- Build de 3 bits: https://huggingface.co/BuilderHelm/Kanso-Satori-1.0-3bit
- Corpus de entrenamiento v2.2 (Kanso Koi 1.0): https://huggingface.co/BuilderHelm/Kanso-Koi-1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Web de ZenVoice: https://getzenvoice.com
- Descarga de ZenVoice para Mac: https://getzenvoice.com/download
