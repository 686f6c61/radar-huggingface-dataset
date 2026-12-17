# FoxlightAI/qwen3-5-4b-mtp

## Resumen

FoxlightAI/qwen3-5-4b-mtp es un artefacto auxiliar de decodificacion especulativa (MTP sidecar) derivado de Qwen/Qwen3.5-4B, publicado por FoxlightAI bajo licencia Apache 2.0. No es un modelo autonomo: contiene unicamente las cabezas de prediccion multi-token (multi-token prediction, MTP) que utiliza el motor Skulk para acelerar la decodificacion especulativa del modelo objetivo Qwen/Qwen3.5-4B.

El artefacto se extrajo con la herramienta skulk-weights-publisher 0.1.0 a partir de la revision 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a del modelo base y se distribuye en un unico fichero `mtp.safetensors` de aproximadamente 0,2 GB en precision completa bf16 sin cuantizar. La decision de mantener las cabezas en bf16 responde a que la precision del drafter determina directamente la tasa de aceptacion de los tokens propuestos.

Su relevancia es practica: al ser un sidecar independiente de la cuantizacion, un unico artefacto sirve para todas las variantes cuantizadas del modelo objetivo, lo que simplifica el despliegue de decodificacion especulativa en pipelines de inferencia con Skulk.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezas de prediccion multi-token (MTP) para decodificacion especulativa; no es un modelo completo |
| Parametros totales | no disponible (el repo ocupa 0,2 GB en bf16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo objetivo Qwen/Qwen3.5-4B) |
| Tipos de cuantizacion | bf16 sin cuantizar (unica variante publicada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`mtp.safetensors`) |

## Arquitectura y entrenamiento

El artefacto no es una red completa sino un conjunto de cabezas MTP extraidas del modelo Qwen/Qwen3.5-4B. Estas cabezas predicen varios tokens futuros de forma paralela y actuan como drafter en un esquema de decodificacion especulativa: el modelo objetivo verifica las propuestas y acepta o rechaza cada token. El sidecar se mantiene en bf16 sin cuantizar porque la precision del drafter condiciona la tasa de aceptacion y, por tanto, la ganancia real de velocidad.

No se dispone de informacion sobre el entrenamiento de las cabezas MTP, el numero de tokens utilizados, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones adicionales mas alla del propio mecanismo MTP y su integracion con el motor Skulk.

## Capacidades

- Decodificacion especulativa multi-token para el modelo objetivo Qwen/Qwen3.5-4B.
- Propuesta de varios tokens por paso de inferencia, verificados posteriormente por el modelo objetivo.
- Compatibilidad con todas las cuantizaciones del modelo objetivo (un sidecar por modelo base).
- Integracion con el motor Skulk mediante carga automatica desde el catalogo de Skulk Weights Publisher.
- No soporta generacion de texto de forma autonoma: no es un modelo independiente.
- No dispone de tool calling, capacidades de agente, vision, audio ni modo de razonamiento propios.
- Capacidades multilingues: no disponibles (dependen del modelo objetivo).

## Casos de uso

- Aceleracion de inferencia en produccion con Skulk: cargar `mtp.safetensors` junto a Qwen/Qwen3.5-4B para reducir la latencia por token mediante decodificacion especulativa verificada.
- Despliegue con modelos cuantizados: al ser independiente de la cuantizacion, el mismo sidecar sirve para variantes GGUF, AWQ o GPTQ del modelo objetivo, evitando duplicar artefactos.
- Servidores de chat de baja latencia: la decodificacion especulativa reduce el tiempo hasta el primer token y el tiempo por token en cargas interactivas.
- Pipelines de generacion por lotes: mejora el throughput agregado cuando el drafter mantiene una tasa de aceptacion alta.
- Evaluacion comparativa de motores de inferencia: permite medir la ganancia de MTP frente a decodificacion autoregresiva estandar en Skulk.
- Integracion en entornos con memoria limitada: el sidecar ocupa unos 0,2 GB en bf16, un coste adicional pequeno frente al modelo objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM adicional para el sidecar: aproximadamente 0,2 GB en bf16, sumados a la memoria del modelo objetivo Qwen/Qwen3.5-4B.
- GPU recomendadas: no disponibles de forma especifica; dependen del modelo objetivo y del motor Skulk.
- Cabe en GPU de consumo: si, siempre que el modelo objetivo quepa; el sidecar anade un coste marginal de memoria.
- Opciones de despliegue: Skulk (unico motor documentado para este artefacto); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles; dependen de la tasa de aceptacion del drafter y del hardware.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FoxlightAI/qwen3-5-4b-mtp | Sidecar MTP (drafter) | no disponible (0,2 GB bf16) | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B | Modelo base completo | no disponible en la informacion | no disponible | Apache 2.0 | Hugging Face |
| Otros sidecars MTP de FoxlightAI | Sidecar MTP | no disponible | no disponible | Apache 2.0 | no disponible |

No se dispone de datos de rendimiento para comparar la ganancia de velocidad frente a alternativas.

## Limitaciones y advertencias

- No es un modelo autonomo: no puede cargarse ni ejecutarse sin el modelo objetivo Qwen/Qwen3.5-4B y el motor Skulk.
- Solo es compatible con la revision concreta del modelo base indicada en la model card (851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a); otras revisiones pueden requerir un sidecar distinto.
- La ganancia de velocidad depende de la tasa de aceptacion del drafter; en dominios muy especializados puede degradarse.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones idiomaticas propias, ya que hereda el comportamiento del modelo objetivo.
- Licencia Apache 2.0 heredada del modelo base; se recomienda revisar los terminos completos del modelo Qwen/Qwen3.5-4B antes de uso comercial.
- Artefacto con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia publica de validacion en produccion.
- No se especifican requisitos de version de Skulk ni de la herramienta skulk-weights-publisher para la carga.

## Enlaces

- Hugging Face: https://huggingface.co/FoxlightAI/qwen3-5-4b-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Motor Skulk: https://github.com/Foxlight-Foundation/Skulk
