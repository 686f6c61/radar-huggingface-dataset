# appvoid/cortex-95m

## Resumen

cortex-95m es un modelo del mundo (world model) discreto basado en flow matching, desarrollado por appvoid y publicado en Hugging Face. Con solo 95 millones de parametros, se presenta como el primer modelo de ese tamano capaz de simular comportamiento mediante animacion, generando continuaciones a nivel de pixel a partir de una imagen previa (image-to-video) y, de forma experimental, tambien a partir de texto (text-to-video). El dominio objetivo es el pixel art de baja resolucion: 16x16, 32x32 y 64x64.

El modelo se entrena desde cero de forma end-to-end y combina atencion espacial, flow matching categorico, entrenamiento conjunto con texto y condicionamiento de movimiento basado en JEPA. Su relevancia radica en explorar si un modelo de mundo de pixel art puede entrenarse de forma escalable con un presupuesto de parametros muy reducido, sirviendo como punto de partida ("gpt" de primera generacion) para modelos de mundo 2D.

El repositorio ocupa 65,7 GB, lo que sugiere que incluye multiples checkpoints, previsualizaciones y artefactos de entrenamiento, mas alla de los pesos del modelo en si.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo del mundo discreto con flow matching categorico, atencion espacial propia y condicionamiento de movimiento basado en JEPA |
| Parametros totales | 95 millones (95m) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (libreria pytorch); formatos concretos de fichero no disponibles |

## Arquitectura y entrenamiento

cortex-95m es un modelo del mundo discreto entrenado desde cero de forma end-to-end con flow matching categorico. Sus caracteristicas arquitectonicas principales, segun la model card, son la atencion espacial propia (spatial self-attention), el flow categorico (categorical flow), el entrenamiento conjunto con texto (joint text training) y el condicionamiento de movimiento basado en JEPA (jepa-based motion conditioning). Cada una de estas decisiones aborda un problema distinto y, en conjunto, hacen viable el entrenamiento escalable de un modelo del mundo a nivel de pixel.

El modelo se entrena de forma generalista, con enfasis en estetica y fisica, y soporta dos modalidades: image-to-video (prediccion de la siguiente posicion a partir del movimiento observado) y text-to-video experimental. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El repositorio incluye un cuaderno de entrenamiento (`notebook-for-cortex.py`), metricas de entrenamiento (`metrics.jsonl`) y metadatos de checkpoint (`latest.json`).

## Capacidades

- Generacion de video a partir de imagen (image-to-video): predice continuaciones animadas a nivel de pixel desde una imagen previa.
- Generacion de video a partir de texto (text-to-video) de caracter experimental.
- Simulacion de comportamiento fisico en pixel art: rebotes, colisiones en cadena, refraccion de rayos, lluvia sobre tejados, ruedas que ruedan sin deslizar, etc.
- Resoluciones nativas de 16x16, 32x32 y 64x64.
- Condicionamiento de movimiento basado en JEPA.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento (etiquetas think): no disponible.

## Casos de uso

- Prototipado de videojuegos en pixel art: el modelo puede generar animaciones de sprites o fondos a partir de un fotograma inicial, lo que permite explorar variaciones de movimiento sin animar manualmente cada frame.
- Simulacion fisica educativa: los ejemplos de la model card (rueda que rueda sin deslizar, rayo que atraviesa una lamina transparente, colision en cadena) muestran su utilidad para ilustrar conceptos de fisica en resoluciones bajas.
- Generacion de assets para demos y prototipos: con resoluciones de 16x16 a 64x64, encaja en pipelines de generacion de contenido retro o de bajo coste computacional.
- Investigacion en modelos del mundo: sirve como linea base reproducible (cuaderno de entrenamiento y metricas incluidos) para estudiar flow matching categorico y condicionamiento JEPA a escala reducida.
- Evaluacion de tecnicas de entrenamiento conjunto texto-imagen: el modelo permite analizar el efecto de un codificador de texto pequeno en la generacion condicionada por texto.
- Generacion de animaciones de baja resolucion para prototipos de interfaz o narrativa visual: su coste de inferencia reducido (95m de parametros) facilita iterar rapidamente en entornos de desarrollo.

## Benchmarks y rendimiento

La model card incluye metricas propias de evaluacion por resolucion, con semillas fijas y sin seleccion de muestras:

| Resolucion | Motion F1 | Precision de pixel en movimiento | Precision de rollout | Copia del primer fotograma |
|---|---:|---:|---:|---:|
| 16x16 | 0,9967 | 0,9867 | 0,9990 | 0,9618 |
| 32x32 | 0,7845 | 0,8213 | 0,9902 | 0,9372 |
| 64x64 | 0,6105 | 0,7291 | 0,9852 | 0,9460 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con 95 millones de parametros, la huella de pesos en precision completa rondaria los 0,4 GB, pero no se especifica el consumo real ni el de los modulos auxiliares (codificador de texto, etc.).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible de forma explicita; por tamano de parametros es probable que quepa en GPU de consumo, pero no hay confirmacion en la informacion proporcionada.
- Opciones de despliegue: la libreria indicada es PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI. El repositorio incluye un cuaderno de entrenamiento y una seccion de inferencia en la model card (el contenido de esa seccion aparece truncado en la informacion disponible).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de modelos comparables en la informacion proporcionada. cortex-95m se presenta como el primer modelo de su tamano capaz de simular comportamiento mediante animacion a nivel de pixel, por lo que no hay alternativas directas documentadas en la model card.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cortex-95m | 95m | no disponible | Motion F1 0,9967 (16x16), 0,7845 (32x32), 0,6105 (64x64) | no disponible | Hugging Face (appvoid/cortex-95m) |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El principal problema identificado por el autor es el entrenamiento end-to-end con un codificador de texto tan pequeno.
- La generacion text-to-video produce versiones de color "negativas" de las animaciones originales; la causa raiz no se ha identificado, aunque parece relacionada con el tamano del codificador.
- Con este numero de parametros, el rendimiento mas alla de 32x32 parece topar con un limite; se requiere entrenamiento a mayor escala para confirmarlo.
- La licencia no esta disponible, por lo que no se puede confirmar el uso comercial.
- Los idiomas soportados no estan disponibles.
- El modelo esta orientado a pixel art de baja resolucion (hasta 64x64); no se documenta su comportamiento en resoluciones mayores.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni caveats adicionales para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/appvoid/cortex-95m
- Cuaderno de entrenamiento: https://huggingface.co/appvoid/cortex-95m/blob/main/notebook-for-cortex.py
- Metadatos de la galeria: https://huggingface.co/appvoid/cortex-95m/blob/main/previews/step-000224864/gallery.json
- Metricas de entrenamiento: https://huggingface.co/appvoid/cortex-95m/blob/main/metrics.jsonl
- Metadatos de checkpoint: https://huggingface.co/appvoid/cortex-95m/blob/main/latest.json
