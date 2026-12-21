# BaireDon/plamo-3-translate-31b-QB-Mix-GGUF

## Resumen

BaireDon/plamo-3-translate-31b-QB-Mix-GGUF es una cuantización en formato GGUF de precisión mixta del modelo de traducción PLaMo 3 Translate 31B, desarrollado originalmente por Preferred Networks (PFN). El modelo base está especializado en traducción automática entre japones, ingles, coreano y ruso, y esta variante ha sido generada con el motor de cuantización propio del autor, QuantBase, bajo el esquema QB-Mix.

El interés de esta ficha radica en que ofrece una alternativa al GGUF oficial Q4_K_M publicado por PFN: con solo 0,64 GB adicionales (20,17 GB frente a 19,53 GB), el autor reporta una reducción del 51,0 % en la divergencia KL (KLD) respecto al modelo original en BF16 y una mejora de 3,6 puntos porcentuales en la coincidencia Top-1 de tokens. Esto la convierte en una opción relevante para quienes despliegan el modelo en entornos con VRAM limitada pero necesitan mayor fidelidad respecto al modelo original.

El modelo cuenta con 31.757.456.384 parámetros (aproximadamente 31,8 mil millones) y se distribuye bajo la licencia PLaMo Community License, que permite uso personal y no comercial sin registro, pero exige registro o acuerdo separado con Preferred Networks para uso comercial. Es una cuantización no oficial, no afiliada ni respaldada por PFN.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base PLaMo 3; arquitectura transformer segun nomenclatura PLaMo, detalle no confirmado en la informacion) |
| Parametros totales | 31.757.456.384 (~31,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso emplea -c 8192, pero no se confirma el maximo del modelo) |
| Tipos de cuantizacion | GGUF de precision mixta QB-Mix (5,05 bits por peso en capas lineales); el modelo base dispone de Q4_K_M oficial |
| Idiomas soportados | japones (ja), ingles (en), coreano (ko), ruso (ru) |
| Licencia | PLaMo Community License (uso personal/no comercial libre; comercial con registro) |
| Formato de pesos | GGUF (archivo unico `plamo-3-translate-31b-QB-Mix.gguf`, 20,17 GB) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base en la documentacion proporcionada. Los metadatos indican que el modelo base es pfnet/plamo-3-translate-31b, un modelo de traduccion de 31,8 mil millones de parametros con soporte para japones, ingles, coreano y ruso, y que esta variante es una cuantizacion derivada (base_model_relation: quantized).

La innovacion tecnica destacable de esta ficha es el proceso de cuantizacion: el autor emplea su propio motor, QuantBase, para producir un GGUF de precision mixta (QB-Mix) en lugar de una cuantizacion uniforme. Segun la model card, las capas lineales promedian 5,05 bits por peso, frente a los 4,89 bits por peso del Q4_K_M oficial. La evaluacion se realizo descuantizando ambos GGUF y ejecutandolos con el mismo forward pass de Transformers que el modelo original, sobre 32 secuencias de 1.024 tokens de traduccion coreano-ruso en formato de mensajeria (32.736 tokens puntuados). No se especifican datos de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Traduccion automatica entre japones, ingles, coreano y ruso, con formato de prompt especifico de PLaMo.
- Generacion de texto conversacional (el tag `conversational` esta presente en los metadatos).
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que facilita su despliegue en infraestructuras de inferencia estandar.
- Uso mediante llama.cpp con soporte para la arquitectura `plamo3`, incluyendo `llama-server`.
- Plantilla de chat oficial (`chat_template.jinja`) y tokenizador GGUF oficiales del modelo base.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Traduccion de mensajeria coreano-ruso: el escenario evaluado por el autor (32 secuencias de 1.024 tokens en formato de mensajeria) demuestra que el modelo esta optimizado para traduccion de conversaciones cortas y medianas; QB-Mix mantiene una coincidencia Top-1 del 89,9 % con el original, adecuada para chats en tiempo real.
- Atencion al cliente multilingue en japones e ingles: el modelo puede gestionar conversaciones multi-turno gracias a su plantilla de chat oficial y a su soporte de los cuatro idiomas, con la ventaja de que el GGUF de 20,17 GB cabe en GPUs de consumo alta.
- Localizacion de documentacion tecnica entre japones, coreano y ruso: al ser un modelo de 31,8B con cuantizacion de 5 bits, ofrece un equilibrio entre calidad y huella de memoria para traducir lotes de documentos en servidores con una sola GPU de 24 GB.
- Despliegue en entornos con VRAM limitada: frente al BF16 original (63,52 GB), QB-Mix reduce el peso a 20,17 GB, lo que permite ejecutar el modelo en una RTX 4090 o similar con `-ngl 99` y contexto de 8.192 tokens, segun el ejemplo de la model card.
- Evaluacion comparativa de tecnicas de cuantizacion: investigadores pueden usar esta ficha como referencia reproducible (KLD, Top-1/5/10 agreement) para medir el impacto de la precision mixta frente a Q4_K_M en tareas de traduccion.
- Integracion en pipelines de traduccion por lotes con llama-server: el ejemplo `llama-server -m plamo-3-translate-31b-QB-Mix.gguf -c 8192 -ngl 99` permite exponer el modelo como API compatible con endpoints, integrarlo en flujos de procesamiento de textos multilingues.
- Traduccion de soporte tecnico japones-ruso: para empresas con clientes en ambos mercados, el modelo cubre el par japones-ruso, poco frecuente en modelos abiertos de este tamano.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad respecto al modelo original (BF16), no benchmarks academicos estandar (MMLU, HumanEval, etc.):

| Metrica | Original (BF16) | Q4_K_M oficial | QB-Mix |
|---|---:|---:|---:|
| Tamano GGUF | 63,52 GB | 19,53 GB | 20,17 GB |
| Bits por peso (capas lineales) | 16 | 4,89 | 5,05 |
| Logit KLD vs original (menor es mejor) | 0 | 0,302 | 0,148 |
| Coincidencia Top-1 | 100 % | 86,3 % | 89,9 % |
| Coincidencia Top-5 | 100 % | 84,7 % | 88,3 % |
| Coincidencia Top-10 | 100 % | 85,2 % | 88,7 % |

Segun el autor, QB-Mix reduce la KLD un 51,0 % y aumenta la coincidencia Top-1 en 3,6 puntos porcentuales respecto al Q4_K_M oficial, con un coste de solo 0,64 GB adicionales. La evaluacion se realizo sobre 32 secuencias x 1.024 tokens de traduccion coreano-ruso (32.736 tokens puntuados).

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF pesa 20,17 GB; con overhead de contexto (8.192 tokens) y buffers de llama.cpp, se estima un consumo en torno a 22-24 GB de VRAM para descarga completa en GPU (`-ngl 99`).
- GPU recomendadas: RTX 4090 (24 GB) para descarga completa con contexto moderado; A100 40/80 GB, H100 o RTX A6000 (48 GB) para contextos mas largos o mayor concurrencia.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con `-ngl 99` y contexto de 8.192 tokens segun el ejemplo oficial; en GPUs de 16 GB requeriria descarga parcial a CPU o contexto reducido.
- Opciones de despliegue: llama.cpp (build con soporte `plamo3`), `llama-server` para API compatible con endpoints; no se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Notas |
|---|---|---|---|---|---|
| BaireDon/plamo-3-translate-31b-QB-Mix-GGUF | 31,8B | no disponible | GGUF, 20,17 GB | PLaMo Community License | KLD 0,148 vs BF16; Top-1 89,9 % |
| pfnet/plamo-3-translate-31b-GGUF (Q4_K_M oficial) | 31,8B | no disponible | GGUF, 19,53 GB | PLaMo Community License | KLD 0,302; Top-1 86,3 % |
| pfnet/plamo-3-translate-31b (BF16 original) | 31,8B | no disponible | BF16, 63,52 GB | PLaMo Community License | Referencia; KLD 0 |
| Otros modelos de traduccion de ~30B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion |

La comparativa directa mas relevante es frente al Q4_K_M oficial y al BF16 original del mismo modelo base; no se proporcionan datos de modelos de traduccion alternativos de tamano similar.

## Limitaciones y advertencias

- Es una cuantizacion no oficial: no esta afiliada ni respaldada por Preferred Networks, Inc.
- Licencia restrictiva para uso comercial: la PLaMo Community License exige registro con Preferred Networks o acuerdo separado segun ingresos; el uso personal, academico y no comercial es libre sin registro.
- Idiomas limitados a japones, ingles, coreano y ruso; no se documenta soporte para castellano ni otros idiomas.
- Riesgo de alucinacion y deriva respecto al original: aunque QB-Mix mejora la fidelidad frente a Q4_K_M, la coincidencia Top-1 es del 89,9 %, lo que implica un 10,1 % de discrepancias en la distribucion de siguiente token respecto al BF16.
- La evaluacion de fidelidad se limita a un unico dominio (traduccion coreano-ruso en formato de mensajeria) y a 32.736 tokens; el comportamiento en otros pares de idiomas o dominios no esta verificado.
- Requiere una build de llama.cpp con soporte `plamo3`; versiones sin ese soporte no cargaran el modelo.
- Longitud de contexto maxima no confirmada: el ejemplo usa 8.192 tokens, pero no se especifica el limite real del modelo base.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso; no debe asumirse su disponibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BaireDon/plamo-3-translate-31b-QB-Mix-GGUF
- Modelo base: https://huggingface.co/pfnet/plamo-3-translate-31b
- GGUF oficial Q4_K_M: https://huggingface.co/pfnet/plamo-3-translate-31b-GGUF
- Licencia PLaMo Community (ingles): https://plamo.preferredai.jp/info/plamo-community-license-en
- Licencia PLaMo Community (japones): https://plamo.preferredai.jp/info/plamo-community-license-ja
- Seccion de licencia del modelo base: https://huggingface.co/pfnet/plamo-3-translate-31b#license
