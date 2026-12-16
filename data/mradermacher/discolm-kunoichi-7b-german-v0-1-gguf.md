# mradermacher/discolm-kunoichi-7b-german-v0.1-GGUF

## Resumen

`discolm-kunoichi-7b-german-v0.1-GGUF` es la version cuantizada en formato GGUF del modelo `discolm-kunoichi-7b-german-v0.1`, un modelo de lenguaje de 7.241.732.096 parametros (~7,24 B) construido mediante tecnicas de merge con mergekit sobre una base de arquitectura Mistral. El modelo original lo publica el usuario `Blizado`, y esta variante cuantizada la genera `mradermacher`, un conocido distribuidor de cuantizaciones GGUF para modelos open source.

El modelo esta orientado a generacion de texto conversacional en aleman e ingles, con enfasis declarado en roleplay y chat, empleando el formato de plantilla ChatML. Su relevancia practica reside en que permite ejecutar localmente un modelo de ~7 B especializado en aleman con requisitos de memoria moderados gracias a las cuantizaciones de 2,8 GB (Q2_K) a 7,8 GB (Q8_0), lo que lo hace apto para GPUs de consumo.

La informacion disponible sobre el modelo es limitada: la model card es una plantilla generica de cuantizacion de `mradermacher` y no incluye detalles sobre datos de entrenamiento, benchmarks ni licencia explicita, por lo que varias especificaciones se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Mistral (segun tags de la model card; detalles de capas y dimensiones no disponibles) |
| Parametros totales | 7.241.732.096 (~7,24 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Aleman (de) e ingles (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (tambien existe el modelo base en formato transformers/Hugging Face) |

## Arquitectura y entrenamiento

El modelo deriva de una base Mistral de ~7,24 B de parametros, segun los tags `mistral` y `mergekit` de la model card. La etiqueta `merge` indica que el modelo se ha construido fusionando pesos de otros modelos mediante mergekit, una tecnica habitual para combinar capacidades de varios modelos fine-tuneados sin necesidad de un entrenamiento adicional completo. El modelo original (`Blizado/discolm-kunoichi-7b-german-v0.1`) es el resultado de ese merge, y esta ficha corresponde a la cuantizacion posterior en GGUF realizada por `mradermacher`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla que modelos concretos se fusionaron para producir el modelo base. La model card de esta variante GGUF es una plantilla generica de cuantizacion y no aporta detalles tecnicos adicionales sobre el entrenamiento.

## Capacidades

- Generacion de texto conversacional en aleman e ingles, con enfasis en dialogos multi-turno.
- Orientacion a roleplay y chat, segun los tags `roleplay` y `chat`.
- Compatibilidad con el formato de plantilla ChatML.
- Compatibilidad con endpoints de inferencia (tag `endpoints_compatible`).
- Capacidad de ejecucion local mediante llama.cpp y derivados (Ollama, LM Studio, etc.) gracias al formato GGUF.
- No hay evidencia en la informacion disponible de soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- **Asistentes conversacionales en aleman**: el modelo puede gestionar conversaciones multi-turno en aleman con un formato ChatML, adecuado para prototipos de chatbots locales que necesiten privacidad y no dependan de APIs externas.
- **Roleplay y entretenimiento**: los tags `roleplay` y `chat` indican que el modelo se ha orientado a personajes conversacionales; puede usarse en aplicaciones de ficcion interactiva o juegos de rol de texto en aleman.
- **Ejecucion local en equipos de consumo**: las cuantizaciones Q4_K_M (4,5 GB) permiten desplegar el modelo en GPUs de 8 GB o en CPU con llama.cpp, ideal para desarrolladores que quieran experimentar sin infraestructura en la nube.
- **Traduccion asistida aleman-ingles en entornos privados**: al soportar ambos idiomas, puede emplearse en tareas de traduccion o reescritura bilingue en pipelines locales donde no se quiera enviar datos a servicios externos.
- **Generacion de texto en aplicaciones de escritorio**: integrable via llama.cpp u Ollama en aplicaciones de escritorio o plugins de editores para asistencia de escritura en aleman.
- **Prototipado de investigacion sobre merges**: al ser un modelo construido con mergekit, sirve como caso de estudio para investigadores que quieran evaluar el efecto de fusiones de modelos en tareas conversacionales en aleman.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia** (segun cuantizacion, con overhead adicional de contexto y KV cache):
  - Q2_K (2,8 GB): ~3,5-4 GB de VRAM.
  - Q3_K_M (3,6 GB): ~4,5-5 GB.
  - Q4_K_M (4,5 GB): ~5,5-6 GB, opcion recomendada por el autor de la cuantizacion.
  - Q5_K_M (5,2 GB): ~6-7 GB.
  - Q6_K (6,0 GB): ~7-8 GB.
  - Q8_0 (7,8 GB): ~9-10 GB.
  - f16 (14,6 GB): ~16 GB o mas.
- **GPU recomendadas**: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100, H100. Cualquier GPU con 8 GB o mas puede ejecutar cuantizaciones Q4 o inferiores.
- **Cabe en GPU de consumo**: si, en tarjetas de 8 GB o mas con cuantizaciones Q4_K_M o inferiores; en tarjetas de 6 GB con Q3 o Q2.
- **Opciones de despliegue**: llama.cpp, Ollama, LM Studio, text-generation-webui, y cualquier runtime compatible con GGUF. No se menciona soporte de vLLM o TGI para esta variante GGUF.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| discolm-kunoichi-7b-german-v0.1-GGUF | ~7,24 B | no disponible | de, en | no disponible | GGUF en Hugging Face |
| DiscoLM German 7B (modelo base de la familia) | ~7 B | no disponible | de, en | no disponible | Hugging Face |
| Llama 3.1 8B Instruct | ~8 B | 128 K | multilingue | Llama 3.1 Community License | Hugging Face, GGUF, amplio ecosistema |
| Mistral 7B Instruct v0.3 | ~7,24 B | 32 K | en (principal), multilingue parcial | Apache 2.0 | Hugging Face, GGUF, amplio ecosistema |

Nota: la comparativa con DiscoLM German 7B se basa en la pertenencia a la misma familia de modelos; los datos de contexto y licencia de los modelos alemanes de la familia DiscoLM no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- **Licencia no disponible**: la model card no especifica licencia, lo que impide confirmar si el uso comercial esta permitido. Es imprescindible consultar el modelo base (`Blizado/discolm-kunoichi-7b-german-v0.1`) antes de usarlo en produccion.
- **Riesgo de alucinacion**: al ser un modelo de ~7 B orientado a roleplay y chat, es probable que genere contenido inventado en tareas factuales; no se han publicado evaluaciones que cuantifiquen este riesgo.
- **Idiomas limitados**: solo se declaran aleman e ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- **Contexto desconocido**: no se especifica la longitud de contexto, lo que dificulta planificar aplicaciones que requieran ventanas largas.
- **Modelo derivado de merge**: al construirse mediante mergekit, su comportamiento puede ser menos predecible que el de un modelo entrenado de forma convencional; no hay documentacion sobre los modelos fusionados.
- **Cuantizaciones de baja precision**: las variantes Q2_K y Q3_K pueden degradar notablemente la calidad; el autor recomienda Q4_K_M o superiores.
- **Sin benchmarks**: no hay datos publicados que permitan comparar su rendimiento con otros modelos.
- **Fecha de creacion**: el modelo se publico en diciembre de 2024 y la cuantizacion tiene actualizaciones posteriores; conviene verificar la version mas reciente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/discolm-kunoichi-7b-german-v0.1-GGUF
- Modelo base: https://huggingface.co/Blizado/discolm-kunoichi-7b-german-v0.1
- Pagina de descargas del autor: https://hf.tst.eu/model#discolm-kunoichi-7b-german-v0.1-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
