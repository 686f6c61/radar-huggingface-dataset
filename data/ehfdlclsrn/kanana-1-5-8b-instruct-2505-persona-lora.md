# ehfdlclsrn/kanana-1.5-8b-instruct-2505-Persona-LORA

## Resumen

kanana-1.5-8b-instruct-2505-Persona-LORA es un ajuste fino mediante LoRA del modelo kakaocorp/kanana-1.5-8b-instruct-2505, publicado por el usuario ehfdlclsrn en Hugging Face. Se trata de un adaptador de bajo rango entrenado con la libreria Unsloth sobre el modelo instructivo de 8 mil millones de parametros de Kakao Corp, orientado a la personalizacion del comportamiento conversacional (de ahi el sufijo "Persona" en el nombre).

El modelo base Kanana 1.5 es un transformer decoder-only de 8B desarrollado por Kakao Corp, disenado originalmente para tareas de generacion de texto e instrucciones, con especial atencion al coreano y al ingles. Este adaptador LoRA hereda la arquitectura y las capacidades del modelo base, y anade un ajuste especifico de personalidad o estilo conversacional, aunque la model card no documenta los datos ni la metodologia exacta del entrenamiento.

La relevancia de esta ficha es limitada: el repositorio tiene cero descargas y cero likes en el momento de la consulta, el tamano del repo es de solo 0,1 GB (coherente con un adaptador LoRA, no con pesos completos) y la documentacion es practicamente inexistente mas alla de la plantilla generada automaticamente por Unsloth. Se recomienda precaucion antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del modelo base Kanana 1.5 8B); adaptador LoRA |
| Parametros totales | 8B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors del adaptador; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (segun la model card); el modelo base soporta coreano e ingles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre kakaocorp/kanana-1.5-8b-instruct-2505, un transformer decoder-only de 8B parametros. El entrenamiento se realizo con Unsloth, una libreria de optimizacion de ajuste fino que acelera el entrenamiento (la model card afirma "2x faster") y reduce el uso de memoria mediante kernels optimizados y tecnicas como LoRA de bajo rango. Tambien se mencionan las etiquetas `trl` y `llama`, lo que sugiere el uso de TRL para el pipeline de entrenamiento supervisado.

No se documenta el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF/DPO, ni el rango o alpha del adaptador LoRA. Tampoco se especifica si el ajuste se realizo sobre el modelo completo en precision completa o cuantizado. La ausencia de esta informacion impide evaluar la calidad y el alcance real del ajuste.

## Capacidades

- Generacion de texto e instrucciones, heredadas del modelo base Kanana 1.5 8B instruct.
- Personalizacion de estilo o "persona" conversacional, objetivo declarado del adaptador.
- Soporte multilingue limitado segun la model card (solo se declara `en`); el modelo base soporta coreano e ingles.
- Tool calling / function calling: no documentado en la informacion disponible; probablemente heredado del modelo base, pero sin confirmacion.
- Razonamiento multi-paso y agentes: no documentado.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Prototipado de asistentes conversacionales con personalidad definida: el adaptador permite experimentar con estilos de respuesta concretos sobre un modelo 8B sin reentrenar desde cero, util en fases tempranas de diseno de producto.
- Investigacion sobre personalizacion mediante LoRA: sirve como ejemplo practico de como un adaptador de bajo rango modifica el comportamiento conversacional de un modelo instructivo.
- Chatbots de nicho con tono controlado: si el ajuste ha capturado un registro especifico (formal, cercano, etc.), puede emplearse en demos internas de atencion al cliente.
- Generacion de respuestas con estilo de marca: para equipos que quieran evaluar si un LoRA pequeno basta para alinear el tono con una guia de estilo.
- Educacion y experimentacion: util en cursos o talleres sobre fine-tuning con Unsloth y TRL, dado el bajo coste de almacenamiento del adaptador (0,1 GB).
- Base para nuevos ajustes incrementales: al ser un adaptador LoRA, puede combinarse o continuar entrenandose con otros datasets sin tocar los pesos completos.

En todos los casos, la falta de documentacion y de benchmarks obliga a validar el comportamiento empiricamente antes de cualquier uso real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de evaluacion, comparaciones ni curvas de entrenamiento.

## Requisitos de hardware

- El adaptador LoRA ocupa aproximadamente 0,1 GB; requiere cargar el modelo base Kanana 1.5 8B para inferencia.
- VRAM estimada para el modelo base en FP16: aproximadamente 16 GB; en 8 bits, unos 8-9 GB; en 4 bits, unos 5-6 GB (estimaciones generales para un modelo de 8B, no verificadas para este modelo concreto).
- GPU recomendadas: A100 40/80 GB o H100 para FP16 sin cuantizar; RTX 4090 (24 GB) para FP16; RTX 3090/4080 o superiores para cuantizacion 8/4 bits.
- Cabe en GPU de consumo (RTX 3060 12 GB, RTX 4060 Ti 16 GB) si se cuantiza a 4 bits.
- Opciones de despliegue: transformers (con PEFT para cargar el adaptador), vLLM, TGI (la etiqueta `text-generation-inference` esta presente), llama.cpp/Ollama solo si se fusiona y convierte el adaptador a GGUF (no documentado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kanana-1.5-8b-instruct-2505-Persona-LORA (este) | 8B (base) + LoRA | no disponible | apache-2.0 | Hugging Face, 0 descargas |
| kakaocorp/kanana-1.5-8b-instruct-2505 (base) | 8B | no disponible | no disponible en esta ficha | Hugging Face, modelo oficial |
| Llama 3.1 8B Instruct | 8B | 128K | Llama 3.1 Community License | Amplia disponibilidad |
| Qwen2.5 7B Instruct | 7B | 128K | Apache 2.0 | Amplia disponibilidad |

La comparacion con Llama 3.1 8B y Qwen2.5 7B es orientativa por tamano y categoria; no se dispone de datos de rendimiento de este adaptador para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Documentacion practicamente inexistente: no se describen datos de entrenamiento, hiperparametros ni evaluacion.
- Cero descargas y cero likes: no hay evidencia de uso ni validacion por parte de la comunidad.
- Riesgo elevado de alucinacion y de comportamientos no deseados, al no haber benchmarks ni evaluaciones de seguridad.
- Idiomas: la model card solo declara ingles, aunque el modelo base soporta coreano; el soporte real de castellano no esta verificado.
- Licencia apache-2.0 declarada, pero conviene verificar la licencia del modelo base Kanana 1.5 antes de uso comercial, ya que las condiciones del modelo base pueden imponer restricciones adicionales.
- El adaptador debe cargarse junto con el modelo base; no es un modelo autonomo.
- No se documenta compatibilidad con tool calling, agentes ni modos de razonamiento extendido.
- Fecha de creacion del repositorio inusualmente futura (2026-12-09) segun los metadatos, lo que sugiere posibles inconsistencias en el registro.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ehfdlclsrn/kanana-1.5-8b-instruct-2505-Persona-LORA
- Modelo base: https://huggingface.co/kakaocorp/kanana-1.5-8b-instruct-2505
- Unsloth (libreria de entrenamiento): https://github.com/unslothai/unsloth
- TRL (libreria de entrenamiento): https://github.com/huggingface/trl
