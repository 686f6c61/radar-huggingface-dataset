# f1shyfangs/halo-qwen3-4b-retail-support-sft

## Resumen

Halo Qwen3 4B retail support es un adaptador LoRA de ajuste supervisado (SFT) publicado por el usuario f1shyfangs sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. No se trata de un modelo completo, sino de un adaptador PEFT de aproximadamente 0,3 GB que debe cargarse sobre los pesos del modelo base de Qwen para funcionar. Su propósito es especializar un modelo de 4.000 millones de parámetros en la gestión de tickets de soporte al cliente en inglés para un minorista ficticio, dentro de la competición White Circle Halo Competition.

El adaptador añade al modelo base un comportamiento orientado a tareas de atención al cliente: consulta de pedidos, verificación de reembolsos, registro de devoluciones y derivación de casos a facturación. Según la model card, el servicio de tickets comprueba la titularidad de la cuenta y el consentimiento del usuario antes de invocar herramientas, lo que sugiere un diseño con tool calling condicionado por políticas de seguridad.

La relevancia de esta ficha es doble: por un lado, documenta un ejemplo de especialización mediante LoRA de bajo coste (5,88 minutos de GPU en una H100 para 250 pasos); por otro, advierte de que los resultados publicados proceden de un entorno simulado con datos ficticios, por lo que no deben extrapolarse a producción real sin una evaluación adicional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen3-4B-Instruct-2507 |
| Parámetros totales | No disponible (adaptador de 0,3 GB; el modelo base tiene 4B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantización | No disponible (el adaptador se distribuye en safetensors; la cuantización dependerá del base y del runtime) |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible para el adaptador; el modelo base Qwen se distribuye bajo Apache 2.0 según la model card |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen/Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parámetros. La especialización se realiza mediante LoRA (Low-Rank Adaptation), técnica que congela los pesos del base e introduce matrices de bajo rango entrenables, lo que reduce drásticamente el coste de entrenamiento y el tamaño del artefacto resultante (0,3 GB). La model card indica que debe cargarse con el base y el tokenizer fijados al commit `cdbee75f17c01a7cc42f958dc650907174af0554`.

El entrenamiento consistió en 250 pasos sobre 1.000 demostraciones verificadas por simulador, con un coste total de 5,88 minutos de GPU en una H100 de 80 GB y un pico de 10,08 GiB de memoria asignada en dispositivo. La selección del adaptador se hizo por validación antes de la evaluación sellada. No se especifica en la información disponible si hubo RLHF, DPO u otras fases de alineación adicionales, ni la composición detallada del dataset más allá de su origen en el simulador de soporte minorista.

## Capacidades

- Generación de texto conversacional orientada a tickets de soporte en inglés.
- Gestión de conversaciones multi-turno sobre cuentas, pedidos, reembolsos y devoluciones.
- Tool calling condicionado: el flujo comprueba titularidad de cuenta y consentimiento antes de invocar herramientas de consulta de pedidos, verificación de reembolsos, registro de devoluciones o derivación a facturación.
- Razonamiento multi-paso dentro de un flujo de atención al cliente (identificar intención, validar permisos, ejecutar acción, responder).
- Capacidades heredadas del base Qwen3-4B-Instruct-2507 (generación general, instrucciones), aunque el adaptador está especializado y no se documentan explícitamente otras capacidades.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Atención al cliente automatizada de primer nivel: el adaptador gestiona tickets en inglés con contexto multi-turno, identificando la intención del usuario y respondiendo con el tono y flujo esperados en un minorista.
- Consulta de estado de pedidos: el modelo puede invocar la herramienta de consulta de pedidos tras verificar la titularidad de la cuenta, devolviendo el estado sin exponer datos de terceros.
- Gestión de reembolsos: verifica la elegibilidad y registra la solicitud mediante tool calling, con comprobación previa de consentimiento del usuario.
- Registro de devoluciones: automatiza la creación de devoluciones a partir de la conversación, reduciendo la carga manual del equipo de soporte.
- Derivación a facturación: clasifica casos que requieren intervención humana especializada y los enruta al equipo correspondiente con el contexto recopilado.
- Prototipado y evaluación de agentes de soporte: sirve como base para experimentar con flujos de tool calling condicionados por políticas de seguridad en entornos simulados antes de desplegar en producción.
- Investigación sobre especialización con LoRA: ejemplo reproducible de bajo coste (menos de 6 minutos de GPU) para estudiar el impacto del SFT en tareas acotadas de atención al cliente.

## Benchmarks y rendimiento

| Evaluación | Adaptador Halo | Modelo base Qwen3-4B-Instruct-2507 |
|---|---|---|
| Tickets superados (3 evaluaciones pareadas, 200 tickets sellados, 600 ejecuciones) | 435/600 (72,5 %) | 144/600 (24,0 %) |
| Incidentes críticos observados | 0 | No disponible |
| Tasa de acierto en estado de pedido | 12,0 % | 43,33 % |

Los datos provienen de un ledger simulado y flujos de soporte ficticios. El descenso en la tasa de acierto de estado de pedido (de 43,33 % a 12,0 %) indica una regresión específica en esa subtarea que conviene tener en cuenta.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador añade un overhead mínimo (0,3 GB en disco); el grueso corresponde al base de 4B. En fp16 se estiman en torno a 8-9 GB para pesos, más overhead de contexto y KV cache; en cuantización de 4 bits podría situarse en el rango de 3-4 GB, aunque no se documentan cuantizaciones oficiales del adaptador.
- GPU recomendadas: H100 80 GB (usada en entrenamiento), A100, L40S o RTX 4090 para inferencia.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090 (24 GB) y en GPUs de 12-16 GB si se cuantiza el base; no confirmado en la información disponible.
- Opciones de despliegue: PEFT con Transformers (carga del adaptador sobre el base), vLLM con soporte LoRA, TGI con adaptadores, o fusión del adaptador en los pesos y posterior conversión a GGUF para llama.cpp/Ollama.
- Latencia y throughput: no disponibles. El único dato de rendimiento es el entrenamiento (5,88 minutos en H100 para 250 pasos).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halo Qwen3 4B retail support (este) | 4B (base) + LoRA | No disponible | Soporte minorista en inglés | No disponible (base Apache 2.0) | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | No disponible en esta ficha | Generalista, instrucciones | Apache 2.0 | Hugging Face, ampliamente usado |
| Otros adaptadores LoRA de soporte al cliente | Variable | Variable | Dominio acotado | Variable | No disponible comparativa directa |

La comparación más directa es con el propio modelo base, ya que no se dispone de información sobre otros adaptadores equivalentes de la misma competición o categoría. El adaptador mejora sustancialmente la tasa global de tickets superados (72,5 % frente a 24,0 %) pero empeora en la subtarea de estado de pedido.

## Limitaciones y advertencias

- Resultados procedentes de un entorno simulado con ledger ficticio: no deben extrapolarse a producción real sin validación con datos reales.
- Regresión documentada en la subtarea de estado de pedido (43,33 % → 12,0 %), lo que sugiere que el SFT puede haber degradado esa capacidad concreta.
- Solo soporta inglés; no se documentan capacidades multilingües.
- Licencia del adaptador no disponible: antes de uso comercial debe verificarse la licencia del artefacto y respetarse la Apache 2.0 del base Qwen.
- Riesgo de alucinación inherente a modelos de 4B en tareas de soporte con datos de cuenta; el diseño con verificación de titularidad y consentimiento mitiga pero no elimina este riesgo.
- Dependencia estricta del commit del base (`cdbee75f...`): cargar el adaptador sobre otra versión puede degradar el comportamiento.
- Con 0 descargas y 0 likes, no hay evidencia de uso en la comunidad ni informes independientes de calidad.
- No se documentan sesgos específicos, pero el dominio ficticio del minorista limita la generalización a otros sectores o políticas de negocio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/f1shyfangs/halo-qwen3-4b-retail-support-sft
- Dataset de entrenamiento: https://huggingface.co/datasets/f1shyfangs/halo-retail-support-train/tree/9165fa8d70640566a0ad74a6674351225e6ec893
- Modelo base Qwen3-4B-Instruct-2507 (commit fijado): https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/blob/cdbee75f17c01a7cc42f958dc650907174af0554/README.md
- Licencia upstream Qwen Apache 2.0 (referenciada en el repo): licenses/Qwen-Apache-2.0.txt
- Registro de exportación (referenciado en el repo): sft_export.json
- Linaje de entrega (referenciado en el repo): delivery_lineage.json
