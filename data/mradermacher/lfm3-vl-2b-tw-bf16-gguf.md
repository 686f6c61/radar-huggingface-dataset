# mradermacher/LFM3-VL-2B-TW-BF16-GGUF

## Resumen

LFM3-VL-2B-TW-BF16-GGUF es una coleccion de cuantizaciones estaticas en formato GGUF del modelo justin0711/LFM3-VL-2B-TW-BF16, un modelo vision-lenguaje de la familia LFM3 (Liquid AI) afinado especificamente para chino tradicional (zh-TW, Taiwan) y con capacidades de tool calling. El trabajo de cuantizacion lo firma mradermacher, que genera las versiones Q2_K a f16 junto con los ficheros mmproj necesarios para el procesamiento de imagenes. El modelo original combina un backbone de lenguaje con un adaptador visual y ha sido sometido a un merge de LoRA, segun indican las etiquetas de la model card.

El interes practico de esta publicacion es que permite ejecutar un modelo multimodal de ~1.730 millones de parametros en hardware de consumo mediante llama.cpp y derivados (Ollama, LM Studio, etc.), manteniendo el soporte de vision y de llamadas a herramientas. La ventana de contexto, el numero de tokens de entrenamiento y la composicion del dataset no se detallan en la informacion disponible.

La relevancia actual radica en la combinacion de tres factores poco frecuentes en modelos de este tamano: especializacion en chino tradicional de Taiwan, capacidad vision-lenguaje y soporte declarado de tool calling, todo bajo la licencia LFM 1.0 (lfm1.0), que no es de codigo abierto pleno y debe revisarse antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (familia LFM3, backbone de lenguaje + adaptador visual mmproj); detalles internos no disponibles |
| Parametros totales | 1.728.801.600 (~1,73 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | chino (zh) e ingles (en) segun la model card; el autor lo etiqueta como chino tradicional (zh-TW, Taiwan) |
| Licencia | lfm1.0 (licencia LFM 1.0, "other" en Hugging Face) |
| Formato de pesos | GGUF (safetensors en el modelo base) |
| Tamano del repo | 16,5 GB (incluye todas las cuantizaciones) |
| Libreria declarada | transformers (modelo base); GGUF para llama.cpp |

## Arquitectura y entrenamiento

La informacion disponible no describe en detalle la arquitectura interna del modelo base justin0711/LFM3-VL-2B-TW-BF16. Por las etiquetas y el nombre se deduce que pertenece a la familia LFM3 de Liquid AI, en su variante vision-lenguaje (LFM3-VL) de aproximadamente 2B parametros, y que incorpora un proyector multimodal separado (ficheros mmproj en la distribucion GGUF) que conecta el codificador de imagen con el modelo de lenguaje. El sufijo "BF16" del modelo base indica que los pesos originales estan en bfloat16, y la etiqueta "lora-merged" senala que se aplico un merge de adaptadores LoRA sobre el modelo de partida.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron fases de RLHF, DPO o similar. Tampoco se documentan innovaciones tecnicas concretas (atencion lineal, decodificacion especulativa, modo de razonamiento explicito) mas alla de las capacidades declaradas de vision y tool calling. Las cuantizaciones publicadas por mradermacher son estaticas; el autor indica que las versiones con imatrix no estaban disponibles en el momento de la publicacion.

## Capacidades

- Generacion de texto conversacional en chino tradicional (Taiwan) e ingles.
- Procesamiento de imagenes (vision-lenguaje) mediante el proyector mmproj incluido en el repo.
- Tool calling / function calling, segun las etiquetas del modelo.
- Conversaciones multi-turno (pipeline "conversational").
- Compatibilidad con endpoints (etiqueta endpoints_compatible), lo que facilita su despliegue como servicio.
- No se documentan capacidades de audio, video ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Atencion al cliente en Taiwan: el modelo puede gestionar conversaciones multi-turno en chino tradicional con un tono local adecuado, y su soporte de tool calling permite conectarlo a sistemas de consulta de pedidos o estado de cuenta.
- Analisis de documentos con imagenes: al ser vision-lenguaje, puede extraer informacion de capturas, formularios escaneados o fotos de recibos y responder preguntas sobre ellos en zh-TW o en.
- Asistente de escritorio local: con cuantizaciones Q4_K_M (~1,2 GB) cabe en equipos modestos y puede desplegarse con Ollama o LM Studio para tareas de resumen y respuesta sin conexion.
- Automatizacion de agentes ligeros: el soporte de function calling permite integrarlo en flujos donde el modelo decide que herramienta invocar (busqueda, calculo, APIs internas) con un coste de inferencia bajo.
- Prototipado rapido de productos bilingues zh-TW/en: util para validar experiencias de usuario en ambos idiomas antes de escalar a modelos mayores.
- Educacion y accesibilidad: descripcion de imagenes y respuesta a preguntas visuales en chino tradicional para aplicaciones de apoyo a la lectura o al estudio.
- Procesamiento por lotes en CPU: las versiones Q2_K a Q4_K permiten ejecutar el modelo en servidores sin GPU para tareas de clasificacion o extraccion de informacion a bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead de contexto y proyector visual):
  - Q2_K (~0,9 GB): ~1,5-2 GB.
  - Q4_K_M (~1,2 GB): ~2-2,5 GB.
  - Q8_0 (~1,9 GB): ~3-3,5 GB.
  - f16 (~3,6 GB): ~4,5-5 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090); en el extremo profesional, A100/H100 no aportan ventaja significativa por el tamano reducido del modelo.
- Cabe en GPU de consumo: si, practicamente en todas las GPU dedicadas modernas; tambien puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con la API de OpenAI (etiqueta endpoints_compatible); vLLM y TGI no soportan GGUF de forma nativa sin conversion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano (~1,7B) se espera inferencia interactiva en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LFM3-VL-2B-TW (este) | ~1,73B | no disponible | si | si | lfm1.0 | GGUF en HF |
| Qwen2-VL-2B | ~2B | no disponible en esta ficha | si | si | Apache 2.0 (Qwen) | HF, GGUF comunitarios |
| SmolVLM-2B | ~2B | no disponible en esta ficha | si | parcial | Apache 2.0 | HF, GGUF comunitarios |

La comparativa se limita a la categoria de modelos vision-lenguaje de ~2B; los datos de contexto y rendimiento de los alternativas no se han verificado en la informacion disponible y deben contrastarse en sus model cards oficiales. La diferencia principal de este modelo frente a Qwen2-VL-2B y SmolVLM-2B es la especializacion en chino tradicional de Taiwan y una licencia mas restrictiva (lfm1.0 frente a Apache 2.0).

## Limitaciones y advertencias

- Licencia LFM 1.0: no es una licencia de codigo abierto pleno; es imprescindible revisar los terminos (LICENSE enlazado en la model card) antes de cualquier uso comercial o redistribucion.
- Sesgos: al estar afinado para chino tradicional de Taiwan, puede mostrar sesgos culturales y linguisticos propios de ese contexto; el comportamiento en chino simplificado o en otros idiomas no esta garantizado.
- Riesgo de alucinacion: como todo modelo de ~2B, la precision factua es limitada y puede inventar datos, especialmente en tareas de vision con imagenes ambiguas.
- Contexto: la longitud de contexto no esta documentada, lo que dificulta planificar casos de uso con documentos largos.
- Idiomas: solo se declaran zh y en; el rendimiento en castellano no esta verificado.
- Cuantizaciones estaticas: no hay versiones con imatrix en el momento de la publicacion, por lo que las cuantizaciones de baja calidad (Q2_K, Q3_K_M) pueden degradar notablemente el rendimiento.
- Modelo derivado: los resultados dependen del modelo base justin0711/LFM3-VL-2B-TW-BF16, cuyas limitaciones y procedimiento de entrenamiento no se detallan en la informacion disponible.
- Produccion: al ser un modelo de 2B, no es adecuado para tareas de razonamiento complejo o codigo de alta precision sin validacion humana.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/LFM3-VL-2B-TW-BF16-GGUF
- Modelo base: https://huggingface.co/justin0711/LFM3-VL-2B-TW-BF16
- Pagina de descargas del autor: https://hf.tst.eu/model#LFM3-VL-2B-TW-BF16-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Licencia LFM 1.0: https://huggingface.co/mradermacher/LFM3-VL-2B-TW-BF16-GGUF/blob/main/LICENSE
