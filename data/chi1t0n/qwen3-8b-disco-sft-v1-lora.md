# Chi1t0n/qwen3-8b-disco-sft-v1-lora

## Resumen

Qwen3-8B Disco-style LoRA (sft-v1) es un adaptador LoRA de estilo (style-transfer) construido sobre el modelo base Qwen/Qwen3-8B, desarrollado por el usuario Chi1t0n y publicado en Hugging Face. Su proposito no es mejorar las capacidades cognitivas del modelo base, sino reescribir su voz: hace que el modelo responda con la estetica narrativa del videojuego Disco Elysium, es decir, narracion en segunda persona, varias "voces de habilidad" que se alternan, tono melancolico y abundante lenguaje figurado. Es un modelo no oficial, sin vinculacion con ZA/UM ni con los titulares de derechos del juego.

El adaptador tiene un tamano aproximado de 350 MB (0,3 GB en el repositorio) y se distribuye exclusivamente como pesos LoRA en formato safetensors para la libreria PEFT. No incluye los pesos del modelo base: para usarlo hay que cargar Qwen/Qwen3-8B por separado. El entrenamiento se hizo en dos fases sobre el mismo adaptador (preentrenamiento continuado con texto del juego y ajuste supervisado con pares pregunta-respuesta estilizados), con una configuracion LoRA de r=32, alpha=64 y dropout 0,05 sobre siete proyecciones.

Es relevante ahora como ejemplo practico de personalizacion estilistica barata: demuestra que con un adaptador pequeno y un dataset modesto se puede imponer una voz muy reconocible sobre un modelo de 8B, manteniendo la licencia Apache-2.0 del modelo base. Sus idiomas declarados son chino e ingles; no hay soporte declarado de castellano, y el propio autor advierte de que el ingles esta menos pulido que el chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-8B |
| Parametros totales | adaptador de ~350 MB; el modelo base Qwen3-8B tiene 8 mil millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |
| Libreria | peft |
| Configuracion LoRA | r=32, alpha=64, dropout 0.05, sobre q/k/v/o/gate/up/down |
| Modelo base | Qwen/Qwen3-8B |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-8B, un transformer decoder-only de 8 mil millones de parametros. La contribucion del autor es un LoRA de rango 32 y alpha 64 con dropout 0,05, inyectado en las proyecciones q, k, v, o, gate, up y down. El entrenamiento se realizo en dos etapas que actualizan el mismo adaptador, de modo que el repositorio ya contiene el resultado acumulado de ambas y no requiere cargar adaptadores adicionales.

La primera etapa es un preentrenamiento continuado (CPT) con dialogos y narracion del juego en chino e ingles, aproximadamente 28.000 segmentos y unos 20 MB de texto, durante 1 epoch con learning rate 1,5e-4 y longitud de secuencia 2048. La segunda etapa es un ajuste supervisado (SFT) con 625 pares de "pregunta cotidiana a respuesta estilizada" (535 en chino y 90 en ingles), cuyas respuestas fueron generadas localmente por Qwen4-35B-A3B, durante 3 epochs con learning rate 5e-5, longitud de secuencia 1536, formato sin modo de razonamiento y calculo de loss unicamente sobre los tokens de respuesta. No se menciona uso de RLHF ni DPO. El autor incluye una comprobacion de reproduccion literal: con decodificacion greedy sobre 40 pares de lineas adyacentes del texto del juego, la subcadena comun mas larga con la linea real siguiente tuvo mediana de 1 caracter y maximo de 4, sin ningun caso de 20 caracteres o mas, lo que sugiere que el adaptador no memoriza el corpus de forma extensa (muestra pequena).

## Capacidades

- Generacion de texto con estilo narrativo especifico: narracion en segunda persona, tono melancolico y uso frecuente de metaforas.
- Simulacion de multiples "voces de habilidad" que se alternan en una misma respuesta, imitando el formato del juego.
- Emision de etiquetas de tirada estilo juego, por ejemplo "[Empatia - Medio: Exito]", con contenido generado de forma aleatoria.
- Transferencia de estilo sobre preguntas cotidianas (el ejemplo de la model card es "que cenar").
- Generacion bilingue chino-ingles, con mejor calidad declarada en chino.
- Hereda del modelo base Qwen3-8B las capacidades generales de generacion, pero el adaptador no esta orientado a ellas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada para este adaptador.
- Soporte de agentes y razonamiento multi-paso: no disponible; de hecho el modo de razonamiento debe desactivarse.
- Capacidades especiales: modo de pensamiento desaconsejado (el autor indica que con thinking mode el formato es inestable).

## Casos de uso

- Prototipado de narrativa interactiva: usar el adaptador para generar respuestas de un "arbol de dialogos" con voces internas del personaje, aprovechando la alternancia de habilidades y el tono del juego en un motor de ficcion interactiva.
- Generacion de contenido creativo con voz de marca: aplicar el estilo a textos de blog o guiones donde se busque un narrador en segunda persona y melancolico, siempre con supervision editorial por el riesgo de contenido facticio.
- Experimentacion academica en style-transfer: servir como caso de estudio reproducible de como un LoRA pequeno sobre un modelo de 8B impone una voz muy marcada con un dataset de unos 20 MB.
- Demos y bots tematicos: desplegar un bot conversacional de ambientacion Disco Elysium en eventos o comunidades de fans, con la advertencia de que no es un producto oficial.
- Generacion de ejemplos para juegos de rol de mesa: producir descripciones y tiradas ficticias para partidas, dado que las etiquetas de tirada son aleatorias y encajan en ese contexto ludico.
- Evaluacion de tecnicas de mitigacion de memorizacion: el adaptador y su comprobacion de reproduccion literal sirven para estudiar hasta que punto el CPT sobre texto con derechos de autor filtra contenido.
- Investigacion sobre formato y control de salida: util para medir la estabilidad de formatos estructurados (negritas, etiquetas) bajo distintos parametros de muestreo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una comprobacion cualitativa de reproduccion literal (subcadena comun mas larga con la linea real siguiente: mediana 1 caracter, maximo 4, 0 de 40 casos con 20 caracteres o mas; el modelo base Qwen3-8B obtiene mediana 2, maximo 4 y 0 de 40).

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador anade ~350 MB sobre el modelo base. Qwen3-8B en precision completa (fp16/bf16) requiere del orden de 16 GB de VRAM; en cuantizacion de 8 bits, alrededor de 8-9 GB; en 4 bits, alrededor de 5-6 GB (estimaciones estandar para un modelo de 8B, no cifras publicadas por el autor).
- GPU recomendadas: A100 o H100 para servicio de alta concurrencia; RTX 4090 (24 GB) o RTX 3090 para fp16 en consumer; RTX 4080/4070 Ti (16 GB) en cuantizacion 8 bits.
- Cabe en GPU consumer: si, en tarjetas de 16 GB o mas en cuantizacion, y en 24 GB en precision completa.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar Qwen3-8B y fusionar o adjuntar el LoRA. Es compatible con frameworks que soportan PEFT (transformers + peft); para servir en produccion se puede fusionar el adaptador y exportar a vLLM, TGI o llama.cpp/Ollama tras conversion. La model card no detalla configuraciones de despliegue.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B Disco-style LoRA (este) | 8B base + LoRA ~350 MB | no disponible | Style-transfer / escritura creativa | Apache-2.0 | Hugging Face (adaptador) |
| Qwen/Qwen3-8B (base) | 8B | no disponible | Proposito general | Apache-2.0 | Hugging Face |
| Qwen3-8B + LoRA de dominio generico | 8B base + LoRA | no disponible | Ajuste de tarea | segun autor | Hugging Face |

No se dispone de datos de benchmarks ni de adaptadores comparables equivalentes en la informacion proporcionada; la comparacion se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- El adaptador imprime habitualmente los nombres de habilidad en negrita y emite etiquetas de tirada cuyo contenido es aleatorio, lo que puede confundirse con informacion real.
- Puede inventar nombres de habilidad inexistentes en el juego o atribuir lineas a la habilidad equivocada.
- Puede mencionar nombres de personajes o lugares del juego de forma ocasional.
- El contenido factual de las explicaciones puede ser erroneo; no es fiable para preguntas de conocimiento (el autor cita errores en explicaciones de fisica).
- Las respuestas en ingles suelen ser mas largas que en chino y tienden a colocar la etiqueta de tirada al inicio.
- Con el modo de razonamiento activado el formato de salida es inestable; debe usarse con thinking desactivado.
- No hay soporte declarado de castellano; los idiomas son chino e ingles.
- El texto del juego usado en el preentrenamiento esta protegido por derechos de autor y no se distribuye; el adaptador se publica bajo Apache-2.0, pero el uso comercial del estilo derivado de una obra con derechos de autor requiere revision legal.
- Modelo no oficial y sin afiliacion con ZA/UM; no debe presentarse como producto oficial.
- El entrenamiento SFT se genero con otro modelo (Qwen4-35B-A3B), lo que puede introducir sesgos y artefactos de ese generador.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Chi1t0n/qwen3-8b-disco-sft-v1-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Libreria PEFT: https://huggingface.co/docs/peft
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este adaptador.
