# Chungulus/DeepSeek-V4.1-Flash-1214-Uncensored-MTP-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-MTP-GGUF es una conversión a formato GGUF de un modelo de lenguaje derivado de DeepSeek-V4.1-Flash-1214-Uncensored, publicada por el usuario Chungulus. Se trata concretamente de un borrador (draft) de decodificación especulativa de tres etapas denominado DSpark, pensado para acelerar la inferencia de un modelo objetivo (target) compatible dentro de llama.cpp. El repositorio no contiene el modelo completo, sino el draft que acompaña al target.

El modelo base declarado es OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored, una variante sin censura del DeepSeek-V4.1-Flash. Los metadatos del Hub indican 14.225.362.146 parámetros de pesos y un tamaño de repositorio de 8,5 GB. El draft preserva los pesos expertos en formato MXFP4 del checkpoint original y utiliza BF16 para los pesos densos compatibles, todo ello empaquetado en GGUF con soporte para llama.cpp.

La relevancia de esta ficha radica en que documenta una pieza de infraestructura de inferencia (un draft de decodificación especulativa) más que un modelo autónomo listo para uso general. El autor indica que el target Q4_K_M complementario se está construyendo por separado y que las pruebas de generación emparejada están pendientes, por lo que el artefacto debe considerarse en fase temprana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (draft de decodificación especulativa DSpark de tres etapas sobre un modelo base DeepSeek-V4.1-Flash; arquitectura exacta del target no disponible) |
| Parametros totales | 14.225.362.146 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 para pesos expertos, BF16 para pesos densos compatibles (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (DFLASH GGUF) |

## Arquitectura y entrenamiento

El artefacto es un draft de decodificación especulativa denominado DSpark, con tres etapas nativas, convertido desde el checkpoint de OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored a DFLASH GGUF. La conversión conserva los pesos expertos en MXFP4 del checkpoint original y emplea BF16 para los pesos densos compatibles. El autor afirma haber verificado las tres etapas del draft y la estructura de tensores GGUF, pero las pruebas de generación emparejada con el target están pendientes en el momento de la publicación.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si hubo fases de RLHF, DPO u otro ajuste por preferencias. Tampoco se detalla la arquitectura interna del modelo base (transformer, MoE, híbrida u otra), más allá de la referencia a "pesos expertos" en la descripción de la conversión, que sugiere un diseño con componentes de mezcla de expertos. La innovación técnica destacable es el propio mecanismo DSpark de decodificación especulativa, que debe habilitarse mediante un build específico de llama.cpp y argumentos de línea de comandos concretos.

## Capacidades

- Decodificación especulativa: actúa como draft de tres etapas para acelerar la generación del modelo objetivo compatible en llama.cpp.
- Conversación: el tag "conversational" indica uso orientado a diálogo, aunque no se detallan capacidades específicas.
- Compatibilidad con endpoints: el tag "endpoints_compatible" sugiere integración con endpoints de inferencia.
- Variante sin censura: el modelo base es una versión "uncensored", lo que implica que se han relajado las restricciones de contenido del modelo original.
- Generación de texto, razonamiento, código y matemáticas: no disponible de forma explícita en la información proporcionada; se heredarían del modelo base si este las soporta.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Aceleración de inferencia en llama.cpp: el uso principal es emparejar este draft con su target DeepSeek-V4.1-Flash-1214 compatible para reducir la latencia de generación mediante decodificación especulativa con el tipo `draft-dspark`.
- Despliegue local en estaciones de trabajo: al ser un artefacto GGUF, se integra en pipelines de llama.cpp para servir el modelo base en entornos sin GPU de datacenter, aprovechando la cuantización MXFP4/BF16 del draft.
- Evaluación de decodificación especulativa: investigadores pueden usar este draft para medir la tasa de aceptación y el speedup frente a la generación autoregresiva estándar del target.
- Prototipado de asistentes conversacionales sin censura: el modelo base "uncensored" permite experimentar con casos de diálogo donde las restricciones de contenido del modelo original resultan limitantes, siempre que se cumplan las obligaciones legales y éticas.
- Integración en endpoints compatibles: el tag "endpoints_compatible" facilita su uso en servidores de inferencia que consumen GGUF, aunque las pruebas de generación emparejada están pendientes.
- Investigación sobre arquitecturas MoE cuantizadas: el artefacto preserva pesos expertos en MXFP4, lo que lo convierte en material de estudio para técnicas de cuantización de mezcla de expertos en formato GGUF.
- Benchmarking de builds de llama.cpp con soporte DSpark: sirve para validar builds concretos del repositorio de llama.cpp que incluyen soporte DSpark frente a versiones sin él.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 8,5 GB, por lo que el draft en sí requiere aproximadamente esa cantidad de memoria, además de la memoria del target que se cargue en paralelo.
- GPU recomendadas: no disponible. El uso con llama.cpp permite ejecución en CPU y GPU, pero no se especifican modelos concretos.
- Cabe en consumer GPU: no disponible de forma confirmada; el tamaño de 8,5 GB del draft sugiere que podría caber en GPU consumer de 12 GB o superiores, pero debe sumarse la memoria del target.
- Opciones de despliegue: llama.cpp con soporte DSpark (build específico en el repositorio ggml-org/llama.cpp), mediante `--model-draft` y `--spec-type draft-dspark`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; las pruebas de generación emparejada están pendientes.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (drafts de decodificación especulativa en GGUF para llama.cpp).

## Limitaciones y advertencias

- Es un draft, no un modelo completo: requiere un target compatible (DeepSeek-V4.1-Flash-1214) y no puede usarse de forma autónoma para generación de texto.
- Pruebas pendientes: el autor indica explícitamente que las pruebas de generación emparejada están pendientes, por lo que el rendimiento real no está validado.
- Dependencia de un build específico: requiere un build de llama.cpp con soporte DSpark (commit f5b4584c7f76af92728f642124a0043436cafbc3), lo que limita la portabilidad.
- El target Q4_K_M complementario se está construyendo por separado y no está incluido en este repositorio.
- Variante "uncensored": el modelo base relaja las restricciones de contenido, lo que implica riesgos de generar contenido inapropiado o dañino y exige controles adicionales en producción.
- Riesgo de alucinación: no disponible de forma específica; se hereda del modelo base.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución y sin garantías; no obstante, el modelo base podría tener condiciones adicionales no reflejadas en esta ficha.
- Contexto: la longitud de contexto no está documentada en la información disponible.
- Cero descargas y cero likes en el momento de la consulta: el artefacto es muy reciente y sin validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Chungulus/DeepSeek-V4.1-Flash-1214-Uncensored-MTP-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Revisión concreta del modelo base: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored/tree/0ad3380dc97461699c1e695920195c6900a4a21e
- Build de llama.cpp con soporte DSpark: https://github.com/ggml-org/llama.cpp/tree/f5b4584c7f76af92728f642124a0043436cafbc3
