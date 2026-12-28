# deep1024/DimReader-CAD-4B

## Resumen

DimReader-CAD-4B es un adaptador LoRA de investigación que convierte dibujos técnicos de mecanizado en programas de CadQuery capaces de construir la pieza representada. Lo desarrolla el usuario deep1024 sobre su modelo base `deep1024/DimReader-4B`, un modelo de visión-lenguaje derivado de la familia Qwen3-VL de aproximadamente 4.000 millones de parámetros. El problema que aborda es la conversión automática de planos de ingeniería (image-to-CAD) a código geométrico ejecutable, una tarea relevante para fabricación, automatización de presupuestos y generación de modelos 3D a partir de documentación existente.

La versión 3, publicada el 24 de diciembre de 2026, reconoce ocho tipos de pieza (bloque fresado, eje torneado, placa ranurada, brida, casquillo, escuadra en L, bloque escalonado y cubo pequeño) y acierta exactamente 235 de 360 dibujos sintéticos nuevos (65%). El modelo es un adaptador PEFT de 0,1 GB que se carga sobre el modelo base y requiere dos vistas de la misma imagen (original y rotada 90 grados) junto con un prompt fijo. No está listo para planos reales: en el único plano real probado (un cubo de polea) falla la colocación de cuatro taladros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model (base Qwen3-VL) con adaptador LoRA (PEFT) |
| Parametros totales | Aproximadamente 4B en el modelo base; el adaptador LoRA ocupa 0,1 GB |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card solo documenta inferencia en fp16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA montado sobre `deep1024/DimReader-4B`, un VLM de la familia Qwen3-VL entrenado para leer planos. El adaptador añade la capacidad de generar código CadQuery a partir de la imagen. La entrada consiste en dos imágenes (el dibujo original y el mismo rotado 90 grados en sentido horario) más un prompt en inglés que fija convenciones de ejes (X/Y/Z para bloques, eje X para ejes y casquillos, eje Z para bridas) y exige que la salida sea únicamente código Python que almacene el sólido en la variable `result`. Las imágenes de entrenamiento tenían 1400 px de ancho.

El entrenamiento se realizó sobre dibujos sintéticos de ocho tipos de pieza, con 360 ejemplos de test nuevos. La evaluación se hizo con decodificación greedy en fp16 y un único intento por dibujo. La model card documenta un experimento de "ocho intentos" mediante una comprobación geométrica sin answer key (que las líneas del código caigan sobre el dibujo): 219 de 320 exactos frente a 202 en un solo intento (p = 0,0076), aunque los bloques escalonados empeoran (17 frente a 20). También se corrigió un sesgo de proyección en primera angulación (first-angle) que afectaba a las versiones 1 y 2.

## Capacidades

- Generación de código CadQuery a partir de imágenes de planos de ingeniería.
- Reconocimiento de ocho tipos de pieza: bloque fresado, eje torneado, placa ranurada, brida, casquillo, escuadra en L, bloque escalonado y cubo pequeño.
- Interpretación de vistas ortográficas con texto lateral (mediante la segunda imagen rotada).
- Conversión de unidades: si el plano está en pulgadas, multiplica por 25,4 (según el prompt fijado).
- Colocación de taladros roscados al diámetro de broca.
- Salida restringida a código Python ejecutable, sin explicaciones.
- No dispone de tool calling, modo thinking, audio ni capacidades de agente.

## Casos de uso

- **Automatización de presupuestos de mecanizado**: el modelo puede convertir planos de clientes en programas CadQuery que generen el sólido, a partir del cual se estiman volumen, peso y coste de material. Es adecuado para piezas de los ocho tipos entrenados con documentación limpia y sintética.
- **Generación de modelos 3D de catálogo**: a partir de planos de piezas estándar (bridas, casquillos, ejes), el modelo produce el código que reconstruye la geometría para un catálogo CAD versionado.
- **Prototipado rápido en investigación de fabricación**: permite evaluar pipelines de image-to-CAD sin anotación manual, usando el código generado como punto de partida corregible por un ingeniero.
- **Asistencia a ingenieros en CadQuery**: el modelo puede servir como borrador inicial de un script CadQuery para una pieza sencilla, que el ingeniero revisa y ajusta.
- **Benchmarking académico de VLM en dominios técnicos**: el conjunto de 360 dibujos sintéticos con puntuación geométrica exacta (tolerancia de 0,01% de volumen) sirve como test reproducible para comparar modelos de drawing-to-CAD.
- **Generación de datos sintéticos de entrenamiento**: el pipeline de evaluación (imagen + código + sólido de referencia) puede reutilizarse para producir pares supervisados que entrenen modelos más grandes.

## Benchmarks y rendimiento

Resultados de la versión 3 sobre 360 dibujos sintéticos nuevos, un intento greedy en fp16:

| Tipo de pieza | Dibujos | Exactos v3 | Detalle v3 | Exactos v2 |
|---|---|---|---|---|
| Bloque fresado | 80 | 43 | 71,4% | 37 |
| Eje torneado | 40 | 34 | 97,6% | 32 |
| Placa ranurada | 40 | 19 | 63,7% | 0 |
| Brida | 40 | 29 | 92,7% | 0 |
| Casquillo | 40 | 29 | 85,6% | 0 |
| Escuadra en L | 40 | 28 | 92,3% | 0 |
| Bloque escalonado | 40 | 20 | 86,6% | 0 |
| Cubo pequeño | 40 | 33 | 91,8% | 0 |
| Total tipos entrenados | 360 | 235 (65%; IC 95%: 60-70) | — | 69 |
| Escuadra en U (no entrenada) | 40 | 0 | 53,7% | 0 |

"Exacto" significa que el material erróneo (de más o de menos) es inferior al 0,01% de la pieza. "Detalle" vale 100% si el sólido es la pieza correcta y 0% si es el stock bruto sin operaciones. La versión 2 solo se entrenó con bloques y ejes, de ahí sus ceros en el resto de tipos; en los planos antiguos para los que se diseñó, acierta 74 de 120 entre bloques y ejes. En un plano real (cubo de polea), la versión 3 construye el disco correctamente pero coloca mal cuatro taladros.

## Requisitos de hardware

- VRAM estimada: aproximadamente 8-10 GB en fp16 para el modelo base de 4B más el adaptador; el adaptador en sí ocupa 0,1 GB.
- GPU recomendadas: RTX 4090, RTX A6000, A100 40/80 GB o H100 para inferencia rápida; una RTX 3090 o 4080 es suficiente en fp16.
- Consumer GPU: sí, cabe en GPUs con 12-24 GB de VRAM; no cabe en GPUs de 8 GB sin cuantización, opción no documentada por el autor.
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText` + `peft.PeftModel.from_pretrained` (la única documentada); vLLM, TGI, llama.cpp u Ollama no están documentados para este adaptador.
- Latencia y throughput: no disponibles. La configuración de referencia usa `max_new_tokens=640` y decodificación greedy.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos de drawing-to-CAD en la información disponible. Las alternativas más cercanas serían otros adaptadores sobre Qwen3-VL de 4B o modelos especializados en image-to-CAD, pero no se dispone de datos de rendimiento de ninguno de ellos en esta ficha. Comparación con su propio modelo base:

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DimReader-CAD-4B | ~4B (LoRA) | No disponible | Drawing-to-CAD | Apache 2.0 | Hugging Face |
| DimReader-4B | ~4B | No disponible | Lectura de planos | Apache 2.0 | Hugging Face |
| Otros modelos drawing-to-CAD | No disponible | No disponible | Drawing-to-CAD | No disponible | No disponible |

La model card indica que `DimReader-4B` obtiene puntuaciones cercanas a cero escribiendo programas CAD, por lo que el adaptador aporta toda la capacidad de generación de código.

## Limitaciones y advertencias

- Sesgo de proyección: la versión 3 corrige el sesgo de primera angulación de las versiones 1 y 2, pero los resultados siguen siendo desiguales (23 de 43 en first-angle frente a 20 de 37 en third-angle para bloques).
- Generalización limitada: solo ocho tipos de pieza; en la escuadra en U no entrenada, 0 aciertos exactos (53,7% de detalle).
- Rendimiento en planos reales: en el único plano real probado (cubo de polea), la versión 3 falla la posición de cuatro taladros. El autor advierte explícitamente de que no está listo para planos reales.
- Riesgo de alucinación: el modelo puede generar código que compila sin errores pero con geometría incorrecta; la propia model card recomienda leer el código antes de ejecutarlo.
- Seguridad: la salida es código Python ejecutable; debe ejecutarse siempre en un sandbox.
- Formatos de imagen y prompt: el modelo espera exactamente el prompt fijado y dos vistas (original y rotada 90 grados horario) con dibujos de 1400 px de ancho; desviaciones pueden degradar el rendimiento.
- Idiomas: solo inglés; no se documenta soporte de castellano ni de otros idiomas.
- Licencia: Apache 2.0 permite uso comercial, pero al ser un adaptador sobre un modelo base, deben revisarse también las condiciones del modelo base y de las dependencias (Qwen3-VL).
- Repositorio pequeño (0,1 GB) y solo 73 descargas en el momento de la consulta: es un modelo de investigación, sin garantías de mantenimiento continuo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/deep1024/DimReader-CAD-4B
- Modelo base: https://huggingface.co/deep1024/DimReader-4B
- Repositorio DimBench-RL: https://github.com/Deepesh1024/DimBench-RL
- Resultados y test de la versión 3: https://github.com/Deepesh1024/DimBench-RL/tree/main/drawing_to_cad/version3
- Pre-registro del benchmark: https://github.com/Deepesh1024/DimBench-RL/blob/main/drawing_to_cad/version3/PREREG.md
- Demo online: https://deep1024-dimbench-rl-demo.hf.space/?tab=3d
- CadQuery: https://github.com/CadQuery/cadquery
