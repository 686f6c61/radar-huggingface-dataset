# mradermacher/Qwen4-35B-A3B-Uncensored-v3-BF16-GGUF

## Resumen
`mradermacher/Qwen4-35B-A3B-Uncensored-v3-BF16-GGUF` es una coleccion de cuantizaciones en formato GGUF de un modelo derivado de la familia Qwen4, en concreto la variante MoE `Qwen4-35B-A3B` sometida a un proceso de "abliteration" o "uncensored" por el autor `hletrd`. El modelo base original no lo publica mradermacher, sino que este lo convierte a GGUF y lo cuantiza en multiples precisiones (de Q2_K a Q8_0), facilitando su ejecucion local con `llama.cpp`, `Ollama` y otros runtimes compatibles.

El modelo destaca por combinar una arquitectura de mezcla de expertos (MoE) con un total de aproximadamente 56,38 mil millones de parametros en pesos completos y cerca de 3 mil millones activos por token (segun la nomenclatura "A3B"), lo que le permite ofrecer una capacidad de razonamiento propia de un modelo grande a un coste de inferencia propio de uno pequeño. La variante "abliterated/uncensored" elimina parcialmente las capas y direcciones de rechazo del modelo original, algo que interesa a desarrolladores que necesitan un modelo sin filtros de seguridad integrados para tareas de investigacion, roleplay o generacion creativa sin restricciones.

La relevancia actual reside en su disponibilidad en cuantizaciones de 25 a 60 GB, compatibles con GPUs de consumo de gama alta (RTX 4090, 5090) y con estaciones de trabajo o servidores con multiples GPUs, ademas de incluir archivos `mmproj` que anaden soporte multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), familia Qwen4 (`qwen4_moe`) |
| Parametros totales | 56.376.690.560 (~56,38 B) |
| Parametros activos | Aproximadamente 3 B por token (segun sufijo A3B; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | No disponibles (tag `language: en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones) con archivos mmproj para multimodal |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura Qwen4 MoE, una transformer de mezcla de expertos. Los metadatos del Hub confirman 56.376.690.560 parametros en pesos completos (formato BF16 en el repositorio base), lo que es consistente con un modelo de ~35 B activos y una rama MoE que amplia el total a ~56 B. El sufijo "A3B" indica que se activan alrededor de 3 mil millones de parametros por token durante la inferencia, lo que reduce los requisitos computacionales respecto a un modelo denso de tamanio similar.

El modelo original `hletrd/Qwen4-35B-A3B-Uncensored-v3-BF16` es una derivacion "abliterated/uncensored" del Qwen4 base. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens visto ni si hubo fases de RLHF, DPO u otra optimizacion por preferencias. Se infiere que la abliteration consiste en la eliminacion de direcciones de activacion asociadas al rechazo (refusal), un proceso tipico para producir variantes "sin filtros". No se documenta el metodo concreto.

Los tags incluyen `vllm`, `multimodal` y `qwen4_moe`, lo que indica soporte de despliegue en vLLM y capacidad multimodal (imagen-texto) mediante los archivos `mmproj`.

## Capacidades
- Generacion de texto conversacional (tag `conversational`).
- Razonamiento multi-paso en un modelo MoE de gran capacidad activa efectiva.
- Capacidad multimodal: los archivos `mmproj-Q8_0` y `mmproj-f16` permiten entrada de imagenes junto con texto.
- Variante "uncensored" que reduce los rechazos del modelo base, orientada a produccion de contenido sin restricciones.
- Compatibilidad con endpoints tipo OpenAI (tag `endpoints_compatible`).
- Despliegue en vLLM (tag `vllm`) y en `llama.cpp` gracias al formato GGUF.
- Capacidades multilingues no documentadas (solo se declara `en`).

## Casos de uso
- **Investigacion sobre seguridad y alineacion**: evaluar el efecto de la abliteration comparando este modelo con el Qwen4 base en tareas de rechazo y generacion de contenido sensible.
- **Roleplay y ficcion creativa sin filtros**: el modelo permite generar narrativa de genero oscuro o personajes moralmente ambiguos sin rechazos, util en plataformas de ficcion interactiva.
- **Asistencia en generacion de codigo**: su naturaleza MoE y la cuantizacion Q4_K_M (~36,7 GB) permiten ejecutar un modelo de 56 B en una RTX 4090 24 GB con offload o en una configuracion multi-GPU para tareas de autocompletado y explicacion de codigo.
- **Procesamiento multimodal local**: con `mmproj-Q8_0` y el GGUF adecuado se puede realizar captioning de imagenes y analisis visual en entornos sin conexion a la nube.
- **Despliegue en vLLM para servicio de chatbots internos**: el soporte `vllm` y `endpoints_compatible` permite exponer el modelo como API y atender conversaciones multiusuario.
- **Analisis de documentos y resumenes largos**: un MoE de esta capacidad puede resumir y responder preguntas sobre documentos tecnicos; no obstante, la longitud de contexto no se encuentra documentada.
- **Evaluacion comparativa de cuantizaciones**: el repositorio ofrece 11 niveles de cuantizacion GGUF, permitiendo experimentos sobre el trade-off precisión/VRAM/latencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- **VRAM estimada para inferencia** (solo pesos, sin contexto ni overhead):
  - Q2_K (~25,7 GB): ~28 GB recomendado.
  - Q4_K_S / Q4_K_M (~35,3–36,7 GB): ~38–40 GB recomendado.
  - Q5_K_M (~41,6 GB): ~44 GB recomendado.
  - Q6_K (~51,8 GB): ~55 GB recomendado.
  - Q8_0 (~60,4 GB): ~64 GB recomendado.
  - mmproj multimodal: +0,7 GB (Q8_0) o +1,0 GB (f16).
- **GPU recomendadas**: A100 80 GB (cualquier cuantizacion hasta Q8_0), H100 80 GB, 2×RTX 4090 24 GB (hasta Q4_K_M con split), 1×RTX 6000 Ada 48 GB (hasta Q5_K_M con poco contexto).
- **Consumer GPU**: si, cabe en RTX 4090 24 GB solo con Q2_K (~25,7 GB) recurriendo a offload parcial a CPU/RAM; Q3_K_S (~27,9 GB) tambien requiere offload. Para Q4 en adelante se necesita al menos 40 GB en VRAM (multi-GPU o workstation).
- **Opciones de despliegue**: `llama.cpp`, `LM Studio`, `Ollama`, `text-generation-webui`, `koboldcpp`, `vLLM` (tag del modelo), `transformers` con pesos BF16 del repo base para fines de conversion.
- **Throughput y latencia**: no disponible. Como referencia general de un MoE con ~3 B activos, se espera mayor velocidad que un modelo denso de 56 B equivalente, pero no hay mediciones publicadas en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-v3-BF16-GGUF (este) | ~56,4 B | ~3 B | No disponible | Apache 2.0 | GGUF | Variante abliterated, multilingue no documentado |
| hletrd/Qwen4-35B-A3B-Uncensored-v3-BF16 (base) | ~56,4 B | ~3 B | No disponible | Apache 2.0 | safetensors (BF16) | Repositorio origen, sin cuantizar |
| Qwen4-35B-A3B (original, no abliterated) | ~56,4 B | ~3 B | No disponible | Apache 2.0 | BF16 | Filtros de seguridad activos, no disponible en el repositorio |
| Otros MoE abliterated de la comunidad | No disponible | No disponible | No disponible | Variable | GGUF | Comparacion no confirmada con datos verificables |

## Limitaciones y advertencias
- **Sesgos y contenido**: al tratarse de una variante "uncensored/abliterated", el modelo puede producir contenido sensible, ofensivo o no seguro sin rechazos, lo que traslada toda la responsabilidad al operador.
- **Alucinacion**: no hay benchmarks publicados que cuantifiquen la fiabilidad del modelo tras la abliteration; se espera un riesgo de alucinacion similar al del Qwen4 base, pero no verificado.
- **Idiomas**: solo se declara `en`; el rendimiento en castellano no esta documentado.
- **Contexto**: no se informa de la longitud de contexto, lo que impide planificar aplicaciones que dependan de ventanas largas.
- **Licencia**: Apache 2.0 permite uso comercial, pero las implicaciones del proceso de abliteration sobre la responsabilidad del despliegue no estan cubiertas por la licencia.
- **Estado de calidad**: los archivos Q2_K y Q3_K_M estan marcados por el autor como de menor calidad ("lower quality" en Q3_K_M); conviene preferir Q4_K_M o superiores para produccion.
- **Repositorio grande**: el espacio total del repo es de 413 GB, lo que exige almacenamiento y ancho de banda considerables si se quiere descargar el conjunto completo de cuantizaciones.
- **Soporte multimodal**: los archivos `mmproj` son necesarios pero no se documenta explicitamente la version de `llama.cpp` minima requerida para su uso.

## Enlaces
- Repositorio Hugging Face (este modelo): https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-v3-BF16-GGUF
- Modelo base: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-v3-BF16
- Cuantizaciones imatrix (weighted): https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-v3-BF16-i1-GGUF
- Pagina de resumen y lista de descargas: https://hf.tst.eu/model#Qwen4-35B-A3B-Uncensored-v3-BF16-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Ejemplo de uso de GGUF (README de referencia): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre tipos de cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
