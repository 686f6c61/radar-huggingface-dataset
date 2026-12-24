# aimlapi/NemoChonk-Flash-422B-A24B

## Resumen

NemoChonk Flash 422B A24B (comercializado como Mistral 5 Flash) es un modelo de lenguaje de tipo Mezcla de Expertos (MoE) desarrollado por Mistral AI y redistribuido en Hugging Face por la cuenta aimlapi. Se trata de un modelo de pesos abiertos publicado en fase de vista previa, con 422,1 mil millones de parámetros totales y 24,1 mil millones activos por token, lo que permite una inferencia mucho más económica que un modelo denso de tamaño equivalente.

La propuesta diferencial del modelo es su ventana de contexto de 1 millón de tokens combinada con entrada multimodal (texto e imagen), orientada específicamente a tareas de agentes y programación. En el índice Artificial Analysis Intelligence Index v5.0.2 alcanza 40,4 puntos, situándose por encima de modelos como Amazon Ergo (38,0) y GLM-5.3 (31,3), y muy cerca de DeepSeek V4.1 Flash 1214 Max (40,6) con apenas una fracción de parámetros activos.

Su relevancia actual radica en que Mistral AI ofrece una alternativa de pesos abiertos dentro de su ecosistema Mistral 5 para cargas de trabajo de agentes autónomos y generación de código con contextos extensos, mientras que la cuenta aimlapi proporciona además acceso gestionado mediante una API compatible con OpenAI para quienes no dispongan de infraestructura de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), familia Mistral 5 |
| Parametros totales | 422,1 B |
| Parametros activos | 24,1 B |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos con 422,1 mil millones de parámetros totales y 24,1 mil millones activos por token. La ficha del autor indica que acepta tanto texto como imagen como entrada, lo que apunta a una arquitectura multimodal. No se detalla en la información disponible el número de encoders visuales, la estructura interna de enrutamiento entre expertos ni si la atención es lineal o estándar.

No se proporcionan datos sobre el volumen de tokens de entrenamiento, la composición del dataset ni los métodos de alineación (RLHF, DPO, etc.). Lo que sí se especifica es un parámetro de control de razonamiento (`reasoning_effort`) con tres niveles —`low`, `high` y `max`—, lo que indica un entrenamiento orientado a razonamiento adaptativo, y una configuración de muestreo recomendada: `temperature=1.0`, `top_p=1.0` y `min_p=0.005`. Mistral recomienda su fork propio de vLLM para el despliegue local del modelo.

## Capacidades

- Generación de texto y razonamiento, con control de profundidad mediante el parámetro `reasoning_effort` (`low`, `high`, `max`).
- Generación y comprensión de código, con especial énfasis en tareas de programación según el autor.
- Procesamiento de imágenes como entrada (texto e imagen en entrada).
- Soporte para agentes autónomos y flujos de varios pasos, declarado como punto fuerte del modelo.
- Ventana de contexto de hasta 1 millón de tokens para documentos y conversaciones extensas.
- Capacidades multilingües: no detalladas en la información disponible.
- Tool calling / function calling: no confirmado de forma explícita en la información disponible.

## Casos de uso

- Agentes de programación sobre repositorios completos: con 1M tokens de contexto, el modelo puede cargar el árbol de un repositorio entero, dependencias y documentación en una única ventana y generar parches o refactorizaciones que tienen en cuenta el conjunto del proyecto.
- Revisión de código en pipelines de CI/CD: dado su perfil de rendimiento en programación y su capacidad para seguir instrucciones largas, puede integrarse en pasos automatizados de revisión de pull requests con contexto amplio del historial de cambios.
- Atención al cliente automatizada: la ventana de 1M tokens permite conservar el historial completo de interacciones, documentos de producto y políticas internas sin necesidad de recuperación externa, gestionando conversaciones multi-turno de larga duración.
- Análisis de documentación técnica masiva: ingesta de manuales, especificaciones o expedientes completos de cientos de miles de tokens para responder consultas con referencias cruzadas.
- Flujos de agentes con herramientas: su orientación declarada a agentes lo hace adecuado para orquestar secuencias multi-paso donde el modelo decide, planifica y ejecuta acciones auxiliares.
- Comprensión de documentos con imágenes: al aceptar imagen como entrada, puede procesar capturas de pantalla, diagramas o páginas escaneadas combinadas con texto para tareas de extracción de información.
- Despliegue gestionado para prototipado: mediante el endpoint compatible con OpenAI de AI/ML API se puede evaluar el modelo sin infraestructura propia antes de comprometer hardware local.

## Benchmarks y rendimiento

Los datos provienen de la model card de Mistral y no han sido re-ejecutados por el distribuidor.

| Artificial Analysis Intelligence Index v5.0.2 | Total / activos | Puntuación |
|---|---|---|
| DeepSeek V4.1 Flash 1214 (Max) | 552B / 8B-16B | 40,6 |
| **Mistral 5 Flash Preview (Max)** | **422,1B / 24,1B** | **40,4** |
| Amazon Ergo | 1,1T / 55B | 38,0 |
| GLM-5.3 | 744B / 40B | 31,3 |

No se han publicado resultados individuales de MMLU, HumanEval, GSM8K u otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 422,1B parámetros totales, la carga en precisión nativa exige decenas de GPUs si no se aplica cuantización.
- GPU recomendadas por Mistral: 8x H100, 4x H200 o 2x B200 para el despliegue con su fork de vLLM.
- GPU de consumo (RTX 4090 y similares): no es viable con el modelo completo en precisión nativa; no hay cifras de cuantización publicadas que permitan estimar un despliegue en una sola tarjeta.
- Opciones de despliegue: fork de vLLM de Mistral (Mistral5-NemoChonk-Preview); no se confirma compatibilidad con llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.
- Alternativa sin GPU: endpoint gestionado de AI/ML API con facturación por token y API compatible con OpenAI.

## Comparativa con modelos similares

| Modelo | Parámetros (total / activos) | Contexto | Índice AA v5.0.2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral 5 Flash Preview (NemoChonk Flash) | 422,1B / 24,1B | 1M tokens | 40,4 | mistral-5-ecosystem-open-weight-license | Pesos abiertos + API de terceros |
| DeepSeek V4.1 Flash 1214 (Max) | 552B / 8B-16B | no disponible | 40,6 | no disponible | no disponible |
| Amazon Ergo | 1,1T / 55B | no disponible | 38,0 | no disponible | no disponible |
| GLM-5.3 | 744B / 40B | no disponible | 31,3 | no disponible | no disponible |

La comparativa de contexto, licencia y disponibilidad del resto de modelos no está detallada en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; como todo modelo de lenguaje de gran escala, requiere verificación en producción.
- Idiomas soportados: no especificados, por lo que la calidad multilingüe no puede garantizarse sin evaluación propia.
- Restricciones de licencia: la licencia `mistral-5-ecosystem-open-weight-license` es de tipo "other"; es necesario revisar su texto completo antes de cualquier uso comercial o redistribución.
- Versión en vista previa (Preview): el comportamiento y los pesos pueden cambiar en versiones posteriores.
- Los benchmarks citados proceden de la model card de Mistral y no han sido verificados de forma independiente por el distribuidor.
- Despliegue local muy exigente: requiere 8x H100, 4x H200 o 2x B200 según Mistral, lo que descarta la inferencia en GPU de consumo.
- No se detalla la compatibilidad con cuantizaciones ni con runtimes distintos de vLLM.
- Para el uso mediante API gestionada, el acceso implica delegar los datos en un tercero (AI/ML API).

## Enlaces

- Hugging Face del modelo redistribuido: https://huggingface.co/aimlapi/NemoChonk-Flash-422B-A24B
- Pesos originales de Mistral AI: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/blob/main/LICENSE.md
- Fork de vLLM de Mistral: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Endpoint gestionado en AI/ML API: https://aimlapi.com/models/mistralai-mistral-5-flash
- Discord del distribuidor: https://discord.gg/pnv9K7D3Dg
