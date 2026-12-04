# domenicor046/reader-v4

## Resumen

Reader V4 es un modelo de visión por computador especializado en la detección de tinta sobre volúmenes de superficie (surface volumes) de papiros carbonizados de Herculano, en el contexto del Vesuvius Challenge. Lo desarrolla Domenico Russo y se distribuye con licencia MIT. No es un modelo de lenguaje: es un checkpoint de inferencia orientado a segmentación de trazos de tinta a partir de tomografías de rayos X de rollos de papiro, cuyo objetivo es recuperar texto griego legible sin abrir físicamente el rollo.

La innovación principal es el entrenamiento desde cero con aprendizaje positivo-no etiquetado (positive-unlabeled, PU), apoyado en la herramienta ScribblePU del mismo autor. Frente a Reader V3, que emplea máscaras de tinta gruesas, V4 se supervisa con etiquetas de línea central de 3 píxeles de grosor y deja el resto del rollo como no etiquetado en lugar de forzarlo a fondo. El resultado son trazos de anchura de pluma, letras que se separan limpiamente y huecos y contadores (interiores de O, Δ, Θ, C, Ξ) que permanecen abiertos en vez de rellenarse.

El modelo mantiene la misma velocidad de inferencia 1x que Reader V3 y un rendimiento de detección estadísticamente indistinguible en las cinco ventanas de rollos no vistos evaluadas, por lo que se plantea como un reemplazo directo del checkpoint anterior sin cambios en el pipeline. El repositorio ocupa 0,1 GB y el checkpoint se distribuye en formato `.pth` (PyTorch).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint de segmentación de imágenes sobre volúmenes de superficie; se infiere una red convolucional o U-Net, pero no se especifica) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | no disponible (checkpoint `bf16`/`.pth`; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (orientado a griego antiguo sobre papiro; no es un modelo lingüístico) |
| Licencia | MIT |
| Formato de pesos | `.pth` (PyTorch), checkpoint `reader-v4.pth` con sha256 `d3bf96b910916d0a9653aaaf11d6033cbc17b3db32c0130a56084917fab8fecb` |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de la red. El modelo se entrena con el trainer `koine_machines` del equipo del Vesuvius Challenge y se infiere con su pipeline `koine_machines.inference.infer`, que procesa volúmenes de superficie renderizados en formato Zarr y produce imágenes TIFF de 8 bits (blanco = tinta) para las dos caras de lectura. El entrenamiento se realizó desde cero durante 70 000 pasos a 256 px y 20 000 pasos a 384 px en `bf16`, seguido de dos pasadas cortas de pulido: una para eliminar artefactos de teselado a velocidad 1x estándar y otra que añade un término BCE de máscara completa para reforzar trazos tenues sin fusionar letras.

La clave técnica es la construcción de etiquetas: a partir del corpus de entrenamiento de Reader V3 se redujo cada máscara de tinta a su línea central medial de 3 píxeles y se trató todo lo demás como no etiquetado. La función de pérdida es la `BrierNNPULoss` (No-Ascent Brier-nnPU) de ScribblePU, que permite supervisar trazos finos sin enseñar halos gruesos. Según el autor, las etiquetas de línea central fina colapsaban con pérdidas estándar, y el enfoque PU es lo que hace viable esta supervisión.

## Capacidades

- Detección de tinta sobre volúmenes de superficie de papiros carbonizados, generando imágenes de las dos caras de lectura.
- Producción de trazos a anchura de pluma con separación limpia entre letras contiguas.
- Preservación de huecos y contadores abiertos (O, Δ, Θ, C, Ξ) sin relleno sólido.
- Inferencia a velocidad 1x, comparable a Reader V3, sin pipelines multi-pasada más lentos.
- Ejecución con el mismo comando de inferencia que Reader V3 (`koine_machines.inference.infer`), con parámetros `--overlap 0.5 --blend-mode hann --direction both`.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento: es un modelo puramente visual de segmentación.

## Casos de uso

- Lectura de papiros de Herculano no abiertos: el modelo se aplica sobre el volumen de superficie renderizado de un rollo para producir una imagen TIFF con los trazos de tinta, permitiendo a los papirólogos identificar letras sin manipular físicamente el rollo.
- Reemplazo directo de Reader V3 en pipelines existentes: al ser un cambio de checkpoint en el comando `koine_machines`, los equipos que ya procesan rollos con V3 pueden migrar sin reinstalar dependencias ni reescribir scripts.
- Reconstrucción de líneas de texto en segmentos concretos: el autor muestra lecturas sobre PHerc. 0306B (rollo nunca visto), PHerc. 0139 w047 (segmento retenido) y PHerc. 0343, lo que indica su uso para verificar lecturas de líneas específicas en rollos en estudio.
- Investigación en aprendizaje positivo-no etiquetado: al ser el primer lector de tinta entrenado con PU, sirve como referencia reproducible para experimentos con supervisión débil en imágenes médicas o de patrimonio, donde las anotaciones finas son costosas.
- Generación de figuras comparativas para publicación: los scripts `read_showcase.py` y `make_cards.py` permiten reproducir las comparaciones V3/V4 sobre los mismos volúmenes y ventanas de visualización.
- Docencia y divulgación sobre el Vesuvius Challenge: el modelo y sus scripts permiten demostrar el flujo completo desde tomografía hasta imagen legible con un único checkpoint y comandos documentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos en la información disponible. La model card indica que el rendimiento de detección es "estadísticamente indistinguible de V3 en las cinco ventanas de rollos retenidos", pero no aporta métricas numéricas (precisión, recall, IoU ni F1) ni tablas comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El checkpoint ocupa 0,1 GB en el repositorio, lo que sugiere un modelo pequeño que probablemente cabe en GPUs de consumo, pero no se documenta la VRAM necesaria.
- GPU recomendadas: no disponible. El pipeline `koine_machines` se ejecuta en `bf16`, lo que requiere GPU compatible con bfloat16.
- ¿Cabe en GPU de consumo? No confirmado; por el tamaño del checkpoint es plausible, pero no hay datos oficiales.
- Opciones de despliegue: exclusivamente el pipeline `koine_machines` del repositorio villa (`pip install -e ink-detection`; en Windows añadir `--no-compile`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: se afirma velocidad 1x idéntica a Reader V3, sin cifras absolutas de tiempo por volumen.

## Comparativa con modelos similares

| Modelo | Tipo | Etiquetas de entrenamiento | Velocidad relativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Reader V4 | Lector de tinta (PU) | Línea central de 3 px, resto no etiquetado | 1x | MIT | Hugging Face + GitHub |
| Reader V3 | Lector de tinta | Máscaras de tinta gruesas | 1x | no disponible en la información | GitHub |
| Pipelines multi-pasada | Lectores de tinta | no disponible | 3x–10x más lentos | no disponible | no disponible |

La comparación se limita a lo que menciona la model card; no se dispone de parámetros, contexto ni métricas numéricas de los modelos alternativos.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no admite prompts; cualquier expectativa de uso conversacional es incorrecta.
- El rendimiento se ha validado solo en ventanas de rollos del Vesuvius Challenge; no hay evidencia de generalización a otros dominios de imagen.
- La evaluación se apoya en comparaciones cualitativas y en la afirmación de paridad estadística con V3, sin métricas publicadas que la respalden de forma verificable.
- La arquitectura y el número de parámetros no se documentan, lo que dificulta estimar requisitos de hardware y reproducibilidad.
- El resultado depende del renderizado del volumen de superficie y del preprocesado del pipeline `koine_machines`; un volumen mal renderizado degradará la lectura.
- La visualización requiere ajuste manual del estiramiento de contraste (percentiles 60-75 a 99), lo que introduce subjetividad en la interpretación.
- Riesgo de artefactos de teselado y de trazos tenues perdidos, mitigado parcialmente por las pasadas de pulido, pero no eliminado.
- Licencia MIT permite uso comercial y modificación, pero el modelo se apoya en el corpus de entrenamiento de Reader V3 y en ScribblePU, cuyas condiciones deben verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/domenicor046/reader-v4
- GitHub del modelo: https://github.com/DomRusso2/reader-v4
- Reader V3: https://github.com/DomRusso2/reader-v3
- ScribblePU: https://github.com/DomRusso2/scribble-pu
- Repositorio villa (pipeline `koine_machines`): https://github.com/ScrollPrize/villa
- Figura principal: https://raw.githubusercontent.com/DomRusso2/reader-v4/main/figures/hero.jpg
- Comparativa PHerc. 0306B: https://raw.githubusercontent.com/DomRusso2/reader-v4/main/figures/card_0306B_winners.jpg
- Comparativa PHerc. 0139 w047: https://raw.githubusercontent.com/DomRusso2/reader-v4/main/figures/card_0139_w047.jpg
- Comparativa PHerc. 0343: https://raw.githubusercontent.com/DomRusso2/reader-v4/main/figures/card_0343_nieuwlaar.jpg
