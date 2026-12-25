# hitakshiA/milaan-mb-reader-7b-lora

## Resumen

Milaan Reader 7B LoRA (repo `hitakshiA/milaan-mb-reader-7b-lora`) es un adaptador LoRA de rango 32 entrenado sobre el modelo multimodal BharatGen Patram 1.5 7B, desarrollado por la usuaria hitakshiA. Su objetivo es leer paginas de libros de medicion manuscritos, es decir, las tablas rayadas que un ingeniero rellena a mano en una obra de construccion en la India y que sirven para pagar a los contratistas. El adaptador se aplica al modelo de texto, al adaptador existente y a la torre de vision del modelo base.

El repositorio no contiene los pesos base: solo el adaptador LoRA, con un tamano de 1,5 GB. Las versiones r1, r2, r3 y r4 se conservan para seguir la evolucion; la r4 es la recomendada por el autor. El entrenamiento utilizo datos sinteticos generados con digitos NIST SD 19, UCI pen digits, fuentes manuscritas abiertas, 262 paginas impresas de DocLayNet y, a partir de r4, tablas de libros meteorologicos manuscritos de UoS Data Rescue y paginas sinteticas en marathi e hindi.

Es relevante porque aborda un problema de OCR real y poco cubierto: la lectura de tablas manuscritas en contexto de construccion, con un modelo abierto y licencia Apache 2.0, aunque sus resultados muestran un compromiso entre mejorar longitudes y cantidades a costa de empeorar la lectura de numeros de tuberia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 32) sobre modelo base multimodal BharatGen Patram 1.5 7B (texto + torre de vision) |
| Parametros totales | No disponible (adaptador LoRA sobre modelo base de 7B; el repo pesa 1,5 GB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en), hindi (hi), marathi (mr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); los pesos base deben obtenerse de bharatgenai/Patram1.5-7B |

## Arquitectura y entrenamiento

El adaptador se aplica sobre BharatGen Patram 1.5 7B, un modelo multimodal con torre de vision y modelo de texto. El LoRA tiene rango 32 y se entrena simultaneamente sobre el modelo de texto, el adaptador y la torre de vision. No se incluyen los pesos base en el repositorio.

El conjunto de entrenamiento combina datos sinteticos y reales: tablas de libros de medicion ficticias dibujadas con digitos NIST SD 19 (dominio publico), UCI pen digits (CC BY 4.0) y fuentes manuscritas abiertas; 262 paginas impresas de DocLayNet (CDLA-Permissive 1.0) para no degradar la lectura de texto normal; y, desde la version r4, tablas manuscritas de libros meteorologicos de los siglos XIX y XX de UoS Data Rescue (CC BY 4.0), ademas de paginas y articulos sinteticos en marathi e hindi generados con digitos UCI Devanagari (CC BY 4.0) y frases de Common Voice (CC0). No se usaron libros de medicion reales ni paginas de los conjuntos de test de los benchmarks.

Se documentan cuatro ejecuciones incrementales: r1 (primera ejecucion), r2 (paginas mas dificiles, paso 800), r3 (paginas completas sin lineas de fila, 2.600 pasos) y r4 (manuscrito real antiguo, marathi e hindi, 3.000 pasos), siendo r4 la version recomendada. No se indica si hubo RLHF o DPO.

## Capacidades

- Lectura OCR de paginas de libros de medicion manuscritos con tablas rayadas.
- Extraccion de longitudes, cantidades y numeros de tuberia en celdas manuscritas.
- Reconocimiento de texto impreso ordinario (sin degradacion apreciable respecto al base).
- Soporte multilingue en ingles, hindi y marathi, con especial atencion a digitos Devanagari.
- Procesamiento de imagenes de paginas completas, incluidas paginas sin lineas de fila (r3).
- Capacidad de lectura de manuscrito historico (tablas meteorologicas de los siglos XIX y XX, a partir de r4).
- No se documenta soporte de tool calling, agentes ni modo de razonamiento explicito.

## Casos de uso

- Digitalizacion de libros de medicion en obra: el modelo lee las celdas manuscritas de longitudes, cantidades y numeros de tuberia para convertirlas en registros estructurados que alimenten la certificacion de pagos a contratistas.
- Control de pagos a subcontratistas: extraer cantidades y longitudes de las tablas para cuadrar mediciones antes de emitir certificaciones, con verificacion humana de sumas.
- Auditoria de obra publica: procesar lotes de paginas escaneadas de libros de medicion y generar un indice buscable de partidas y numeros de tuberia para revisiones posteriores.
- Archivo de documentacion historica de ingenieria: usar la version r4 para transcribir tablas manuscritas de libros meteorologicos de los siglos XIX y XX en proyectos de recuperacion de datos.
- Digitalizacion de documentacion en hindi y marathi: leer paginas y articulos en estos idiomas, incluidos digitos Devanagari, para proyectos de preservacion documental en India.
- Preprocesado OCR en pipelines de gestion de construccion: integrar el adaptador sobre Patram 1.5 7B como paso previo a la extraccion estructurada de partidas y al calculo de mediciones.
- Lectura de paginas impresas mixtas: al mantener el rendimiento en paginas ordinarias (88,2% de palabras correctas en OHR-Bench), sirve para procesar expedientes que combinan texto impreso y tablas manuscritas.

## Benchmarks y rendimiento

Resultados en celdas manuscritas reales (paginas de test privadas, una obra; no compartidas):

| Version | Longitudes correctas | Cantidades correctas | Numeros de tuberia correctos |
|---|---|---|---|
| Patram 1.5 original | 74,8% | 66,3% | 89,0% |
| r1 | 81,0% | 73,3% | 88,4% |
| r2 | 87,2% | 79,1% | 83,3% |
| r3 | 88,4% | 80,1% | 83,9% |
| r4 | 86,9% | 80,8% | 87,5% |

Paginas ordinarias (199 paginas de OHR-Bench, palabras leidas correctamente): original 88,0%, r3 88,5%, r4 88,2%.

Otros idiomas, palabras leidas correctamente (Sarvam Indic OCR Bench):

| Version | Ingles | Hindi | Marathi |
|---|---|---|---|
| Patram 1.5 original | 95,3% | 75,6% | 74,0% |
| r3 | 95,3% | 72,4% | 70,7% |
| r4 | 95,9% | 74,2% | 73,3% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El adaptador LoRA pesa 1,5 GB y requiere cargar el modelo base de 7B (pesos no incluidos).
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: la libreria indicada es PEFT; no se documentan otros entornos (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Milaan Reader 7B LoRA (r4) | LoRA rango 32 sobre base 7B | No disponible | 86,9% longitudes, 80,8% cantidades, 87,5% numeros de tuberia en celdas manuscritas reales | Apache 2.0 | Hugging Face (adaptador, sin pesos base) |
| BharatGen Patram 1.5 7B (base) | 7B | No disponible | 74,8% longitudes, 66,3% cantidades, 89,0% numeros de tuberia | No disponible en la informacion | Hugging Face |
| Milaan Reader 7B (run 4, fusionado) | 7B fusionado | No disponible | Mismos resultados que r4 | Apache 2.0 | Hugging Face |
| Milaan Reader 7B LoRA (solo LoRA) | LoRA sobre base 7B | No disponible | Mismos resultados que r4 | Apache 2.0 | Hugging Face |

No se han identificado en la informacion proporcionada otros modelos comparables especializados en lectura de libros de medicion manuscritos.

## Limitaciones y advertencias

- Todas las versiones ajustadas leen los numeros de tuberia largos algo peor que el modelo base (87,5% frente a 89,0% en r4).
- Siguen confundiendo algunos 7 con 1.
- Las celdas de test se revisaron durante la eleccion de hiperparametros, por lo que los resultados no constituyen una evaluacion ciega.
- La version r3 pierde capacidad en hindi y marathi; el autor recomienda usar r4.
- No utilizar las lecturas para efectuar pagos sin verificar las sumas o sin revision humana.
- El entrenamiento se realizo con datos sinteticos y no con libros de medicion reales, por lo que la generalizacion a otros formatos de obra es incierta.
- Los pesos base no se incluyen en el repositorio; es necesario descargarlos de bharatgenai/Patram1.5-7B.
- Este adaptador es una version propia de hitakshiA; BharatGen no lo ha creado, revisado ni respaldado.
- La licencia Apache 2.0 se aplica al adaptador; deben revisarse las condiciones del modelo base.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/hitakshiA/milaan-mb-reader-7b-lora
- Milaan Reader 7B (run 4, fusionado): https://huggingface.co/hitakshiA/Milaan-Reader-7B
- Milaan Reader 7B LoRA: https://huggingface.co/hitakshiA/Milaan-Reader-7B-LoRA
- Modelo base BharatGen Patram 1.5 7B: https://huggingface.co/bharatgenai/Patram1.5-7B
