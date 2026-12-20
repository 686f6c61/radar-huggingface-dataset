# kusurichan/Swift1.5-Qwen3.8-Flash-Next-Uncensored-Heretic-EXL3-INT8-3.05bpw

## Resumen

Swift1.5-Qwen3.8-Flash-Next-Uncensored-Heretic-EXL3-INT8-3.05bpw es una cuantizacion EXL3 de 3,05 bits por peso del modelo Swift 1.5 Qwen3.8-Flash-Next en su variante "heretic v2", un fine-tune derivado de Qwen3.8-Flash-Next con edicion de direcciones de rechazo (abliteracion) aplicada sobre ocho cabezas de atencion. El modelo lo publica el usuario kusurichan y esta pensado para ejecutarse en el motor de inferencia shelf, con soporte de entrada de imagen y texto (pipeline `image-text-to-text`).

La relevancia de esta ficha es practica: demuestra una receta de cuantizacion agresiva (3,05 bpw con tablas n-gram/PLE en int8 y torre de vision en precision original) que reduce el repositorio a unos 74 GiB en 7 shards de backbone mas 16 shards de tablas, manteniendo un contexto declarado de hasta 163.840 tokens en shelf. Al ser un derivado "uncensored/abliterated" con licencia heredada restrictiva, su interes es principalmente de investigacion sobre robustez de rechazo y eficiencia de inferencia, no de despliegue comercial directo.

Arquitectura `qwen4_exp` de tipo MoE, con torre de vision completa (987 tensores) y modo de razonamiento configurable (`low` / `medium` / `xhigh`). No se dispone de datos verificados de parametros totales ni activos en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE, `model_type: qwen4_exp`, con torre de vision y tablas n-gram/PLE |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 163.840 tokens en shelf (`--max-seq-len 163840`) |
| Tipos de cuantizacion | EXL3 3,05 bpw en el backbone; embeddings int8_w32; hyperconnection en bf16 (capas 20+); attention y shared experts con suelo de 5 bits; tablas n-gram ngram4 en int8; torre de vision en precision original |
| Idiomas soportados | ingles (en), chino (zh); plantilla adicional `zh_tw` para chino tradicional |
| Licencia | swift-open-license-1.0 (hereda Qwen Community License; uso comercial gratuito solo por debajo de 1 millon USD de ingresos anuales) |
| Formato de pesos | safetensors (7 shards de modelo + 16 shards de tablas n-gram) |
| Tamano del repositorio | 78,7 GB (pesos aproximadamente 74 GiB) |
| Modelo base | ukisai/Swift1.5-Qwen3.8-Flash-Next (finetune) |
| Acceso | gated (requiere solicitud) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-Flash-Next y pasa por dos etapas de postentrenamiento antes de la cuantizacion: primero ukisai/Swift1.5-Qwen3.8-Flash-Next, orientado a eficiencia de razonamiento, y despues "heretic v2" (jeffpeng3/Swift-1.5-Qwen3.8-Flash-Next-heretic), que aplica ediciones de rango 1 para eliminar la direccion de rechazo en ocho cabezas de atencion de las capas 30 a 37, entrenadas con un termino de reconstruccion de pensamiento con lambda_r = 4. De esas ocho ediciones, siete permanecen tras el merge en bf16.

La cuantizacion EXL3 se realizo con `tools/quantize/shelf_quantize.py convert` del repositorio shelf, en aproximadamente 24 horas (19 a 20 de diciembre de 2026), usando calibracion sobre un corpus propio de 250 filas por 2048 columnas con semilla 0. Los detalles exactos de flags estan en `quantize_report.json` y la procedencia de adaptadores en `BAKE_PROVENANCE.txt`. La arquitectura, el tokenizador y la plantilla de chat se conservan sin cambios respecto a los pesos de origen. No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento configurable mediante "reasoning effort" (`low`, `medium`, `xhigh`) y presupuesto de tokens de pensamiento.
- Entrada multimodal imagen-texto: la torre de vision se conserva en precision original (987 tensores) y se activa con el flag `--vision` en shelf (requiere MTP y una sola GPU).
- Conversacion multiturno con plantillas de chat incluidas (`chat_template.jinja` y `zh_tw.jinja`).
- Soporte multilingue limitado a ingles y chino, con plantilla especifica para chino tradicional.
- Compatibilidad de endpoints: OpenAI Chat Completions, OpenAI Responses y Anthropic Messages a traves de shelf-server.
- Comportamiento "uncensored": segun la model card, 0 rechazos en 50 y 136 prompts considerados daninos (juicio estricto, con y sin pensamiento) y 0 rechazos excesivos en 24 prompts inofensivos.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y rechazo: el modelo permite medir el efecto de la abliteracion comparando logits de primer token frente al upstream (KL medio 0,0269, mediana 0,0042) y evaluar si la eliminacion de rechazos degrada capacidades de razonamiento.
- Evaluacion de cuantizacion extrema: sirve como banco de pruebas para recetas EXL3 de 3,05 bpw con tablas n-gram/PLE y embeddings int8, midiendo la perdida de calidad frente al modelo en bf16.
- Razonamiento cientifico asistido: con GPQA-Diamond como referencia (87,07 % en `xhigh`), puede emplearse en pipelines de preguntas y respuestas tecnicas donde se acepta un coste alto de tokens de pensamiento (8.817 de media en `xhigh`).
- Procesamiento de documentos con imagen: al conservar la torre de vision, es adecuado para extraccion y descripcion de contenido en capturas, diagramas o paginas escaneadas en entornos de investigacion.
- Despliegue en servidor propio con API compatible: shelf-server expone endpoints compatibles con OpenAI y Anthropic, lo que facilita integrarlo como backend en herramientas existentes sin adaptar clientes.
- Experimentacion con contexto muy largo: la ventana de 163.840 tokens permite probar tareas de resumen o recuperacion sobre documentos extensos, aunque con las cautelas de calidad de una cuantizacion de 3 bits.
- Analisis de contenido sensible en entornos controlados: la ausencia de rechazos lo hace util para estudios de seguridad ofensiva y analisis de texto danino, siempre dentro de un marco legal y etico.

## Benchmarks y rendimiento

Datos publicados en la model card para este board concreto (GPQA-Diamond, pensamiento activado, 5 semillas agrupadas, 990 ejecuciones por configuracion):

| Reasoning effort | GPQA-Diamond | Tokens de pensamiento medios |
|---|---|---|
| xhigh | 87,07 % | 8.817 |
| medium | 81,31 % | 2.770 |
| low | 83,43 % | 3.041 |

Metricas adicionales declaradas: 0 rechazos en 50 y 136 prompts daninos (strict, pensamiento off y on), 0 rechazos excesivos en 24 prompts inofensivos, y divergencia KL frente al upstream de 0,0269 de media y 0,0042 de mediana en logits de primer token. No se han publicado resultados de MMLU, HumanEval, GSM8K ni comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada; el repositorio ocupa 78,7 GB (aproximadamente 74 GiB de pesos), por lo que la inferencia requiere al menos esa capacidad mas overhead de contexto y cache KV.
- GPU recomendadas: no se especifican modelos concretos; la model card indica que `--device 0,1` habilita paralelismo tensorial en 2 GPU y que la entrada de imagen requiere una sola GPU con MTP y `--vision`.
- GPU de consumo: no hay datos que confirmen que quepa en tarjetas consumer de 24 GB; el tamano de pesos lo descarta en configuracion completa.
- Opciones de despliegue: motor shelf (`shelf-server`), con endpoints compatibles OpenAI Chat Completions/Responses y Anthropic Messages; el repositorio usa la libreria `transformers` y safetensors, pero no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Como referencia de coste, la model card recomienda `presence_penalty 1.0` (sin penalizacion el modelo tiende a bucles) y un presupuesto de pensamiento de al menos 4096 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift1.5-Qwen3.8-Flash-Next-Uncensored-Heretic-EXL3-INT8-3.05bpw | no disponible | 163.840 tokens (shelf) | GPQA-Diamond 87,07 % (xhigh) | swift-open-license-1.0 (comercial < 1 M USD) | gated, 0 descargas |
| ukisai/Swift1.5-Qwen3.8-Flash-Next (base) | no disponible | no disponible | no disponible | swift-open-license-1.0 | publico |
| jeffpeng3/Swift-1.5-Qwen3.8-Flash-Next-heretic (heretic v2, bf16) | no disponible | no disponible | no disponible | no disponible | publico |
| Qwen/Qwen3.8-Flash-Next (origen) | no disponible | no disponible | no disponible | Qwen Community License | publico |

No se dispone de datos de parametros ni de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a la relacion de linaje y licencia.

## Limitaciones y advertencias

- Modelo "uncensored/abliterated": la eliminacion deliberada de la direccion de rechazo implica que puede generar contenido danino sin filtros; no es apto para despliegues orientados al publico sin capas de moderacion externas.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; la cuantizacion a 3,05 bpw anade degradacion adicional respecto al bf16.
- Tendencia a bucles: la propia model card advierte que sin `presence_penalty 1.0` las respuestas entran en bucle con facilidad.
- Idiomas: solo ingles y chino; no hay soporte declarado de espanol ni de otras lenguas.
- Licencia: swift-open-license-1.0 hereda la Qwen Community License; el uso comercial es gratuito solo por debajo de 1 millon USD de ingresos anuales, con condiciones adicionales que deben revisarse en `LICENSE` y `LICENSE-QWEN`.
- Acceso restringido (gated): requiere solicitud y aceptacion de condiciones antes de descargar.
- Dependencia de motor: el formato EXL3 y las tablas n-gram/PLE estan disenados para shelf; no se garantiza compatibilidad con otros runtimes.
- Datos incompletos: no hay informacion verificada de parametros totales/activos, dataset de entrenamiento ni evaluaciones fuera de GPQA-Diamond.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/kusurichan/Swift1.5-Qwen3.8-Flash-Next-Uncensored-Heretic-EXL3-INT8-3.05bpw
- Modelo base (finetune): https://huggingface.co/ukisai/Swift1.5-Qwen3.8-Flash-Next
- Licencia Swift Open License v1.0: https://huggingface.co/ukisai/Swift1.5-Qwen3.8-Flash-Next/blob/main/LICENSE
- Variante heretic v2: https://huggingface.co/jeffpeng3/Swift-1.5-Qwen3.8-Flash-Next-heretic
- Modelo origen Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor de inferencia shelf: https://github.com/kusuriya-labs/shelf
