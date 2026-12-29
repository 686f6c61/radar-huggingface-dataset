# MouseWurX/Wicked-Nano5-95B-Mistral-GGUF

## Resumen

Wicked-Nano5-95B-Mistral-GGUF es una cuantización GGUF en formato mixto del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un modelo de arquitectura MoE (mezcla de expertos) de 95.192.439.439 parámetros totales y aproximadamente 7.000 millones de parámetros activos (denominación A7B). Lo publica el usuario MouseWurX aplicando su metodología propia denominada WickTrim, orientada a reducir el error de cuantización respecto al modelo original mediante precisión mixta e imatrix.

El problema que resuelve es permitir ejecutar localmente un modelo de 95B con un presupuesto de VRAM muy inferior al de los pesos completos: el repo publica cinco variantes entre 27,3 GB y 45,9 GB, frente a los aproximadamente 53 GB de la release oficial de Mistral. La página registra 53.345 descargas en seis días desde su creación (23 de diciembre de 2026), lo que indica una adopción rápida en el ecosistema llama.cpp.

Es relevante porque combina tres características poco frecuentes en un mismo paquete: arquitectura MoE de gran escala, cuantizaciones de baja precisión (IQ2_XXS a IQ3_M) con evaluación cuantitativa de fidelidad frente al modelo de referencia, y soporte multimodal (visión) mediante un fichero adicional. La licencia es la Mistral 5 Ecosystem Open Weight License, no una licencia permisiva estándar, y el autor señala explícitamente que no es una publicación oficial de Mistral ni cuenta con su aval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer; detalles internos no disponibles |
| Parametros totales | 95.192.439.439 |
| Parametros activos | No disponible (la denominación A7B sugiere del orden de 7.000 millones) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF mixta con imatrix: IQ2_XXS (27,3 GB y 29,8 GB), IQ2_M (34,0 GB), IQ3_XXS (40,0 GB), IQ3_M (45,9 GB) |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open Weight License (`license: other`) |
| Formato de pesos | GGUF (llama.cpp) |

Datos adicionales del repositorio: tamaño total del repo 273,4 GB; pipeline `text-generation`; etiqueta `endpoints_compatible`; etiquetas `moembc`, `nemochonk`, `wicktrim`, `imatrix`, `mixed-precision`, `conversational`; referencia a 12 preprints en arXiv (identificadores 2611.26157, 2605.00649, 2505.22988, 2210.17323, 2604.18556, 1609.07843, 2407.09141, 2606.19558, 2609.07664, 1804.06334, 2011.09161 y 2411.00640).

## Arquitectura y entrenamiento

El modelo subyacente es una arquitectura MoE de 95.192.439.439 parámetros totales, con una fracción activa por token de aproximadamente 7.000 millones según la nomenclatura A7B del modelo base. MouseWurX no publica detalles sobre número de expertos, top-k de enrutamiento, número de capas, dimensiones de atención ni mecanismos de atención concretos; toda esa información queda como no disponible en la ficha.

El entrenamiento corresponde al modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` publicado por Mistral el 17 de diciembre de 2026. La ficha no aporta datos sobre volumen de tokens, composición del corpus, fases de post-entrenamiento (RLHF, DPO) ni innovaciones de entrenamiento del modelo original.

La aportación técnica de esta publicación es la infraestructura de cuantización WickTrim, descrita en un informe técnico alojado en Hugging Face Spaces y en el repositorio GitHub del mismo nombre, junto con las herramientas Lamplight y Lightsmith. Utiliza mezcla de precisión combinada con una matriz de importancia (imatrix) para asignar precisiones distintas a distintas partes del modelo, incluidos los expertos. El autor reporta métricas de fidelidad medidas como la coincidencia del siguiente token elegido frente al modelo sin cuantizar, y advierte de que las variantes de 27,3 GB y 34,0 GB pueden quedar atrapadas en bucles de repetición. Para el movimiento de expertos a memoria del sistema, el flujo previsto es la opción `--cpu-moe` de llama.cpp.

## Capacidades

- Generación de texto conversacional en formato chat (etiqueta `conversational` y `pipeline_tag: text-generation`).
- Razonamiento y generación de código: el autor evalúa fidelidad de cuantización con corpus de código C y de otros lenguajes, lo que indica uso previsto en tareas de programación.
- Capacidad de visión declarada por el autor en la propia model card ("Capable of Vision"), que requiere un fichero adicional no especificado en la información disponible.
- Soporte de ejecución en llama.cpp, con opción de descarga parcial de expertos a CPU (`--cpu-moe`).
- Compatibilidad con endpoints de inferencia (`endpoints_compatible` en los metadatos).
- Tool calling, function calling, agentes, modo "thinking", audio, multilingüismo explícito y longitud de contexto: no disponibles en la información proporcionada.

## Casos de uso

- Ejecución local de un MoE de 95B en un puesto de trabajo con GPU de 48 GB: con la variante 45,9GB-IQ3_M y `--cpu-moe` para los expertos, solo una fracción del modelo debe residir en VRAM, lo que permite tener un modelo de escala fronteriza en hardware de gama alta de consumo profesional.
- Asistencia de programación en local sin envío de código a terceros: el autor mide fidelidad de cuantización sobre código C y otros lenguajes, por lo que la variante 40,0GB-IQ3_XXS o 45,9GB-IQ3_M resulta adecuada para autocompletado y explicación de código en entornos con requisitos de confidencialidad.
- Prototipado de asistentes conversacionales multi-turno en llama.cpp: el formato GGUF y la etiqueta `conversational` permiten integrar el modelo en un servidor local compatible con la API de llama.cpp y exponerlo a aplicaciones de chat internas.
- Evaluación comparativa de metodologías de cuantización: las métricas de coincidencia de siguiente token frente al modelo completo (84,7 % a 94,1 % en Wikipedia; 89,2 % a 95,2 % en C; 89,6 % a 95,7 % en otros lenguajes) permiten a un equipo de investigación replicar y contrastar el enfoque WickTrim frente a cuantizaciones convencionales.
- Análisis de documentos con entrada de imagen: la capacidad de visión, aunque requiere el fichero adicional, habilita escenarios de extracción de información de capturas, diagramas o documentos escaneados en un pipeline local.
- Despliegue en entornos con presupuesto de memoria ajustado mediante la variante 27,3GB-IQ2_XXS: útil para pruebas de concepto y demos en máquinas con 24-32 GB, asumiendo la pérdida de fidelidad documentada (84,7 % de coincidencia en Wikipedia) y el riesgo de bucles de repetición.
- Servicio de inferencia en infraestructura propia con GPUs de 40-48 GB: las variantes IQ3 mantienen una fidelidad superior al 92 % en las tres categorías medidas, lo que las hace aptas para tareas de producción con validación humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta métricas internas de fidelidad de cuantización, definidas como la frecuencia con la que la primera opción del modelo cuantizado para el siguiente token coincide con la del modelo completo:

| Fichero | Descarga | VRAM que ocupa | Wikipedia | C | Otros lenguajes |
|---|---|---|---|---|---|
| 27.3GB-IQ2_XXS | 27,3 GB | 27,0 GB | 84,7 % | 89,2 % | 89,6 % |
| 29.8GB-IQ2_XXS | 29,8 GB | 29,0 GB | 85,9 % | 89,8 % | 90,3 % |
| 34.0GB-IQ2_M | 34,0 GB | 33,1 GB | 88,7 % | 91,6 % | 92,1 % |
| 40.0GB-IQ3_XXS | 40,0 GB | 39,1 GB | 92,4 % | 94,1 % | 94,3 % |
| 45.9GB-IQ3_M | 45,9 GB | 45,1 GB | 94,1 % | 95,2 % | 95,7 % |

Con expertos descargados a memoria del sistema (`--cpu-moe`), la VRAM necesaria para el fichero se reduce a 2,7 GB en el caso de 27.3GB-IQ2_XXS y a 4,6 GB en el resto de variantes.

## Requisitos de hardware

- VRAM estimada para inferencia, con todos los expertos en GPU: entre 27,0 GB (27.3GB-IQ2_XXS) y 45,1 GB (45.9GB-IQ3_M), según los datos declarados por el autor.
- VRAM con `--cpu-moe`: 2,7 GB para la variante 27.3GB-IQ2_XXS y 4,6 GB para el resto, más el espacio de caché KV y contexto, no cuantificado en la información disponible.
- GPU recomendadas: no disponibles explícitamente. Por presupuesto de VRAM, las variantes IQ3 encajan en GPU de 48 GB (por ejemplo, clase RTX 6000 Ada o A6000 con holgura ajustada) y las IQ2 en GPU de 24-32 GB.
- GPU de consumo: el modelo completo no cabe en una RTX 4090 de 24 GB; las variantes IQ2 de 27,3 GB solo son viables con descarga de expertos a CPU.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), con soporte de `--cpu-moe`; el resto de runtimes (vLLM, TGI, Ollama) no se detallan en la información proporcionada, aunque los GGUF son compatibles habitualmente con Ollama.
- Latencia y throughput estimados: no disponibles. El autor indica que las estimaciones de memoria se calcularon a partir de los ficheros y que no ha medido el rendimiento con todos los expertos en cada configuración.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Fidelidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wicked-Nano5-95B-Mistral-GGUF (este) | 95.192.439.439 | No disponible | 84,7-94,1 % de coincidencia en Wikipedia | Mistral 5 Ecosystem Open Weight | Hugging Face, GGUF de 27,3 a 45,9 GB |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95.192.439.439 | No disponible | Referencia sin cuantizar | Mistral 5 Ecosystem Open Weight | Hugging Face, publicación oficial de Mistral (~53 GB según el autor) |
| Otras cuantizaciones GGUF del mismo modelo base | 95.192.439.439 | No disponible | El autor indica que sus ficheros de más de 50 GB quedan más cerca del original | Según el emisor de cada cuantización | Disponibles, no detalladas |

No se dispone de comparación con modelos de otros fabricantes de tamaño y arquitectura similares en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce divergencia respecto al modelo original; el autor documenta pérdidas de fidelidad de hasta el 15,3 % en coincidencia de siguiente token en Wikipedia para la variante de 27,3 GB.
- Las variantes de 27,3 GB y 34,0 GB pueden quedar atrapadas repitiendo texto, según advierte el autor.
- El modelo no es una publicación oficial de Mistral y no cuenta con su aval; conviene no atribuir al fabricante comportamiento o calidad que no haya validado.
- La licencia Mistral 5 Ecosystem Open Weight License impone restricciones de uso comercial que no se detallan en la información disponible; es obligatorio revisar `LICENSE.md` antes de cualquier despliegue en producción.
- El soporte de visión requiere un fichero adicional que no se identifica ni se detalla en la información disponible.
- No hay datos sobre idiomas soportados, longitud de contexto, sesgos, tasas de alucinación ni resultados de benchmarks estándar (MMLU, HumanEval, GSM8K), por lo que cualquier evaluación de calidad debe realizarse de forma independiente.
- El repositorio ocupa 273,4 GB en total; descargar la totalidad de las variantes puede ser poco práctico, y conviene descargar solo el fichero elegido.
- Las estimaciones de memoria del autor se derivan de los ficheros y no están verificadas con mediciones en todas las configuraciones de expertos.
- El modelo base es una release etiquetada como "Preview", lo que implica que su comportamiento puede no ser estable ni definitivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MouseWurX/Wicked-Nano5-95B-Mistral-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Informe técnico WickTrim: https://huggingface.co/spaces/MouseWurX/WickTrim-paper
- Repositorio WickTrim en GitHub: https://github.com/MouseWurX/WickTrim
- Lamplight: https://github.com/MouseWurX/lamplight
- Lightsmith: https://github.com/MouseWurX/Lightsmith
- Perfil del autor en Hugging Face: https://huggingface.co/MouseWurX
- Vídeo explicativo: https://www.youtube.com/watch?v=_x4YjVZVz5Q
- Informe Lightwell: https://huggingface.co/spaces/MouseWurX/Lightwell-paper
- Anuncio de Mistral del modelo original: https://x.com/MistralAI/status/2133583970558263676
- Historial de subidas del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/commits/main
- Historial de subidas de esta cuantización: https://huggingface.co/MouseWurX/Wicked-NemoChonk-95B-A7B-Mistral-5-Nano-GGUF/commits/main
