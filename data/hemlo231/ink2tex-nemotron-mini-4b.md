# hemlo231/ink2tex-nemotron-mini-4b

## Resumen

Ink2TeX es un adaptador LoRA sobre el modelo de lenguaje nvidia/Nemotron-Mini-4B-Instruct, desarrollado por el usuario hemlo231 para la competicion White Circle Halo (pista `ft-nemotron`). El adaptador ensena a un modelo puramente textual, sin capacidad de vision, a reconstruir expresiones matematicas manuscritas a partir de las coordenadas de los trazos del lapiz. La entrada es una secuencia de puntos x,y sobre una rejilla de 64x64, con barras inclinadas que marcan cada levantamiento del lapiz, y la salida es la expresion en LaTeX.

El modelo base obtiene un 0% en esta tarea, tanto en zero-shot como con seis ejemplos resueltos. Tras un unico entrenamiento SFT con la libreria Halo sobre 36.528 filas, el adaptador alcanza un 96,5% de coincidencia exacta en LaTeX normalizado sobre 600 expresiones de 34 escritores no vistos, y un 89,3% en disposiciones con simbolos sobre 420 filas de 20 escritores no vistos. Es un ejemplo de adaptacion de un LLM de 4B a una modalidad estructurada (trazos como texto) sin vision.

El interes practico reside en la demostracion de que un modelo de 4B con LoRA puede resolver una tarea de transcripcion geometrica cuando la representacion de entrada se serializa de forma adecuada, aunque el alcance esta limitado a expresiones aritmeticas de uno o dos operandos generadas sinteticamente a partir de glifos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Nemotron-Mini-4B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 4B (modelo base); adaptador LoRA r=64, alpha=128 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (entrenamiento con `max_length` 1024) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el base admite las cuantizaciones habituales de Nemotron-Mini-4B) |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Community Model License (adaptador como modelo derivado) |
| Formato de pesos | safetensors (adaptador LoRA PEFT); requiere el base nvidia/Nemotron-Mini-4B-Instruct en revision `791833e92ebddb0bc2c1007f6d2b6764f886a2ae` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Nemotron-Mini-4B-Instruct, un transformer decoder-only de 4B parametros. El LoRA tiene rango 64, alpha 128 y dropout 0,05, y se inserta en las proyecciones q, k, v, o, up y down. El entrenamiento se realizo con Halo 1.3.0 (SFT) sobre el subconjunto `full` del dataset hemlo231/ink2tex-handwritten-arithmetic: 36.528 filas que cubren cada digito elegible de entrenamiento aproximadamente dos veces, mas disposiciones cuyos simbolos son tinta propia de cada escritor.

La configuracion fue: learning rate 1e-4 con scheduler coseno, 69 pasos de warmup, 2 epocas a 32 filas por paso (2.284 pasos), bf16, semilla 42, `max_length` 1024 sin packing y entrenamiento unicamente del turno del asistente. Como la plantilla de chat de Nemotron no cierra turno de asistente, el entrenamiento fija `eos_token: <extra_id_1>`, el token que abre el turno siguiente. El coste fue de 34 minutos en una H100. La innovacion clave es la representacion de entrada: los trazos se serializan como texto (`x,y x,y / x,y ...`) y el modelo aprende a inferir digitos, orden y estructura (superindice, barra de fraccion, operador) a partir de esas coordenadas.

## Capacidades

- Transcripcion de trazos manuscritos a LaTeX: convierte secuencias de coordenadas x,y en expresiones como `23`, `2^{3}`, `\frac{2}{3}`, `2-3`, `2+3`, `2\times 3`.
- Reconocimiento de digitos manuscritos y de simbolos aritmeticos (`+`, `\times`, barras de fraccion, parentesis, `\%`, `<`, `>`, `:`).
- Reconstruccion de disposicion espacial: superindices, fracciones y operadores a partir de la geometria de los puntos.
- Generacion de texto (heredada del base Nemotron-Mini-4B-Instruct).
- Tool calling / function calling: no documentado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado para este adaptador.
- Capacidades multilingues: no disponibles.
- Vision: no. El modelo es puramente textual y procesa los trazos como numeros serializados.
- Modo thinking: no disponible.

## Casos de uso

- Digitalizacion de apuntes matematicos manuscritos: dado un trazo capturado por una tableta o pantalla tactil, serializar los puntos y obtener LaTeX listo para incrustar en documentos o sistemas de edicion de formulas.
- Correccion automatica de ejercicios aritmeticos: transcribir la expresion escrita por el alumno y compararla con la esperada, aprovechando el 96,5% de exactitud en disposiciones de digitos.
- Entrada de formulas en herramientas educativas: convertir trazos en LaTeX para alimentar un editor de ecuaciones o un sistema de evaluacion simbolica.
- Investigacion sobre representaciones no visuales: estudiar como un LLM textual codifica geometria cuando los trazos se serializan como coordenadas, sirviendo de base para experimentos de modalidad alternativa.
- Prototipos de reconocimiento de escritura en competiciones y benchmarks: el adaptador y su pipeline de evaluacion (`python -m ink2tex.evaluate`) permiten reproducir y comparar resultados sobre los conjuntos de test publicados.
- Integracion en demos interactivas: el writeup incluye una demo en la que el usuario dibuja y compara la salida del modelo, util para validar el comportamiento antes de desplegar.
- Filtrado y anotacion de datasets de formulas manuscritas: transcribir automaticamente muestras para preetiquetar corpus antes de una revision humana.

## Benchmarks y rendimiento

Coincidencia exacta en LaTeX normalizado, decodificacion greedy, scorer determinista, sin juez LLM. Checkpoint elegido en validacion; cada fichero de test puntuado una sola vez. Los intervalos remuestrean grupos de filas que comparten tinta.

| Conjunto de test | Base | v1 (primera version) | Este adaptador (v2) |
|---|---:|---:|---:|
| Disposiciones de digitos: 600 filas, 34 escritores no vistos | 0,0% | 90,8% (86,0-95,0) | 96,5% (93,3-98,8) |
| Disposiciones con simbolos: 420 filas, 20 escritores no vistos | no disponible | 7,6% | 89,3% (82,6-95,5) |

En las mismas 600 filas, v2 supera a v1 en 5,7 puntos (bootstrap pareado, IC 95% +2,5 a +9,3). 26 de 34 escritores son perfectos, las seis disposiciones de un grupo son correctas en el 91% de los grupos y 20 de los 21 errores son digitos mal leidos. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el base de 4B en bf16 ocupa aproximadamente 8 GB; con el adaptador LoRA fusionado, el total ronda los 8-9 GB. En cuantizacion de 4 bits, alrededor de 3-4 GB.
- GPU recomendadas: H100 (usada para el entrenamiento), A100, y en general GPU con al menos 8-10 GB de VRAM para bf16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060 Ti, 3070, 4060 Ti, 4070, 4080, 4090) en bf16; en 4 bits cabe en GPU de 4-6 GB.
- Opciones de despliegue: transformers + peft (flujo documentado con `merge_and_unload`), vLLM y TGI para el base una vez fusionado el adaptador; llama.cpp/Ollama requeririan conversion a GGUF del modelo fusionado.
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento completo costo 34 minutos en una H100; la inferencia con `max_new_tokens` 32 y decodificacion greedy es ligera para un 4B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ink2TeX (este adaptador) | 4B + LoRA r=64 | no disponible | Trazos a LaTeX | NVIDIA Community Model License | Hugging Face (adaptador PEFT) |
| nvidia/Nemotron-Mini-4B-Instruct | 4B | no disponible | LLM de texto general | NVIDIA Community Model License | Hugging Face |
| Ink2TeX v1 (branch `v1-pilot`) | 4B + LoRA | no disponible | Trazos a LaTeX | NVIDIA Community Model License | Hugging Face (rama del repo) |

No se dispone de datos de otros modelos comparables de transcripcion de trazos a LaTeX en la informacion proporcionada; la comparacion se limita a las versiones del propio proyecto y al modelo base.

## Limitaciones y advertencias

- Los trazos de digitos y simbolos son escritura real de dos datasets de UCI, pero cada expresion la compone un generador: posiciones, tamanos y operadores dibujados (`+`, `\times`, barras de fraccion) son sinteticos, y cada glifo se escribio de forma aislada. Los tests miden escritores nuevos y cadenas de digitos nuevas dentro de ese generador, no escritura natural.
- Solo admite dos operandos de uno o dos digitos.
- Las disposiciones con simbolos provienen unicamente de escritores de UJI.
- El modelo base no ve imagenes; toda la informacion geometrica debe serializarse como coordenadas, lo que exige un encoder previo (disponible en el repositorio de codigo).
- Riesgo de alucinacion y de digitos mal leidos: 20 de los 21 errores del test de digitos son digitos incorrectos.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Restricciones de licencia: es un modelo derivado de nvidia/Nemotron-Mini-4B-Instruct bajo NVIDIA Community Model License; los pesos no son un modelo original de NVIDIA y NVIDIA no los ha hecho ni respaldado. Revisar los terminos de la licencia antes de uso comercial. Los datos de entrenamiento son CC BY 4.0.
- El adaptador requiere el base en la revision concreta `791833e92ebddb0bc2c1007f6d2b6764f886a2ae`; usar otra revision puede romper la compatibilidad.
- El tokenizer y la plantilla de chat requieren fijar `eos_token: <extra_id_1>` para cerrar correctamente la generacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hemlo231/ink2tex-nemotron-mini-4b
- Modelo base: https://huggingface.co/nvidia/Nemotron-Mini-4B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/hemlo231/ink2tex-handwritten-arithmetic
- Writeup y demo: https://huggingface.co/spaces/hemlo231/ink2tex
- Codigo: https://github.com/XERO47/halo/tree/ink2tex/ink2tex
- Libreria Halo: https://github.com/whitecircle/halo
- Licencia NVIDIA Community Model License: https://huggingface.co/hemlo231/ink2tex-nemotron-mini-4b/blob/main/nvidia-community-model-license-aug2024.pdf
