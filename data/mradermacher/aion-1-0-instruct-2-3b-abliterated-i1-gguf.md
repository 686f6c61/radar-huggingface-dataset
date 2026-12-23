# mradermacher/Aion-1.0-Instruct-2.3B-Abliterated-i1-GGUF

## Resumen

Aion-1.0-Instruct-2.3B-Abliterated-i1-GGUF es una cuantizacion en formato GGUF, generada por mradermacher, del modelo OpenIntelligenceNet/Aion-1.0-Instruct-2.3B-Abliterated. Se trata de un modelo de lenguaje de 2.288.831.488 parametros (aproximadamente 2,3B) orientado a generacion de texto y conversacion, con ajuste instructivo y una variante "abliterated" (orientada a reducir los rechazos del modelo, tambien etiquetada como uncensored). El repositorio ofrece un amplio conjunto de cuantizaciones con metodo imatrix/weighted, desde IQ1_S hasta Q6_K, pensadas para ejecucion en CPU y GPU de consumo.

El modelo esta pensado para despliegues ligeros: su tamano permite ejecutarlo en equipos sin GPU dedicada o con VRAM limitada, y el formato GGUF lo hace compatible con llama.cpp, Ollama y otros runners locales. La licencia es MIT, lo que facilita su uso comercial y su integracion en aplicaciones. La informacion publicada no incluye detalles sobre arquitectura interna, longitud de contexto, datos de entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 2.288.831.488 (aproximadamente 2,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con cuantizaciones i1 (imatrix/weighted): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q2_K, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K, entre otras |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizaciones i1); el modelo base esta en formato transformers/HF |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo (tipo de transformer, atencion, capas, dimensiones) en la informacion disponible. Los metadatos del Hub indican que el modelo base es OpenIntelligenceNet/Aion-1.0-Instruct-2.3B-Abliterated, con aproximadamente 2,3B de parametros, y que esta version es una cuantizacion GGUF con metodo imatrix/weighted generada por mradermacher.

Tampoco se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La etiqueta "abliterated" sugiere que el modelo base fue modificado para reducir los rechazos (uncensored), pero no se detalla el procedimiento. La cuantizacion imatrix busca preservar mejor la calidad en cuantizaciones de baja precision respecto a las cuantizaciones estaticas.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, etiqueta conversational).
- Ajuste instructivo: el modelo esta orientado a seguir instrucciones.
- Variante abliterated/uncensored: reduce los rechazos en comparacion con el modelo base.
- Ejecucion en CPU y GPU de consumo gracias al formato GGUF y al tamano reducido.
- Soporte de cuantizaciones de baja precision (hasta IQ1_S) para entornos con muy poca memoria.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.

## Casos de uso

- Chat local en portatiles sin GPU: el modelo cabe en cuantizaciones Q4_K_M (1,6 GB) o Q5_K_M (1,8 GB) y puede ejecutarse con llama.cpp u Ollama en CPU, ofreciendo un asistente conversacional sin conexion.
- Prototipado rapido de aplicaciones conversacionales: al ser un modelo pequeno y con licencia MIT, permite iterar en desarrollo con coste de infraestructura minimo antes de escalar a modelos mayores.
- Generacion de texto en dispositivos edge: su tamano permite integrarlo en Raspberry Pi o mini-PC con cuantizaciones IQ3/IQ4 para tareas de generacion de texto o resumen de documentos cortos.
- Filtrado y clasificacion de texto en pipelines locales: puede usarse para tareas de etiquetado o reformulacion en entornos con requisitos de privacidad, ya que no requiere enviar datos a la nube.
- Experimentacion con modelos abliterated: util para investigacion sobre seguridad, alineamiento y comportamiento de modelos sin censura en un entorno controlado.
- Evaluacion de cuantizaciones: el repositorio incluye un amplio rango de cuantizaciones (desde 0,8 GB hasta 1,8 GB), lo que permite comparar calidad y rendimiento segun el nivel de compresion en un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0-1,8 GB segun cuantizacion (IQ2_M ~1,0 GB, Q4_K_M ~1,6 GB, Q5_K_M ~1,8 GB, Q6_K no incluido en la lista de tamanos proporcionada pero superior a Q5_K_M).
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM es suficiente; el modelo cabe en GPU de consumo como GTX 1650, RTX 3050, RTX 4060 o superiores. Tambien puede ejecutarse en CPU sin GPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 2 GB o mas de VRAM.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. El modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas (contexto, arquitectura) para comparar con alternativas de forma rigurosa. Como referencia de categoria, modelos de tamano similar (aproximadamente 2-3B) incluyen Qwen2.5-3B, Llama-3.2-3B y Phi-3-mini, pero no se dispone de datos comparativos en la informacion proporcionada para establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Aion-1.0-Instruct-2.3B-Abliterated-i1-GGUF | ~2,3B | no disponible | MIT | GGUF (Hugging Face) |
| Qwen2.5-3B | ~3B | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha |
| Llama-3.2-3B | ~3B | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha |
| Phi-3-mini | ~3,8B | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha |

## Limitaciones y advertencias

- La variante abliterated/uncensored puede producir contenido que el modelo base rechazaria; no es adecuada para aplicaciones que requieran filtros de seguridad estrictos sin una capa adicional de moderacion.
- Riesgo de alucinacion: al ser un modelo de 2,3B, la fiabilidad factual es limitada; no se han publicado evaluaciones que cuantifiquen este riesgo.
- Idioma: la model card indica soporte solo de ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Longitud de contexto: no disponible; no se puede asumir una ventana larga.
- Licencia MIT: permite uso comercial, pero el modelo base y la modificacion abliterated pueden tener implicaciones eticas y legales segun el uso; se recomienda revision propia antes de produccion.
- No se dispone de informacion sobre sesgos conocidos ni sobre el proceso de entrenamiento del modelo base.
- Las cuantizaciones de muy baja precision (IQ1_S, IQ1_M, IQ2_XXS) degradan notablemente la calidad; la propia model card las etiqueta como "for the desperate" o "very low quality".

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Aion-1.0-Instruct-2.3B-Abliterated-i1-GGUF
- Modelo base: https://huggingface.co/OpenIntelligenceNet/Aion-1.0-Instruct-2.3B-Abliterated
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Aion-1.0-Instruct-2.3B-Abliterated-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Aion-1.0-Instruct-2.3B-Abliterated-i1-GGUF
- Referencia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
