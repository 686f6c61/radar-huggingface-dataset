# mradermacher/Gemma-4-E2B-Uncensored-GGUF

## Resumen

Gemma-4-E2B-Uncensored-GGUF es la distribucion en formato GGUF del modelo Gemma-4-E2B-Uncensored, publicado por el usuario AgenticMonarch y cuantizado por mradermacher. Se trata de una variante "uncensored" (sin el alineamiento de seguridad habitual) derivada de la familia Gemma 4 de Google, en su variante E2B. El repositorio ofrece unicamente pesos cuantizados en GGUF para inferencia local, no los pesos originales en safetensors.

El modelo cuenta con 4.628.569.635 parametros totales segun los metadatos de safetensors del repositorio base, lo que lo situa en la gama de modelos pequenos-medianos aptos para hardware de consumo. La nomenclatura "E2B" sugiere una variante de eficiencia de la familia Gemma 4, aunque la model card no detalla la arquitectura interna ni la longitud de contexto.

Su relevancia practica reside en que permite ejecutar un modelo de la familia Gemma 4 sin restricciones de alineamiento en equipos locales mediante llama.cpp u Ollama, con cuantizaciones desde Q2_K (3,1 GB) hasta f16 (9,4 GB). No obstante, la informacion publicada es muy escasa: no hay benchmarks, no se especifica licencia y la model card se limita a listar los ficheros cuantizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Gemma 4, variante E2B; detalles no publicados) |
| Parametros totales | 4.628.569.635 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors solo en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la documentacion proporcionada. Por la nomenclatura y la familia a la que pertenece (Gemma 4, variante E2B), cabe esperar un transformer decoder-only, pero la model card no confirma ni detalla capas, atencion, ni si emplea mezcla de expertos. Tampoco se especifican los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La unica informacion tecnica relevante es el proceso de cuantizacion realizado por mradermacher: cuantizaciones estaticas (no imatrix) generadas a partir del modelo base AgenticMonarch/Gemma-4-E2B-Uncensored, con un proceso de conversion a formato HF y posterior cuantizacion GGUF. Existe una version con cuantizaciones ponderadas/imatrix en un repositorio separado. La presencia de ficheros mmproj (multi-modal supplement) indica que el modelo base incorpora capacidades multimodales, presumiblemente vision.

## Capacidades

- Generacion de texto conversacional en ingles.
- Capacidades multimodales: la presencia de ficheros mmproj sugiere soporte de entrada de imagenes (vision), aunque no se detalla en la model card.
- Modelo "uncensored": sin el alineamiento de seguridad estandar de la familia Gemma, lo que permite generar contenido que los modelos alineados rechazarian.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Uso conversacional multi-turno (tag conversational).
- No se documenta soporte explicito de tool calling, function calling, agentes ni modo de razonamiento extendido.
- Capacidades multilingues: limitadas al ingles segun los metadatos.

## Casos de uso

- Experimentacion con modelos sin alineamiento: investigadores que estudian el comportamiento de modelos sin las capas de rechazo pueden desplegar esta variante en local para analizar sesgos y respuestas en dominios sensibles.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que requiera tematicas adultas o violentas que los modelos alineados suelen declinar, ejecutandose en hardware de consumo.
- Prototipado de asistentes conversacionales en ingles: gracias al formato GGUF y a las cuantizaciones Q4_K (3,5 GB), se puede integrar en aplicaciones de escritorio o moviles con llama.cpp.
- Analisis de imagenes en local: los ficheros mmproj permiten usar el modelo como asistente multimodal para describir o razonar sobre imagenes sin enviar datos a la nube.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece un espectro amplio de cuantizaciones (de Q2_K a f16) que permite medir el impacto de la cuantizacion en la calidad de salida.
- Despliegue en entornos aislados: al ser un modelo pequeno (4,6B parametros) y en GGUF, encaja en escenarios de air-gapped o sin conectividad donde no se puede usar una API en la nube.
- Fine-tuning o destilacion como base: al estar disponible el modelo base en safetensors, se puede partir de el para ajustes especificos antes de cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, aproximada segun tamano de fichero):
  - Q2_K: ~3,1 GB
  - Q3_K_S / Q3_K_M / Q3_K_L / IQ4_XS: ~3,2-3,4 GB
  - Q4_K_S / Q4_K_M: ~3,5 GB
  - Q5_K_S / Q5_K_M: ~3,7 GB
  - Q6_K: ~3,9 GB
  - Q8_0: ~5,0 GB
  - f16: ~9,4 GB
  - Anadir ~0,7-1,1 GB si se usa el mmproj multimodal.
- GPU recomendadas: cualquier GPU consumer con al menos 6-8 GB de VRAM para cuantizaciones Q4-Q8; RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090 para f16 y contexto largo. Para servidor, A100 o H100 no son necesarias dado el tamano reducido.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas con 8 GB o mas para Q4-Q5; incluso en iGPU o CPU con suficiente RAM para cuantizaciones bajas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. La tag endpoints_compatible sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma-4-E2B-Uncensored-GGUF (este) | 4,63B | no disponible | no disponible | GGUF | Variante sin alineamiento, solo ingles |
| Gemma-4-E2B (original) | ~4,6B (presumible) | no disponible | no disponible | safetensors/GGUF | Version alineada de Google; no confirmada en la informacion |
| Gemma-2-2B-it | 2,6B | 8K | Gemma license | safetensors/GGUF | Generacion anterior, mas pequeno |
| Llama-3.2-3B-Instruct | 3,2B | 128K | Llama 3.2 Community License | safetensors/GGUF | Alternativa pequena multilingue |

Nota: los datos de las alternativas son de conocimiento general y pueden no coincidir exactamente con las versiones vigentes; no se dispone de comparaciones de rendimiento publicadas para este modelo.

## Limitaciones y advertencias

- Ausencia de alineamiento de seguridad: al ser "uncensored", el modelo puede generar contenido danino, ofensivo, ilegal o sexualmente explicito sin filtros. No es apto para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo de alucinacion: no hay datos de evaluacion que permitan cuantificar la fiabilidad factual; los modelos pequenos sin alineamiento suelen presentar tasas de alucinacion elevadas.
- Idiomas: solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Licencia no especificada: no se indica la licencia del modelo base ni de la cuantizacion, lo que impide determinar si el uso comercial esta permitido. Es imprescindible verificar la licencia del modelo base AgenticMonarch/Gemma-4-E2B-Uncensored antes de cualquier uso en produccion.
- Documentacion insuficiente: no se publican detalles de arquitectura, contexto, entrenamiento ni benchmarks, lo que dificulta evaluar su idoneidad tecnica.
- Procedencia: el modelo base es una modificacion de terceros de la familia Gemma; no es una publicacion oficial de Google y puede diferir del comportamiento del modelo original.
- Cuantizaciones bajas (Q2_K, Q3_K): pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso serio.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/Gemma-4-E2B-Uncensored-GGUF
- Modelo base: https://huggingface.co/AgenticMonarch/Gemma-4-E2B-Uncensored
- Cuantizaciones imatrix/ponderadas: https://huggingface.co/mradermacher/Gemma-4-E2B-Uncensored-i1-GGUF
- Pagina de descarga del autor: https://hf.tst.eu/model#Gemma-4-E2B-Uncensored-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Web de nethype GmbH: https://www.nethype.de/
