# ChiatzenW/TripoSG-Turbo-unofficial

## Resumen

TripoSG-Turbo-unofficial es un conjunto de dos adaptadores LoRA (146 MB cada uno) desarrollados por ChiatzenW que se aplican sobre el modelo base VAST-AI/TripoSG para acelerar la generación de mallas 3D a partir de una imagen (pipeline image-to-3D). El modelo original requiere 100 pasos de red para producir una forma 3D; estos adaptadores destilados reducen el coste a 8 pasos (o incluso 4 en modo preview), manteniendo la forma general pero con menor calidad superficial.

Es un proyecto personal, no oficial ni respaldado por VAST-AI o Tripo, publicado bajo licencia MIT. Su relevancia práctica reside en que permite iterar rápidamente sobre ideas o generar borradores en 0,26-1,2 segundos en una RTX 4090, frente a los 5,7 segundos del modelo original, a costa de una calidad inferior demostrada en pruebas ciegas (el original fue preferido en 30 de 40 pares frente al mejor modo turbo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre el modelo base TripoSG (distilacion few-step) |
| Parametros totales | No disponible (adaptadores de 146 MB cada uno; parametros del modelo base no disponibles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo image-to-3D, no textual) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible (adaptadores LoRA; el repo ocupa 0,3 GB) |

## Arquitectura y entrenamiento

El modelo consiste en dos adaptadores LoRA destilados que se montan sobre TripoSG (VAST-AI/TripoSG), un modelo image-to-3D que genera mallas 3D a partir de una imagen. La destilación reduce el número de pasos de red necesarios para la inferencia: de los 100 pasos del modelo original a 8 pasos (modo por defecto, que además aplica un paso de limpieza que rehace la segunda mitad de la forma en 6 pasos) o 4 pasos (modo preview). El modo por defecto realiza 20 pasos de red en total, el modo fast 8 y el modo preview 4.

El entrenamiento se evaluó sobre 100 imágenes de test con sujetos no vistos en entrenamiento y dos semillas de ruido. No se especifican en la información disponible el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables en un pipeline de generación 3D). La métrica de deriva (distancia Chamfer entre superficies) cuantifica la desviación respecto a la forma de TripoSG a 50 pasos normalizada por la distancia entre dos formas de TripoSG con distinto ruido.

## Capacidades

- Generación de mallas 3D sin color ni texturas a partir de una imagen de un objeto completo.
- Tres modos de inferencia: 8 pasos + limpieza (por defecto, 20 pasos de red), 8 pasos (fast) y 4 pasos (preview).
- Eliminación automática de fondo mediante BiRefNet; las imágenes PNG con transparencia se usan tal cual.
- Control del grid de malla: 256 (1,6 s adicionales) o 512 (10-12 s adicionales).
- Opción `--tidy` para eliminar fragmentos sueltos de la malla.
- Compatible con el pipeline propio de TripoSG usando 8 pasos y `guidance_scale=1.0` (ver `example_stock.py`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Borradores rápidos de assets 3D: generar una primera malla en 0,26-1,2 s para validar silueta y proporciones antes de pasar al modelo original de 100 pasos (5,7 s) para la versión final.
- Exploración de muchas variantes de diseño: el modo preview (4 pasos, 0,26 s) permite probar decenas de ideas por minuto sobre una misma imagen en una RTX 4090.
- Prototipado de assets para videojuegos: el modo 8 pasos + limpieza produce formas aceptables para game assets (2 de 22 preferidos en prueba ciega frente al original), útil en fases tempranas de producción.
- Previsualización interactiva en herramientas de diseño: la latencia subsegundo del modo fast permite integrar la generación en un flujo con retroalimentación casi inmediata.
- Generación de mallas de alta resolución para impresión 3D o render: con `--grid 512 --tidy` se obtiene una malla más fina y sin fragmentos sueltos en 10-12 s adicionales.
- Pipeline de TripoSG existente: el estudiante de 8 pasos funciona con el pipeline oficial del modelo base usando 8 steps y `guidance_scale=1.0`, sin necesidad del código adicional salvo para el paso de limpieza.
- Objetos realistas simples: en la prueba ciega el modo por defecto ganó 5 de 6 pares con objetos realistas (muestra demasiado pequeña para conclusiones firmes).

## Benchmarks y rendimiento

Resultados sobre 100 imágenes de test no vistas en entrenamiento, dos semillas de ruido cada una:

| Modelo | Pasos de red | Deriva (IC 95%) | Variedad | Rotos |
|---|---|---|---|---|
| TripoSG, 100 steps | 200 | 19% (15-23) | - | 0 |
| TripoSG, 48 steps (profesor) | 96 | 15% (12-18) | - | 0 |
| 8-pass + clean-up | 20 | 83% (70-97) | 1,04 | 0 de 200 |
| 8-pass | 8 | 82% (69-96) | 1,04 | 0 de 200 |
| 4-pass | 4 | 92% (78-107) | 0,97 | 0 de 200 |
| TripoSG sin guía | 8 | 166% (132-204) | - | 0 |
| TripoSG sin guía | 4 | 293% (241-353) | - | 0 |
| TripoSG con guía, 8 steps | 16 | 547% (414-726) | - | 0 |
| TripoSG con guía, 4 steps | 8 | 762% (599-971) | - | 1 de 100 |

Rugosidad superficial (24 imágenes de desarrollo, porcentaje de áreas lisas de TripoSG que salen con bultos):

| | Pasos de red | Bultos | Piezas sueltas (mediana) |
|---|---|---|---|
| TripoSG, distinto ruido (mejor posible) | 100 | 15,5% | 1 |
| 8-pass + clean-up | 20 | 18,0% | 2 |
| 8-pass | 8 | 20,0% | 2 |
| TripoSG, 13 steps con guía | 26 | 19,9% | 1,5 |
| 4-pass | 4 | 25,6% | 11 |

Pruebas ciegas (un evaluador, pares sin etiquetar frente a TripoSG a 100 pasos):

| Comparado con TripoSG a 100 pasos | Estudiante preferido |
|---|---|
| 4-pass | 5 de 40 (p < 0,001) |
| 8-pass + clean-up | 10 de 40 (p = 0,002; IC 95% 14-40%) |

## Requisitos de hardware

- VRAM: aproximadamente 6 GB de pico de memoria; se recomienda una GPU NVIDIA con unos 8 GB libres.
- GPU recomendada: RTX 4090 (probado en Linux con CUDA/PyTorch correspondiente); no se especifican otros modelos.
- Cabe en GPU de consumo con al menos 8 GB libres (probado en RTX 4090; no se detallan otras).
- Software: Python 3.11, PyTorch con CUDA, repositorios TripoSG (commit `a2fce33522cebc080247ad35ab811aeeedc19581`) y BiRefNet (commit `ee8863f3d5a45cee9a24359528309b5b8b8ced06`), pesos de TripoSG (revisión `2c1c516d22d58db486a058d98d31bb6177344e06`).
- Latencia de muestreo en RTX 4090: 1,2 s (8-pass + clean-up), 0,5 s (8-pass), 0,26 s (4-pass), 5,7 s (TripoSG 100 pasos).
- Generación de malla: 1,6 s adicionales a grid 256, 10-12 s a grid 512.
- Opciones de despliegue: ejecución local con `generate.py` del repositorio; no se indican vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo 3D).
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Pasos de red | Calidad (deriva) | Licencia | Disponibilidad |
|---|---|---|---|---|
| TripoSG (VAST-AI) | 100 pasos (200 de red) | Deriva 19% a 50 pasos; calidad final superior (preferido en 30 de 40 pares) | No especificada en la informacion | Hugging Face VAST-AI/TripoSG |
| TripoSG-Turbo-unofficial (8-pass + clean-up) | 20 | Deriva 83%, bultos 18,0% | MIT | Hugging Face ChiatzenW/TripoSG-Turbo-unofficial |
| TripoSG-Turbo-unofficial (4-pass) | 4 | Deriva 92%, bultos 25,6%, 11 piezas sueltas | MIT | Hugging Face ChiatzenW/TripoSG-Turbo-unofficial |

No se dispone en la información de comparativas con otros modelos image-to-3D (como Trellis o Hunyuan3D).

## Limitaciones y advertencias

- Calidad inferior al original: TripoSG a 100 pasos fue preferido en 30 de 40 pares ciegos; el modelo turbo es para borradores y exploración, no para calidad final.
- Persisten bultos y hoyos en superficies lisas incluso en el modo por defecto (18,0% frente a 15,5% del original).
- Objetos finos (lazos, varitas, raquetas) son raros en el entrenamiento porque BiRefNet fallaba a menudo con ellos; el modelo puede fallar en esos casos.
- Todas las imágenes de entrenamiento y test fueron generadas (objetos tipo juguete, game assets y realistas); el rendimiento en fotos reales no está validado.
- No produce color ni texturas, solo geometría.
- El modo 4-pass tiene 11 piezas sueltas de mediana: solo para previews muy aproximados.
- El paso de limpieza del modo por defecto se eligió entre 15 variantes sobre las mismas 24 imágenes de desarrollo, por lo que la métrica de 18,0% de bultos está ligeramente sesgada a favor.
- Mantener `use_flash_decoder` desactivado: ese decodificador tiene una licencia restrictiva separada.
- Las pruebas ciegas las realizó una única persona (el propietario del proyecto) con 40 pares por comparación; muestra reducida.
- Proyecto personal no oficial, no respaldado por VAST-AI ni Tripo; sin garantía de mantenimiento (0 descargas, 0 likes en el momento de la ficha).
- Licencia MIT en los adaptadores, pero el uso en producción depende también de las licencias del modelo base TripoSG y de BiRefNet.

## Enlaces

- Hugging Face: https://huggingface.co/ChiatzenW/TripoSG-Turbo-unofficial
- Modelo base: https://huggingface.co/VAST-AI/TripoSG
- Repositorio TripoSG (commit fijado `a2fce33522cebc080247ad35ab811aeeedc19581`): https://github.com/VAST-AI-Research/TripoSG
- BiRefNet (segmentación de fondo): https://huggingface.co/ZhengPeng7/BiRefNet (revisión `ee8863f3d5a45cee9a24359528309b5b8b8ced06`)
- Script de integración con el pipeline de TripoSG: `example_stock.py` dentro del repositorio del modelo
- Ejemplos de salida: `examples.jpg` y `worst_cases.jpg` en el repositorio del modelo
