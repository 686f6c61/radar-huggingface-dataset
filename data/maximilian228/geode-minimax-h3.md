# Maximilian228/Geode-MiniMax-H3

## Resumen

Geode-MiniMax-H3 es un paquete de pesos cuantizados del modelo de generación de vídeo MiniMax H3, preparado por el usuario Maximilian228 para su ejecución en el motor NPU de la aplicación Geode en teléfonos Android con Snapdragon. El modelo convierte texto (y opcionalmente una primera y una última imagen) en vídeos de 24 fotogramas por segundo con audio, en cuatro pasos de difusión, sin salir del dispositivo.

El paquete no es un modelo autónomo en formato estándar: los archivos están serializados en el orden de lectura del motor propio de Geode y no son legibles por otras herramientas. Se compone de un transformador de vídeo (DiT) de 50 bloques en 4 bits, una cabeza de píxeles en 8 bits, codificadores de imagen y decodificador de audio en fp16, y un codificador de texto derivado de Qwen3-VL-32B-Instruct en 4 bits. El repositorio ocupa 27,1 GB.

Su relevancia radica en demostrar inferencia de generación de vídeo con audio completamente local en un móvil (RedMagic 10 Pro, Snapdragon 8 Elite), con tiempos medidos de 92 a 105 segundos para un vídeo de 5 segundos a 832 x 480. La licencia comunitaria de MiniMax H3 excluye expresamente la Unión Europea, el Reino Unido, Corea del Sur y Estados Unidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (DiT) de 50 bloques para vídeo, con adaptador DWD de 4 pasos de pi-H3 1.5; codificador de texto Qwen3-VL-32B-Instruct (50 primeras capas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits GPTQ (DiT y codificador de texto), 8 bits (cabeza de píxeles y torre de imagen), fp16 (codificador de imagen y decodificador de audio) |
| Idiomas soportados | inglés |
| Licencia | minimax-h3-community-license-agreement (con restricciones territoriales y de uso) |
| Formato de pesos | binarios propietarios del motor NPU de Geode (`dit_npu4.bin`, `head_npu8.bin`, `te_npu4.bin`, `tower_npu8.bin`, `tokenizer.bin`, `geode.json`); no compatible con safetensors ni GGUF |
| Resoluciones | 832 x 480 y 1344 x 768, horizontal o vertical |
| Duracion | 3 a 10 s a 832 x 480; hasta 6 s horizontal y 7 s vertical a 1344 x 768 |
| Frecuencia de fotogramas | 24 fps |
| Tamano en dispositivo | 27,1 GB |

## Arquitectura y entrenamiento

El componente principal es un transformador de difusión de 50 bloques derivado de MiniMax H3, podado para las modalidades de texto y primera/última imagen, con el adaptador de 4 pasos de pi-H3 1.5 fusionado. La cuantización se realizó con GPTQ usando las propias filas del modelo, detrás de una rotación de Hadamard de 256 puntos y una escala por salida; una matriz concreta de cada bloque (`fc2`) se mantiene en 8 bits. El codificador de texto es un GPTQ a 4 bits de las 50 primeras capas de Qwen3-VL-32B-Instruct, con rotación de Hadamard de 1024 puntos. La cabeza de píxeles (pixel head de pi-H3 1.5) y la torre de imagen del codificador de texto están en 8 bits; el codificador de imagen (VAE de vídeo de MiniMax H3) y el decodificador de audio (VAE de audio) en fp16. No hubo reentrenamiento.

La generación emplea cuatro pasos de difusión, con el primero a aproximadamente la mitad de anchura y altura (`low_first` en `geode.json`). El paquete incluye un manifiesto con configuración, tamaños y SHA-256 de cada archivo. Los pesos están almacenados en el orden de lectura del motor NPU de Geode, lo que impide su uso fuera de esa aplicación.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) a 24 fps con audio sincronizado.
- Generación de vídeo a partir de texto más primera y última imagen (image-to-video con condicionamiento de fotogramas clave).
- Generación conjunta de audio y vídeo (text-to-audio-video) mediante decodificador de audio dedicado.
- Resoluciones de 832 x 480 y 1344 x 768, en orientación horizontal o vertical.
- Duración configurable de 3 a 10 segundos según resolución.
- Prompts en inglés; el autor indica que descripciones más detalladas de imagen, movimiento y sonido mejoran el seguimiento.
- Ejecución completamente local en el dispositivo, sin envío de datos a servidores.
- Inferencia en NPU de Snapdragon mediante el motor propio de Geode.
- No dispone de tool calling, modo de razonamiento explícito ni capacidades de agente.

## Casos de uso

- Creación de clips cortos para redes sociales desde el móvil: el modelo genera vídeos de 3 a 10 segundos a 24 fps con sonido en aproximadamente 92 segundos para 5 segundos a 832 x 480, sin conexión ni subida de datos, adecuado para publicaciones verticales de 1344 x 768 de hasta 7 segundos.
- Prototipado de anuncios y storyboards: a partir de una primera y una última imagen se controla el fotograma inicial y final, útil para previsualizar transiciones y planos antes de una producción con herramientas de escritorio.
- Generación de vídeo en entornos con requisitos de privacidad: al no salir los datos del teléfono, encaja en flujos donde el contenido no puede pasar por servicios en la nube, como material médico o corporativo interno.
- Pruebas de concepto de vídeo con audio para educación y divulgación: el decodificador de audio integrado permite producir explicaciones breves con sonido sin pipeline adicional.
- Investigación sobre cuantización extrema en dispositivos: los datos publicados de PSNR frente a BF16 (34,22 dB y 33,12 dB en el último paso a 1344 x 768) y las desviaciones del codificador de texto (4,8 % mediana, 7,4 % peor caso) sirven como referencia para estudiar el impacto de 4 bits en difusión de vídeo.
- Evaluación de motores NPU en móvil: el paquete y su manifiesto `geode.json` permiten medir latencias por componente (codificador de texto 3,9 a 7,0 s; codificador de imagen 0,7 a 1,4 s; decodificador de audio 1,0 a 1,1 s) en Snapdragon 8 Elite.
- Demostraciones offline en ferias o entornos sin red: la inferencia local con 27,1 GB en almacenamiento permite mostrar generación de vídeo en un dispositivo de mano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, VBench) en la informacion disponible. El autor sí reporta métricas de fidelidad de la cuantización y tiempos de ejecución:

| Metrica | Valor |
|---|---|
| PSNR del transformador (último paso frente a BF16, 1344 x 768, 5 s, prompt 1) | 34,22 dB |
| PSNR del transformador (último paso frente a BF16, 1344 x 768, 5 s, prompt 2) | 33,12 dB |
| PSNR de la cabeza de píxeles en 8 bits frente a BF16 (832 x 480) | 68,2 dB |
| PSNR de la cabeza de píxeles en 8 bits frente a BF16 (1344 x 768) | 76,0 dB |
| Distancia del codificador de texto frente a BF16 (42 prompts no usados en la cuantización) | 4,8 % mediana, 7,4 % peor caso |
| Distancia del codificador de texto NVFP4 (referencia del autor) | 3,5 % mediana, 12,6 % peor caso |
| Codificador de texto en móvil (252 tokens) | 3,9 a 7,0 s |
| Codificador de imagen en móvil | 0,7 s (0,3 % de desviación) a 832 x 480; 1,4 s (0,2 %) a 1344 x 768 |
| Decodificador de audio en móvil | 1,0 a 1,1 s (0,1 % de desviación) |
| Vídeo completo 832 x 480, 5 s, desde texto (RedMagic 10 Pro) | 92 s |
| Vídeo completo 832 x 480, 5 s, desde texto con primera imagen | 105 s |

Memoria mínima requerida por el motor según duración y resolución:

| Resolucion | 3 s | 5 s | 6 s | 8 s | 10 s |
|---|---|---|---|---|---|
| 832 x 480 | 0,9 GB | 1,2 GB | no disponible | 1,5 GB | 1,8 GB |
| 1344 x 768 | 1,5 GB | 2,2 GB | 2,7 GB | no disponible | no disponible |

Una imagen adicional suma hasta 0,1 GB. El autor señala que más memoria no acelera la generación.

## Requisitos de hardware

- Almacenamiento: 27,1 GB para los pesos del paquete.
- Memoria: entre 0,9 GB y 2,7 GB según resolución y duración (tabla anterior), más hasta 0,1 GB por imagen de condicionamiento.
- Hardware objetivo: teléfonos con NPU Snapdragon compatible con el motor NPU de Geode; la aplicación realiza una prueba con un modelo pequeño antes de habilitar la ejecución. La única ejecución completa reportada es en un RedMagic 10 Pro (Snapdragon 8 Elite).
- GPU de escritorio: no aplica; los archivos no son legibles por vLLM, llama.cpp, Ollama ni TGI. El autor midió componentes en PC solo para validar la cuantización, no para inferencia completa.
- Latencia observada: 92 s (texto a vídeo, 832 x 480, 5 s) y 105 s (texto más primera imagen, misma configuración) en Snapdragon 8 Elite; el autor indica que la temperatura de la batería (37 °C frente a 40 °C) afectó a la segunda medición.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Geode-MiniMax-H3 | DiT de vídeo cuantizado a 4 bits para NPU móvil | no disponible | no disponible | MiniMax H3 Community (excluye UE, Reino Unido, Corea del Sur y EE. UU.) | Solo en la app Geode para Android con Snapdragon |
| MiniMaxAI/MiniMax-H3 | Modelo base de generación de vídeo | no disponible | no disponible | MiniMax H3 Community | Hugging Face, formatos estándar |
| Lakonik/pi-H3 | Adaptador y cabeza de píxeles de 4 pasos sobre MiniMax H3 | no disponible | no disponible | MiniMax H3 Community | Hugging Face |
| Qwen/Qwen3-VL-32B-Instruct | Modelo multimodal de texto e imagen usado como codificador de texto | 32B | no disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Restricción territorial de licencia: la MiniMax H3 Community License Agreement no cubre la Unión Europea, el Reino Unido, Corea del Sur ni Estados Unidos; el autor prohíbe descargar, usar o redistribuir los archivos o los vídeos generados en esas regiones.
- Restricciones de uso: prohibido el uso ilegal o dañino, la explotación de menores, la suplantación de personas sin consentimiento, la desinformación para dañar o influir en elecciones, el acoso, el uso militar y el entrenamiento de otros modelos de IA con los archivos o los vídeos. Los vídeos publicados deben declararse generados por máquina. Las empresas con ingresos superiores a 20 millones de dólares anuales necesitan permiso escrito de MiniMax (api@minimax.io).
- Compatibilidad nula fuera de Geode: los pesos están en un formato propietario del motor NPU de Geode y no se pueden cargar en otras herramientas.
- Solo inglés en los prompts.
- Deriva de contenido frente a BF16: el autor advierte de que la versión cuantizada genera otra versión de la escena, con detalles distintos.
- Audio atenuado: en una escena el viento salió aproximadamente 10 dB más bajo en las tres semillas probadas; otras dos escenas mantuvieron el nivel.
- Codificador de texto con mayor desviación en imágenes: algunas filas de una imagen salen bastante distintas respecto a BF16.
- Riesgo de alucinación visual y sonora: al ser un modelo generativo de difusión, el contenido no está garantizado respecto al prompt; las descripciones detalladas mejoran el seguimiento.
- Sesgos: no se han documentado sesgos específicos en la información disponible, pero el modelo hereda los del modelo base MiniMax H3 y del codificador Qwen3-VL-32B-Instruct.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y solo se ha reportado una ejecución completa en un único modelo de teléfono.
- Dependencia de hardware: requiere un Snapdragon con NPU compatible; no hay datos de rendimiento en otras plataformas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Maximilian228/Geode-MiniMax-H3
- Modelo base MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Adaptador pi-H3: https://huggingface.co/Lakonik/pi-H3
- Codificador de texto Qwen3-VL-32B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Aplicación Geode: https://geode.tifu.xyz
- Contacto de licencias MiniMax: api@minimax.io
