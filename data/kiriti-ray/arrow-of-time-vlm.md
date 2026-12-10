# Kiriti-Ray/arrow-of-time-vlm

## Resumen

Arrow of Time VLM es un adaptador PEFT de rango 8 (LoRA) entrenado sobre el modelo base Qwen2.5-VL-3B-Instruct, desarrollado por el usuario Kiriti-Ray. El adaptador aborda una tarea muy concreta: determinar la direccion temporal de secuencias de video, es decir, distinguir si un clip se reproduce hacia delante o hacia atras, ademas de supervisar la identidad de formas presentes en la escena. No se trata de un modelo generalista nuevo, sino de un ajuste fino experimental sobre la capacidad visual del Qwen2.5-VL-3B-Instruct.

El entrenamiento se realizo sobre 64 videos sinteticos generados proceduralmente, cada uno presentado en su version directa e invertida, con un unico epoch y 128 actualizaciones AdamW. El adaptador congela la mayor parte del modelo base y entrena proyecciones query y value en las seis ultimas capas del decodificador de lenguaje, con cuantizacion NF4 en las matrices de atencion y MLP del decodificador, mientras que la vision, los embeddings y la cabeza de salida permanecen en BF16.

Su relevancia es limitada y de caracter piloto: segun los propios resultados del autor, no se observa evidencia de un deficit de movimiento especifico de la cuantizacion ni de una recuperacion mediante el ajuste emparejado. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo es de 0.0 GB, lo que sugiere que los pesos del adaptador pueden no estar efectivamente publicados o son de tamano despreciable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2.5-VL) con adaptador LoRA de rango 8 sobre el decodificador de lenguaje |
| Parametros totales | no disponible (modelo base Qwen2.5-VL-3B-Instruct: 3B aproximados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NF4 para matrices de atencion y MLP del decodificador; BF16 para vision, embeddings y cabeza de salida |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (licencia de investigacion de Qwen) |
| Formato de pesos | safetensors (PEFT adapter) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-VL-3B-Instruct, un transformer multimodal con torre de vision y decodificador de lenguaje. El ajuste LoRA utiliza rango 8 y alpha 16 sobre las proyecciones query y value de las seis ultimas capas del decodificador de lenguaje. Las matrices de atencion y MLP del decodificador se reconstruyen en NF4, mientras que la torre de vision, los embeddings y la cabeza de salida se mantienen en BF16. El entrenamiento consistio en un unico epoch con 128 actualizaciones AdamW, tasa de aprendizaje 0.0002 y semilla 17.

La supervision combina entropia cruzada para la direccion del movimiento y la identidad de formas, junto con una destilacion emparejada con perdida smooth L1 (coeficiente 0.25) que supervisa el cambio en la preferencia A/B al invertir el video, aplicada sobre los 7 de 64 pares de movimiento que el profesor BF16 resolvio correctamente. El dataset de entrenamiento son 64 videos sinteticos generados proceduralmente, cada uno mostrado hacia delante y hacia atras, con escenas de lineas y de bucles. No se menciona RLHF ni DPO. El codigo de entrenamiento y el generador estan en el repositorio de GitHub del autor.

## Capacidades

- Clasificacion de direccion temporal en videos sinteticos: el adaptador se entrena para determinar si un clip se reproduce hacia delante o hacia atras.
- Identidad de formas: la supervision incluye la identidad de las formas presentes en la escena, con resultados de 64/64 en todos los condicionantes evaluados.
- Razonamiento visual sobre pares de videos: el modelo se evalua con preguntas de preferencia A/B sobre pares de movimiento.
- Herencia de capacidades del modelo base Qwen2.5-VL-3B-Instruct: al ser un adaptador PEFT, conserva las capacidades multimodales del base, aunque no se documentan en la model card.
- Soporte de tool calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas.
- Capacidades especiales (thinking mode, audio, etc.): no documentadas.

## Casos de uso

- Investigacion sobre percepcion de direccion temporal en VLMs: el adaptador sirve como banco de pruebas controlado para estudiar si la cuantizacion NF4 degrada la capacidad de distinguir el sentido temporal de un video, usando el protocolo de evaluacion publicado.
- Analisis de sesgos de atajo en tareas de video: los resultados muestran que las escenas de lineas admiten atajos por los extremos del clip, lo que permite usar el adaptador para estudiar como los modelos explotan senales espurias.
- Deteccion de contenido invertido en pipelines de verificacion: en un escenario de moderacion o forense, un modelo afinado para direccion temporal podria apoyar la deteccion de clips reproducidos al reves, aunque los resultados piloto (4/64 en pares de movimiento) no respaldan un uso en produccion.
- Evaluacion comparativa de tecnicas de cuantizacion: el adaptador y su script de evaluacion permiten reproducir la comparativa entre BF16 y NF4 con y sin adaptador, util para equipos que investigan cuantizacion de VLMs.
- Docencia y experimentacion con PEFT: al ser un adaptador pequeno y con codigo publicado, sirve como ejemplo didactico de ajuste LoRA con destilacion emparejada sobre un VLM.
- Base para replicar el experimento con datos naturales: el autor senala que la transferencia a video natural queda abierta, por lo que el adaptador puede usarse como punto de partida para reproducir el montaje con datos reales.

## Benchmarks y rendimiento

Resultados de la evaluacion sintetica held-out publicados por el autor. Cada fraccion cuenta videos fuente para los que ambas respuestas son correctas; los 64 videos held-out usan semillas no vistas del mismo generador con ocho fotogramas de 112 x 112.

| Condicion | Pares de movimiento | Pares de forma | Movimiento en lineas | Movimiento en bucles |
| --- | ---: | ---: | ---: | ---: |
| Base BF16 | 6/64 | 64/64 | 2/32 | 4/32 |
| Base NF4 | 7/64 | 64/64 | 0/32 | 7/32 |
| NF4 + adaptador emparejado | 4/64 | 64/64 | 0/32 | 4/32 |
| NF4 + adaptador CE | 4/64 | 64/64 | 2/32 | 2/32 |
| Adaptador emparejado, primer fotograma repetido | 0/64 | 64/64 | 0/32 | 0/32 |
| NF4 + adaptador puntual | 2/64 | 64/64 | 0/32 | 2/32 |
| BF16 + adaptador CE | 5/64 | 64/64 | 4/32 | 1/32 |
| BF16 + adaptador emparejado | 4/64 | 64/64 | 2/32 | 2/32 |

El autor concluye que el piloto no aporta evidencia de un deficit de movimiento especifico de la cuantizacion ni de una recuperacion mediante el ajuste emparejado. Los resultados son de una unica semilla de entrenamiento y de datos sinteticos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, el modelo base Qwen2.5-VL-3B-Instruct en BF16 requiere aproximadamente 6-8 GB de VRAM, y en NF4 aproximadamente 2-3 GB, mas el coste de la torre de vision y del procesamiento de video.
- GPU recomendadas: no especificadas por el autor. Por tamano del base, una RTX 4090 (24 GB) o A100/H100 son suficientes; una GPU consumer de 8-12 GB podria bastar en NF4.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del base (3B) y la cuantizacion NF4, aunque no hay mediciones publicadas.
- Opciones de despliegue: el autor proporciona un script `experiment.py` con modos `--precision nf4` y `--packed` para la evaluacion. No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arrow of Time VLM (este) | 3B base + adaptador LoRA rango 8 | no disponible | Direccion temporal en video sintetico | qwen-research | Repo Hugging Face, 0 descargas |
| Qwen2.5-VL-3B-Instruct (base) | 3B | no disponible en esta ficha | VLM generalista | qwen-research | Publico en Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros adaptadores o modelos comparables de direccion temporal en video en la informacion proporcionada.

## Limitaciones y advertencias

- Resultados piloto de una unica semilla de entrenamiento: el propio autor advierte que no hay evidencia solida de mejora ni de deficit por cuantizacion.
- Rendimiento bajo en la tarea objetivo: el mejor resultado en pares de movimiento es 7/64 (base NF4), y el adaptador emparejado obtiene 4/64; en escenas de lineas los resultados son 0/32 en varias condiciones.
- Datos exclusivamente sinteticos: los videos son generados proceduralmente con escenas de lineas y bucles; la transferencia a video natural no se ha evaluado.
- Atajos conocidos: las escenas de lineas admiten atajos por los extremos del clip, y los bucles tienen extremos que coinciden exactamente, lo que puede inflar o distorsionar resultados.
- Sesgos conocidos: no documentados.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Limitaciones de contexto o idioma: no documentadas.
- Restricciones de licencia: se aplica la licencia de investigacion de Qwen (qwen-research); el adaptador es una modificacion de los pesos originales y debe acompanarse de la licencia y el aviso upstream. Revisar las condiciones antes de cualquier uso comercial.
- El repositorio muestra 0.0 GB de tamano y 0 descargas, por lo que la disponibilidad efectiva de los pesos del adaptador no esta confirmada.
- No se documentan capacidades de tool calling, agentes ni multilingues para este adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kiriti-Ray/arrow-of-time-vlm
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Repositorio de codigo y generador: https://github.com/Kiriti96-Ray/arrow-of-time-vlm
