# Lucasgitguy-co/PenGPT-local-LvW-0.2

## Resumen

PenGPT local LvW 0.2 es un modelo de generacion de escritura manuscrita en forma de trazos de pluma (pen strokes), no de imagenes: recibe texto en neerlandes o ingles y produce secuencias vectoriales que, renderizadas, dan lugar a la escritura de una persona concreta. Lo desarrolla el usuario Lucasgitguy-co como ajuste fino de PenGPT-Local 2.1 sobre seis hojas manuscritas rellenadas por seis personas distintas (una de ellas el propio autor), recogidas en el dataset LvW-Handwriting-2026.

El modelo tiene 2.001.932 parametros (aproximadamente 2M) y es de una escala deliberadamente minima: el autor indica que se ejecuta en local, sin GPU, con numpy, y se distribuye en multiples formatos (npz, safetensors, GGUF, PyTorch, ONNX, OpenVINO y MLX). Su relevancia practica radica en que permite generar caligrafia personalizada reproducible, exportable a SVG o a G-code para plotter de plumillas, completamente offline.

La diferencia frente a la version anterior (LvW 0.1, que solo escribia en la letra del autor) es que esta version soporta seis manos distintas, identificadas como `writer-1` a `writer-6` en orden aleatorio, y que, segun las pruebas del autor, atribuye correctamente la mano en un 64% de los casos frente al 16% del modelo base de 6,1M de parametros con el mismo entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo autoregresivo de trazos de pluma; libreria propia `pengpt`, heredada de PenGPT de Sam Greydanus) |
| Parametros totales | 2.001.932 (~2M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f32 (GGUF `six-f32.gguf`); el autor indica que las copias de 8 bits escribian de forma distinta y no se incluyen |
| Idiomas soportados | neerlandes (nl) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `six.npz` (numpy), `model.safetensors` + `config.json` + `tokenizer.json`, `gguf/six-f32.gguf`, `six.pt` (PyTorch), `onnx/`, `openvino/`, `mlx/` |

## Arquitectura y entrenamiento

El modelo parte de PenGPT-Local 2.1, al que se aplica un ajuste fino supervisado para aprender el estilo de escritura de seis personas a partir de seis hojas manuscritas (315 palabras en total, entre 42 y 61 palabras por mano). El entrenamiento consistio en 1.500 pasos de 48 palabras con tasa de aprendizaje 1e-3 ejecutados en un Apple M4; tres cuartas partes de cada lote eran palabras de las seis hojas y el resto provenian del corpus de entrenamiento original de PenGPT-Local para preservar la capacidad de deletrear correctamente. El script esta publicado en el repositorio LvW-Handwriting (`finetune.py`).

La salida del modelo son movimientos de pluma (trazos vectoriales) que se pueden renderizar en SVG, anadir papel rayado o exportar a G-code para un plotter. El autor verifico la equivalencia numerica de todos los formatos distribuidos: safetensors, npz, GGUF, ONNX, OpenVINO y MLX producen los mismos movimientos de pluma que PyTorch en 30 de 30 textos probados con las seis manos. El ajuste de acentos proviene del modelo base, ya que las hojas manuscritas no incluian acentos.

## Capacidades

- Generacion de texto manuscrito como secuencias de trazos vectoriales, en neerlandes e ingles.
- Seleccion de mano entre seis estilos de escritura (`writer-1` a `writer-6`, en orden aleatorio).
- Variacion estocastica mediante `--seed` y control de la generacion con `--temperature` y `--top_k`.
- Exportacion a SVG y generacion de hojas con pauta (`--page`).
- Exportacion a G-code para plotters con plumilla (`--gcode`).
- Ejecucion completamente offline con numpy como unica dependencia.
- Disponibilidad en siete formatos de pesos con paridad de comportamiento verificada.
- No dispone de tool calling, agentes, vision, audio ni razonamiento multi-paso; no es un modelo de lenguaje conversacional.

## Casos de uso

- Generacion de notas manuscritas personalizadas: el cliente final escribe una frase y obtiene un SVG con la letra de una de las seis personas representadas, con variacion realista en cada pasada gracias al control de semilla.
- Diseno grafico y maquetacion: integracion del SVG generado en Illustrator, Inkscape o en un pipeline web para producir rotulos, dedicatorias o elementos de estilo manuscrito sin escanear papel.
- Documentos para plotter de plumilla: la exportacion directa a G-code permite dibujar la escritura generada con una impresora de plumillas, con pautas y espaciado realistas.
- Pruebas de reconocimiento de escritura (OCR/HTR): el modelo sirve para sintetizar palabras con las que evaluar o entrenar sistemas de lectura manuscrita, aunque el autor aclara que no ha medido este beneficio.
- Generacion de datos de caligrafia a escala: investigadores en vision por computador pueden producir conjuntos controlados de trazos vectoriales con una mano fija y comparar invariantes de estilo.
- Demos educativas de modelos generativos: por su tamano (2M de parametros) y su dependencia de numpy, es apto para explicar en un portatil o una Raspberry como funciona un modelo autoregresivo entrenado sobre trazos, sin GPU.
- Reproduccion de pruebas de atribucion de estilo: el protocolo del autor (comparar la escritura generada con muestras reales de cada persona) puede replicarse para evaluar otros modelos de estilo manuscrito.

## Benchmarks y rendimiento

Las pruebas del autor miden la atribucion de mano (que tan cerca esta la escritura generada de la persona correcta) y la legibilidad segun TrOCR, con 135 intentos por fila y un rango de acierto por azar del 17% al 25%:

| Entrenamiento | Mano correcta | Legible por TrOCR |
|---|---|---|
| PenGPT-Local 2.1, solo estilo | 47% | 72% |
| Receta de este modelo, 500 pasos | 51% | 76% |
| Receta de este modelo, 1.000 pasos | 59% | 77% |
| Receta de este modelo, 1.500 pasos (publicado) | 64% | 72% |
| Modelo PenGPT de 6,1M, 1.500 pasos | 16% | 78% |

Notas del autor: la fila publicada se eligio despues de ver los resultados, y el modelo publicado se reentreno con todas las palabras, por lo que no tiene una medida propia en datos no vistos. Aparte, 368 de 426 palabras con acento (86%) tienen la marca correcta en la posicion correcta. La paridad entre formatos se comprobo en 30 de 30 textos con las seis manos.

## Requisitos de hardware

- VRAM estimada: insignificante; el modelo es de ~2M de parametros y el autor lo ejecuta con numpy, sin GPU.
- GPU recomendadas: no se requiere GPU; el entrenamiento de referencia se hizo en un Apple M4.
- GPU de consumo: cabe en cualquier CPU moderna, Raspberry Pi incluida; no se ha documentado soporte acelerado especifico.
- Despliegue: script `pen.py` con numpy; variantes por backend con `backends.py --runtime onnx|openvino|mlx`; GGUF mediante `pip install gguf` dentro de `pen.py`, y el autor advierte que llama.cpp y Ollama no pueden ejecutarlo.
- Latencia y throughput: no disponibles; el tamano del modelo sugiere tiempos de milisegundos a segundos por frase en CPU, pero no se han publicado medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (mano correcta) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PenGPT local LvW 0.2 | ~2M | no disponible | 64% | Apache 2.0 | Hub, 7 formatos |
| PenGPT local LvW 0.1 | mayor que 2M (no disponible) | no disponible | no disponible; solo escribe en la mano del autor | Apache 2.0 | Hub |
| PenGPT-Local 2.1 (base) | no disponible | no disponible | 47% (solo estilo) | Apache 2.0 | Hub |
| PenGPT 6,1M | 6,1M | no disponible | 16% (1.500 pasos) | Apache 2.0 | Repositorio GitHub |
| PenGPT original de Sam Greydanus | no disponible | no disponible | no disponible | Apache 2.0 | GitHub |

## Limitaciones y advertencias

- Cada mano procede de una sola hoja: las letras, mayusculas y digitos ausentes en esa hoja son una prediccion del modelo.
- Solo aprendio unas 50 palabras por mano, por lo que puede escribir mal algunas palabras o con letras descuidadas; el autor recomienda probar otra semilla.
- Aproximadamente una de cada siete palabras acentuadas presenta la marca ausente o mal colocada; el aro de la a con anillo suele parecer una tilde.
- A veces omite el signo final de la frase, sobre todo el de exclamacion.
- El fichero contiene todavia las 1.900 manos de PenGPT-Local; el autor solo ha verificado las seis nuevas.
- No se ha evaluado si las personas distinguen la escritura generada de la real ni si ayuda a entrenar OCR.
- Uso etico: el autor pide explicitamente que no se utilice para hacer pasar escritura como de otra persona; las hojas originales tienen licencia CC BY 4.0 y el modelo Apache 2.0.
- Riesgo de atribucion erronea: incluso en la fila publicada, solo el 64% de los intentos se acerca a la persona correcta, con un 17%-25% esperable por azar.
- No es un modelo de lenguaje: no generara texto nuevo ni mantendra conversacion, solo escribira el texto que se le pasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/PenGPT-local-LvW-0.2
- Modelo base PenGPT-Local 2.1: https://huggingface.co/Lucasgitguy-co/PenGPT-Local
- Version 0.1: https://huggingface.co/Lucasgitguy-co/PenGPT-local-LvW-0.1
- Dataset de hojas manuscritas: https://huggingface.co/datasets/Lucasgitguy-co/LvW-Handwriting-2026
- Dataset de las seis manos: https://huggingface.co/datasets/Lucasgitguy-co/LvW-Handwriting-Six-Hands
- Repositorio con script de ajuste fino: https://github.com/Gitguy268/LvW-Handwriting
- Repositorio PenGPT-Local: https://github.com/Gitguy268/PenGPT-Local
