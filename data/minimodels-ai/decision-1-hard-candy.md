# minimodels-ai/decision-1-hard-candy

## Resumen

minimodels-ai/decision-1-hard-candy es un modelo de clasificación de texto derivado de google/gemma-4-31b-it, ajustado por el autor minimodels-ai para funcionar como motor de decisión calibrado. No se presenta como un modelo generativo de propósito general, sino como un clasificador especializado que expone una API nativa `/v1/systemone` con tres modos de salida: `choice`, `score` y `noul`. El modelo se sirve mediante un runtime propio denominado Skyfall 1.1.0, escrito en C++20 con kernels CUDA, que se distribuye empaquetado en un contenedor Docker autocontenido y ejecutable sin red.

Con 31.273.088.876 parámetros totales (unos 31,3 mil millones) y un tamaño de repositorio de 23 GB en formato safetensors, el modelo hereda la arquitectura de la familia Gemma 4 en su variante instruct. Incorpora componentes específicos de inferencia: lectura bidireccional `bos_sink`, reutilización de caché KV intra-petición, decodificación especulativa sin pérdida con un modelo borrador empaquetado, poda de contexto en capas tempranas y razonamiento selectivo calibrado por umbral de incertidumbre.

Su relevancia actual reside en el enfoque de despliegue: en lugar de ofrecer pesos para inferencia genérica, el autor entrega un artefacto de producción con endpoints HTTP, variables de entorno documentadas y presupuestos de tokens por decisión. Está publicado bajo licencia Apache 2.0, aunque el modelo base (Gemma 4) tiene sus propias condiciones de uso que conviene verificar por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 (variante instruct); runtime C++20/CUDA Skyfall 1.1.0 |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 81.920 tokens (MAX_LEN por defecto) |
| Tipos de cuantizacion | 4-bit (según tag del repositorio); no se detallan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (sujeta además a las condiciones del modelo base Gemma 4) |
| Formato de pesos | safetensors (repo de 23 GB), con pesos de draft y adaptadores empaquetados |
| Modelo base | google/gemma-4-31b-it |
| Pipeline | text-classification |
| Runtime | Skyfall 1.1.0 (C++20/CUDA), contenedor Docker offline |
| Endpoints | GET /health, GET /v1/models, POST /v1/systemone |
| Descargas | 66 |
| Fecha de creacion | 2026-11-19 |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-31b-it, un transformer decoder-only de aproximadamente 31,3 mil millones de parámetros. Sobre esa base, minimodels-ai aplica un ajuste orientado a decisión calibrada, con adaptadores y tensores adicionales incluidos en el repositorio, así como un checkpoint de draft para decodificación especulativa. No se especifica en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación técnica principal no está en el entrenamiento sino en el runtime de servicio. Skyfall 1.1.0 incorpora lectura bidireccional `bos_sink`, reutilización de caché KV dentro de una misma petición (`pass1_kv`) para el intercambio de opciones y la lectura de razonamiento, decodificación especulativa sin pérdida con lookahead de 4 tokens (`DRAFT_K=4`), poda de atención en capas tempranas que retiene el 35 % del contexto cuando la prompt supera los 4096 tokens, y un mecanismo de razonamiento selectivo activado por un umbral de incertidumbre (`TAU_COT=0.35`) con un máximo de 320 tokens de scratchpad y 8,2 segundos de reloj.

## Capacidades

- Clasificación y decisión calibrada: salidas en modo `choice`, `score` y `noul` a través del endpoint `/v1/systemone`.
- Razonamiento selectivo: activa un scratchpad interno solo cuando la incertidumbre supera `TAU_COT`, con límite de tokens y tiempo de pared.
- Decodificación especulativa: usa un modelo borrador empaquetado para acelerar la generación con verificación sin pérdida.
- Manejo de contexto largo: ventana de hasta 81.920 tokens con poda de atención configurable.
- Intercambio de opciones con reutilización de caché KV intra-petición.
- Servicio HTTP autocontenido: endpoints de salud, listado de modelos y decisión.
- Ejecución offline: contenedor Docker con `--network none` y todos los pesos incluidos.
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni multilingüismo explícito.

## Casos de uso

- Enrutamiento de decisiones binarias o multietiqueta en pipelines de producción: el endpoint `/v1/systemone` devuelve `choice` o `score` calibrados, adecuado para clasificar tickets, intenciones o categorías con una ventana de contexto amplia.
- Moderación y filtrado de contenido: el modo `score` permite umbrales calibrados sobre textos largos, y la poda de atención mantiene la latencia controlada en prompts extensos.
- Clasificación de documentos legales o técnicos: con 81.920 tokens de contexto, puede procesar contratos o informes completos sin truncar, reteniendo el 35 % del contexto en capas tempranas para eficiencia.
- Sistemas de decisión con presupuesto de cómputo: el parámetro `TOKEN_BUDGET_PER_DECISION` (1045 tokens de media) acota el coste por decisión, útil en entornos con facturación por token.
- Evaluación automática de respuestas o pares de opciones: el modo de intercambio de opciones con reutilización de caché KV permite comparar alternativas sin recalcular el contexto completo.
- Despliegue en infraestructura aislada: el contenedor offline con `--network none` encaja en entornos con requisitos de seguridad que impiden acceso a red durante la inferencia.
- Clasificación con razonamiento acotado: cuando la incertidumbre es alta, el modelo genera hasta 320 tokens de scratchpad con un límite de 8,2 segundos, útil para casos donde se necesita justificación breve sin coste descontrolado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 23 GB en safetensors; con cuantización 4-bit el peso en memoria ronda los 16-18 GB, aunque no se detalla el desglose exacto. El runtime carga además pesos de draft y adaptadores.
- GPU recomendadas: se requiere CUDA (`--gpus all` en el ejemplo de Docker). No se especifican modelos concretos; por tamaño, cabría esperar A100 40/80 GB, H100 o RTX 4090 (24 GB) en configuración 4-bit ajustada.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) con cuantización 4-bit, aunque no está confirmado por el autor.
- Opciones de despliegue: exclusivamente el runtime Skyfall 1.1.0 vía contenedor Docker. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras. El arranque en frío tarda entre 20 y 90 segundos por el calentamiento de kernels CUDA.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (clasificadores de decisión calibrados sobre Gemma 4) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El modelo base es Gemma 4, cuyos términos de uso pueden imponer restricciones adicionales a la licencia Apache 2.0 declarada; conviene revisar las condiciones de Google antes de uso comercial.
- No se documentan idiomas soportados; el rendimiento en castellano o en idiomas distintos del inglés es desconocido.
- No hay datos de benchmarks ni evaluaciones independientes que permitan validar la calibración de las decisiones.
- El pipeline declarado es text-classification, pero el uso previsto es un endpoint propietario (`/v1/systemone`); la integración con librerías estándar de Hugging Face no está garantizada.
- El despliegue está atado al runtime Skyfall 1.1.0 y al contenedor Docker; no se ofrecen pesos para otras herramientas de inferencia.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible, aunque al derivar de un modelo generativo de gran tamaño es esperable cierta sensibilidad a sesgos del corpus original.
- La poda de atención retiene solo el 35 % del contexto en prompts largos, lo que puede degradar la precisión en tareas que requieren recuperar detalles distribuidos.
- El razonamiento selectivo está limitado a 320 tokens y 8,2 segundos, lo que puede ser insuficiente para problemas complejos.
- El número de descargas (66) y la ausencia de likes sugieren un modelo con escasa validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/minimodels-ai/decision-1-hard-candy
- Modelo base: https://huggingface.co/google/gemma-4-31b-it
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- No se han encontrado en la información disponible enlaces a papers, blogs, repositorios o demos adicionales.
