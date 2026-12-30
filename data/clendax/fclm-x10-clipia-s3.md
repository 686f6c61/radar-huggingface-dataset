# clendax/fclm-x10-clipia-s3

## Resumen

FCLM X10 Clipia S3 es un ajuste fino mediante QLoRA del modelo Qwen2.5-7B-Instruct, desarrollado por Fab / Clipia Studio (Francia) como asistente conversacional orientado al frances y al pilotaje de herramientas de creacion audiovisual (imagenes, video, musica, voz, montaje). El modelo se ejecuta en local, presumiblemente via llama.cpp y formato GGUF, y se presenta como la tercera etapa de entrenamiento (S3) de una serie que culminara en la version final FCLM V10.

La propuesta diferencial es la combinacion de un LLM de 7.000 millones de parametros con una identidad anclada ("FCLM X10 Clipia, creado por Fab / Clipia Studio"), un tono directo en frances y capacidades de orquestacion de agentes especializados en generacion de clips a partir de canciones e imagenes. El modelo base aporta las capacidades genericas de razonamiento, codigo y multilingue, mientras que el ajuste QLoRA refuerza identidad, idioma y dialogos cotidianos.

Su relevancia practica es limitada para la comunidad open source: pese a estar etiquetado como "local-llm" y "gguf", la model card declara explicitamente que los pesos no son descargables y que el acceso es de pago mediante suscripcion a Clipia X10 Ultra (9,90 EUR a 49,90 EUR/mes). El modelo no es de codigo abierto y no se puede auditar, redistribuir ni evaluar de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen2.5-7B-Instruct (arquitectura del modelo base; no se detalla si se ha modificado) |
| Parametros totales | 7B (modelo base Qwen2.5-7B-Instruct); tamano del modelo fusionado S3: 7,48 GB |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32 768 tokens (valor del export GGUF servido en la version v4) |
| Tipos de cuantizacion | GGUF Q4_K_M (4,4 GB) mencionado para la version v4; la exportacion GGUF de S3 fallo y queda pendiente |
| Idiomas soportados | Frances (principal), ingles |
| Licencia | clipia-proprietary-showcase (licencia propietaria de Clipia Studio; acceso solo por suscripcion) |
| Formato de pesos | Adaptador QLoRA (349,24 MB) y modelo fusionado (7,48 GB), no publicos; GGUF previsto para servicio |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct, un transformer denso de 7.000 millones de parametros con 32.768 tokens de contexto. El ajuste se realizo con QLoRA (cuantizacion del modelo base en 4 bits con adaptadores de bajo rango), no como un entrenamiento desde cero. La etiqueta "qlora" y los datos de la model card indican que se adaptaron unicamente los pesos de los adaptadores sobre el base congelado. No se especifica el rango, los modulos objetivo ni la tasa de aprendizaje de LoRA.

El entrenamiento de S3 se ejecuto en Kaggle sobre 2 GPU NVIDIA T4 durante 2 h 45 min 57 s (9.956,7 s), completando 754 de 754 pasos con una perdida final de 0,098, partiendo del checkpoint S2 (`fclm-s2-final`). No se detalla la composicion del dataset (numero de tokens, proporciones de codigo, dialogo o instrucciones), ni se menciona RLHF o DPO. La identidad se ancla con ejemplos de dialogo en los que el modelo se presenta como "FCLM X10 Clipia, creado por Fab / Clipia Studio". Tambien se refuerzan el frances natural y directo, el codigo, las preguntas cotidianas y de negocio, y el pilotaje de herramientas de imagen, video, musica, voz, lip-sync y montaje. No se han publicado innovaciones tecnicas nuevas: el modelo hereda la arquitectura del Qwen2.5 base.

## Capacidades

- Generacion de texto conversacional en frances e ingles, con tono directo y natural.
- Identidad anclada: se presenta como FCLM X10 Clipia, creado por Fab / Clipia Studio.
- Razonamiento general, codigo y matemáticas heredados del Qwen2.5-7B-Instruct (no se documentan mejoras medidas).
- Pilotaje de herramientas y agentes especializados en imagen, video, musica, voz, lip-sync y montaje.
- Generacion de clips de video a partir de canciones y generacion de imagenes como caso de uso prioritario.
- Guardrails: rechazo de peticiones ilegales con alternativas legitimas cuando existan.
- No disponible: soporte de tool calling documentado, contexto multilingue adicional o modo de razonamiento explicito.

## Casos de uso

- Asistente conversacional en frances para usuarios no tecnicos: el modelo se ejecuta en local via llama.cpp, que evita enviar conversaciones a un servicio en la nube y ofrece privacidad en dialogos cotidianos.
- Generacion de clips a partir de canciones: el modelo actua como orquestador de herramientas de video, imagen y montaje, encadenando pasos de planificacion y llamadas a agentes especializados.
- Generacion de imagenes guiada por lenguaje natural: el modelo interpreta la peticion y llama a un herramienta de generacion de imagen, con el tono directo y en frances como ventaja para usuarios francoparlantes.
- Automatizacion de tareas de negocio cotidianas: preguntas frecuentes, correos y guiones breves, aprovechando los refuerzos declarados en S3 sobre "business" y vida cotidiana.
- Creacion de musica y voz: el modelo coordina herramientas de sintesis musical, locucion y lip-sync para produccion de contenido audiovisual.
- Uso en entornos aislados sin conexion: al servirse como GGUF y ejecutarse via llama-server o llama.cpp, es desplegable en una maquina local sin dependencia de API externa.
- Prototipado de agentes de creacion multimedia: el modelo puede ser la capa de planificacion para pipelines internos de Clipia X10 Ultra.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta MMLU, HumanEval, GSM8K ni comparativas numericas con otros modelos; solo indica una loss final de 0,098 que no es interpretable sin la composicion del dataset.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5-6 GB en GGUF Q4_K_M (4,4 GB de pesos) e inferencia con contexto largo; 7,48 GB en el fusionado sin cuantizar (FP16/BF16 aproximadamente 15 GB si se sirve en precision completa).
- GPU recomendadas: NVIDIA T4 (16 GB) o superior para inferencia; el entrenamiento se realizo en 2x T4. Para contexto completo de 32.768 tokens, se recomienda una GPU con 16-24 GB (RTX 3090, RTX 4090, A10, L4, A100).
- Cabe en GPU de consumo: si, en GPUs con 8 GB o mas mediante Q4_K_M con contexto reducido; 12-16 GB para contexto extendido.
- Opciones de despliegue: llama.cpp y llama-server (mencionado explicitamente); GGUF compatible con Ollama y LM Studio en la medida en que se disponga de los pesos (no publicos).
- Latencia y throughput: no disponibles. El acceso se gestiona a traves de Clipia X10 Ultra; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FCLM X10 Clipia S3 | 7B | 32 768 | Sin benchmarks publicados | clipia-proprietary-showcase | Solo por suscripcion; pesos no descargables |
| Qwen2.5-7B-Instruct | 7B | 32 768 | Benchmarks publicos (MMLU, HumanEval, etc.) | Apache 2.0 | Abierto en Hugging Face |
| Mistral-7B-Instruct | 7B | 32 768 | Benchmarks publicos | Apache 2.0 | Abierto en Hugging Face |
| Llama 3.1 8B Instruct | 8B | 131 072 | Benchmarks publicos | Llama 3.1 Community License | Abierto en Meta/Hugging Face |

## Limitaciones y advertencias

- Alucinacion: es un modelo de 7B afinado por QLoRA; sin benchmarks publicados ni evaluaciones de veracidad, el riesgo de alucinacion es significativo en uso de produccion.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad; los guardrails se limitan a mostrar rechazos de peticiones ilegales en la model card.
- Idiomas: cobertura limitada a frances e ingles; el rendimiento en otros idiomas, incluido el espanol, no esta documentado.
- Licencia: propietaria (clipia-proprietary-showcase). No se permite la descarga, redistribucion ni uso comercial sin acceso contratado a Clipia X10 Ultra.
- Pesos no publicos: no es posible auditar el ajuste, reproducir los resultados ni evaluar el modelo de forma independiente. Los datos de entrenamiento y la composicion del dataset no se han divulgado.
- Exportacion GGUF de S3 fallida: la version S3 no tiene GGUF funcional segun la model card, por lo que no es desplegable localmente hasta que se corrija.
- Estado experimental: S3 es una etapa intermedia y no la version final; la model card indica que habra S4, S5 y FCLM V10.
- Contexto: 32.768 tokens, la mitad que modelos como Llama 3.1 8B (128K), lo que limita tareas que requieran ventanas muy largas.

## Enlaces

- Hugging Face: https://huggingface.co/clendax/fclm-x10-clipia-s3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Sitio del producto: https://clipiax10-ultra.com
