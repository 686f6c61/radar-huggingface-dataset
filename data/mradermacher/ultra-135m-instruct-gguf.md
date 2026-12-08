# mradermacher/Ultra-135M-Instruct-GGUF

## Resumen

Ultra-135M-Instruct-GGUF es la version cuantizada en formato GGUF del modelo Ultra-135M-Instruct, desarrollado originalmente por ultra-labs y convertido a GGUF por mradermacher. Se trata de un modelo de lenguaje de tipo transformer con 134.515.008 parametros totales (aproximadamente 135 millones), disenado para tareas conversacionales en ingles. Su reducido tamano lo posiciona en la categoria de modelos ultraligeros, pensados para despliegue en entornos con recursos muy limitados.

La relevancia de esta publicacion radica en que facilita el uso del modelo base mediante el ecosistema llama.cpp y derivados, ofreciendo un abanico de cuantizaciones que van desde Q2_K (0,2 GB) hasta f16 (0,4 GB). Esto permite ejecutar el modelo en CPU, en dispositivos de bajos recursos o incluso en moviles, algo inviable con modelos de mayor tamano.

No obstante, la informacion disponible sobre el modelo base es muy escasa: no se detallan la arquitectura exacta, el contexto maximo, la composicion del dataset de entrenamiento ni los resultados de benchmarks. La model card del repositorio GGUF se limita a listar las cuantizaciones generadas y a remitir al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalle no disponible) |
| Parametros totales | 134.515.008 (aproximadamente 135M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no especifica la arquitectura interna del modelo base Ultra-135M-Instruct mas alla de que se trata de un transformer de aproximadamente 135 millones de parametros. No se detalla el numero de capas, dimensiones ocultas, cabezas de atencion ni si emplea tecnicas como atencion lineal o decodificacion especulativa.

Tampoco se dispone de datos sobre el proceso de entrenamiento: numero de tokens, composicion del dataset, tecnicas de alineacion (RLHF, DPO, SFT) ni innovaciones tecnicas destacables. El repositorio GGUF unicamente documenta el proceso de cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf) realizado por mradermacher sobre los pesos del modelo base. No se han generado cuantizaciones con imatrix/weighted por parte de este autor.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta "conversational" del repositorio.
- Instruccion y seguimiento de dialogos multi-turno (presumible por el sufijo "Instruct", aunque no se detalla el formato de prompt).
- Compatibilidad con endpoints (tag "endpoints_compatible").
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, matematicas, codigo, vision, audio ni modo thinking.
- Capacidad multilingue limitada al ingles segun los metadatos.

## Casos de uso

- Prototipado rapido y pruebas de concepto: gracias a su tamano de 0,2 GB en cuantizaciones Q4, permite validar pipelines de generacion de texto en local sin necesidad de GPU dedicada.
- Despliegue en dispositivos de borde: el modelo puede ejecutarse en Raspberry Pi, moviles o navegadores mediante llama.cpp o WebLLM, habilitando asistentes conversacionales offline en ingles.
- Filtrado y clasificacion de texto ligera: con 135M de parametros, es adecuado para tareas de etiquetado, moderacion o enrutamiento de consultas en entornos con latencia estricta.
- Educacion e investigacion: sirve como modelo de referencia para estudiar el comportamiento de LLM pequenos, tecnicas de cuantizacion y el impacto de la compresion en la calidad.
- Generacion de respuestas cortas en chatbots embebidos: integrable en aplicaciones de escritorio o plugins que requieran un modelo local sin conexion.
- Pruebas de regresion en pipelines de CI: su rapida carga y bajo consumo permiten usarlo como modelo de sustitucion en tests automatizados de infraestructura de inferencia (vLLM, llama.cpp, Ollama).
- No se recomienda para tareas que exijan alta precision factual, razonamiento complejo o soporte multilingue, dada la ausencia de benchmarks y su reducido tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todas las cuantizaciones; Q4_K_M ocupa aproximadamente 0,2 GB en disco y una cantidad similar en memoria.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; tambien funciona en CPU.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 2060, RTX 4090, etc.) e incluso en GPUs integradas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y potencialmente vLLM o TGI si se convierte el GGUF a safetensors (no verificado).
- Latencia y throughput estimados: no disponibles; por el tamano, se espera un throughput muy alto en CPU y practicamente instantaneo en GPU, aunque no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ultra-135M-Instruct-GGUF | 135M | no disponible | no disponible | GGUF | Conversacional en ingles |
| SmolLM-135M-Instruct | 135M | 2.048 tokens (segun model card publica) | Apache 2.0 | safetensors, GGUF | Alternativa de HuggingFaceTB con benchmarks publicos |
| Qwen2.5-0.5B-Instruct | 494M | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Mayor tamano y contexto, multilingue |
| TinyLlama-1.1B-Chat | 1.1B | 2.048 tokens | Apache 2.0 | safetensors, GGUF | Mayor capacidad pero mas recursos |

La comparativa se ofrece como referencia de categoria; los datos de los modelos alternativos provienen de sus model cards publicas y no de la informacion proporcionada para este modelo.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicos: no es posible evaluar su calidad real frente a alternativas.
- Tamano muy reducido (135M): alta probabilidad de alucinaciones, errores factuales y razonamiento limitado.
- Solo soporta ingles; no se recomienda para castellano ni otros idiomas.
- Licencia no disponible: riesgo legal para uso comercial hasta confirmar los terminos del modelo base.
- Contexto maximo desconocido: no se puede planificar su uso en conversaciones largas o documentos extensos.
- Formato de prompt no documentado en el repositorio GGUF: requiere consultar el modelo base para conocer la plantilla de chat.
- No se han generado cuantizaciones imatrix/weighted, que suelen ofrecer mejor calidad a igual tamano; las cuantizaciones Q2 y Q3 pueden degradar notablemente la calidad.
- Sin informacion sobre sesgos, datos de entrenamiento ni medidas de seguridad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Ultra-135M-Instruct-GGUF
- Modelo base: https://huggingface.co/ultra-labs/Ultra-135M-Instruct
- Pagina de descargas del autor: https://hf.tst.eu/model#Ultra-135M-Instruct-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
