# mradermacher/Qwen4-35B-A3B-Uncensored-Aggressive-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Aggressive-GGUF es la coleccion de cuantizaciones GGUF estaticas publicada por mradermacher a partir del modelo hletrd/Qwen4-35B-A3B-Uncensored-Aggressive, una variante de la familia Qwen4 MoE de 35.000 millones de parametros totales con unos 3.000 millones activos por token ("A3B"). El modelo derivado tiene el comportamiento de seguridad/alineamiento reducido deliberadamente (tags abliterated y uncensored) y anade soporte multimodal mediante ficheros mmproj, lo que permite ejecutar tambien entrada de imagen desde el stack GGUF. La publicacion atiende un caso concreto: disponer del modelo en formatos comprimidos (desde Q2_K hasta Q8_0) para ejecutarlo en llama.cpp, Ollama o servidores vLLM sobre hardware consumer y de centro de datos.

El repo originario declara licencia Apache 2.0 y un unico idioma anunciado, el ingles. Los metadatos del Hub indican 56.376.690.560 parametros en los pesos completos (diferente de los 35B del nombre, lo que sugiere un cabezal multimodal de vision adicional o pesos empaquetados de forma distinta). El interes practico ahora es que se trata de un volcado reciente (creado el 24 de diciembre de 2026) con un catalogo completo de quants y un modelo base MoE de activacion dispersa, lo que reduce el coste por token frente a modelos densos de su tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag: qwen4_moe), multimodal con ficheros mmproj |
| Parametros totales | 35B (nombre del modelo); 56.376.690.560 segun metadatos del Hub |
| Parametros activos | 3B (denominacion "A3B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, y complementos multimodales mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | ingles (unico declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion estatica de la conversion HF) |

Detalle de tamano de los ficheros GGUF disponibles:

| Quant | Tamano (GB) | Nota del autor |
|---|---:|---|
| mmproj-Q8_0 | 0,7 | complemento multimodal |
| mmproj-f16 | 1,0 | complemento multimodal |
| Q2_K | 25,7 | |
| Q3_K_S | 27,9 | |
| Q3_K_M | 29,6 | menor calidad |
| Q3_K_L | 31,0 | |
| IQ4_XS | 31,8 | |
| Q4_K_S | 35,3 | rapido, recomendado |
| Q4_K_M | 36,7 | rapido, recomendado |
| Q5_K_S | 40,8 | |
| Q5_K_M | 41,6 | |
| Q6_K | 51,8 | muy buena calidad |
| Q8_0 | 60,4 | rapido, mejor calidad |

## Arquitectura y entrenamiento

La model card identifica el modelo con el tag "qwen4_moe", es decir, un transformer con capas de mezcla de expertos y activacion dispersa: de ~35B parametros totales solo se activan ~3B por token. Los metadatos del Hub (56,37B de parametros en los pesos completos) y la presencia de ficheros mmproj apuntan a un componente multimodal de vision integrado en el paquete, aunque la ficha del repo no detalla como se proyecta esa entrada ni con que arquitectura de codificador visual.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO o tecnicas de decodificacion especulativa. El tag "abliterated" indica una modificacion posterior al entrenamiento para reducir la direccion de rechazo en el espacio de activaciones, y "uncensored/Aggressive" sugiere un ajuste adicional para suprimir respuestas de negativa, pero ni el procedimiento concreto ni los datos empleados estan documentados en la informacion disponible. La cuantizacion es estatica (convert_type: hf, quantize_version: 2, output_tensor_quantised: 1); existe aparte una linea de quants con imatrix en el repo hermano -i1-GGUF.

## Capacidades

- Generacion de texto y razonamiento en ingles.
- Conversacion multi-turno (tag conversational).
- Procesamiento multimodal de imagen a traves de los ficheros mmproj (Q8_0 y f16).
- Comportamiento sin filtros de seguridad: el ajuste abliterated/uncensored reduce las negativas por defecto.
- Compatibilidad con endpoints y servidores (tag endpoints_compatible, tag vllm).
- No se documenta soporte de tool calling, function calling, modo thinking ni capacidades de audio en la informacion disponible.

## Casos de uso

- Investigacion sobre alineamiento y comportamiento sin censura: el modelo permite estudiar como varia el comportamiento tras el proceso de abliteration comparando respuestas frente al modelo base no abliterated.
- Automatizacion de tareas internas de redaccion tecnica en ingles: con ~3B parametros activos el coste por token es bajo y puede desplegarse por API propia sin depender de terceros.
- Analisis de imagenes en flujos de soporte interno: los ficheros mmproj permiten pasar capturas de pantalla o documentacion escaneada al modelo desde llama.cpp.
- Prototipado de agentes de chat en entornos controlados: la ventana de contexto es desconocida, pero el modelo esta marcado como conversacional y admite despliegue via vLLM o endpoints compatibles.
- Generacion de contenido creativo sin filtros editoriales: guiones, ficcion o material de marketing con tematicas que los modelos alineados rechazan, asumiendo la revision humana posterior.
- Evaluacion de hardware y cuantizaciones: el catalogo de 11 quants (25,7 GB a 60,4 GB) sirve para medir el equilibrio calidad/tamano de GGUF en un MoE de activacion dispersa.
- Recuperacion de texto y resumenes en contextos con datos sensibles: despliegue local sobre GPU de un solo nodo con Q4_K_M (~36,7 GB) sin salida de datos a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~26 GB con Q2_K, ~36 GB con Q4_K_M, ~52 GB con Q6_K y ~61 GB con Q8_0, mas 0,7-1,0 GB adicionales si se usa el proyector multimodal.
- Al ser un MoE de ~3B activos, el consumo de memoria viene dado por el total de pesos (35B en el nombre, 56B en metadatos) y no por los parametros activos; el computo por token es, sin embargo, el de un modelo de ~3B.
- GPU adecuadas: una A100 80 GB o H100 para Q8_0 con contexto largo; A100 40 GB, L40S o RTX A6000 para Q4_K_M/Q5_K_M; dos RTX 4090 (24 GB cada una) con tensor split para Q4_K_M.
- En GPU consumer: Q2_K (~25,7 GB) solo entra con reparto entre dos tarjetas de 24 GB; Q4_K_M (~36,7 GB) queda holgado en dos RTX 4090 o en una RTX 6000 Ada de 48 GB. No cabe en una unica tarjeta de 24 GB.
- Opciones de despliegue: llama.cpp y Ollama para GGUF, servidores compatibles con endpoints (LiteLLM o middleware equivalente), vLLM si se dispone del modelo en HF o se soporta el formato GGUF; el repo gemelo -i1-GGUF ofrece quants con imatrix.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; en un MoE de 3B activos se espera una tasa de tokens por segundo mas alta que en un modelo denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---:|---|
| Qwen4-35B-A3B-Uncensored-Aggressive-GGUF (este) | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF, 11 quants + mmproj | Abliterated, multimodal, solo ingles |
| hletrd/Qwen4-35B-A3B-Uncensored-Aggressive | 35B totales / 3B activos | no disponible | Apache 2.0 | Pesos HF (base de este repo) | Version sin cuantizar del mismo modelo |
| mradermacher/Qwen4-35B-A3B-Uncensored-Aggressive-i1-GGUF | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF con imatrix | Mismo modelo, quants ponderados |
| Qwen4-35B-A3B (familia original no abliterated) | 35B totales / 3B activos | no disponible | Apache 2.0 | HF y GGUF | Version con alineamiento estandar |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated y uncensored: no aplica las salvaguardas habituales de rechazo, por lo que puede producir contenido inapropiado, peligroso o ilegal; requiere filtrado y supervision humana en cualquier despliegue abierto.
- Riesgo de alucinacion no evaluado: no hay benchmarks ni datos de evaluacion publicados en esta ficha.
- Contexto desconocido: la longitud de ventana no figura en la model card, asi que no debe asumirse soporte de conversaciones extensas.
- Idioma: solo se declara ingles; no hay evidencia de rendimiento en castellano.
- Licencia Apache 2.0 heredada del modelo base, pero conviene verificar si el modelo base impone restricciones adicionales al uso comercial, especialmente por el componente multimodal.
- La discrepancia entre parametros del nombre (35B) y metadatos (56,37B) obliga a dimensionar el hardware por el valor real, no por el nominal.
- Al ser una cuantizacion estatica, la perdida de calidad es mayor en Q2_K/Q3_K_* que en las variantes IQ del repo -i1-GGUF.
- Repo recien publicado (diciembre de 2026) con 0 likes: poca comunidad que haya validado el comportamiento del modelo.
- No documenta soporte de tool calling ni de agentes; para pipelines con herramientas habra que verificar el formato de chat esperado.

## Enlaces

- Repo GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-Aggressive-GGUF
- Modelo base: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive
- Quants con imatrix: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-Aggressive-i1-GGUF
- Indice de ficheros: https://hf.tst.eu/model#Qwen4-35B-A3B-Uncensored-Aggressive-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuants: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
