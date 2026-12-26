# Maximilian228/Geode-MiniMax-H3

## Resumen

Geode-MiniMax-H3 es un paquete de pesos cuantizados del modelo de generacion de video con audio MiniMax H3, adaptado para ejecutarse en el motor NPU de la aplicacion Geode en telefonos Android con Snapdragon. Lo publica el usuario Maximilian228 y deriva de tres modelos base: MiniMaxAI/MiniMax-H3 (modelo generativo), Lakonik/pi-H3 (adaptador de destilacion en 4 pasos, version 1.5) y Qwen/Qwen3-VL-32B-Instruct (codificador de texto). Resuelve el problema de llevar generacion texto-a-video, imagen-a-video y texto-audio-video a un dispositivo movil sin salida a red, con un unico repositorio de 27,1 GB.

La arquitectura combina un transformer de video (DiT) de 50 bloques cuantizado a 4 bits GPTQ, un cabezal de pixeles en 8 bits, un codificador de imagen y un decodificador de audio en fp16, y un codificador de texto derivado de Qwen3-VL-32B truncado a las primeras 50 capas y cuantizado a 4 bits. El formato de los ficheros es propietario: solo lo lee el motor NPU de Geode, no vLLM, llama.cpp ni ninguna otra herramienta habitual.

Su relevancia es acotada pero singular: es un ejemplo de pipeline de difusion cuantizada a 4 bits ejecutable en NPU movil, con generacion de video de 832x480 y 1344x768 de hasta 20 y 8 segundos respectivamente a 24 fps con audio, y con mediciones publicadas de fidelidad frente al modelo BF16. La licencia comunitaria de MiniMax excluye explicitamente la Union Europea, Reino Unido, Corea del Sur y Estados Unidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) de 50 bloques con adaptador de destilacion en 4 pasos (pi-H3 1.5); codificador de texto Qwen3-VL-32B-Instruct truncado a 50 capas |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo medido usa 252 tokens de texto) |
| Tipos de cuantizacion | 4 bits GPTQ (transformer y codificador de texto), 8 bits (cabezal de pixeles y torre de imagen), fp16 (codificador de imagen y decodificador de audio) |
| Idiomas soportados | en |
| Licencia | minimax-h3-community-license-agreement (licencia "other"; componentes Qwen bajo Apache-2.0) |
| Formato de pesos | binarios propietarios del motor NPU de Geode (`di1_npu4.bin`, `head_npu8.bin`, `te_npu4.bin`, `tower_npu8.bin`, `tokenizer.bin`, `geode.json`); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El transformer de video es un DiT de 50 bloques derivado de MiniMax H3. Los pesos BF16 se podaron para las modalidades de texto y de primera/ultima imagen, se les fusiono el adaptador de 4 pasos de pi-H3 1.5 y se cuantizaron con GPTQ usando las propias filas del modelo, tras una rotacion de Hadamard de 256 puntos y con una escala por salida. La matriz `fc2` de cada bloque se conserva en 8 bits. El cabezal de pixeles (pixel head de pi-H3 1.5) y la torre de imagen del codificador de texto estan en 8 bits; el codificador de imagen (VAE de video de MiniMax H3) y el decodificador de audio (VAE de audio) en fp16. El codificador de texto procede de Qwen3-VL-32B-Instruct, limitado a las primeras 50 capas y cuantizado a 4 bits tras una rotacion de Hadamard de 1024 puntos, con una escala por salida. Todos los ficheros se almacenan en el orden de lectura del motor de Geode; no hubo reentrenamiento.

La generacion completa se hace en 4 pasos a la resolucion final del video (hasta el 23 de diciembre de 2026 el primer paso se hacia a aproximadamente la mitad de ancho y alto, unos 16 % mas rapido, pero introducia trazos falsos y motas en videos que arrancan con imagen). El modelo fue entrenado para videos de hasta 15 segundos, por lo que las salidas mas largas pueden repetirse.

## Capacidades

- Generacion texto-a-video en resoluciones 832x480 y 1344x768 (horizontal o vertical), a 24 fps.
- Generacion imagen-a-video con primera y ultima imagen como condicionamiento.
- Generacion texto-a-audio-video: el video se produce con pista de audio decodificada por el VAE de audio.
- Duraciones: de 3 a 20 segundos a 832x480 y de 3 a 8 segundos a 1344x768.
- Prompts exclusivamente en ingles; la model card indica que cuantos mas detalles se den de imagen, movimiento y sonido, mejor se sigue la instruccion.
- Ejecucion 100 % local en el dispositivo, sin salida a red.
- Sin soporte de tool calling, function calling ni agentes; no es un modelo de lenguaje conversacional.

## Casos de uso

- Generacion de clips cortos desde texto en movil: el modelo produce videos de 3 a 20 segundos con audio a 24 fps en un telefono con NPU Snapdragon, con un consumo maximo de 0,9 a 3,1 GB de memoria segun duracion a 832x480, lo que lo hace apto para crear contenido en campo sin conexion.
- Animacion de fotos personales (imagen-a-video): a partir de una primera y una ultima imagen se genera la transicion, anadiendo hasta 0,1 GB al presupuesto de memoria por imagen; util para convertir fotos fijas en recuerdos animados.
- Creacion de videos con audio sincronizado sin participacion de red: el pipeline de 4 pasos con decodificador de audio integrado evita subir material sensible a servicios en la nube, relevante en entornos con requisitos de privacidad (siempre dentro de las regiones permitidas por la licencia).
- Prototipado de ideas de escena para estudios de animacion: permite iterar en movilidad sobre storyboards con transiciones de primera a ultima imagen y evaluar la narrativa antes de pasar a pipelines de mayoria de calidad.
- Demostracion de cuantizacion GPTQ en NPU para investigacion: los datos publicados (PSNR de 34,22 dB y 33,12 dB frente a BF16 en el ultimo paso a 1344x768, y 68,2 dB / 76,0 dB para el cabezal de pixeles) sirven de referencia para estudios de compresion de modelos de difusion de video.
- Integracion en aplicaciones Android con requisitos de sistemas aislados: el paquete se carga desde un directorio `npu8/` con manifiesto `geode.json` que incluye tamanos y SHA-256 de cada fichero, facilitando la verificacion de integridad en despliegues empaquetados.
- Evaluacion de latencia por componente en movil: las mediciones publicadas (codificador de texto de 252 tokens en 3,9-7,0 s; codificador de imagen en 0,7-1,4 s; decodificador de audio en 1,0-1,1 s en Snapdragon 8 Elite) permiten planificar presupuestos de tiempo para flujos de trabajo interactivos.

## Benchmarks y rendimiento

Mediciones publicadas en la model card (transform�dor a 1344x768, 5 s, con entradas en 8 bits como en el telefono, dos prompts y una semilla):

| Metrica | prompt 1 | prompt 2 |
|---|---|---|
| PSNR ultimo paso frente a BF16 | 34,22 dB | 33,12 dB |

Cabezal de pixeles en 8 bits frente a BF16 (en PC): 68,2 dB para un video de 832x480 y 76,0 dB para uno de 1344x768.

Codificador de texto en 4 bits frente a BF16 sobre 42 prompts no usados en la cuantizacion: 4,8 % de distancia mediana, 7,4 % en el peor caso; con imagenes la distancia es mayor (algunas filas de la imagen difieren bastante). La version NVFP4 del codificador es mas fiel en texto: 3,5 % mediana y 12,6 % peor caso.

Tiempos por componente en un Snapdragon 8 Elite (una ejecucion cada uno):

| Componente | 832x480, 5 s | 1344x768, 5 s | Referencia |
|---|---|---|---|
| Codificador de texto (252 tokens) | 3,9-7,0 s | igual | no disponible |
| Codificador de imagen | 0,7 s (0,3 % de error) | 1,4 s (0,2 % de error) | fp32 |
| Decodificador de audio | 1,0-1,1 s (0,1 % de error) | igual | fp32 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, VBench, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM minima por video en el telefono (calculada por el motor): 0,9 GB (3 s), 1,2 GB (5 s), 1,6 GB (8 s), 1,8 GB (10 s), 2,5 GB (15 s) y 3,1 GB (20 s) a 832x480; 1,6 GB (3 s), 2,2 GB (5 s), 2,7 GB (6 s) y 3,2 GB (8 s) a 1344x768. Cada imagen de condicionamiento anade hasta 0,1 GB. Mas memoria no acelera la generacion.
- Almacenamiento en dispositivo: 27,1 GB.
- Hardware obligatorio: NPU de Snapdragon compatible con el motor NPU de Geode; la aplicacion valida la NPU con un modelo pequeno antes de cargar el modelo. Hasta la fecha, un video completo se ha generado en un RedMagic 10 Pro (Snapdragon 8 Elite).
- No cabe en GPU de consumo: los ficheros estan en formato propietario y solo los lee Geode en Android; no son utilizables en A100, H100 ni RTX 4090 con vLLM, llama.cpp, Ollama o TGI.
- Latencia conocida por componente en Snapdragon 8 Elite: codificador de texto 3,9-7,0 s, codificador de imagen 0,7-1,4 s, decodificador de audio 1,0-1,1 s. El tiempo total de generacion de video renderizado no esta cifrado en la card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resolucion/duracion | Licencia | Ejecucion |
|---|---|---|---|---|---|
| Geode-MiniMax-H3 (este) | no disponible (DiT de 50 bloques a 4 bits) | 252 tokens en el ejemplo medido | 832x480 y 1344x768; 3-20 s y 3-8 s; 24 fps con audio | MiniMax H3 Community (excluye UE, RU, Corea del Sur y EE. UU.) | Solo app Geode en NPU Snapdragon |
| MiniMax H3 (base) | no disponible en la informacion | no disponible | no disponible | MiniMax H3 Community | Servidor / GPU (no se detalla) |
| Lakonik/pi-H3 1.5 | no disponible en la informacion | no disponible | adaptador de 4 pasos y cabezal de pixeles | no disponible | origen de los adaptadores cuantizados |
| Qwen3-VL-32B-Instruct (componente de texto) | 32.000 millones | no disponible | no aplica | Apache-2.0 | GPU o CPU en fp16/BF16 |

No se dispone de otros modelos comparables de texto-a-video en NPU movil dentro de la informacion suministrada.

## Limitaciones y advertencias

- Restriccion geografica de licencia: la MiniMax H3 Community License Agreement no cubre la Union Europea, el Reino Unido, Corea del Sur ni Estados Unidos; la model card prohibe descargar, usar o redistribuir los ficheros o los videos generados en esos territorios.
- Restricciones de uso: prohibido contenido ilegal o danino, explotacion de menores, suplantacion de personas sin consentimiento, desinformacion para perjudicar o influir en elecciones, acoso y uso militar; tambien prohibido entrenar otros modelos de IA con los ficheros o los videos; todo video publicado debe indicar que es generado por maquina.
- Umbral comercial: companias con productos comerciales que facturen mas de 20 millones de dolares anuales necesitan permiso escrito de MiniMax (api@minimax.io).
- Formato propietario: los binarios solo funcionan en Geode sobre NPU Snapdragon; no son legibles por ninguna otra herramienta y no hay ruta de conversion documentada.
- Idioma: solo ingles en los prompts; no se documenta soporte multilingue.
- Alucinacion y deriva de salida: en una ejecucion autonoma el modelo cuantizado dibuja otra version de la escena que el BF16, con otros detalles; el sonido puede salir mas bajo (en una escena el viento cayo unos 10 dB en las tres semillas probadas, aunque dos escenas mas quedaron a nivel).
- Duracion maxima de entrenamiento: 15 s; los videos de hasta 20 s pueden repetirse.
- Fidelidad del codificador de texto con imagenes: algunas filas de la imagen difieren notablemente frente a BF16, con efecto mayor que en texto.
- Fecha y calidad de la version: el cambio a generacion a resolucion completa en los 4 pasos es reciente (23 de diciembre de 2026); la model card indica que Geode lo ofrece como actualizacion del modelo.
- No es un modelo de lenguaje: no soporta tool calling, function calling, agentes ni conversacion general.

## Enlaces

- Hugging Face: https://huggingface.co/Maximilian228/Geode-MiniMax-H3
- Aplicacion Geode: https://geode.tifu.xyz
- Modelo base MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Adaptador pi-H3: https://huggingface.co/Lakonik/pi-H3
- Codificador de texto Qwen3-VL-32B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Licencia: fichero `LICENSE` del repositorio
- Contacto de licencias MiniMax: api@minimax.io
