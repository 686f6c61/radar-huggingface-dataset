# aimlapi/NemoChonk-Flash-422B-A24B

## Resumen

NemoChonk Flash 422B A24B (también comercializado como Mistral 5 Flash) es un modelo de lenguaje de tipo Mixture of Experts (MoE) publicado por Mistral AI como versión preview y redistribuido en Hugging Face por el agregador aimlapi. Cuenta con 422,1 mil millones de parámetros totales y 24,1 mil millones activos por token, lo que lo sitúa en la categoría de modelos MoE de gran escala con coste de inferencia reducido respecto a un modelo denso de tamaño equivalente.

Su principal atractivo es la combinación de una ventana de contexto de 1 millón de tokens con entrada multimodal (texto e imagen) y un enfoque declarado en agentes y generación de código. Según la model card, obtiene 40,4 puntos en el Artificial Analysis Intelligence Index v5.0.2, ligeramente por debajo de DeepSeek V4.1 Flash 1214 (40,6) y por encima de Amazon Ergo (38,0) y GLM-5.3 (31,3), datos que proceden de la propia Mistral y no han sido revalidados por el redistribuidor.

La relevancia de esta ficha radica en que aimlapi ofrece el modelo como endpoint compatible con la API de OpenAI, además de los pesos originales alojados por Mistral, lo que facilita tanto el despliegue local en clústeres de GPU de gama alta como el consumo mediante pago por token.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), familia Mistral 5 |
| Parámetros totales | 422,1B |
| Parámetros activos | 24,1B |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (categoría "other") |
| Formato de pesos | no disponible (se recomienda despliegue con fork de vLLM de Mistral) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de tipo transformer con mezcla de expertos (MoE), con 422,1B parámetros totales y 24,1B activos por token. La model card no detalla el número de expertos, el ratio de enrutamiento ni la composición del dataset de entrenamiento, por lo que esos datos deben considerarse no disponibles en la información proporcionada. Tampoco se especifica si hubo fases de RLHF, DPO u otro alineamiento posterior.

Sí se documentan dos elementos operativos relevantes: la entrada es multimodal (texto e imagen) y el modelo expone un parámetro `reasoning_effort` con valores `low`, `high` y `max`, lo que indica un modo de razonamiento configurable con distintos niveles de esfuerzo computacional. La configuración de muestreo recomendada por Mistral es `temperature=1.0`, `top_p=1.0` y `min_p=0.005`. Para el despliegue local, Mistral recomienda su fork de vLLM (Mistral5-NemoChonk-Preview), lo que sugiere que el modelo requiere kernels y rutas de atención específicas no presentes en la versión upstream estándar.

## Capacidades

- Generación de texto en modo conversacional y de un solo turno.
- Razonamiento configurable mediante `reasoning_effort` con tres niveles (`low`, `high`, `max`).
- Entrada multimodal: acepta texto e imagen.
- Generación de código, con énfasis declarado en tareas de programación.
- Capacidades orientadas a agentes y razonamiento multi-paso, según la model card.
- Ventana de contexto de 1M tokens, adecuada para documentos extensos y sesiones largas.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada, aunque el enfoque en agentes lo hace esperable.
- Capacidades multilingües: no disponibles; la model card no lista idiomas soportados.

## Casos de uso

- Atención al cliente automatizada: con 1M tokens de contexto, el modelo puede mantener conversaciones multi-turno con historial extenso, documentación de producto y políticas internas cargadas en el mismo prompt sin truncar.
- Generación de código en producción: su enfoque declarado en programación y su modo de razonamiento configurable permiten integrarlo en pipelines de revisión de código, generación de tests o asistencia dentro del IDE, ajustando `reasoning_effort` según la latencia aceptable.
- Agentes autónomos multi-paso: la combinación de contexto largo y capacidades de agente permite orquestar tareas que requieren consultar múltiples fuentes, mantener estado intermedio y ejecutar acciones encadenadas.
- Análisis de documentos extensos con imágenes: al aceptar texto e imagen, puede procesar informes con gráficos, capturas de pantalla o diagramas junto al texto completo del documento en una única ventana de 1M tokens.
- Investigación y síntesis bibliográfica: el contexto de 1M tokens permite cargar decenas de artículos o patentes y pedir comparativas, resúmenes estructurados o extracción de entidades sin trocear el corpus.
- Despliegue como servicio gestionado: a través del endpoint compatible con OpenAI de AI/ML API, equipos sin GPUs de gama alta pueden consumir el modelo con pago por token para prototipado o cargas variables.
- Evaluación comparativa interna: al estar disponible tanto en local (vLLM fork) como vía API, sirve para medir calidad frente a alternativas MoE en tareas propias antes de comprometerse con un proveedor.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de la model card de Mistral y no han sido revalidados por el redistribuidor.

| Modelo | Parámetros total / activo | Artificial Analysis Intelligence Index v5.0.2 |
|---|---|---|
| DeepSeek V4.1 Flash 1214 (Max) | 552B / 8B-16B | 40,6 |
| Mistral 5 Flash Preview (Max) | 422,1B / 24,1B | 40,4 |
| Amazon Ergo | 1,1T / 55B | 38,0 |
| GLM-5.3 | 744B / 40B | 31,3 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 422,1B parámetros totales, el despliegue en precisión completa requiere varios cientos de GB de memoria, por lo que Mistral recomienda configuraciones multi-GPU.
- GPU recomendadas por Mistral: 8x H100, 4x H200 o 2x B200.
- Compatibilidad con GPU de consumo: no disponible; el tamaño del modelo hace inviable su ejecución en GPUs consumer (RTX 4090, etc.) sin cuantización agresiva no documentada.
- Opciones de despliegue: fork de vLLM de Mistral (Mistral5-NemoChonk-Preview); el comando de servicio está en la model card original de Mistral. No se documentan soportes para llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Alternativa sin GPU: endpoint compatible con OpenAI en AI/ML API con pago por token.

## Comparativa con modelos similares

| Modelo | Parámetros total / activo | Contexto | Índice AA v5.0.2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral 5 Flash Preview (NemoChonk Flash) | 422,1B / 24,1B | 1M | 40,4 | mistral-5-ecosystem-open-weight-license | Pesos en HF (Mistral) + API AI/ML |
| DeepSeek V4.1 Flash 1214 | 552B / 8B-16B | no disponible | 40,6 | no disponible | no disponible |
| Amazon Ergo | 1,1T / 55B | no disponible | 38,0 | no disponible | no disponible |
| GLM-5.3 | 744B / 40B | no disponible | 31,3 | no disponible | no disponible |

Los datos de contexto, licencia y disponibilidad de los modelos comparables no aparecen en la información proporcionada y se marcan como no disponibles. La comparativa se limita al índice de inteligencia citado por Mistral.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no documenta evaluación de sesgos.
- Riesgo de alucinación: no cuantificado en la información proporcionada; como todo modelo generativo de gran escala, requiere verificación en tareas factuales.
- Limitaciones de contexto o idioma: el contexto es de 1M tokens, pero no se especifica la degradación de rendimiento en posiciones lejanas ni los idiomas cubiertos.
- Restricciones de licencia: la licencia `mistral-5-ecosystem-open-weight-license` es de categoría "other" y no equivale a Apache 2.0 ni MIT; es obligatorio revisar el texto completo en el enlace de licencia antes de uso comercial.
- Estado preview: el modelo se publica como preview, por lo que pueden existir cambios de pesos, comportamiento o licencia en versiones posteriores.
- Benchmarks no verificados: las puntuaciones del índice AA proceden de Mistral y no han sido reproducidas por el redistribuidor.
- Despliegue local costoso: requiere 8x H100, 4x H200 o 2x B200 según Mistral, lo que excluye entornos de desarrollo convencionales.
- Dependencia de un fork de vLLM: el soporte local no está garantizado en la versión upstream estándar de vLLM.
- Esta ficha describe la redistribución de aimlapi; los pesos y la licencia son de Mistral AI, y la responsabilidad sobre el comportamiento del modelo recae en el autor original.

## Enlaces

- Hugging Face (redistribución aimlapi): https://huggingface.co/aimlapi/NemoChonk-Flash-422B-A24B
- Pesos originales de Mistral AI: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/blob/main/LICENSE.md
- Fork de vLLM de Mistral: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Endpoint en AI/ML API: https://aimlapi.com/models?utm_source=huggingface&utm_medium=model_card&utm_campaign=hf_nemochonk_flash
- Discord de soporte: https://discord.gg/pnv9K7D3Dg
