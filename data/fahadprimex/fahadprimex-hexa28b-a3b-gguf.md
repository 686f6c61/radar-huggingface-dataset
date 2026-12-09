# FahadPrimeX/FahadPrimeX-Hexa28B-A3B-GGUF

## Resumen

FahadPrimeX-Hexa28B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por FahadPrimeX, distribuido en formato GGUF para su uso con llama.cpp y herramientas compatibles. Parte de una base etiquetada como "qwen3.5" y se presenta como una variante de 28.06 mil millones de parametros totales con aproximadamente 3 mil millones de parametros activos por token, tras aplicar una poda fisica de expertos del 20,1 por ciento, un reajuste Ridge de 512x512 en forma cerrada, un proceso de "curación" en BF16 equilibrado y un entrenamiento de refuerzo multi-longitud denominado ReST-GRPO ("HexaThink").

El modelo se publica bajo licencia Apache 2.0 y se ofrece en dos cuantizaciones listas para ejecutar: Q4_K_M (15,72 GB) y Q8_0 (27,38 GB). La model card lo orienta a uso conversacional y menciona soporte para arabe entre sus etiquetas, aunque no se detalla la cobertura linguistica real. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 8 de diciembre de 2026.

La relevancia de esta ficha es limitada pero informativa: se trata de una publicacion muy reciente y sin validacion externa, con datos tecnicos escasos y sin benchmarks publicados. Resulta util como referencia de un experimento de poda de expertos sobre una base tipo Qwen, pero no hay evidencia independiente de su calidad ni de su comportamiento en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, base etiquetada como qwen3.5 |
| Parametros totales | 27.609.592.448 (28,06B segun la model card) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | No disponible (el ejemplo de llama.cpp usa -c 8192, pero no se confirma como contexto nativo) |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (GGUF) |
| Idiomas soportados | No disponible; la etiqueta "arabic" sugiere soporte de arabe, sin detalle |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas MoE, construido sobre una base identificada como "qwen3.5". El proceso descrito en la model card incluye una poda fisica de expertos con una reduccion del 20,1 por ciento, seguida de un reajuste en forma cerrada mediante regresion Ridge de matrices 512x512, un proceso de "Balanced BF16 Healing" y un ajuste final con RL multi-longitud denominado HexaThink basado en ReST-GRPO. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO convencionales.

La innovacion declarada es la combinacion de poda de expertos con reajuste analitico y un esquema de RL multi-longitud ("HexaThink"). No se aportan detalles sobre la atencion (si es estandar o lineal), sobre decodificacion especulativa ni sobre tecnicas adicionales de eficiencia. Tampoco se documenta el proceso de destilacion o calibracion que respalde las cifras de fidelidad del 98,5-99 por ciento (Q4_K_M) y 99,9 por ciento (Q8_0) frente a BF16 que menciona la model card.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta "conversational" y el ejemplo con `-cnv`.
- Razonamiento y modo "thinking" implicito en la denominacion HexaThink, sin documentacion tecnica del mecanismo.
- Soporte declarado de arabe (etiqueta "arabic"), sin datos de cobertura ni evaluacion.
- Compatibilidad con llama.cpp y con endpoints compatibles (etiqueta "endpoints_compatible").
- Uso potencial como modelo base para ajuste fino, al estar bajo Apache 2.0.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni otras capacidades especiales.

## Casos de uso

- Prototipado local de asistentes conversacionales: con la cuantizacion Q4_K_M (15,72 GB) el modelo cabe en una GPU de 24 GB y permite desplegar un chatbot multi-turno con llama.cpp u Ollama sin infraestructura en la nube.
- Evaluacion de tecnicas de poda de expertos: util para investigadores que quieran reproducir o comparar el efecto de la poda del 20,1 por ciento y el reajuste Ridge sobre una base tipo Qwen.
- Experimentacion con modelos MoE de bajo coste de inferencia: al activar solo unos 3B parametros por token, el coste computacional por token es bajo en comparacion con un modelo denso de 28B, lo que facilita pruebas en hardware modesto.
- Procesamiento de texto en arabe en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 y la etiqueta de arabe permiten integrarlo en productos propietarios, siempre que se valide la calidad real.
- Generacion de texto en pipelines de CI/CD para pruebas internas: el formato GGUF y la compatibilidad con llama.cpp facilitan la automatizacion de pruebas de regresion de prompts.
- Base para ajuste fino con LoRA o QLoRA: al ser Apache 2.0 y estar disponible en GGUF, se puede usar como punto de partida para adaptaciones de dominio, aunque la cuantizacion limita el ajuste directo sobre los pesos GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para Q4_K_M: aproximadamente 16 GB de pesos, con overhead de contexto; encaja en GPU de 24 GB.
- VRAM estimada para Q8_0: aproximadamente 27,4 GB de pesos; requiere 32-48 GB de VRAM o un Mac Studio con memoria unificada suficiente.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M; A100 40 GB, H100 o configuraciones de 48 GB para Q8_0.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 (24 GB) y GPUs con 24 GB o mas para Q4_K_M; Q8_0 no cabe en GPUs de consumo de 24 GB.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama y LM Studio segun la model card; no se mencionan vLLM ni TGI para este formato.
- Latencia y throughput: no disponibles; al ser MoE con unos 3B activos, se espera un throughput superior al de un denso de 28B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| FahadPrimeX-Hexa28B-A3B | 28,06B / ~3B | No disponible | Apache 2.0 | GGUF (Q4_K_M, Q8_0) |
| Qwen3-30B-A3B (referencia de la familia) | ~30B / ~3B | No disponible en esta ficha | Apache 2.0 | Safetensors y GGUF |
| Mixtral 8x7B | ~46,7B / ~12,9B | 32K | Apache 2.0 | Safetensors y GGUF |

La comparativa se ofrece a titulo orientativo: no hay datos de rendimiento del modelo de FahadPrimeX que permitan una comparacion cuantitativa con Qwen3-30B-A3B ni con Mixtral 8x7B. La principal diferencia observable es la poda de expertos aplicada y el esquema de RL declarado, sin validacion independiente.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia independiente de calidad, razonamiento, codigo o matematicas.
- Modelo muy reciente y sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la probabilidad de validacion por la comunidad.
- La model card no documenta el dataset de entrenamiento, el numero de tokens ni el proceso de RLHF/DPO, lo que dificulta evaluar sesgos y riesgos de alucinacion.
- La poda de expertos del 20,1 por ciento puede degradar capacidades en dominios poco representados; las cifras de fidelidad del 98,5-99 por ciento son declaraciones del autor sin verificacion externa.
- Cobertura linguistica no documentada: la etiqueta "arabic" no garantiza un rendimiento equilibrado en castellano u otros idiomas.
- El contexto nativo no esta confirmado; el ejemplo con `-c 8192` es una configuracion de ejecucion, no una especificacion del modelo.
- Aunque la licencia Apache 2.0 permite uso comercial, la falta de documentacion sobre procedencia de datos y entrenamiento exige una evaluacion legal y de calidad previa a produccion.
- No se documenta soporte de tool calling ni de agentes, por lo que no deberia asumirse en integraciones que dependan de function calling.

## Enlaces

- Repositorio GGUF: https://huggingface.co/FahadPrimeX/FahadPrimeX-Hexa28B-A3B-GGUF
- Modelo base: https://huggingface.co/FahadPrimeX/FahadPrimeX-Hexa28B-A3B
- llama.cpp: https://github.com/ggerganov/llama.cpp
