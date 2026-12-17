# aimlapi/Mistral-5-Flash-NemoChonk-422B-A24B

## Resumen

Mistral 5 Flash (nombre interno NemoChonk, publicado en fase preview) es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Mistral AI. Cuenta con 422,1 mil millones de parametros totales y 24,1 mil millones activos por token, lo que lo situa en la categoria de modelos frontera de gran escala pero con un coste de inferencia contenido gracias a la activacion dispersa.

El modelo acepta texto e imagen como entrada y destaca, segun la documentacion del autor, en tareas de agentes y generacion de codigo, con una ventana de contexto de 1 millon de tokens. La ficha de Hugging Face que se analiza aqui (`aimlapi/Mistral-5-Flash-NemoChonk-422B-A24B`) es una publicacion de AI/ML API sobre los pesos originales de Mistral AI, no un ajuste propio.

Su relevancia radica en que compite directamente con otros MoE de gran escala como DeepSeek V4.1 Flash o GLM-5.3 en el indice de inteligencia de Artificial Analysis, y en que Mistral distribuye pesos abiertos bajo su licencia de ecosistema, lo que permite despliegue local en configuraciones de 8x H100 o 2x B200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, segun etiquetas del autor |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

La informacion disponible indica que se trata de un modelo MoE con 422,1B de parametros totales y 24,1B activos por token, con capacidad multimodal de entrada (texto e imagen). No se detalla en la model card el numero de expertos, la estrategia de enrutamiento, el tipo de atencion ni la composicion del dataset de entrenamiento.

Tampoco se especifican el numero de tokens de preentrenamiento, si hubo etapas de RLHF o DPO, ni innovaciones tecnicas concretas mas alla del control de esfuerzo de razonamiento mediante el parametro `reasoning_effort` (valores `low`, `high` y `max`) y unos parametros de muestreo recomendados (`temperature=1.0`, `top_p=1.0`, `min_p=0.005`). Mistral recomienda su fork de vLLM para el despliegue.

## Capacidades

- Generacion de texto y razonamiento con control de esfuerzo mediante `reasoning_effort` (`low`, `high`, `max`).
- Entrada multimodal: texto e imagen.
- Generacion de codigo, con enfasis declarado en tareas de programacion.
- Capacidades orientadas a agentes, segun la model card ("strong on agents and coding").
- Ventana de contexto de 1 millon de tokens, adecuada para documentos extensos y conversaciones largas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Modo de razonamiento extendido tipo thinking: no se menciona explicitamente en la informacion disponible.

## Casos de uso

- Agentes autonomos de larga duracion: con 1M de tokens de contexto y 24,1B de parametros activos, el modelo puede mantener el estado de una tarea multi-paso extensa sin truncar el historial, a un coste por token inferior al de un modelo denso de 422B.
- Asistentes de programacion en IDE: la model card declara buen rendimiento en codigo; el modelo puede integrarse en flujos de autocompletado, revision de cambios y generacion de tests mediante una API compatible con OpenAI.
- Analisis de documentos extensos con imagenes: al aceptar texto e imagen y disponer de 1M de tokens, es adecuado para extraer informacion de informes, contratos o documentacion tecnica que combine tablas escaneadas y texto.
- Orquestacion de herramientas en produccion: el control de `reasoning_effort` permite ajustar latencia y coste por peticion, usando `low` para tareas rutinarias y `max` para decisiones complejas.
- Despliegue on-premise en entornos con requisitos de soberania de datos: los pesos abiertos y la licencia de ecosistema de Mistral permiten ejecutar el modelo en infraestructura propia con 8x H100 o 2x B200.
- Evaluacion comparativa de modelos frontera: util como referencia en pipelines de benchmarking interno frente a DeepSeek V4.1 Flash o GLM-5.3, ya que publica puntuacion en el indice de Artificial Analysis.
- Acceso sin GPU mediante API: AI/ML API ofrece un endpoint compatible con OpenAI con pago por token, adecuado para prototipado rapido sin infraestructura.

## Benchmarks y rendimiento

Datos publicados por Mistral en su model card (no re-ejecutados por el autor de la ficha de Hugging Face):

| Modelo | Parametros total / activo | Artificial Analysis Intelligence Index v5.0.2 |
|---|---|---|
| DeepSeek V4.1 Flash 1214 (Max) | 552B / 8B-16B | 40,6 |
| Mistral 5 Flash Preview (Max) | 422,1B / 24,1B | 40,4 |
| Amazon Ergo | 1,1T / 55B | 38,0 |
| GLM-5.3 | 744B / 40B | 31,3 |

No se han publicado en la informacion disponible resultados de benchmarks clasicos como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 422,1B de parametros totales, la inferencia en precision completa exige varios cientos de GB de memoria, por lo que el despliegue practico requiere cuantizacion o paralelismo multi-GPU.
- GPU recomendadas por Mistral: 8x H100, 4x H200 o 2x B200.
- Cabe en GPU de consumo: no disponible; el tamano del modelo lo descarta en configuraciones de una sola GPU consumer.
- Opciones de despliegue: fork de vLLM mantenido por Mistral (`github.com/mistral/Mistral5-NemoChonk-Preview`); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Parametros de muestreo recomendados: `temperature=1.0`, `top_p=1.0`, `min_p=0.005`; `reasoning_effort` en `low`, `high` o `max`.

## Comparativa con modelos similares

| Modelo | Parametros total / activo | Contexto | Indice AA v5.0.2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral 5 Flash Preview (Max) | 422,1B / 24,1B | 1M | 40,4 | mistral-5-ecosystem-open-weight-license | Pesos abiertos + API AI/ML API |
| DeepSeek V4.1 Flash 1214 (Max) | 552B / 8B-16B | no disponible | 40,6 | no disponible | no disponible |
| Amazon Ergo | 1,1T / 55B | no disponible | 38,0 | no disponible | no disponible |
| GLM-5.3 | 744B / 40B | no disponible | 31,3 | no disponible | no disponible |

La comparativa se limita al indice de Artificial Analysis v5.0.2 citado en la model card; no hay datos de contexto, licencia ni disponibilidad para los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; como modelo generativo de gran escala, existe riesgo inherente, especialmente en tareas sin verificacion externa.
- Limitaciones de contexto o idioma: no se declaran idiomas soportados; la ventana de 1M tokens puede degradar la calidad en posiciones intermedias, aunque no hay datos publicados al respecto.
- Restricciones de licencia: la licencia `mistral-5-ecosystem-open-weight-license` es de tipo "other" y no equivale a Apache 2.0 ni MIT; es necesario revisar el texto completo antes de uso comercial.
- Estado preview: el modelo base se publica como preview, por lo que su comportamiento y disponibilidad pueden cambiar.
- La ficha de Hugging Face analizada es una publicacion de terceros (AI/ML API) sobre los pesos originales de Mistral AI; no es un ajuste propio ni incluye garantias adicionales.
- Despliegue local muy exigente: requiere 8x H100, 4x H200 o 2x B200, lo que limita su uso a infraestructura de centro de datos.
- No se especifican formatos de pesos ni opciones de cuantizacion, lo que dificulta planificar despliegues en hardware distinto al recomendado.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/aimlapi/Mistral-5-Flash-NemoChonk-422B-A24B
- Pesos originales de Mistral AI: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/blob/main/LICENSE.md
- Fork de vLLM de Mistral: https://github.com/mistral/Mistral5-NemoChonk-Preview
- API de AI/ML API: https://aimlapi.com/models?utm_source=huggingface&utm_medium=model_card&utm_campaign=hf_nemochonk_flash
- Discord: https://discord.gg/pnv9K7D3Dg
