# 1c99/map-anything-p150

## Resumen

`1c99/map-anything-p150` es un port a hardware Tenstorrent Blackhole p150a del modelo MapAnything de Meta (AirLab), un sistema de reconstruccion 3D a partir de imagenes que estima profundidad metrica, rayos, poses de camara, confianza y mascara usando solo fotografias como entrada. El modelo original corresponde a Keetha et al., arXiv:2509.13414, y este repositorio redistribuye un port con cabezas de profundidad y pose reescritas para evitar las restricciones no comerciales de los ficheros originales.

El port se publica como una validacion tecnica de la ejecucion de MapAnything sobre un acelerador Tenstorrent Blackhole p150a mediante la libreria `ttnn` y `tt-metal`. El autor reporta un "frozen gate" superado para 2 y 4 vistas (18 de 18 filas evaluadas), con precision dentro de los limites fijados frente a una referencia fp32 en CPU. El rendimiento medido es de 230 ms por forward con 2 vistas y 501 ms con 4 vistas, sin incluir carga de modelo ni conversion a nube de puntos.

Es relevante porque demuestra que modelos de reconstruccion 3D basados en transformers pueden ejecutarse en aceleradores no-GPU de Tenstorrent, aunque el repositorio es experimental, no empaquetado y solo validado en un conjunto de datos concreto (TUM RGB-D). No es un modelo listo para produccion: el propio autor indica que no hay forma de un solo comando para ejecutar fotos propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de reconstruccion 3D multi-vista (MapAnything); port a Tenstorrent Blackhole p150a con `ttnn` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada de imagenes a 518 x 392) |
| Tipos de cuantizacion | no disponible (ejecucion en bf16 sobre dispositivo; referencia fp32 en CPU) |
| Idiomas soportados | no disponible (modelo de vision, no de texto) |
| Licencia | Apache-2.0 (pesos de `facebook/map-anything-apache`; cabezas reescritas por el autor) |
| Formato de pesos | safetensors (pesos no re-alojados; se descargan de `facebook/map-anything-apache` en commit `00f9c245`) |

## Arquitectura y entrenamiento

El modelo subyacente es MapAnything, un sistema de reconstruccion 3D que, dada una o varias fotografias, produce profundidad metrica, rayos, poses de camara, mapas de confianza y una mascara, todo a partir de imagenes. El port ejecuta la red en un Tenstorrent Blackhole p150a usando `ttnn` y `tt-metal`, mientras que las ultimas capas de pose, la cabeza de escala y la conversion a puntos 3D se ejecutan en CPU. Las cabezas de profundidad y pose fueron reescritas por el autor a partir de una descripcion, porque los ficheros originales de esas cabezas llevan una licencia CC BY-NC-SA 4.0 no comercial.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO, ya que el modelo es de vision y el repositorio no documenta el entrenamiento. La innovacion tecnica destacable es la portabilidad a hardware Tenstorrent: el autor valida que la ejecucion en dispositivo se mantiene dentro de 1,5 veces la distancia a la referencia fp32 que la ejecucion bf16 en CPU, con un suelo adicional. El gate congela el resultado para 2 y 4 vistas; 8 vistas se imprimen pero no se juzgan.

## Capacidades

- Reconstruccion 3D multi-vista a partir de 2 o 4 fotografias (validado en el gate).
- Estimacion de profundidad metrica.
- Estimacion de rayos por pixel.
- Estimacion de poses de camara.
- Mapas de confianza por prediccion.
- Generacion de mascara de validez.
- Conversion de salidas a nube de puntos 3D (en CPU).
- Entrada exclusivamente de imagenes a 518 x 392.
- No soporta tool calling, agentes, texto ni capacidades multilingues (es un modelo de vision).
- No se ha validado para mas de 8 vistas ni para camaras, escenas exteriores o tamanos de fotograma distintos de TUM RGB-D.

## Casos de uso

- Reconstruccion 3D de escenas de interior a partir de unas pocas fotos: el modelo toma 2 o 4 imagenes y devuelve profundidad metrica, poses y nube de puntos, adecuado para prototipos de captura 3D con un p150a.
- Validacion de hardware Tenstorrent en pipelines de vision: sirve como banco de pruebas para comprobar que un transformer de vision de reconstruccion 3D se ejecuta en Blackhole con precision aceptable frente a CPU.
- Investigacion en reconstruccion multi-vista: el gate y las tablas de precision permiten reproducir comparativas entre ejecucion en dispositivo y referencia bf16/fp32.
- Prototipos de robotica o realidad aumentada en laboratorio: la estimacion de poses y profundidad metrica es util para experimentos de localizacion con 2 o 4 vistas, siempre que se use en el conjunto TUM RGB-D.
- Evaluacion de cuantizacion y precision numerica: el autor documenta limites de tolerancia y pruebas de ruido en pesos, util para estudiar robustez numerica de ports a aceleradores no-GPU.
- Docencia y formacion en compilacion de modelos para hardware especifico: el repositorio incluye comandos de ejecucion, gestion de cache de kernels y medicion de latencia, utiles como ejemplo de port real.

## Benchmarks y rendimiento

Precision frente a referencia fp32 en CPU (limite: 1,5 veces la distancia de la ejecucion bf16 en CPU mas un suelo):

| Vistas | Filas evaluadas | Peor d_device / limite | Escenas (tarjeta / bf16 CPU) |
|---|---|---|---|
| 2 | 4 | 0,317 | 8 / 8 |
| 4 | 4 | 0,344 | 8 / 8 |
| 2 y 4 agrupadas | 10 | 0,412 | 16 / 16 |
| 8 (no juzgadas) | 10 impresas, 0 evaluadas | 0,408 | 8 / 2 |

Rendimiento medido en p150a, tt-metal `18b718f8`, escena de desarrollo, cache de kernels caliente, sin trace:

| Vistas | Por forward | Medianas de 4 bloques de 20 forwards |
|---|---|---|
| 2 | 230 ms | 220-232 ms |
| 4 | 501 ms | 499-504 ms |

El primer forward con 2 vistas y cache de kernels vacia tardo 46,8 s (medido una vez). El tiempo cubre desde los pixeles preprocesados en memoria host hasta las salidas crudas de la red en memoria host; no incluye abrir el dispositivo, construir el modelo, cargar y redimensionar fotos ni convertir salidas a puntos 3D.

## Requisitos de hardware

- Un Tenstorrent Blackhole p150a (requisito del port).
- `tt-metal` en commit `18b718f8`, compilado, con su `python_env`.
- Pillow 12.3.0.
- Pesos `model.safetensors` descargados de `facebook/map-anything-apache` (commit `00f9c245`), con verificacion SHA-256.
- Ocho secuencias de TUM RGB-D descomprimidas en una carpeta (CC BY 4.0).
- VRAM estimada: no disponible (no es GPU; el modelo se ejecuta en el acelerador Tenstorrent).
- GPU recomendadas: no aplica; no se documenta ejecucion en GPU en este repositorio.
- Opciones de despliegue: ejecucion directa con `tt-metal` y `ttnn` mediante `dev/device_run.py`; no hay empaquetado, servidor ni comando unico para fotos propias.
- Latencia: 230 ms por forward con 2 vistas y 501 ms con 4 vistas en p150a, cache caliente.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `1c99/map-anything-p150` | no disponible | imagenes 518 x 392, 2 o 4 vistas validadas | gate PASS en 18 filas; 230-501 ms por forward en p150a | Apache-2.0 (pesos de `facebook/map-anything-apache`; cabezas reescritas) | Hugging Face + GitHub del autor |
| `facebook/map-anything-apache` | no disponible | imagenes multi-vista | no disponible en la informacion proporcionada | Apache-2.0 | Hugging Face |
| Otros modelos de reconstruccion 3D multi-vista | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de reconstruccion 3D en la informacion proporcionada.

## Limitaciones y advertencias

- Solo probado en TUM RGB-D (fotogramas de 640 x 480), un p150a y tt-metal `18b718f8`; otras camaras, escenas exteriores y tamanos de fotograma no estan comprobados.
- 8 vistas no se juzgan; mas de 8 vistas no se han probado.
- Solo imagenes; el gate evalua `forward()`, no el `infer()` de los autores con precision mixta bf16.
- Puntos ciegos documentados: en datos sinteticos, un error de profundidad del 30 % en una vista de una escena de 8 vistas paso todas las filas; las filas por numero de vistas no miran la pose; con un 5 % de ruido en los pesos, `mask_agreement` y `rotation_deg` superaron sus limites por poco (1,1 y 1,3 veces).
- Solo se usaron los pesos Apache-2.0; las cabezas de los autores son CC BY-NC-SA 4.0 y fueron reescritas por un modelo de codigo a partir de una descripcion, lo que deja una duda legal segun el propio autor.
- Uso solo de investigacion; no apto para uso clinico, medicion ni seguridad.
- No oficial: no afiliado ni respaldado por Tenstorrent, Meta, AirLab ni Hugging Face.
- No hay empaquetado ni servidor; no existe un comando unico para ejecutar fotos propias.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/1c99/map-anything-p150
- Repositorio GitHub del port: https://github.com/1c99/map-anything-p150
- Seccion "How the heads were written": https://github.com/1c99/map-anything-p150#how-the-heads-were-written
- Seccion "Run it": https://github.com/1c99/map-anything-p150#run-it
- Seccion "The 18 gated rows": https://github.com/1c99/map-anything-p150#the-18-gated-rows
- Seccion "Licences and credits": https://github.com/1c99/map-anything-p150#licences-and-credits
- Fichero `scenes.py`: https://github.com/1c99/map-anything-p150/blob/main/code/tt_mapanything/scenes.py
- Pesos upstream: https://huggingface.co/facebook/map-anything-apache
- Paper: arXiv:2509.13414 (Keetha et al.)
- TUM RGB-D: cvg.cit.tum.de (CC BY 4.0, Sturm et al., IROS 2012)
