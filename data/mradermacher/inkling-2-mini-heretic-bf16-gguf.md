# mradermacher/Inkling-2-Mini-Heretic-BF16-GGUF

## Resumen

Inkling-2-Mini-Heretic-BF16-GGUF es una cuantizacion estatica en formato GGUF del modelo darrellbest/Inkling-2-Mini-Heretic-BF16, publicada por mradermacher el 3 de diciembre de 2026. El modelo base es una variante "heretic" (abliterada y sin censura) del modelo Inkling-2-Mini, una arquitectura Mixture-of-Experts (MoE) segun las etiquetas del repositorio, con 26.070.385.152 parametros totales segun los tensores safetensors del modelo base. El repositorio contiene unicamente los pesos cuantizados en GGUF, no el modelo original.

El objetivo de esta publicacion es facilitar el despliegue del modelo en entornos con recursos limitados mediante llama.cpp y herramientas compatibles, ofreciendo un espectro de cuantizaciones que van desde Q2_K (11,0 GB) hasta Q8_0 (27,9 GB), ademas de dos ficheros mmproj (Q8_0 y f16) que actuan como suplemento multimodal. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

La relevancia de esta ficha es practica: permite a desarrolladores e investigadores evaluar rapidamente el tamano, las opciones de cuantizacion y los requisitos de hardware de una variante sin censura de un modelo MoE de aproximadamente 26 000 millones de parametros, antes de descargar los 190,5 GB que ocupa el repositorio completo. No se dispone de informacion publicada sobre la longitud de contexto, la composicion del dataset de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), segun etiqueta del repositorio; detalles de capas y atencion no disponibles |
| Parametros totales | 26.070.385.152 (26,07 B) segun safetensors del modelo base |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16; existen quants imatrix en el repo i1-GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en BF16 |
| Tamano del repositorio | 190,5 GB |
| Libreria declarada | transformers |
| Modelo base | darrellbest/Inkling-2-Mini-Heretic-BF16 |

## Arquitectura y entrenamiento

La etiqueta "moe" del repositorio indica que el modelo base emplea una arquitectura Mixture-of-Experts, aunque no se dispone de informacion sobre el numero de expertos, el numero de parametros activos por token ni el mecanismo de enrutamiento. El sufijo "Heretic" y las etiquetas "abliterated", "uncensored" y "ara" sugieren que el modelo base ha sido modificado mediante tecnicas de abliteracion (abliterated) para eliminar o reducir los rechazos de contenido, probablemente mediante la ablacion de direcciones de activacion asociadas a comportamientos de negativa. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO.

Esta publicacion concreta no reentrena el modelo: mradermacher aplica cuantizacion estatica (convert_type: hf, output_tensor_quantised: 1, quantize_version: 2) sobre los pesos BF16 del modelo base para generar los ficheros GGUF. Ademas de las cuantizaciones estaticas, el autor ofrece una variante con quants imatrix (i1-GGUF) que suele ofrecer mejor calidad por bit en tamanos pequenos. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta "conversational".
- Razonamiento y generacion de codigo: no confirmado explicitamente en la informacion disponible; debe validarse con pruebas propias.
- Soporte multimodal: la presencia de ficheros mmproj (Q8_0 y f16) indica que el modelo base admite entrada de imagenes, aunque la model card no detalla la arquitectura de vision.
- Modo sin censura: las etiquetas "abliterated", "uncensored" y "heretic" indican que el modelo ha sido modificado para reducir rechazos, lo que afecta al comportamiento en prompts sensibles.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Etiquetas think: la model card no las menciona; no confirmado.

## Casos de uso

- Evaluacion de modelos MoE en local: investigadores pueden descargar Q4_K_M (17,6 GB) y ejecutarlo en llama.cpp para medir calidad y latencia de una arquitectura MoE de 26 B sin necesidad de infraestructura de datacenter.
- Investigacion sobre abliteracion y alineacion: el modelo permite estudiar como la eliminacion de direcciones de rechazo afecta a la calidad general, comparando respuestas con la variante original no abliterada.
- Generacion de texto creativo sin filtros: escritores y guionistas pueden usar el modelo para explorar narrativas con tematicas adultas o controversiales que otros modelos rechazarian, asumiendo la responsabilidad legal y etica del contenido.
- Procesamiento de imagenes con mmproj: cargando el fichero mmproj-f16 junto al GGUF principal en llama.cpp, se pueden realizar tareas de descripcion de imagenes o VQA en ingles, util para prototipos de vision por computador.
- Despliegue en estaciones de trabajo con GPU consumer: la cuantizacion Q4_K_S (16,2 GB) cabe en GPUs con 24 GB de VRAM, como la RTX 4090, permitiendo inferencia local sin conexion a la nube para datos sensibles.
- Fine-tuning ligero o adaptacion mediante LoRA sobre el modelo base: aunque esta publicacion es solo GGUF, el modelo base BF16 puede servir como punto de partida para adaptaciones con PEFT en entornos con suficiente VRAM.
- Benchmarking de cuantizaciones: comparar la perplejidad y la calidad de salida entre Q2_K, IQ4_XS y Q8_0 para decidir el equilibrio optimo entre tamano y fidelidad en un pipeline de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (incluye pesos, sin contar KV cache): Q2_K ~11,0 GB; Q3_K_S ~12,7 GB; Q3_K_M ~13,8 GB; Q3_K_L ~14,3 GB; IQ4_XS ~14,9 GB; Q4_K_S ~16,2 GB; Q4_K_M ~17,6 GB; Q5_K_S ~18,7 GB; Q5_K_M ~20,0 GB; Q6_K ~23,6 GB; Q8_0 ~27,9 GB.
- GPU recomendadas: RTX 3090/4090 (24 GB) para Q4_K_M y Q5_K_S; A100 40 GB o H100 para Q6_K y Q8_0 con contexto largo; GPUs con 16 GB (RTX 4080, A4000) solo para Q2_K o Q3_K_S con contexto reducido.
- Cabe en GPU consumer: si, en RTX 3090/4090 para cuantizaciones hasta Q5_K_M; Q6_K y Q8_0 requieren 32 GB o mas (RTX 5090, A6000) o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; los ficheros mmproj requieren llama.cpp con soporte multimodal (llama-mtmd o similar). vLLM y TGI no aceptan GGUF de forma nativa, por lo que para esos motores habria que usar el modelo base BF16.
- Latencia y throughput estimados: no disponibles. Al ser MoE, el throughput dependera del numero de parametros activos, dato no publicado.

## Comparativa con modelos similares

No se dispone de informacion suficiente para comparar con alternativas concretas de la misma categoria (MoE de ~26 B abliterado en GGUF). Se indica "no disponible" para evitar inventar datos.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Inkling-2-Mini-Heretic-BF16-GGUF | 26,07 B (MoE) | no disponible | Apache 2.0 | GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo abliterado y sin censura: puede generar contenido ofensivo, ilegal o danino; no es apto para aplicaciones orientadas al publico sin filtros adicionales.
- Solo ingles declarado: el rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea deficiente.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como todo modelo generativo, puede inventar hechos, especialmente en cuantizaciones agresivas como Q2_K.
- La cuantizacion Q2_K y Q3_K_M degradan la calidad de forma notable segun las notas del propio autor ("lower quality" en Q3_K_M); para produccion se recomienda Q4_K_M o superior.
- Longitud de contexto desconocida: no se puede planificar el uso en tareas de contexto largo sin validacion empirica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado por un modelo sin censura puede infringir normativas locales (por ejemplo, en la UE) y traslada la responsabilidad legal al desplegador.
- El repositorio pesa 190,5 GB por incluir todas las cuantizaciones; la descarga selectiva de un solo fichero es imprescindible para evitar consumo excesivo de almacenamiento.
- No hay garantia de que el modelo base heretic mantenga las capacidades del Inkling-2-Mini original; la abliteracion suele degradar el rendimiento en tareas que requieren matices eticos o de seguridad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Inkling-2-Mini-Heretic-BF16-GGUF
- Modelo base: https://huggingface.co/darrellbest/Inkling-2-Mini-Heretic-BF16
- Quants imatrix: https://huggingface.co/mradermacher/Inkling-2-Mini-Heretic-BF16-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Inkling-2-Mini-Heretic-BF16-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
