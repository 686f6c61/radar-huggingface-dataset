# beileng/rewrite4-flash-early-nvfp4

## Resumen

rewrite4-flash (Early SFT) es un modelo derivado de Qwen4-35B-A3B, desarrollado por el usuario beileng, especializado en la reescritura de texto en chino para eliminar el llamado "estilo de IA" (去AI味) en novelas web, narrativa y textos de rol. No es un modelo de generacion o continuacion creativa desde cero, sino un modelo de reescritura de texto existente.

Se trata de una arquitectura MoE con 35B parametros totales y aproximadamente 3B activos por token, cuantizada en NVFP4 mediante ModelOpt. El checkpoint publicado corresponde a una fase temprana de SFT (v18, step 2742) y se distribuye junto con un backend de reescritura de codigo abierto (bei-leng/rewrite) y un documento tecnico detallado.

Es relevante porque ofrece una solucion local y especializada para un caso de uso muy concreto (limpiar prosa generada por IA en chino), con optimizaciones de despliegue en vLLM/SGLang sobre GPUs Blackwell y un formato de pesos hibrido NVFP4/FP8/BF16 que reduce requisitos de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con Gated DeltaNet, atencion dispersa QSA, HyperConnections, expertos compartidos y MTP embebido |
| Parametros totales | 35B (segun nombre del modelo base); PLE lookup table de 20.5B en FP8, expertos MoE en NVFP4 |
| Parametros activos | ~3B por token (indicado en la model card) |
| Longitud de contexto | Recomendada 14336-16384 tokens; max_tokens de generacion 10240 |
| Tipos de cuantizacion | NVFP4 W4A4 (group_size=16) para 40 capas x 256 expertos enrutados; FP8 para PLE; BF16 para DeltaNet, QSA, HyperConnections, expertos compartidos y MTP |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 (sujeta a los terminos oficiales de Qwen) |
| Formato de pesos | safetensors (33 shards, ~43.66 GiB totales, repo 46.9 GB), compatibles con ModelOpt |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen4-35B-A3B, un MoE disperso con capas Gated DeltaNet (linear attention), atencion dispersa QSA, conexiones HyperConnections y un unico cabezal MTP (Multi-Token Prediction) embebido para decodificacion especulativa. Los 40 bloques de expertos MoE contienen 256 expertos enrutados cada uno, cuantizados en NVFP4 con grupo de 16, calibrados mediante activaciones forward sobre 96 muestras de cuatro dominios distintos (v18). Los parametros activos por token rondan los 3B, lo que permite un throughput alto con decodificacion especulativa (k=2) en vLLM.

El entrenamiento publicado corresponde a la fase de SFT puro (v18, step 2742), sin RLHF ni DPO en este checkpoint. La model card menciona que existe una version posterior con alineamiento online mediante GRM + BRPO, pero esta no se incluye en este repositorio. El proceso de entrenamiento se documenta en TECHNICAL_REPORT.md, que recoge la evolucion de datasets de v15 a v18, recetas de entrenamiento MoE disperso y experimentos de muestreo. La cuantizacion se realiza con NVIDIA ModelOpt, y el modelo esta disenado para servir en vLLM/SGLang con `--quantization modelopt_mixed`.

## Capacidades

- Reescritura de texto en chino: transforma prosa generada por IA o con "estilo de IA" (八股) en texto mas natural, manteniendo el significato y la voz del original.
- Modo de razonamiento (thinking): la model card utiliza etiquetas think marcadas como `special: true` en el vocabulario de Qwen4, con parser `qwen4` en vLLM para separar la cadena de pensamiento del texto final.
- Aplicacion a novelas web, narrativa y textos de角色 (roleplay) en chino.
- Integracion con backend de reescritura (bei-leng/rewrite) con preprocesamiento `locate` de localizacion de cuerpo y `JEVnovel` para puntuacion a nivel de frase.
- API exposure via servidor vLLM/SGLang (endpoint compatible con OpenAI).
- Compatible con SillyTavern (酒馆) mediante el backend de reescritura.
- Soporte de decodificacion especulativa via MTP embebido (k=2) para alta concurrencia.

## Casos de uso

- Limpieza de novelas web generadas por IA: reescribir capitulos completos para eliminar expresiones tipicas de LLM (estructuras repetitivas, muletillas, transiciones rigidas) manteniendo los elementos de trama, gracias al contexto de 14K-16K tokens y al razonamiento intermedio para coherencia local.
- Integracion en pipelines de escritura asistida: servir el modelo con `--quantization modelopt_mixed` en vLLM y exponer endpoint OpenAI compatible para que el editor envie fragmentos y reciba version reescrita con parametros de muestreo recomendados (temperature 0.90, min_p 0.08).
- Roll-play multijugador en SillyTavern: usar el backend bei-leng/rewrite para que las respuestas de personajes mantengan una voz consistente sin marcas de IA (reglas de persona, genero y hablante actualizadas en INSTRUCTION.txt).
- Revision editorial automatica de manuscritos chinos: el modelo puede recortar tipico "八股" sin perder matices; requiere pasar el texto previo y la instruccion del sistema (INSTRUCTION.txt) y configurar `max_tokens=10240`.
- Generacion controlada de contenido para novelas interactivas: reescribir opciones o ramas narrativas con temperatura alta (0.98-1.05) y min_p bajo (0.075-0.08) cuando se busca mayor desviacion estilistica.
- Investigacion sobre escritura asistida en chino: banco de pruebas local para estilos y medidas de "naturalidad" (JEVnovel) y para evaluar metodos de reescritura frente a modelos genericos (Qwen4-35B-A3B base).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que existe un informe tecnico (TECHNICAL_REPORT.md) que incluye "13篇基准横评" (13 evaluaciones comparativas), pero las cifras no aparecen detalladas en la informacion suministrada. Existe ademas una comparacion cualitativa "同题双盲评测" (evaluacion doble ciego) que compara este early SFT con la version intermedia BRPO, sin valores numericos publicados aqui.

## Requisitos de hardware

- VRAM estimada: pesos ~43.66 GiB en el repo; la model card no da una cifra oficial de VRAM de inferencia, pero por el tamano de pesos se necesita aproximadamente 44-48 GiB solo para pesos, mas overhead de KV cache y activaciones.
- GPU recomendadas: arquitecturas NVIDIA Blackwell (mencionadas en la model card para `modelopt_mixed` y MTP k=2). GPUs con 80 GiB (H100/H200) o Blackwell con suficiente VRAM para cargar los 33 shards. No consta soporte verificado en consumer GPUs en la informacion disponible.
- Cabe en consumer GPU: no disponible (no se indica).
- Opciones de despliegue recomendadas: vLLM (con `--quantization modelopt_mixed --language-model-only --trust-remote-code --max-model-len 14336` o `16384`), SGLang. Al usar vLLM debe anadirse `--reasoning-parser qwen4` para separar el razonamiento. Si el cliente quiere parsear etiquetas think manualmente, enviar `"skip_special_tokens": false`.
- Parametros de generacion recomendados: temperature 0.90, min_p 0.08, top_p 1.0, top_k -1, repetition_penalty 1.0, max_tokens 10240.
- Latencia y throughput: no se dan valores concretos; la model card indica que con MTP (k=2) en Blackwell se logra "较高并发吞吐" (alto throughput en concurrencia) pero sin cifras publicadas.
- Alternativas de cuantizacion disponibles por el mismo autor en misma coleccion: GGUF Q4_K_M (para llama.cpp/Ollama) y LoRA adaptador para entrenamiento/reentrenamiento; la version early ofrece tambien GGUF Q4_K_M en repo separado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Foco | Licencia | Comentarios |
|---|---|---|---|---|---|
| rewrite4-flash-early-nvfp4 (este) | 35B MoE (~3B activos) | 14K-16K recomendado | Reescritura china de novelas web | Apache-2.0 (terminos Qwen) | Early SFT v18, NVFP4 con ModelOpt |
| Qwen4-35B-A3B (base) | 35B MoE (~3B activos) | No disponible en la informacion | Modelo generalista en chino | Apache-2.0 (Qwen) | Generico; no especializado en reescritura |
| rewrite4-flash-in-brpo-nvfp4 | 35B MoE (~3B activos) | No disponible | Reescritura China + RL (GRM+BRPO) | Apache-2.0 (Qwen) | Version intermedia recomendada por autor, mejor que early SFT |
| rewrite4-flash-early-q4km (GGUF Q4_K_M) | 35B MoE | No disponible | Reescritura China, cuantizacion de menor precision | Apache-2.0 (Qwen) | Mismo checkpoint en GGUF para llama.cpp/Ollama |

La propia model card indica que rewrite4-flash-in-brpo-nvfp4 (version intermedia con alineamiento RL) supera a este early SFT en calidad de desestilizacion, consistencia de persona y estabilidad logica en evaluacion doble ciego. No hay comparativa frente a modelos de terceros (por ejemplo, Qwen3, Llama u otros especializados en reescritura) en la informacion disponible.

## Limitaciones y advertencias

- Es un modelo especifico de chino (zh) unicamente; no soporta castellano ni otros idiomas.
- No es un modelo de generacion desde cero ni de continuacion creativa: solo reescritura sobre texto de entrada.
- Es un checkpoint de SFT temprano (v18, step 2742); la model card recomienda explicitamente migrar a la version intermedia BRPO para despliegue diario por su superioridad en calidad de "去八股", persona y logica.
- Sensible a parametros de muestreo: usar top_p=1.0, top_k=-1, repetition_penalty=1.0 y min_p; no usar top_p/top_k por defecto (introducen语病 y cambios rigidos segun la card).
- Al desplegar en vLLM sin `--reasoning-parser qwen4`, las etiquetas think se pueden mezclar con el cuerpo de la respuesta; si se quiere parsear en el cliente hay que pasar `skip_special_tokens=false`.
- Debe usarse el INSTRUCTION.txt incluido en el propio repo (no reutilizar el de rewrite4-medium: cambio de reglas de persona, genero y hablante).
- Riesgo de alucinacion no cuantificado en la informacion disponible; como modelo de reescritura, puede alterar el contenido original si no se controla la temperatura.
- Uso restringido por el autor: "solo para investigacion" y no usar para generacion ilegal o inapropiada.
- Licencia Apache-2.0 no exime de los terminos del modelo base Qwen; consultar los terminos oficiales de Qwen antes de uso comercial.
- El recuento de parametros del repo no esta verificado oficialmente (nota de Hugging Face); no inferir tamano ni VRAM directamente desde el conteo.
- Requiere hardware Blackwell para el mejor rendimiento con NVFP4 y MTP; no hay garantia declarada de funcionamiento completo en consumer GPUs.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beileng/rewrite4-flash-early-nvfp4
- Informe tecnico (TECHNICAL_REPORT.md): https://huggingface.co/beileng/rewrite4-flash-early-nvfp4/blob/main/TECHNICAL_REPORT.md
- Backend de reescritura en GitHub: https://github.com/bei-leng/rewrite
- Coleccion rewrite4-flash (BRPO, versiones recomendadas): https://huggingface.co/collections/beileng/rewrite4-flashbrpo-6b266c8c240dc30859539fbe
- Coleccion early checkpoints: https://huggingface.co/collections/beileng/rewrite4-flash-6b1d6649badee1f4161b53bb
- Version BRPO NVFP4: https://huggingface.co/beileng/rewrite4-flash-in-brpo-nvfp4
- Version BRPO GGUF Q4_K_M: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q4km
- Version BRPO GGUF Q3_K_M: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q3km
- Version early GGUF Q4_K_M: https://huggingface.co/beileng/rewrite4-flash-early-q4km
- Version early LoRA adaptador: https://huggingface.co/beileng/rewrite4-flash-early-lora
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
