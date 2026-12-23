# Carangueijo-Labs/Super-Carangas-2B-GGUF

## Resumen

Super-Carangas-2B-GGUF es la distribucion en formato GGUF del modelo Super-Carangas-2B, desarrollado por Carangueijo-Labs. Se trata de un modelo conversacional de aproximadamente 1.881.825.088 parametros (cerca de 1,88 mil millones) orientado a portugues (con variante pt-br) e ingles, publicado bajo licencia Apache-2.0. Su proposito es ofrecer una alternativa ligera y ejecutable en local para tareas de chat y generacion de texto en portugues.

El repositorio contiene unicamente los pesos cuantizados en GGUF derivados del modelo base, no el modelo completo. Se ofrecen dos cuantizaciones: Q4_K_M (1226 MB) y Q8_0 (1919 MB), pensadas para ejecutarse con llama.cpp, Ollama, LM Studio y entornos moviles como PocketPal, Layla o MLC. El tamano reducido y la licencia permisiva lo hacen relevante para despliegues en dispositivos con recursos limitados y para experimentacion rapida en portugues.

La informacion publicada sobre arquitectura interna, datos de entrenamiento y benchmarks es muy escasa: la model card solo documenta el proceso de cuantizacion y las instrucciones de ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 1.881.825.088 (aprox. 1,88 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0 |
| Idiomas soportados | Portugues (pt, pt-br), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo de 3,3 GB) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo base Super-Carangas-2B en la informacion disponible. El nombre y el recuento de parametros (1,88 B) sugieren un transformer denso de escala 2B, pero no se confirma el tipo de arquitectura, el numero de capas, la dimension de atencion ni la ventana de contexto nativa.

Tampoco hay datos sobre el corpus de entrenamiento (numero de tokens, composicion, proporcion de portugues frente a ingles), ni sobre si se aplicaron tecnicas de ajuste como RLHF, DPO o SFT. La model card del repositorio GGUF se limita a describir las cuantizaciones y los comandos de ejecucion, sin detallar el pipeline de entrenamiento del modelo base. Como innovacion tecnica documentada solo consta el proceso de cuantizacion GGUF para su uso en llama.cpp, Ollama, LM Studio y plataformas moviles.

## Capacidades

- Generacion de texto conversacional en portugues (pt-br) e ingles, segun los idiomas declarados en los metadatos.
- Uso como modelo de chat: la model card muestra el comando `llama-cli -hf ... -cnv`, orientado a modo conversacional.
- Ejecucion en llama.cpp, Ollama, LM Studio y entornos moviles (PocketPal, Layla, MLC), segun la model card.
- Compatibilidad con endpoints (tag `endpoints_compatible` en el Hub).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Chat local en portugues de Brasil: el modelo puede ejecutarse con Ollama (`ollama run hf.co/Carangueijo-Labs/Super-Carangas-2B-GGUF:Q4_K_M`) para asistencia conversacional en portuguess sin depender de la nube, gracias a su tamano de 1,88 B parametros y a la cuantizacion Q4_K_M de 1226 MB.
- Asistente en dispositivos moviles: la model card indica explicitamente compatibilidad con PocketPal, Layla y MLC, de modo que puede integrarse en aplicaciones Android/iOS para respuestas offline en portugues.
- Prototipado rapido de aplicaciones de PLN en portugues: al ser Apache-2.0 y estar disponible en GGUF, permite a desarrolladores validar ideas de generacion de texto en portuguess con recursos de hardware modestos antes de escalar a modelos mayores.
- Educacion y experimentacion: su tamano permite ejecutarlo en portatiles sin GPU dedicada (Q4_K_M, 1226 MB), lo que lo hace adecuado para ensenar conceptos de inferencia local con llama.cpp.
- Generacion de texto en entornos con restricciones de privacidad: al ejecutarse completamente en local, puede usarse para procesar texto en portugues que no debe salir de la organizacion.
- Integracion en pipelines de LM Studio: la model card menciona LM Studio como entorno de ejecucion, lo que facilita su uso en flujos de trabajo de escritorio para pruebas de prompts y comparativas de cuantizacion (Q4_K_M frente a Q8_0).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3-1,5 GB para Q4_K_M (archivo de 1226 MB) y aproximadamente 2,0-2,2 GB para Q8_0 (archivo de 1919 MB), considerando el peso mas overhead de contexto y KV cache.
- GPU recomendadas: no se especifican en la model card; por tamano, cualquier GPU consumer con 4 GB o mas de VRAM es suficiente. No hay datos sobre rendimiento en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (por ejemplo, GTX 1650 4 GB, RTX 3050, RTX 4060, RTX 4090) y tambien en CPU.
- Opciones de despliegue: llama.cpp (`llama-cli -hf Carangueijo-Labs/Super-Carangas-2B-GGUF:Q4_K_M -cnv`), Ollama (`ollama run hf.co/Carangueijo-Labs/Super-Carangas-2B-GGUF:Q4_K_M`), LM Studio, PocketPal, Layla y MLC, segun la model card. No se mencionan vLLM ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de arquitectura que permitan una comparativa rigurosa con modelos comparables. A modo orientativo por escala (modelos densos de ~2B en GGUF, licencia permisiva y soporte multilingue), podrian considerarse alternativas como Qwen2.5-1.5B-Instruct o Gemma-2-2B, pero la informacion proporcionada no incluye datos que permitan comparar rendimiento, contexto ni calidad de forma fundamentada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad GGUF | Datos de rendimiento |
|---|---|---|---|---|---|
| Super-Carangas-2B-GGUF | 1,88 B | no disponible | Apache-2.0 | Si (Q4_K_M, Q8_0) | no disponible |
| Alternativas de ~2B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al ser un modelo entrenado principalmente para portugues de Brasil, es esperable un sesgo hacia esa variante linguistica.
- Riesgo de alucinacion: no se ha publicado informacion sobre evaluaciones de fidelidad; con 1,88 B parametros y sin datos de entrenamiento documentados, el riesgo de alucinacion debe considerarse no cuantificado.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada. Los idiomas declarados son solo portugues e ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de licencia; no se identifican restricciones adicionales en la informacion disponible.
- Caveats para produccion: el repositorio es una cuantizacion GGUF del modelo base, no el modelo original; la model card no incluye datos de arquitectura, entrenamiento ni evaluaciones. El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y no hay pipeline declarado, lo que indica una publicacion reciente y sin validacion comunitaria documentada. Para produccion seria necesario evaluar el modelo base y validar las cuantizaciones en el caso de uso concreto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Carangueijo-Labs/Super-Carangas-2B-GGUF
- Modelo base: https://huggingface.co/Carangueijo-Labs/Super-Carangas-2B
- llama.cpp: https://github.com/ggml-org/llama.cpp (referencia de ejecucion mencionada en la model card)
- Ollama: https://ollama.com (referencia de ejecucion mencionada en la model card)
- LM Studio: https://lmstudio.ai (referencia de ejecucion mencionada en la model card)
