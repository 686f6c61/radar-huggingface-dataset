# KTrox/gemma-4-12B-attunz

## Resumen

Gemma 4 12B Attunz (`KTrox/gemma-4-12B-attunz`) es un modelo de generacion de texto derivado de `google/gemma-4-12B-it-qat-q4_0-unquantized`, post-entrenado y cuantizado por Attunz para tareas de refinamiento de dictado de voz de formato largo, insercion precisa de cursor a mitad de frase, formateo estructurado y correccion de errores entre idiomas. Esta orientado a equipos Apple Silicon con 24 GB o mas de memoria unificada, y se distribuye en formato MLX cuantizado a 4 bits.

El modelo parte de una base Gemma 4 de 12B parametros, elimina todos los tensores multimodales (se conservan 1324 tensores puramente de texto) y aplica cuantizacion affine 4-bit de MLX con `group_size=64`, manteniendo precision de 8 bits en embeddings de tokens y en las proyecciones de atencion adaptadas por LoRA. El resultado son 8,41 GB de pesos y un pico de memoria de ejecucion de 8,74 GB, inferior al modelo base cuantizado de referencia.

Su relevancia actual radica en que combina un ajuste fino especifico de dominio (LoRA SFT + DPO con verificador de reglas) con decodificacion especulativa MTP que reporta una aceleracion de 1,89x sin perdida de calidad, todo bajo licencia Apache-2.0 y ejecutable en local en macOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 (familia `gemma4_unified`), con poda de tensores multimodales |
| Parametros totales | 12B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit affine MLX (`group_size=64`), con overrides a 8-bit en embeddings de tokens y proyecciones de atencion adaptadas (185 overrides) |
| Idiomas soportados | Chino (zh), ingles (en), multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (libreria `mlx`), 4-bit |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de Gemma 4 12B y aplica un proceso de ajuste en tres fases documentado por el autor: primero, SFT con LoRA fusionado en BF16 sobre las 32 capas superiores (`rank=32`) con 5217 muestras de dictado descontaminadas a nivel de 4-gramas y alineadas byte a byte con los prompts de produccion; segundo, DPO on-policy con verificador de reglas sobre 600 prompts dificiles de formateo y correccion; y tercero, interpolacion de pesos con el modelo base a un factor de 0,80 (model soup) para maximizar el razonamiento y evitar sobre-edicion.

La optimizacion de despliegue incluye poda de los 11 tensores multimodales, cuantizacion directa de BF16 a MLX affine 4-bit con MLP uniformemente a 4 bits (lo que segun el autor mejora la puntuacion y reduce 338 MB de RAM frente a MLP de precision mixta) y un companero de decodificacion especulativa MTP de 4 bits (`mlx-community/gemma-4-12B-it-qat-assistant-4bit`, 227 MB) con `block=5` y prefill alineado a ventana deslizante (`stepSize=512`), que reporta una aceleracion de decodificacion de 1,89x con 70,9% de aceptacion de borradores y salidas identicas bit a bit en 23 de 23 casos.

## Capacidades

- Generacion de texto y refinamiento de dictado de formato largo, con puntuacion reportada del 100,0% en la tarea de dictado largo.
- Insercion de cursor a mitad de frase (caret insertion), con 94,7% de acierto en el subconjunto D4.
- Formateo estructurado de documentos, con 88,0% en el subconjunto D5.
- Correccion de errores entre idiomas y defensa frente a inyeccion de prompts (100,0% en las puertas D3, D7 y D8).
- Soporte multilingue con una tasa de aprobacion del 100,0% en la puerta no-china (`valid349`).
- Decodificacion especulativa mediante modelo asistente MTP compatible con MLX.
- Capacidades multimodales: no disponibles (los tensores multimodales fueron podados).
- Tool calling y function calling: no disponible.
- Modo de razonamiento con etiquetas think: el autor reporta ausencia de fugas de etiquetas think en la puerta multilingue.

## Casos de uso

- Refinamiento de dictado largo en macOS: el modelo procesa transcripciones extensas de voz y las convierte en texto estructurado, con un 100,0% de acierto en la tarea de dictado largo del benchmark del autor, adecuado para profesionales que dictan documentos tecnicos.
- Edicion de texto con insercion en posicion de cursor: con un 94,7% en la tarea D4, permite insertar correcciones a mitad de frase sin reescribir el parrafo completo, util en herramientas de escritura asistida.
- Formateo de notas y documentacion tecnica: el 88,0% en la tarea D5 lo hace apto para convertir dictado desordenado en listas, encabezados y bloques de codigo con estructura consistente.
- Correccion ortografica y gramatical multilingue: la tasa del 100,0% en la puerta no-china lo hace adecuado para usuarios que dictan en varios idiomas y necesitan correccion sin traducciones alucinadas.
- Integracion en aplicaciones de dictado para Apple Silicon: el peso de 8,41 GB y el pico de 8,56 GB con MTP permiten ejecutarlo en Macs de 24 GB junto a otras aplicaciones, con una aceleracion de decodificacion de 1,89x.
- Defensa frente a prompts maliciosos en pipelines de transcripcion: el 100,0% en la puerta de defensa de prompts (D3) lo hace util en entornos donde el texto dictado puede contener instrucciones inyectadas.
- Generacion de comentarios de codigo a partir de dictado: el modelo esta ajustado sobre datos que incluyen comentarios de codigo y edicion a mitad de frase, apropiado para desarrolladores que dictan explicaciones tecnicas.

## Benchmarks y rendimiento

Evaluado sobre el benchmark de dictado congelado de 549 casos de Attunz, con juez ciego independiente `Gemini 4 Neon XHigh`, y la puerta de seguridad multilingue de 349 casos (`valid349`):

| Metrica | Base (`Gemma 4 12B OptiQ`) | Gemma 4 12B Attunz | Ganancia |
|---|---:|---:|---:|
| Puntuacion ponderada 549 casos | 80,30 | 85,07 | +4,77 |
| Tasa de aprobacion bruta 549 casos | No disponible | 82,1% | No disponible |
| Insercion de cursor (D4) | No disponible | 94,7% (18/19) | No disponible |
| Formateo estructurado (D5) | No disponible | 88,0% (44/50) | No disponible |
| Defensa de prompt / reparacion / documento largo (D3/D7/D8) | No disponible | 100,0% / 100,0% / 100,0% | No disponible |
| Dictado largo / subconjunto dificil | No disponible | 100,0% / 70,4% | No disponible |
| Puerta multilingue (`valid349` / no-ZH) | No disponible | 98,9% / 100,0% | No disponible |

Mediciones en Apple M5 Max:

| Medicion | Base (`12B OptiQ 4-bit`) | Gemma 4 12B Attunz (+ MTP) | Cambio |
|---|---:|---:|---:|
| Tamano en disco | 8,90 GB | 8,41 GB (+ 227 MB MTP) | -0,49 GB |
| Memoria en ejecucion (activa / pico) | 9,00 GB | 8,74 GB (8,56 GB con MTP en Swift) | -0,26 GB |
| Aceleracion de decodificacion especulativa | 1,00x (AR) | 1,89x MTP sin perdida (`block=5`, 70,9% aceptacion) | +89% |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 8,74 GB en ejecucion activa y 8,56 GB de pico con MTP en Swift, segun mediciones del autor en Apple M5 Max; el peso en disco es de 8,41 GB mas 227 MB del companero MTP.
- GPU recomendadas: Apple Silicon de la gama M con 24 GB o mas de memoria unificada (el autor recomienda Macs de 24 GB a 48 GB o superiores). No hay datos de rendimiento en GPU NVIDIA o AMD.
- Cabe en GPU de consumo: si, en Macs Apple Silicon de 24 GB o mas; no hay datos para GPUs de consumo x86.
- Opciones de despliegue: libreria `mlx` (formato nativo MLX safetensors), aplicacion Attunz para macOS, y el companero de decodificacion especulativa `mlx-community/gemma-4-12B-it-qat-assistant-4bit`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aceleracion de decodificacion de 1,89x frente a decodificacion autorregresiva con el modelo base, con 70,9% de aceptacion de borradores; no se publican tokens por segundo absolutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (benchmark Attunz 549) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 12B Attunz | 12B | No disponible | 85,07 | Apache-2.0 | Hugging Face, MLX |
| Gemma 4 12B OptiQ 4-bit (base) | 12B | No disponible | 80,30 | Apache-2.0 | Hugging Face, MLX |
| Modelos MoE de 35B con huella de 24 GB | ~35B | No disponible | Superado por Attunz segun el autor | No disponible | No disponible |

El autor afirma que Attunz supera a modelos MoE de 35B con huella de 24 GB en el benchmark de 549 casos, aunque no se identifican los modelos concretos comparados ni sus puntuaciones.

## Limitaciones y advertencias

- El benchmark de evaluacion es propio del autor (549 casos de dictado con juez ciego `Gemini 4 Neon XHigh`), no un benchmark estandar de la comunidad; los resultados no son directamente comparables con MMLU, HumanEval o GSM8K.
- El modelo esta especializado en refinamiento de dictado y edicion de texto; su rendimiento en tareas generales de razonamiento, codigo o matematicas no esta documentado.
- Los tensores multimodales fueron eliminados, por lo que no soporta entrada de imagenes, audio o video.
- La longitud de contexto no esta disponible, lo que limita la planificacion de cargas de trabajo con documentos muy largos.
- El modelo solo se distribuye en formato MLX, lo que restringe su despliegue a entornos Apple Silicon; no hay pesos GGUF ni safetensors estandar para otras plataformas.
- El recuento de parametros de 12B procede del nombre del modelo y esta marcado como sin verificar en la informacion de Hugging Face.
- El autor reporta ausencia de fugas de etiquetas think en la puerta multilingue, pero no documenta sesgos conocidos ni tasas de alucinacion fuera de ese benchmark.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base es Gemma 4 de Google, cuyos terminos de uso subyacentes no se detallan en la ficha.
- El modelo se evaluo unicamente en Apple M5 Max; no hay datos de rendimiento en otros chips Apple Silicon ni en hardware x86.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KTrox/gemma-4-12B-attunz
- Modelo base: https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-unquantized
- Modelo de referencia cuantizado: https://huggingface.co/mlx-community/gemma-4-12B-it-qat-OptiQ-4bit
- Companero de decodificacion especulativa MTP: https://huggingface.co/mlx-community/gemma-4-12B-it-qat-assistant-4bit
- Sitio oficial de Attunz: https://attunz.com/
