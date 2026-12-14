# en0002/Qwen4-35B-A3B-ja-clean-PLE-BF16-GGUF

## Resumen

Qwen4-35B-A3B-ja-clean-PLE-BF16-GGUF es una cuantizacion en formato GGUF de un modelo Qwen4 de tipo Mixture of Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos, especializado en japones. Lo publica el usuario en0002 a partir del modelo base satost112/Qwen4-35B-A3B-ja-clean, que a su vez deriva del Qwen4-35B-A3B de Alibaba Cloud / Qwen Team. El modelo original esta orientado a conversacion y generacion de texto en japones.

La aportacion tecnica de esta publicacion es doble: por un lado aplica cuantizacion GGUF (Q6_K, Q4_K_M e IQ3_S) manteniendo en BF16 los modulos PLE (per-layer embeddings) y N-gram, que son especialmente sensibles a la cuantizacion; por otro, el archivo IQ3_S incorpora la tecnica GSQ-RCO de IST Austria. El autor ha verificado el funcionamiento con llama.cpp (version b13171) y proporciona comandos de ejemplo para llama-server con configuracion de offload parcial a CPU, pensados para equipos con 16 GB de VRAM y 32 GB de RAM.

Es relevante para desarrolladores que necesitan ejecutar localmente un modelo MoE de gran tamano en japones con hardware de consumo, gracias a la combinacion de cuantizacion agresiva, offload selectivo de expertos y decodificacion especulativa con draft MTP. La licencia Apache 2.0 del modelo base permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con modulos PLE (per-layer embeddings) y N-gram |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre del modelo indica 35B-A3B |
| Parametros activos | 3.000 millones (segun el nombre del modelo) |
| Longitud de contexto | No disponible en la informacion proporcionada; los ejemplos de llama-server usan 16.384 y 32.768 tokens |
| Tipos de cuantizacion | Q6_K, Q4_K_M (con imatrix), IQ3_S (GSQ-RCO) |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura del identificador. Incluye modulos PLE (per-layer embeddings) y mecanismos N-gram que el autor mantiene en BF16 durante la cuantizacion para preservar la calidad, ya que estos componentes son sensibles a la precision reducida. La variante IQ3_S aplica la tecnica GSQ-RCO desarrollada por el Distributed Algorithms and Systems Lab de IST Austria.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO del modelo base. El modelo original fue desarrollado por Alibaba Cloud / Qwen Team; la adaptacion al japones (ja-clean) es obra de satost112 (Skilbridge Inc.), y la cuantizacion GGUF la realiza en0002. El calculo de la matriz de importancia (imatrix) para la cuantizacion Q4_K_M emplea el dataset kunishou/hh-rlhf-49k-ja, publicado bajo licencia MIT.

## Capacidades

- Generacion de texto conversacional en japones, con soporte de modo thinking (razonamiento) configurable mediante las etiquetas think.
- Razonamiento multi-paso en modo thinking, con nivel de esfuerzo ajustable (reasoning-effort low en los ejemplos).
- Decodificacion especulativa mediante draft MTP (multi-token prediction), con hasta 2 tokens draft por paso.
- Ejecucion eficiente en hardware limitado gracias a offload selectivo de expertos y embeddings a CPU.
- Soporte de llama.cpp y llama-server para despliegue local.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documentan capacidades de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Asistente conversacional en japones en local: el modelo puede gestionar conversaciones multi-turno en japones en equipos con 16 GB de VRAM y 32 GB de RAM mediante offload parcial de expertos a CPU, adecuado para entornos con requisitos de privacidad.
- Generacion de texto en japones para aplicaciones de escritorio: con Q4_K_M (63 GB en disco) y llama.cpp, se puede integrar en herramientas locales de redaccion o resumen en japones.
- Prototipado de agentes con razonamiento ligero: el modo thinking con reasoning-effort low permite tareas de razonamiento moderado en japones sin necesidad de GPU de gama alta.
- Evaluacion de cuantizaciones MoE: los tres niveles (Q6_K, Q4_K_M, IQ3_S) permiten comparar el impacto de la cuantizacion en calidad y tamano para modelos MoE con PLE y N-gram.
- Despliegue en servidor con llama-server: los comandos de ejemplo facilitan levantar un servidor HTTP compatible con API de chat para integrarlo en aplicaciones internas.
- Investigacion en tecnicas de cuantizacion: la variante GSQ-RCO IQ3_S sirve para estudiar el rendimiento de tecnicas avanzadas de cuantizacion en modelos MoE.
- Uso en entornos con RAM limitada: IQ3_S ocupa 57,6 GB, lo que permite ejecutar el modelo en estaciones de trabajo con 64 GB de RAM y GPU de consumo mediante offload.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con Q4_K_M y offload parcial de expertos a CPU, el autor verifica funcionamiento con 16 GB de VRAM y 32 GB de RAM en Windows.
- Tamano en disco: Q6_K 70,5 GB; Q4_K_M 63,0 GB; IQ3_S 57,6 GB.
- GPU recomendadas: no disponible. El ejemplo del autor usa una GPU de 16 GB de VRAM combinada con 32 GB de RAM para offload.
- Cabe en GPU de consumo: si, con offload parcial a CPU; no cabe completo en GPUs de 16-24 GB de VRAM dado el tamano de los archivos.
- Opciones de despliegue: llama.cpp (version b13171 verificada), llama-server; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. Los ejemplos usan 8 hilos de CPU (-t 8), cache KV en q8_0 y decodificacion especulativa con draft MTP de 2 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| en0002/Qwen4-35B-A3B-ja-clean-PLE-BF16-GGUF | 35B-A3B (56.376.690.560 en metadatos) | No disponible | Apache 2.0 | GGUF | Hugging Face |
| satost112/Qwen4-35B-A3B-ja-clean | 35B-A3B | No disponible | Apache 2.0 | No disponible | Hugging Face |
| en0002/Qwen4-35B-A3B-ja-clean-GGUF | 35B-A3B | No disponible | Apache 2.0 | GGUF | Hugging Face |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B-A3B | No disponible | No disponible | GGUF | Hugging Face |

## Limitaciones y advertencias

- El propio autor advierte de que, por las caracteristicas del modelo base y de la cuantizacion, el texto generado puede mezclar chino, ingles u otros idiomas distintos del japones.
- El modelo esta orientado exclusivamente al japones; no se documenta soporte multilingue.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados.
- Los comandos de ejemplo de llama-server no estan garantizados como optimos y pueden quedar obsoletos con actualizaciones de llama.cpp; el autor recomienda ajustarlos al entorno.
- Los parametros de muestreo no se incluyen en la model card; deben consultarse en la documentacion oficial del modelo base.
- El modelo IQ3_S depende de la tecnica GSQ-RCO de IST Austria; su licencia y condiciones no se detallan en la informacion disponible.
- No se documentan capacidades de tool calling, agentes avanzados ni vision; no asumir su disponibilidad.
- El repositorio ocupa 191,1 GB en total, lo que exige espacio en disco considerable para descargar todas las variantes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/en0002/Qwen4-35B-A3B-ja-clean-PLE-BF16-GGUF
- Modelo base (adaptacion japonesa): https://huggingface.co/satost112/Qwen4-35B-A3B-ja-clean
- Cuantizacion GGUF sin PLE en BF16: https://huggingface.co/en0002/Qwen4-35B-A3B-ja-clean-GGUF
- Variante GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Dataset imatrix: https://huggingface.co/datasets/kunishou/hh-rlhf-49k-ja
