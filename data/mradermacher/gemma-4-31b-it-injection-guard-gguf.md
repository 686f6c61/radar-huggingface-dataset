# mradermacher/gemma-4-31B-it-injection-guard-GGUF

## Resumen

`mradermacher/gemma-4-31B-it-injection-guard-GGUF` es la version cuantizada en formato GGUF del modelo `abacusai/Smaug-gemma-4-31B-it-injection-guard`, un modelo de lenguaje de la familia Gemma 4 de aproximadamente 30.700 millones de parametros (segun los metadatos del Hub), afinado para instrucciones y especializado en defensa frente a inyeccion de prompts en entornos de agentes y uso de herramientas. La cuantizacion la publica mradermacher, que genera conversiones estaticas compatibles con llama.cpp y otros motores de inferencia local.

El modelo resulta relevante porque aborda uno de los riesgos practicos mas importantes al desplegar agentes con acceso a herramientas: que contenido no confiable (documentos, resultados de busqueda, salidas de API) contenga instrucciones maliciosas que secuestren el comportamiento del agente. Al estar disponible en GGUF con un rango amplio de cuantizaciones (desde Q2_K de 12,0 GB hasta Q8_0 de 32,7 GB), permite ejecutar un modelo de ~31B en hardware de consumo o en servidores sin GPU de gama alta, manteniendo las capacidades conversacionales y de uso de herramientas.

El repositorio se publica bajo licencia Apache 2.0, esta etiquetado para ingles (`en`) y dispone de suplementos multimodales (`mmproj`), lo que indica soporte de entrada de imagen en la arquitectura base. Es una opcion practica para quien necesite un guardrail local de inyeccion de prompts integrado en pipelines de agentes sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Gemma 4 (detalles internos no disponibles); el repositorio incluye suplementos `mmproj` para multimodalidad |
| Parametros totales | 30.697.345.596 (~30,7B), segun metadatos del Hub |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; suplementos mmproj en Q8_0 y f16. No hay quants ponderados/imatrix disponibles por el autor en el momento de la publicacion |
| Idiomas soportados | Ingles (`en`) segun la model card y los tags del Hub |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion estatica de los pesos originales en safetensors/transformers) |

## Arquitectura y entrenamiento

El modelo base es `abacusai/Smaug-gemma-4-31B-it-injection-guard`, construido sobre la arquitectura Gemma 4 en su variante de 31B con ajuste de instrucciones (`it`). La model card del repositorio GGUF no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO; esa informacion no esta disponible en el material consultado. Los tags `prompt-injection`, `agents`, `tool-use` y `dial` indican que el ajuste se orienta a la deteccion y mitigacion de inyecciones de prompt en flujos conversacionales con agentes y llamadas a herramientas.

La aportacion especifica de este repositorio es la conversion a GGUF mediante cuantizacion estatica (version de cuantizacion 2, con tensor quantisation activada y tipo de conversion `hf`). Se ofrecen cuantizaciones desde 2 bits hasta 8 bits, mas dos suplementos multimodales (`mmproj` en Q8_0 y f16) que habilitan el procesamiento de imagenes en motores compatibles. El modelo puede ejecutarse tanto con `transformers` como con motores GGUF como llama.cpp u Ollama, y el repositorio esta marcado como `endpoints_compatible`.

## Capacidades

- Generacion de texto conversacional en ingles con ajuste de instrucciones.
- Defensa frente a inyeccion de prompts: el ajuste especifico (`injection-guard`) esta disenado para detectar o resistir instrucciones maliciosas embebidas en contenido no confiable.
- Soporte de agentes y razonamiento multi-paso, segun los tags `agents` y `tool-use`.
- Uso de herramientas / function calling en flujos de agente.
- Capacidades multimodales de entrada (imagen) mediante los suplementos `mmproj`.
- Ejecucion local en formatos cuantizados GGUF con distintos compromisos de tamano y calidad.
- No se documentan en la informacion disponible capacidades especificas de modo pensamiento (etiquetas think), audio, code execution ni matematica avanzada.

## Casos de uso

- **Guardrail de agentes en produccion**: el modelo actua como filtro intermedio entre el contenido externo (paginas web, correos, documentos) y el agente principal, analizando el texto entrante para detectar intentos de inyeccion de prompts antes de que el agente ejecute herramientas.
- **Procesamiento seguro de RAG**: en pipelines de recuperacion aumentada, el modelo revisa los fragmentos recuperados de la base vectorial para marcar o descartar aquellos que contienen instrucciones maliciosas, evitando que contaminen la respuesta final.
- **Agentes con acceso a herramientas**: gracias a sus etiquetas de `tool-use` y `agents`, puede integrarse como el propio agente que decide llamadas a funciones, con una capa adicional de robustez frente a entradas hostiles.
- **Asistentes de atencion al cliente**: conversaciones multi-turno en ingles donde el modelo gestiona peticiones de usuarios y potenciales intentos de manipulacion del sistema; la cuantizacion Q4_K_M (18,8 GB) permite desplegarlo en una unica GPU de 24 GB.
- **Revision de contenido generado por terceros**: antes de que un modelo genere codigo o ejecute comandos sugeridos por un usuario, este modelo puede validar que la instruccion no contiene intentos de escalada o manipulacion.
- **Despliegue en entornos air-gapped**: al estar disponible en GGUF y con licencia Apache 2.0, puede ejecutarse completamente en local sin envio de datos a terceros, algo adecuado para organizaciones con requisitos de privacidad estrictos.
- **Prototipado de agentes en estaciones de trabajo**: con la cuantizacion Q2_K (12,0 GB) o Q3_K_M (15,4 GB) puede probarse en GPUs de consumo (por ejemplo, RTX 4090 de 24 GB) antes de escalar a infraestructura de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia (solo pesos)**: entre 12,0 GB (Q2_K) y 32,7 GB (Q8_0); para Q4_K_M, el quant recomendado por el autor, 18,8 GB. Hay que anadir el overhead de contexto KV cache, que depende de la longitud de contexto efectiva (no documentada en la informacion disponible).
- **GPU recomendadas**: para Q4_K_M o Q5_K_M (18,8-21,9 GB) es necesario al menos una GPU de 24 GB como RTX 4090, RTX 3090, L4 o A10; las cuantizaciones Q8_0 (32,7 GB) requieren A100 40GB/80GB, H100 o dos GPUs de 24 GB.
- **Cabe en GPU de consumo**: si, en GPUs de 24 GB con cuantizaciones Q2_K a Q5_K_S; en GPUs de 16 GB solo caben Q2_K (12,0 GB) o Q3_K_S (13,9 GB) con contexto reducido.
- **Opciones de despliegue**: llama.cpp, Ollama, cualquier runtime que cargue GGUF (LM Studio, text-generation-webui, koboldcpp) y compatible con endpoints de Hugging Face (`endpoints_compatible`). Para el modelo base sin cuantizar, `transformers` con vLLM o TGI segun el soporte de Gemma 4.
- **Latencia y throughput estimados**: no disponibles en la informacion proporcionada.
- **Suplementos multimodales**: si se requiere vision, sumar 0,9 GB (mmproj-Q8_0) o 1,3 GB (mmproj-f16) al presupuesto de VRAM.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (guardrails de inyeccion de prompts en ~31B o cuantizaciones GGUF equivalentes).

## Limitaciones y advertencias

- **Idioma**: el modelo esta etiquetado solo para ingles; su rendimiento en castellano u otros idiomas no esta garantizado ni documentado.
- **Contexto no documentado**: no se indica la longitud de contexto soportada en la informacion disponible, lo que limita estimar el comportamiento en ventanas largas.
- **Riesgo de alucinacion**: como cualquier LLM de ~31B, puede generar respuestas incorrectas o falsos negativos en la deteccion de inyecciones; no debe usarse como unica capa de seguridad.
- **Cuantizaciones agresivas**: las variantes Q2_K y Q3_K_M reducen notablemente la calidad; el autor marca Q3_K_M como `lower quality` y recomienda Q4_K_S o Q4_K_M.
- **Sin quants imatrix**: el autor indica que los quants ponderados/imatrix no estan disponibles en el momento de la publicacion; las variantes IQ4_XS existen pero no hay versiones ponderadas de otras cuantizaciones.
- **Licencia Apache 2.0**: permite uso comercial, pero conviene revisar las condiciones del modelo base original (`abacusai/Smaug-gemma-4-31B-it-injection-guard`) por si anaden restricciones adicionales no reflejadas en este repositorio.
- **Caveat para produccion**: la especializacion en defensa frente a inyecciones puede requerir validacion con datos propios y pruebas de red-teaming antes de confiar en el modelo como guardrail unico.

## Enlaces

- [Repositorio Hugging Face (GGUF)](https://huggingface.co/mradermacher/gemma-4-31B-it-injection-guard-GGUF)
- [Modelo base original](https://huggingface.co/abacusai/Smaug-gemma-4-31B-it-injection-guard)
- [Pagina de conveniencia y listado de descargas (hf.tst.eu)](https://hf.tst.eu/model#gemma-4-31B-it-injection-guard-GGUF)
- [Guia de uso de GGUF (TheBloke README)](https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF)
- [Grafica comparativa de cuantizaciones (ikawrakow)](https://www.nethype.de/huggingface_embed/quantpplgraph.png)
- [Analisis de tipos de cuantizacion (Artefact2)](https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9)
- [Pagina de solicitudes de cuantizacion del autor](https://huggingface.co/mradermacher/model_requests)
- [nethype GmbH](https://www.nethype.de/)
- [Perfil de nicoboss](https://huggingface.co/nicoboss)
