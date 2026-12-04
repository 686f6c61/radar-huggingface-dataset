# naiss-se/gemma-4-12b-sv-hemma-v0.1-GGUF

## Resumen

Gemma 4 12B Sv Hemma v0.1 — GGUF es la distribucion cuantizada en formato GGUF del ajuste fino sueco `naiss-se/gemma-4-12b-sv-hemma-v0.1`, desarrollado por el colectivo naiss-se (publicado tambien bajo el alias RenaissanceLabsEU). Se trata de un fine-tune de instrucciones sobre `google/gemma-4-12B-it`, entrenado especificamente para mejorar el rendimiento en sueco mediante el dataset `RenaissanceLabsEU/hemma-sv-sft-v0.2`, con un total de 679,9 mil tokens de entrenamiento ejecutados en un Apple M5 MacBook.

El modelo resuelve un problema concreto: los modelos base multilingues suelen degradar su calidad en sueco frente al ingles, especialmente en gramatica fina y registro administrativo. Este ajuste busca corregir esa brecha sin aumentar el tamano del modelo, manteniendo los 11.907.350.576 parametros del Gemma 4 12B original. La distribucion GGUF facilita su despliegue en hardware de consumo mediante Ollama o llama.cpp, con cuantizaciones Q4_K_M y Q6_K.

Es relevante ahora porque demuestra que es viable realizar ajustes finos de calidad en idiomas minoritarios con recursos limitados (un solo portatil Apple M5) y publicarlos en formatos ligeros listos para inferencia local, sin necesidad de infraestructura de GPU dedicada. La licencia Apache 2.0 del modelo base se mantiene, lo que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4, clase `Gemma4UnifiedForConditionalGeneration`) |
| Parametros totales | 11.907.350.576 (11,9 mil millones) |
| Parametros activos | no disponible (no es MoE segun los datos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q6_K (formato GGUF) |
| Idiomas soportados | sueco (sv), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Gemma 4 12B IT de Google, un transformer decoder-only con atencion por capas y las innovaciones propias de la familia Gemma 4. El ajuste fino se realizo sobre el checkpoint de instrucciones (`google/gemma-4-12B-it`), no sobre el modelo base preentrenado, lo que implica que conserva las capacidades conversacionales y de seguimiento de instrucciones del original.

El entrenamiento se llevo a cabo con el dataset `RenaissanceLabsEU/hemma-sv-sft-v0.2`, compuesto por 679,9 mil tokens de datos supervisados de ajuste fino (SFT) en sueco. El proceso completo se ejecuto en un Apple M5 MacBook, lo que constituye un caso de entrenamiento eficiente en hardware de consumo. No se dispone de informacion sobre el uso de RLHF, DPO u otras tecnicas de alineacion adicionales, ni sobre la composicion detallada del dataset (proporcion de dialogos, instrucciones, texto administrativo, etc.).

## Capacidades

- Generacion de texto conversacional en sueco e ingles, con especial enfasis en prosa nativa sueca y registro administrativo (`klarspråk`).
- Razonamiento y respuesta a instrucciones multi-turno, heredado del modelo base Gemma 4 12B IT.
- Generacion de correos electronicos naturales en sueco, segun las pruebas cualitativas del autor.
- Capacidad de seguir instrucciones con formato y estructura, al estar ajustado sobre un modelo IT.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (probablemente heredado del base, pero no confirmado).
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues limitadas a sueco e ingles segun la model card.
- Sin modo thinking explicito ni capacidades de vision o audio documentadas en la informacion disponible.

## Casos de uso

- Atencion al cliente en sueco: el modelo puede gestionar conversaciones multi-turno en sueco con registro natural y sin repeticiones degeneradas, adecuado para chatbots de soporte en empresas suecas que necesiten inferencia local o en servidores sin GPU dedicada.
- Redaccion administrativa publica: gracias a su entrenamiento en `klarspråk` sueco, puede generar borradores de comunicaciones oficiales, notificaciones y textos normativos con el registro adecuado para administraciones publicas suecas.
- Generacion de correos electronicos profesionales: el autor reporta correos naturales en sueco; util para asistentes de correo integrados en herramientas ofimaticas que requieran privacidad (inferencia local con Ollama).
- Correccion y mejora gramatical en sueco: el modelo muestra una mejora de +7,8 puntos en Sv-BLiMP (64 pares, 16 fenomenos gramaticales), lo que lo hace util para tareas de revision linguistica y reescritura.
- Despliegue en portatiles y estaciones de trabajo sin GPU: al estar cuantizado en Q4_K_M y Q6_K, puede ejecutarse en llama.cpp u Ollama en equipos consumer, ideal para prototipado rapido y demos locales.
- Educacion y aprendizaje de sueco: puede emplearse como tutor conversacional para practicar sueco con retroalimentacion gramatical, gracias a su dominio de las 16 fenomenos gramaticales evaluados en Sv-BLiMP.
- Procesamiento de documentos en sueco con requisitos de privacidad: al ejecutarse localmente, permite resumir o reescribir textos sensibles sin enviar datos a la nube.

## Benchmarks y rendimiento

| Benchmark | Base Gemma 4 12B IT | Gemma 4 12B Sv Hemma v0.1 | Diferencia |
|---|---|---|---|
| Sv-BLiMP (64 pares, 16 fenomenos gramaticales) | 87,5% (56/64) | 95,3% (61/64) | +7,8 pts |
| Perdida de validacion SFT sueco (held-out) | 4,319 | 1,059 | -3,260 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las pruebas cualitativas del autor reportan prosa sueca de nivel nativo, `klarspråk` administrativo limpio, correos naturales y ausencia de bucles de repeticion en decodificacion greedy.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7-8 GB para Q4_K_M y 10-11 GB para Q6_K, segun el tamano del repo (17,2 GB total para ambas cuantizaciones) y el numero de parametros (11,9 mil millones).
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB), RTX 4070 Ti Super (16 GB) para Q6_K; RTX 4060 Ti (8-16 GB) o RTX 3070 (8 GB) para Q4_K_M.
- Cabe en GPU consumer: si, en la mayoria de GPUs con 8 GB o mas para Q4_K_M, y en GPUs de 12-16 GB para Q6_K.
- Opciones de despliegue: Ollama (`ollama run hf.co/naiss-se/gemma-4-12b-sv-hemma-v0.1-GGUF:Q4_K_M`), llama.cpp (`llama-cli` o `llama-server`), con requisito de `llama.cpp >= 1.0.0` para soporte nativo de `Gemma4UnifiedForConditionalGeneration`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Rendimiento sueco |
|---|---|---|---|---|---|---|
| Gemma 4 12B Sv Hemma v0.1 (este) | 11,9 B | no disponible | sv, en | Apache 2.0 | GGUF | Sv-BLiMP 95,3% |
| google/gemma-4-12B-it (base) | 11,9 B | no disponible | multilingue | Apache 2.0 | safetensors | Sv-BLiMP 87,5% |
| Otros fine-tunes suecos de ~12B | no disponible | no disponible | sv | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables de la misma categoria (fine-tunes suecos de ~12B) en la informacion proporcionada. La comparacion principal es contra el modelo base, del que se conocen los datos de Sv-BLiMP y perdida de validacion.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al derivar de Gemma 4, puede heredar sesgos del modelo base, pero no se especifican.
- Riesgo de alucinacion: no evaluado en la informacion disponible; como todo modelo generativo, puede producir contenido factualmente incorrecto, especialmente fuera de su dominio de entrenamiento (sueco e ingles).
- Limitaciones de contexto: la longitud de contexto no esta documentada; se desconoce si conserva la ventana del Gemma 4 12B original.
- Limitaciones de idioma: solo sueco e ingles declarados; el rendimiento en otros idiomas puede degradarse respecto al modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar los terminos del modelo base Gemma 4 de Google, que pueden incluir condiciones adicionales de uso aceptable.
- Caveat para produccion: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria; el autor reporta pruebas cualitativas pero no benchmarks estandar (MMLU, HumanEval) que permitan evaluar capacidades generales.
- Requiere `llama.cpp >= 1.0.0` para el soporte nativo de la arquitectura `Gemma4UnifiedForConditionalGeneration`; versiones anteriores pueden no cargar el modelo correctamente.
- El entrenamiento se realizo en un Apple M5 MacBook con 679,9 mil tokens; el volumen de datos es modesto, lo que puede limitar la generalizacion mas alla de los dominios cubiertos por el dataset SFT.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/naiss-se/gemma-4-12b-sv-hemma-v0.1-GGUF
- Modelo original (safetensors): https://huggingface.co/naiss-se/gemma-4-12b-sv-hemma-v0.1
- Alias del modelo original: https://huggingface.co/RenaissanceLabsEU/gemma-4-12b-sv-hemma-v0.1
- Dataset de entrenamiento: https://huggingface.co/datasets/RenaissanceLabsEU/hemma-sv-sft-v0.2
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
