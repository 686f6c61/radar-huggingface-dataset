# LeonidasTGBU/Temple-Tiny-Nanbeige43-3B-Neutrino

## Resumen

Temple-Tiny-Nanbeige43-3B-Neutrino (v2) es un ajuste fino experimental del modelo base Nanbeige/Nanbeige4.3-3B desarrollado por el usuario de Hugging Face LeonidasTGBU dentro de su colección Temple Models. Se trata de una variante orientada a conversación y a la exportación en cuantizaciones agresivas, empaquetada con sidecars propios (Engram v2, DFlash-2, KV-QAT INT4 y WS-Loop k=3) que se cargan de forma opcional junto al checkpoint principal.

El modelo emplea una arquitectura derivada de Nanbeige4.3-3B (transformer de aproximadamente 1.830 millones de parámetros según los metadatos del Hub, aunque el nombre comercial haga referencia a 3B), con pesos en formato safetensors y soporte de código personalizado (`custom_code`). El repositorio ocupa 3,4 GB, y el autor reporta una exportación SuperTern-v3.5 de 2,879 GB con 154 capas lineales cuantizadas y una similitud coseno media de 0,94746 respecto al modelo en BF16.

Su relevancia actual es limitada pero destacable en el ámbito de la investigación en cuantización extrema y en técnicas de aceleración de la decodificación: el autor publica "recibos" de verificación de cada palanca técnica aplicada (KL-anchored Riemann soup, drafter de estados ocultos, QAT de KV en INT4, decodificación especulativa), lo que lo convierte en un artefacto útil para desarrolladores que experimentan con despliegue en GPUs de consumo. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que debe considerarse un proyecto de autor individual, no un modelo de producción con respaldo de comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Nanbeige4.3-3B; no disponible el detalle exacto de capas y dimensiones |
| Parametros totales | 1.832.903.680 (metadatos del Hub); el nombre comercial indica 3B |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Exportación SuperTern-v3.5 (`vq4d_256`, 2,879 GB); exportación NVFP4 (`NVFP4A16`, 3,813 GB); sidecar KV-QAT INT4 para la caché KV; BF16 en el checkpoint base |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (checkpoint principal) y sidecars en `.safetensors` y `.pt` |

Otras especificaciones relevantes:

| Dato | Valor |
|---|---|
| Repositorio | 3,4 GB |
| Librería | transformers (con `--trust-remote-code`) |
| Modelo base | Nanbeige/Nanbeige4.3-3B |
| Pipeline | text-generation |
| Sidecars incluidos | `sidecars/engram_l2_gate.safetensors`, `engrams/quad/`, `engrams/v2/`, `sidecars/dflash_drafter.pt`, `sidecars/kv_qat_fhead_sidecar.safetensors`, `ws_loop_k3/ws_loop_gammas.safetensors`, `htern/` |

## Arquitectura y entrenamiento

El punto de partida es el checkpoint Nanbeige/Nanbeige4.3-3B en precisión BF16. Sobre él, el autor aplica un LoRA de ajuste supervisado de tipo assistant-only con máscara, entrenado sobre WaltonFuture/Riemann-8K-SFT (80 pasos, `kl_beta=0.60`, NLL de validación de -0,12897) y fusionado mediante una media "soup" conservadora con `alpha=0.50`. El resultado reportado es una caída del NLL de test de 1,56845 a 1,52694 con una divergencia KL de 0,01424 respecto al checkpoint inicial y 0 de 3 muestras degeneradas.

El bundel incorpora además varias palancas técnicas verificadas por el autor: un módulo Engram v2 en la visita 0 antes del bucle (ganancia NLL de 0,57998 frente a 1,10413 en estado apagado y 1,10389 con claves aleatorizadas, sobre 499 aciertos), sidecars Engram Quad y Cuckoo v2 (ganancia causal 0,815 y ganancia NLL 3,099 respectivamente), un drafter DFlash-2 que predice estados ocultos para decodificación especulativa (MSE reducido de 8,8217 a 0,1781, coseno 0,9808, coincidencia top-1 del 75,41%), una cuantización QAT fija de la caché KV en INT4 (22 capas × 8 cabezas KV × 128 dimensiones, NLL de 1,47132 y KL frente a BF16 de 0,14118) y unas gammas WS-Loop con k=3 (delta NLL de -0,001459, atestación correcta). No se detalla el número de tokens de entrenamiento ni la composición completa del dataset más allá de la referencia a Riemann-8K-SFT.

## Capacidades

- Generación de texto conversacional en inglés y en el resto de idiomas que herede el modelo base; la ficha no declara cobertura multilingüe.
- Razonamiento aritmético de nivel escolar, con una mejora reportada de +20 puntos en GSM8K (5-shot) respecto a la base.
- Generación de código funcional evaluada en HumanEval+ con ejecución real (evalplus).
- Llamada a herramientas (tool calling / function calling) con formato AST validado: 95,83 % en BF16 y 100 % en la variante NVFP4 sobre 24 sondas.
- Capacidades de agente de un solo paso a través de tool calling; no se declara razonamiento multi-paso sostenido.
- Decodificación especulativa mediante el drafter DFlash-2 incluido como sidecar.
- Caché KV cuantizada en INT4 mediante QAT como palanca de memoria.
- Coherencia multi-eje evaluada con suites internas del autor (87,50 % en BF16, 91,67 % en NVFP4).

## Casos de uso

- Asistentes conversacionales ligeros en GPUs de consumo: con 1.830 millones de parámetros y una exportación SuperTern de 2,879 GB, el modelo cabe en una RTX 3060 de 12 GB o incluso en tarjetas de 8 GB con cuantización extrema, lo que permite desplegar un chatbot local sin depender de la nube.
- Decodificación especulativa en investigación: el drafter DFlash-2 incluido sirve como banco de pruebas para medir la aceleración real de la decodificación especulativa sobre estados ocultos en un transformer pequeño, con métricas de coincidencia top-1 ya reportadas (75,41 %).
- Reducción de memoria en inferencia con caché KV cuantizada: el sidecar KV-QAT INT4 permite experimentar con latencias y consumo de VRAM en contextos largos manteniendo una KL frente a BF16 de 0,14118, útil para proyectos que evalúan el compromiso calidad-memoria.
- Agentes de automatización con herramientas: la tasa de acierto del 95,83 % en BFCL-Clean (23 de 24 sondas) respalda el uso del modelo como planner simple que invoque APIs o funciones en pipelines internos, siempre con validación de argumentos en el cliente.
- Generación de código asistida en entornos con presupuesto muy ajustado: el 65 % de pass@1 en HumanEval+ lo sitúa como opción para autocompletado de utilidades y scripts en estaciones de trabajo sin GPU dedicada, cuantizado a 4 bits y servido con vLLM o llama.cpp.
- Tutoría de matemáticas básicas con verificación: el 82 % en GSM8K 5-shot permite usarlo como generador de soluciones que luego se validan con un evaluador simbólico, un patrón habitual en sistemas educativos locales.
- Banco de pruebas para técnicas de cuantización extrema: el bundel incluye exportaciones vq4d_256 y NVFP4 verificadas y sidecars opcionales, por lo que es útil como referencia reproducible en artículos sobre cuantización ternaria o de 4 bits.

## Benchmarks y rendimiento

El autor publica comparaciones directas entre el modelo base (Gen-0 Base BF16), la versión v2 en BF16 y la versión v2 NVFP4, ejecutadas en una RTX 3090 con `lm_eval` y evalplus. Se excluyen explícitamente GPQA y SWE-bench por avisos de contaminación.

| Benchmark | Base BF16 | v2 BF16 | v2 NVFP4 | Delta v2 vs base |
|---|---:|---:|---:|---:|
| ARC-Challenge (acc_norm, 1.172) | 47,87 % | 50,85 % | — | +2,98 pp |
| PIQA (acc_norm, 1.838) | 72,36 % | 73,12 % | — | +0,76 pp |
| WinoGrande (acc, 1.267) | 57,62 % | 58,72 % | — | +1,10 pp |
| Macro de 3 benchmarks MC | 59,28 % | 60,90 % | — | +1,62 pp |
| GSM8K (5-shot strict, 200 pares vLLM) | 62,00 % | 82,00 % | 74,50 % | +20,00 pp |
| HumanEval+ (evalplus, 40 ejecuciones pass@1) | 50,00 % (20/40) | 65,00 % (26/40) | 55,00 % (22/40) | +15,00 pp |
| BFCL-Clean (24 sondas AST) | 91,67 % (22/24) | 95,83 % (23/24) | 100,00 % (24/24) | +4,16 pp |
| Coherency-Clean (24 sondas multi-eje) | 87,50 % | 87,50 % | 91,67 % (22/24) | 0,00 pp |
| Macro de 7 benchmarks decontaminados | 67,00 % | 73,29 % | — | +6,29 pp |

La macro de siete benchmarks indica 6 victorias, 1 empate y 0 regresiones según el autor.

## Requisitos de hardware

- VRAM estimada: el checkpoint BF16 de 1.830 millones de parámetros requiere en torno a 4 GB de pesos más la caché KV; la exportación NVFP4 de 3,813 GB cabe en GPUs de 8 GB, y la SuperTern-v3.5 de 2,879 GB cabe en GPUs de 6-8 GB.
- GPU recomendadas: RTX 3090 (la referencia de las pruebas del autor), RTX 4090, RTX 4080, A100 o H100 para cargas concurrentes; en GPUs de 8 GB (RTX 3060 Ti, RTX 4060) solo caben las variantes cuantizadas.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 u 8 GB y superiores con cuantización NVFP4 o SuperTern.
- Opciones de despliegue: vLLM con `--trust-remote-code` (el autor indica que la raíz del repositorio carga sin problemas y los sidecars quedan aislados en subdirectorios), transformers con código personalizado; no se menciona compatibilidad con llama.cpp, Ollama o TGI, y la presencia de `custom_code` la hace improbable sin conversión previa.
- Latencia y throughput estimados: el autor reporta 1.081 tokens/s en modo batched con vLLM NVFP4 sobre RTX 3090 en arranque en frío; no se proporcionan datos de latencia por token ni de throughput en BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Temple-Tiny-Nanbeige43-3B-Neutrino (este) | 1.830 M (metadatos) | No disponible | Apache 2.0 | Hugging Face, 0 descargas, autor individual | Exportaciones extremas, sidecars propios |
| Nanbeige/Nanbeige4.3-3B | ~3 B (según nombre) | No disponible | No disponible en esta ficha | Hugging Face, modelo base oficial | Origen del ajuste; sirve como referencia BF16 |
| Qwen2.5-1.5B-Instruct | 1.540 M | 32.768 tokens | Apache 2.0 | Ampliamente distribuido | Mismo rango de tamaño; benchmarks públicos comparables |
| Llama 3.2 1B Instruct | 1.240 M | 131.072 tokens | Llama 3.2 Community License | Ampliamente distribuido | Mismo rango; licencia restrictiva para uso comercial |

No se dispone de comparativas directas entre este modelo y los alternativos de la misma categoría publicadas por el autor. Las cifras de Qwen y Llama proceden de documentación pública general, no de ejecuciones conjuntas con este modelo.

## Limitaciones y advertencias

- Proyecto de autor individual con 0 descargas y 0 likes en el momento de la consulta; no cuenta con soporte comunitario ni con un proceso de publicación revisado por terceros.
- Las métricas reportadas proceden de ejecuciones del propio autor en un único host (RTX 3090) y no han sido replicadas de forma independiente.
- Los benchmarks de GPQA y SWE-bench se excluyen explícitamente por avisos de contaminación, lo que limita la evaluación en áreas de razonamiento avanzado y tareas de ingeniería.
- La coherencia multi-eje es baja en cifras absolutas (87,50 % en BF16), y el autor reconoce muestras de degeneración en las evaluaciones de fusión (0 de 3 tras la soup, pero no antes).
- El tamaño real (1.830 M parámetros en metadatos) no coincide con el nombre comercial "3B", lo que puede confundir la planificación de memoria.
- La ventana de contexto no se publica, por lo que no debe asumirse un contexto largo sin verificarlo en el config del modelo base.
- Idiomas soportados no disponibles; se recomienda validar el rendimiento en castellano antes de cualquier despliegue en producción.
- El uso de `trust_remote_code` implica ejecutar código del autor; debe revisarse el repositorio antes de cargarlo en entornos productivos.
- La licencia Apache 2.0 permite uso comercial del ajuste, pero el modelo base Nanbeige podría tener condiciones adicionales no detalladas en esta ficha.
- Los sidecars (Engram, DFlash-2, KV-QAT, WS-Loop) son específicos de la cadena de herramientas del autor y no forman parte de una ruta de inferencia estándar; su uso en vLLM genérico no está garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Tiny-Nanbeige43-3B-Neutrino
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Checkpoint previo mencionado en la model card: https://huggingface.co/LeonidasTGBU/Temple-Tiny-Nanbeige43-3B-Complete
- Variante NVFP4 mencionada: https://huggingface.co/LeonidasTGBU/Temple-Tiny-Nanbeige43-3B-NVFP4
- Dataset de SFT referenciado: https://huggingface.co/datasets/WaltonFuture/Riemann-8K-SFT
