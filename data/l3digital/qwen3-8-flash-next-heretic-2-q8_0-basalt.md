# L3Digital/Qwen3.8-Flash-Next-Heretic-2-Q8_0-Basalt

## Resumen

Qwen3.8-Flash-Next-Heretic-2-Q8_0-Basalt es una conversion independiente, realizada por L3Digital, del modelo Qwen3.8-Flash-Next-heretic-2 de trohrbaugh a un unico fichero para el motor de inferencia Basalt. El modelo subyacente es un mixture-of-experts (MoE) de la familia Qwen con 125B parametros totales, 6B parametros activos y 48 capas con 512 expertos por capa, capacitado para leer texto e imagenes y con una ventana de contexto nativa de 262.144 tokens. Esta variante concreta es una edicion «decensored» (etiquetada como heretic y abliterated) que reduce los rechazos del modelo original.

La relevancia de esta publicacion reside en su formato: un unico paquete Basalt de 180,4 GiB (193,7 GB) que incluye el codificador de vision y dos drafters de decodificacion especulativa (DFlash 2 de Inco AI y el MTP propio del modelo), con los expertos enrutados y casi todas las matrices grandes cuantizadas en Q8_0. Requiere una GPU NVIDIA Blackwell y abundante RAM de sistema, ya que no cabe en una tarjeta de 96 GB y parte de los expertos permanece en memoria principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), transformer con 48 capas y 512 expertos por capa |
| Parametros totales | 125B (mas una tabla n-gram de 51B) |
| Parametros activos | 6B |
| Longitud de contexto | 262.144 tokens nativa |
| Tipos de cuantizacion | Q8_0 en expertos enrutados y casi todas las matrices grandes; resto de matrices en el mismo formato que el original; existe variante hermana en MXFP8 |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | qwen-community-1.0 (etiquetada como «other» en el repositorio) |
| Formato de pesos | Basalt pack (un unico fichero, 180,4 GiB / 193,7 GB) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-Flash-Next, un MoE de 125B parametros con 6B activos, 48 capas y 512 expertos por capa, disenado para entrada multimodal de texto e imagen. Incluye una tabla n-gram adicional de 51B parametros. El packaging Basalt incorpora el codificador de vision y dos mecanismos de draft para decodificacion especulativa: el DFlash 2 de Inco AI y el Multi-Token Prediction (MTP) propio del modelo. Basalt 0.12.0 es la primera version que puede ejecutar el drafter DFlash 2, que es el seleccionado por defecto; con `--drafter mtp` se emplea el MTP (entre un 8% y un 9% mas rapido en 24 prompts cortos, segun el autor del paquete).

Esta variante procede del checkpoint heretic-2 de trohrbaugh, una edicion «decensored» del modelo original, que posteriormente ha sido referenciada desde BF16 a Q8_0 por L3Digital. La fidelidad frente a los pesos BF16 del padre se midio con divergencia KL media de 0,0202 (intervalo de confianza del 95%: 0,0184 a 0,0219) y una coincidencia del 95,4% en el token mas probable por posicion. La conversion se valido muestreando pesos frente al checkpoint original.

## Capacidades

- Generacion de texto con modo de razonamiento (thinking) activable y desactivable.
- Entrada de imagenes junto con texto (pipeline image-text-to-text); el video no se ha probado.
- Soporte de tool calling y function calling.
- Capacidades agenticas y razonamiento multi-paso.
- Capacidad multilingue (ingles, chino y otros idiomas).
- Ventana de contexto muy larga: se localizaron tres datos ocultos en prompts de hasta 257.474 tokens.
- Decodificacion especulativa mediante DFlash 2 (Basalt 0.12.0) o el MTP propio del modelo (todas las versiones compatibles).

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 262.144 tokens, lo que permite arrastrar historiales amplios e imagenes adjuntas de capturas o documentos.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD o asistentes de repositorio que requieran leer imagenes de diagramas y ficheros de codigo.
- Analisis documental multimodal: extraccion estructurada de informacion de PDFs e imagenes con razonamiento (thinking) activado para campos donde la precision importa.
- Agentes multi-paso: planificacion y ejecucion de cadenas de herramientas con contexto largo y decodificacion especulativa para reducir latencia.
- Evaluacion cientifica asistida: el paquete registra 91,4% en GPQA Diamond, apto para tareas de razonamiento scientifico de alta precision en modo thinking.
- Asistentes de investigacion con acceso a corpus largos: recuperacion de informacion enterrada en prompts de centenares de miles de tokens (comprobado hasta 257.474).

## Benchmarks y rendimiento

Resultados medidos por el autor del paquete (Basalt 0.10.0, en la variante hermana de comparacion del propio autor; Q8_0 y MXFP8 en la tabla del model card):

| Benchmark | Resultado Q8_0 | Resultado MXFP8 |
|---|---|---|
| GPQA Diamond (198 preguntas, una pasada) | 181/198 (91,4%) | 180/198 |
| GSM8K (primeras 200) | 194/200 (97,0%) | 194/200 |
| HumanEval (164) | 159/164 (97,0%) | 161/164 |
| Tool calling (ToolEval bench, media de 3 ejecuciones de 100) | 92,0 | 91,0 |
| Rechazos de 100 (juez 1 / juez 2) | 58 / 59 | 58 / 61 |
| Divergencia KL media frente a BF16 | 0,0202 | 0,0257 |
| Coincidencia de token mas probable | 95,4% | 94,6% |

Velocidad de escritura en Basalt 0.12.0 con DFlash 2, tras 0 y 131.072 tokens: 254 y 239 tokens/s en Q8_0; con MTP: 259 y 218 tokens/s. En MXFP8: 271 y 208 tokens/s (DFlash 2) y 256 y 209 tokens/s (MTP).

## Requisitos de hardware

- GPU obligatoria NVIDIA Blackwell; el modelo no cabe en una tarjeta de 96 GB y parte de los expertos debe quedar en RAM de sistema.
- Memoria medida en RTX PRO 6000 Blackwell (96 GB) con 125 GiB de RAM, Basalt 0.12.0, 262.144 tokens de contexto y una sola peticion simultanea: 96.498 MiB de VRAM en pico, 54,7 GiB de pesos en RAM y 57.600 MiB de RAM aun disponibles tras la carga.
- Basalt ocupa toda la GPU disponible, por lo que esa medicion no es un minimo; tarjetas menores y menos RAM no han sido probadas.
- Opciones de despliegue: exclusivamente el motor Basalt; requiere 0.12.0 o superior (0.10.0 solo funciona con `--drafter mtp`), y el motor llama.cpp, vLLM, Ollama o TGI no se mencionan como compatibles con este pack.
- Rendimiento: 254 tokens/s con DFlash 2 tras 0 tokens de contexto; 239 tokens/s tras 131.072 tokens (configuracion indicada arriba).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Heretic-2-Q8_0-Basalt (este) | 125B MoE (6B activos) + tabla n-gram de 51B | 262.144 | KL 0,0202; 95,4% token coincidente; GPQA D 91,4%; GSM8K 97,0%; HumanEval 97,0%; tool calling 92,0 | qwen-community-1.0 | Paquete unico Basalt de 180,4 GiB |
| Qwen3.8-Flash-Next-Heretic-2-MXFP8-DQ8-Basalt (variante hermana) | 125B MoE (6B activos) + tabla n-gram de 51B | 262.144 | KL 0,0257; 94,6% token; 91,0 tool calling; 58,1 GiB de pesos en RAM | qwen-community-1.0 | Paquete Basalt de 176,9 GiB |
| Qwen3.8-Flash-Next-Basalt (jesdga) | 125B MoE (6B activos) | 262.144 | no disponible (modelo sin edicion «heretic») | no disponible | Multiples tamanos desde 65,6 GiB |

## Limitaciones y advertencias

- El proceso de «decensoring» (heretic / abliterated) reduce los rechazos pero no los elimina: 58 de 100 en la prueba del autor con thinking activado, 59 segun un segundo juez. Un modelo «uncensored» etiquetado no garantiza ausencia de rechazos.
- Algunas pruebas planificadas para el paquete no se han completado: la coincidencia de siguiente token frente al checkpoint no se ha ejecutado, y algunas pruebas superaron los limites fijados por el autor.
- Requisitos de hardware muy restrictivos: GPU Blackwell y RAM de sistema para los expertos que no caben en la tarjeta; sin datos de comportamiento en tarjetas menores.
- Solo compatible con Basalt; en versiones anteriores a 0.12.0 hay que pasar `--drafter mtp` o `--spec 0` para evitar el error `dflash2: meta.dflash2 lacks a setting`.
- El video no ha sido probado; las capacidades multimodales se limitan a imagen y texto en las pruebas realizadas.
- Licencia qwen-community-1.0 (etiquetada como «other»): es necesario revisar sus condiciones antes de uso comercial, ya que no es una licencia permisiva estandar.
- La tabla n-gram de 51B parametros anade peso y complejidad al despliegue.
- Riesgo de alucinacion inherente a modelos generativos de este tamano; el autor no reporta una evaluacion especifica de tasas de alucinacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/L3Digital/Qwen3.8-Flash-Next-Heretic-2-Q8_0-Basalt
- Modelo base (heretic-2): https://huggingface.co/trohrbaugh/Qwen3.8-Flash-Next-heretic-2
- Variante hermana MXFP8: https://huggingface.co/L3Digital/Qwen3.8-Flash-Next-Heretic-2-MXFP8-DQ8-Basalt
- Modelo original sin editar (Basalt, jesdga): https://huggingface.co/jesdga/Qwen3.8-Flash-Next-Basalt
- Motor Basalt (repositorio): https://github.com/jesdga95/basalt
- Release Basalt 0.12.0: https://github.com/jesdga95/basalt/releases/tag/v0.12.0
- Coleccion de packs Basalt de L3Digital: https://huggingface.co/collections/L3Digital/l3digital-basalt-model-packs-6b26c418c84a04a63bc61e29
