# ebilal79/vela-router-v2.6

## Resumen

vela-router-v2.6 es un modelo de enrutamiento (router) de 0,38B parámetros, afinado a partir de `vllm-sr/vela3-fast` por el usuario `ebilal79`, orientado a la gestión de pedidos telefónicos en restaurantes. Su función es, para cada turno del cliente, predecir si el pedido cambia y qué ediciones concretas deben aplicarse sobre la cesta, actuando como filtro de conversación intrascendente (small-talk filter).

El modelo se integra en el paquete `basket_model` del repositorio `enkira-ai/transaction-decision-model`, concretamente en la clase `SmallTalkFilter`. El filtro descarta un turno cuando la confianza de "sin cambio" alcanza al menos `0,9999575614929199`; sobre 151 llamadas registradas, omitió 638 turnos, de los cuales 7 correspondían a pedidos reales. Se trata, por tanto, de un componente de decisión muy especializado y de tamaño reducido, más que de un modelo generativo de propósito general.

El repositorio ocupa 1,5 GB e incluye los pesos (`best.pt`) y un fichero de calibración de confianza (`best.confidence.json`) que el cargador verifica contra los pesos. No se dispone de información sobre arquitectura interna, contexto, idiomas ni licencia en la documentación proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `vllm-sr/vela3-fast`, arquitectura no especificada) |
| Parámetros totales | 0,38B |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `best.pt` (PyTorch) + `best.confidence.json` (calibración de confianza) |

## Arquitectura y entrenamiento

El modelo deriva de `vllm-sr/vela3-fast` mediante un proceso de fine-tuning identificado como `vela-router-7163` y etiquetado como "Contract 4.1 router". La documentación no detalla la arquitectura interna del modelo base (transformer, MoE u otra), ni el número de tokens de entrenamiento, ni la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO.

La innovación destacable es operativa más que arquitectónica: el modelo emite, por turno, una predicción de cambio/no cambio junto con las ediciones a aplicar, y se acompaña de un fichero de calibración (`best.confidence.json`) que el cargador comprueba contra el hash de los pesos para garantizar coherencia. El umbral de confianza para descartar un turno (`0,9999575614929199`) es un parámetro operativo crítico del sistema.

## Capacidades

- Predicción por turno de si el pedido del cliente cambia o no.
- Predicción de las ediciones concretas a aplicar sobre la cesta cuando hay cambio.
- Filtrado de conversación intrascendente (small-talk) mediante umbral de confianza sobre la clase "sin cambio".
- Integración con el paquete `basket_model` (`SmallTalkFilter`) de `enkira-ai/transaction-decision-model`.
- Verificación de integridad de pesos mediante SHA-256 y calibración de confianza asociada.
- No se documentan capacidades de generación de texto libre, razonamiento general, código, matemáticas, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Atención telefónica en restaurantes: el modelo decide en cada turno si el cliente está modificando su pedido o simplemente conversando, permitiendo que el sistema ignore turnos irrelevantes y reduzca el coste de procesamiento posterior.
- Filtrado previo en pipelines de toma de pedidos por voz: al descartar turnos con confianza de "sin cambio" superior al umbral configurado, se evita invocar modelos mayores o lógica de negocio innecesaria.
- Edición incremental de la cesta: cuando se detecta cambio, el modelo propone las ediciones concretas (añadir, quitar o modificar ítems) que el sistema aplica sobre el estado del pedido.
- Reducción de falsos positivos en sistemas de diálogo: el umbral calibrado permite ajustar el compromiso entre turnos omitidos y pedidos reales perdidos (en la evaluación registrada, 638 turnos omitidos con 7 pedidos reales afectados).
- Integración en asistentes de pedido multi-turno: sirve como capa de decisión ligera (0,38B) entre el reconocimiento de voz y la lógica transaccional.
- Control de calidad y auditoría: el fichero de calibración y el hash de pesos permiten verificar que el modelo desplegado coincide con el calibrado antes de ponerlo en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de evaluación proporcionado es operativo: sobre 151 llamadas registradas, el filtro omitió 638 turnos, 7 de ellos pedidos reales, con un umbral de confianza de no-cambio de `0,9999575614929199`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 0,38B parámetros, la inferencia en precisión completa ocuparía del orden de 1-2 GB de pesos, y menos con cuantización, pero no se documentan requisitos oficiales.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: previsiblemente sí por tamaño, pero no confirmado en la documentación.
- Opciones de despliegue: carga mediante el paquete `basket_model` de `enkira-ai/transaction-decision-model`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo es un router especializado de dominio (pedidos de restaurante) y no un modelo generativo de propósito general, por lo que la comparación con alternativas de la misma categoría requeriría datos no disponibles.

## Limitaciones y advertencias

- Licencia no disponible: no puede confirmarse el uso comercial sin consultar al autor.
- Idiomas soportados no disponibles: no se garantiza cobertura multilingüe.
- Longitud de contexto no disponible: se desconoce cuántos turnos o tokens puede considerar el modelo.
- Riesgo de omisión de pedidos reales: en la evaluación registrada, 7 de 638 turnos omitidos correspondían a pedidos reales, lo que implica un riesgo de pérdida de cambios en la cesta si el umbral se relaja.
- Dependencia fuerte del paquete `basket_model` y de la calibración `best.confidence.json`: el modelo no es autónomo sin ese entorno.
- Sesgos conocidos: no documentados.
- Riesgo de alucinación: no evaluado en la documentación; el modelo no es generativo de texto libre, pero puede emitir ediciones incorrectas.
- Caveat de producción: el umbral de confianza es un parámetro crítico y debe validarse con datos propios antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/ebilal79/vela-router-v2.6
- Modelo base: https://huggingface.co/vllm-sr/vela3-fast
- Repositorio de integración: `enkira-ai/transaction-decision-model` (referenciado en la model card; no se proporciona URL directa)
