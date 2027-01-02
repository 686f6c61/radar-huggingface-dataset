# BoyingLi68/SurfShot-14B

## Resumen

SurfShot-14B es un modelo de generacion de video desarrollado por Boying Li, Cheng Zhang, Meng Wei y Jianfei Cai (Monash University), presentado en el paper arXiv:2612.18434 y publicado en Hugging Face bajo el identificador BoyingLi68/SurfShot-14B. El modelo aborda la tarea de "reshooting" de video: reescenificar un video existente desde un angulo de camara distinto manteniendo la misma escena y momento temporal, con control sobre el movimiento de camara y el zoom.

Tecnicamente, el modelo introduce una tecnica denominada "Surface-Anchored Correspondence Injection" (inyeccion de correspondencias ancladas en superficie), que segun la model card permite conservar la coherencia espacial entre la vista original y el video generado. El sufijo "14B" indica un modelo de aproximadamente 14.000 millones de parametros, aunque la model card disponible no detalla la arquitectura interna, el tipo de backbone ni el mecanismo de inyeccion de correspondencias.

La relevancia actual del modelo radica en su propuesta de edicion de video con control explicito de camara, una capacidad que la mayoria de modelos texto-video no ofrecen de forma nativa. No obstante, el repositorio presenta informacion muy limitada: no figura licencia, idiomas, pipeline ni resultados de benchmarks en la informacion proporcionada, y el modelo cuenta con 0 descargas en el momento de la consulta. El tamano del repositorio es de 29,6 GB, coherente con pesos en precision alta o multiples variantes de 14B parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card no detalla el backbone; la tecnica central es "Surface-Anchored Correspondence Injection") |
| Parametros totales | ~14B (segun la denominacion "14B" del modelo; cifra exacta no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo de 29,6 GB; no se listan variantes GGUF/FP8/AWQ) |
| Idiomas soportados | no disponible (en un modelo video-texto aplicaria a prompts textuales, no especificados) |
| Licencia | no disponible |
| Formato de pesos | no disponible (no se explicita safetensors ni otro formato) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo. La model card solo indica que SurfShot introduce "Surface-Anchored Correspondence Injection", un mecanismo orientado a la tarea de video reshooting: la generacion de una nueva toma del mismo momento y escena con una camara distinta, respetando la geometria de la escena original mediante correspondencias ancladas en superficies. El paper referencia arXiv:2612.18434 como fuente tecnica completa, pero el contenido del paper no esta disponible en la busqueda.

No consta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, la existencia de fases de RLHF/DPO, ni innovaciones adicionales como decodificacion especulativa o atencion lineal. El repositorio pesa 29,6 GB, dato compatible con un checkpoint de ~14B parametros en precision bf16/fp16 (~28 GB) mas ficheros auxiliares, aunque el formato de pesos no se explicita.

## Capacidades

- Generacion y edicion de video con control de movimiento de camara y zoom (capacidad central declarada en la model card: "Reshoot videos with control over camera motion and zoom").
- Video reshooting: reescenificacion de un video existente manteniendo la misma escena y momento temporal desde una nueva camara ("Same moment. New camera").
- Consistencia espacial mediante correspondencias ancladas en superficie entre vista original y vista generada (segun el titulo del metodo).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponibles; el modelo es de video, pero no se detalla si acepta imagen de referencia, texto, profundidad o mapas de superficie como entradas.

## Casos de uso

- Postproduccion de video y VFX: reescenificar planos rodados desde una camara fija o con movimiento limitado, generando una nueva trayectoria de camara sobre la misma escena sin volver a rodar, gracias al control de movimiento y zoom del modelo.
- Prototipado rapido de storyboards y previsualizaciones: a partir de una toma existente se generan variantes de camara (zoom in, orbita, dolly) para evaluar encuadres antes de la produccion.
- Creacion de contenido para redes sociales: tomar un clip existente y producir versiones con encuadre o zoom distintos que mantengan el contenido semantico original.
- Edicion de archivo audiovisual: generar nuevas tomas de material historico o de archivo con encuadres alternativos, aprovechando la conservacion del momento escenico.
- Investigacion en generacion de video condicionada por geometria: usar el modelo como linea base para estudiar transferencia de correspondencias de superficie en modelos video.
- Aumento de datos para vision por computador: sintetizar vistas adicionales de una misma escena a partir de videos existentes para entrenar modelos de reconstruccion o seguimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El repositorio no incluye tablas de metricas cualitativas ni cuantitativas; el paper arXiv:2612.18434 podria contenerlas, pero su contenido no forma parte de la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa por tamano, un modelo de ~14B parametros en bf16/fp16 requiere aproximadamente 28 GB solo para pesos, mas memoria para activaciones y el pipeline de video; en cuantizacion int8 bajaría a ~14 GB y en int4 a ~7-8 GB (estimaciones genericas, no publicadas por el autor).
- GPU recomendadas: no disponibles. Por tamano, encajaria en A100 40/80 GB, H100 y similares para precision completa; en consumer serian necesarias GPU de 24 GB (RTX 3090/4090) con cuantizacion agresiva o descarga de pesos a CPU, siempre segun requisitos no publicados.
- Si cabe en consumer GPU: no disponible; no se indica.
- Opciones de despliegue: no disponibles. No se mencionan vLLM, llama.cpp, Ollama, TGI ni un pipeline especifico de difusion (el repo de 29,6 GB sugiere un checkpoint tipo difusion, pero no se confirma en la informacion).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni resultados que permitan establecer una comparativa de parametros, contexto, rendimiento o licencia frente a alternativas de video reshooting o generacion condicionada por camara.

## Limitaciones y advertencias

- La model card es extremadamente escueta: no publica detalles de arquitectura, entrenamiento, datos ni evaluacion, lo que impide evaluar el modelo con el rigor habitual.
- Licencia no disponible: no se puede confirmar el uso comercial, la redistribucion ni las condiciones de atribucion. Tratarlo como uso incierto en produccion.
- Idiomas y prompts no especificados: no consta que idioma entiende el modelo en caso de usar prompts de texto.
- Riesgo de alucinacion en video generado: sin metricas de fidelidad geometrica publicas, la consistencia entre la toma original y la reescenificada no esta verificada por datos independientes.
- Sesgos conocidos: no disponibles; al no publicarse composicion del dataset, no se conocen sesgos de dominio, demografia ni estilo.
- Requisitos de hardware no documentados: el despliegue requiere validacion propia de memoria y latencia antes de llevarlo a produccion.
- Estadisticas del repositorio minimas (0 descargas, 2 likes): menor validacion comunitaria que otros modelos, lo que aumenta el riesgo de encontrar problemas sin soporte.
- No se indican restricciones de uso derivadas de derechos de imagen o de terceros, un aspecto critico en video reshooting de material ajeno.

## Enlaces

- Hugging Face: https://huggingface.co/BoyingLi68/SurfShot-14B
- Paper (arXiv:2612.18434): https://arxiv.org/abs/2612.18434
- Project Page: https://leeby68.github.io/SurfShot/
- GitHub: https://github.com/LeeBY68/SurfShot
- Pagina del autor Boying Li: https://leeby68.github.io/
- Pagina del autor Cheng Zhang: https://chengzhag.github.io/
- Perfil del autor Meng Wei: https://github.com/Meng-Wei
- Pagina del autor Jianfei Cai: https://jianfei-cai.github.io/
