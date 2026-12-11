# AtomicChat/Inkling-2-Mini-Uncensored-GGUF

## Resumen

Inkling-2-Mini-Uncensored-GGUF es una compilación en formato GGUF del modelo thinkingmachines/Inkling-2-Mini, publicada por AtomicChat. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 26.070.385.152 parámetros totales y aproximadamente 3.400 millones de parámetros activos por token, según indica la model card. Incorpora un núcleo con bucles ("looped core") y admite entrada de texto e imagen, lo que lo sitúa en la categoría image-text-to-text. La licencia declarada es Apache-2.0.

La contribución de AtomicChat consiste en un ajuste LoRA orientado a eliminar restricciones de contenido ("uncensored") sobre los pesos del modelo base, distribuido de dos formas: como adaptador LoRA independiente aplicable a cualquier GGUF del repositorio base, y como archivos GGUF ya fusionados con el ajuste incorporado en varias cuantizaciones (AD-Q4_K, AD-IQ3_S, AD-IQ2_M, entre otras). El repositorio incluye además el proyector de visión original sin modificar en formato F16 y BF16.

El modelo resulta relevante para quienes necesitan ejecutar localmente un MoE multimodal de tamaño medio con llama.cpp, con la posibilidad de controlar el equilibrio entre calidad y consumo de VRAM mediante cuantizaciones de 2 a 4 bits y la reasignación selectiva de expertos FFN a la CPU. La model card documenta métricas de divergencia (KLD y top-1) frente al BF16 original para cada cuantización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con núcleo con bucles ("looped core"); multimodal texto-imagen |
| Parámetros totales | 26.070.385.152 (26,07 B) |
| Parámetros activos | ~3,4 B por token (según model card) |
| Longitud de contexto | Hasta 185.000 tokens en las pruebas documentadas con llama.cpp (configuración `-c 185000`); el ejemplo básico usa 32.768 |
| Tipos de cuantización | AD-Q4_K, AD-IQ4_XS, AD-IQ3_S, AD-IQ2_M, LoRA en GGUF (de BF16 a 1-bit); proyector de visión F16 y BF16; borrador DSpark Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); adaptador LoRA en GGUF; proyector mmproj separado |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 26,07 B de parámetros totales y unos 3,4 B activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamaño. La arquitectura incorpora un "looped core", un mecanismo de repetición de bloques que la model card menciona pero no detalla. El modelo procesa tanto texto como imágenes mediante un proyector de visión independiente (`mmproj`), que en esta compilación se distribuye sin cambios respecto al original en F16 y BF16.

Los pesos publicados por AtomicChat son el resultado de aplicar un ajuste LoRA sobre el modelo base para eliminar restricciones de contenido. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO en el modelo base ni en el ajuste LoRA. La model card sí documenta la metodología de evaluación de las cuantizaciones: divergencia KL (KLD) y coincidencia top-1 frente al BF16 original sobre un corpus neutro de 87 fragmentos de 4.096 tokens. La implementación en llama.cpp requiere la arquitectura "Inkling 2 loop" introducida en el PR #32694, con compilaciones b12600 o superiores.

## Capacidades

- Generación de texto conversacional multi-turno.
- Entrada de imagen junto con texto (pipeline image-text-to-text) mediante el proyector de visión incluido.
- Razonamiento y respuestas de tipo conversacional; la model card etiqueta el modelo como "conversational".
- Ejecución local offline con llama.cpp y llama-server.
- Compatibilidad con decodificación especulativa mediante el borrador DSpark Q8_0 opcional.
- Ajuste "uncensored" que reduce el rechazo de peticiones en el modelo fusionado.
- Soporte de plantillas de chat vía `--jinja`.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistencia conversacional local: el modelo puede mantener diálogos multi-turno con hasta 185.000 tokens de contexto en las configuraciones probadas, lo que permite adjuntar historiales extensos o documentación completa sin truncar.
- Análisis de documentos con imágenes: al aceptar entrada image-text-to-text, puede extraer información de capturas, diagramas o páginas escaneadas junto con instrucciones textuales, usando el proyector mmproj F16.
- Despliegue en estaciones de trabajo con GPU de consumo: las cuantizaciones AD-IQ4_XS y AD-IQ3_S, combinadas con la reasignación de expertos FFN a la CPU (`-ot`), permiten ejecutar el modelo en tarjetas como la RTX 3060 o la A10 con picos de VRAM de 13,6 a 15,4 GiB.
- Generación de texto sin restricciones de contenido: el ajuste LoRA está pensado para aplicaciones creativas o de investigación que requieren respuestas no filtradas; debe evaluarse el cumplimiento normativo antes de usarlo en producción.
- Procesamiento por lotes de prompts largos: con 180.000 tokens de entrada reales, la model card reporta 104,4 tok/s de procesamiento de prompt y 19,2 tok/s de generación en una A10, adecuado para tareas de resumen o extracción sobre corpus extensos.
- Servicio de inferencia con llama-server: la integración con `--jinja`, caché KV cuantizada (`-ctk q8_0 -ctv q8_0`) y decodificación especulativa DSpark permite montar un endpoint compatible con clientes de chat en infraestructura propia.
- Investigación sobre cuantización: el repositorio publica métricas KLD y top-1 por cuantización, útil para estudiar la degradación de un MoE de 26 B al comprimirlo a 2-4 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí incluye métricas de fidelidad de cuantización frente al BF16 original:

| Archivo | Tamaño (GB) | KLD vs BF16 | Top-1 | Referencia en repo base (KLD / top-1) |
|---|---:|---:|---:|---|
| AD-Q4_K | 16,53 | 0,0115 | 95,6 % | 0,0080 / 96,3 % |
| AD-IQ3_S | 13,34 | 0,0235 | 93,8 % | 0,0205 / 94,2 % |
| AD-IQ2_M | 8,67 | 0,132 | 85,7 % | 0,130 / 85,7 % |
| LoRA (adaptador) | 0,04 | — | — | — |
| mmproj F16/BF16 | 0,64 | — | — | — |

Mediciones de inferencia en NVIDIA A10 con llama.cpp b12600, archivo AD-IQ4_XS, 2.048 tokens de entrada y 64 de salida:

| Ventana y microbatch | Expertos FFN | VRAM pico (todo GPU → split) | Decode (todo GPU → split) |
|---|---|---:|---:|
| `-c 32000 -ub 336` | bloques 18-23 a CPU | 16,70 → 13,62 GiB | 44,1 → 39,3 tok/s |
| `-c 185000 -ub 128` | bloques 0-5 y 18-23 a CPU | 21,58 → 15,40 GiB | 43,6 → 35,3 tok/s |

Con 180.000 tokens de entrada reales en la configuración de 185K: 104,4 tok/s de procesamiento de prompt y 19,2 tok/s de generación.

## Requisitos de hardware

- VRAM estimada: entre 8,67 GB en disco para AD-IQ2_M y 16,53 GB para AD-Q4_K; el pico medido con AD-IQ4_XS va de 13,62 a 15,40 GiB según la ventana de contexto y la distribución de expertos.
- GPU recomendadas: NVIDIA A10 (mediciones documentadas), RTX 3060 (configuraciones compartidas por un usuario), y por capacidad de VRAM, tarjetas de 16-24 GB para las cuantizaciones Q4; A100/H100 para contexto completo sin descarga de expertos.
- Cabe en GPU de consumo: sí, con cuantizaciones IQ3/IQ4 y reasignación de expertos FFN a la CPU; la RTX 3060 aparece citada en las discusiones del repositorio como plataforma viable.
- Opciones de despliegue: llama.cpp (compilación b12600 o superior, `llama-server`), con soporte de caché KV cuantizada, `--jinja`, `-fa on` y decodificación especulativa DSpark (requiere compilación del PR #32218). vLLM, Ollama y TGI: no disponible en la información proporcionada.
- Throughput estimado: 35-44 tok/s de decodificación en A10 con AD-IQ4_XS y contexto de 32K; 19,2 tok/s con 180K tokens de entrada; 104,4 tok/s de procesamiento de prompt en ese último caso.
- Flags de referencia de la model card: `--no-mmproj-offload -ngl 99 --no-op-offload -b 2048 -fa on -ctk q8_0 -ctv q8_0 -np 1 --fit off --cache-ram 0`.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored (este) | 26,07 B | ~3,4 B | hasta 185K en pruebas | Apache-2.0 | GGUF + LoRA | Multimodal, ajuste uncensored |
| thinkingmachines/Inkling-2-Mini | 26,07 B | ~3,4 B | no disponible | Apache-2.0 | safetensors (base) | Modelo original sin ajuste |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | 35 B (A3B) | ~3 B | no disponible | no disponible | GGUF | Misma familia de compilaciones de AtomicChat; sin datos de benchmark comparables |
| AtomicChat/Ternary-Bonsai-2.5-27B-Uncensored-LoRA-GGUF | 27 B | no disponible | no disponible | no disponible | GGUF + LoRA | Tamaño similar; sin datos de rendimiento en la información disponible |

No se dispone de resultados de benchmarks comunes que permitan una comparación cuantitativa de rendimiento entre estos modelos.

## Limitaciones y advertencias

- El ajuste "uncensored" elimina filtros de contenido: puede generar material ofensivo, ilegal o inseguro; es responsabilidad del desplegador aplicar moderación y cumplir la normativa aplicable.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones de factualidad en la información disponible.
- Idiomas soportados no declarados; no hay garantía de calidad fuera del inglés.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y el ajuste deben verificarse contra la LICENSE del repositorio; el ajuste LoRA cambia el comportamiento respecto al original y puede afectar a la idoneidad para producción.
- Requiere llama.cpp b12600 o superior con soporte de la arquitectura "Inkling 2 loop"; las compilaciones anteriores no cargarán los GGUF actualizados.
- La decodificación especulativa DSpark exige una compilación del PR #32218, aún no integrada en la rama principal según la model card.
- La cuantización AD-IQ2_M degrada notablemente la fidelidad (KLD 0,132, top-1 85,7 %); no se recomienda para tareas sensibles a la precisión.
- El contexto máximo práctico depende de la VRAM: 185K requiere descargar expertos a la CPU y reduce la velocidad de decodificación a ~35 tok/s en A10.
- No se documentan sesgos específicos, datos de entrenamiento ni procesos de alineación del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF del modelo base: https://huggingface.co/AtomicChat/Inkling-2-Mini-GGUF
- PR de llama.cpp con la arquitectura Inkling 2 loop: https://github.com/ggml-org/llama.cpp/pull/32694
- PR antiguo de implementación (obsoleto): https://github.com/ggml-org/llama.cpp/pull/32695
- PR de soporte del borrador DSpark: https://github.com/ggml-org/llama.cpp/pull/32218
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-inkling-2-mini-uncensored-locally
- Demo en AI/ML API: https://aimlapi.com/inkling-2-mini-uncensored
- Atomic Chat: https://atomic.chat/
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- Perfil de X: https://x.com/atomic_chat_hq
- Discusión con configuraciones para RTX 3060/A10: https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF/discussions/6#6b0b252a9e5243b50dd90142
