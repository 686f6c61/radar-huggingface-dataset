# HadrianLabs/Inkling-2-Mini-Hadrian-Aether

## Resumen

Hadrian-Inkling-2-Mini (Aether) es una cuantización en formato `.aether` (`AETHERMF v2`) del modelo multimodal `thinkingmachines/Inkling-2-Mini`, publicada por Hadrian Labs, un laboratorio de IA con sede en Nueva Zelanda. El modelo base es un transformer de mezcla de expertos (MoE) con torre de visión (`inkling2v` ViT) y ventana de contexto de 1.048.576 tokens, orientado a tareas de image-text-to-text con controles de esfuerzo de razonamiento (`reasoning_effort`).

La aportación de esta release es una cuantización nativa para GPUs NVIDIA Blackwell (`sm_120` / `sm_121`) que combina NVFP4 bit-exacto en las capas `L00–L19`, NVFP4 óptimo ponderado por Hessian en la coda BF16 (`L20–L23`), un borrador especulativo DFlash 2 embebido y la torre de visión ViT dentro del mismo fichero. Se distribuye en dos variantes: `NVFP4` (16,47 GiB, 24/24 capas en NVFP4) y `Compact` (15,04 GiB, con capas IQ2_S/IQ3_S en el tronco inferior para caber en una GPU de 16 GB).

Su relevancia radica en que consigue fidelidad cercana a Q8 (perplejidad 6,4754 frente a 6,4828 del `UD-Q8_K_XL` de 21,3 GiB) con un fichero un 23 % más pequeño, y mantiene el contexto completo de 1M tokens y el soporte multimodal sin ficheros adicionales. La contrapartida es una compatibilidad muy restringida: solo funciona con el motor Hadrian Aether compilado con soporte `inkling2` sobre Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con torre de visión ViT (`inkling2v`) y borrador especulativo DFlash 2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | NVFP4 (variante NVFP4 y capas `L12–L23` de Compact); IQ2_S, IQ3_S e IQ4_NL (tronco inferior de Compact); Q8_0 en el tronco denso; BF16 en embeddings, cabeza y controladores de bucle; F32 en routers, norms y biases |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | `.aether` (`AETHERMF v2`), fichero único autocontenido |

## Arquitectura y entrenamiento

El modelo base `thinkingmachines/Inkling-2-Mini` emplea una arquitectura MoE con mecanismo de bucle (`inkling2_loop`), función de activación SwiGLU con softcap `tanh(u/25)`, torre de visión `inkling2v` y controles de `reasoning_effort`. Hadrian Labs no entrena el modelo desde cero: parte de los pesos del modelo base y aplica un pipeline de cuantización específico para Blackwell.

El detalle técnico de la cuantización incluye tres componentes. Primero, NVFP4 bit-exacto sin pérdida de recuantización en las capas `L00–L19` (o `L12–L19` en Compact), tomado directamente de la release nativa. Segundo, NVFP4 óptimo de tres pasadas ponderado por Hessian por experto en la coda BF16 (`L20–L23`), con ajuste exacto al softcap `tanh(u/25)` del SwiGLU de Inkling-2-Mini, lo que reduce el MSE ponderado por activaciones entre un 29,7 % y un 35,9 % frente a RTN ingenuo. Tercero, un borrador de bloques DFlash 2 (`incoai/Inkling-2-Mini-DFlash2`, 0,49 GiB de VRAM) embebido que ofrece aceleraciones de decodificación de 1,88x a 2,00x.

El tronco denso se mantiene en `Q8_0`, los embeddings, cabeza y controladores de bucle en BF16, y los routers, norms y biases en F32, lo que preserva la ventana completa de 1.048.576 tokens y los controles de `reasoning_effort`. La torre de visión se empaqueta como `mmproj-BF16.gguf` con 0 GiB de VRAM en reposo y se carga dinámicamente al enviar imágenes. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento con control de esfuerzo (`reasoning_effort`) y etiquetas think.
- Generación de código: 95,12 % de pass@1 en HumanEval (156/164) en la variante NVFP4.
- Comprensión multimodal image-text-to-text mediante la torre de visión `inkling2v` embebida.
- Contexto largo de hasta 1.048.576 tokens, útil para documentos extensos y conversaciones multi-turno.
- Decodificación especulativa integrada con DFlash 2 para acelerar la generación.
- Soporte de bucle (`inkling2_loop`) para razonamiento iterativo.
- Capacidades multilingües limitadas al inglés (`en`).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Generación de código en producción: con un 95,12 % de pass@1 en HumanEval y decodificación especulativa DFlash 2, el modelo es adecuado para asistentes de código en IDE y pipelines de CI/CD que requieran generación rápida de funciones y tests.
- Análisis de documentos extensos: la ventana de 1.048.576 tokens permite procesar contratos, informes o bases de código completas en una sola pasada sin troceado.
- Atención al cliente multimodal: la torre de visión embebida permite gestionar conversaciones multi-turno con imágenes adjuntas (capturas, facturas, fotos de producto) manteniendo el contexto largo entre turnos.
- Asistente de razonamiento con control de esfuerzo: los controles de `reasoning_effort` permiten ajustar el coste computacional por consulta, útil en entornos donde se necesita equilibrio entre latencia y precisión.
- Despliegue en estación de trabajo con GPU de 16 GB: la variante Compact cabe en una RTX 5060 Ti 16 GB con 100 % de acierto de VRAM a 15K de contexto y 155,1 tok/s, adecuada para prototipado local y demos.
- Procesamiento de imágenes y texto en flujos de accesibilidad: la carga dinámica de la torre de visión con 0 GiB en reposo permite mantener el modelo residente y activar la visión solo cuando llega una imagen.
- Evaluación comparativa de cuantizaciones: el par NVFP4/Compact y las métricas de KLD y perplejidad publicadas sirven como referencia para estudiar el impacto de la cuantización en modelos MoE.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), ejecutados en una NVIDIA RTX 5060 Ti 16 GB (PCIe Gen 5), `temperature=0`, `seed=42`, `effort=0`, sin caché de prompt.

| Build | Formato | Tamano | WikiText-2 KLD (vs. Q8) | WikiText-2 PPL (base 6,4828) | Top-1 agreement | HumanEval pass@1 (n=164) | IC 95 % Wilson | Memoria conductual (n=200) | Vision + DFlash 2 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| Hadrian-Inkling-2-Mini-NVFP4 | AETHERMF v2 | 16,47 GiB | 0,01194 | 6,4754 | 95,70 % | 95,12 % (156/164) | [90,7 %, 97,5 %] | 8/8 canary; 40/40 term | Si (+0 MiB vis) |
| Hadrian-Inkling-2-Mini-Compact | AETHERMF v2 | 15,04 GiB | 0,02006 | 6,5400 | 93,86 % | 94,51 % (155/164) | [89,9 %, 97,1 %] | 98,00 % (196/200) | Si (+0 MiB vis) |
| Hadrian CAND-B (GGUF) | GGUF | 12,75 GiB | 0,02011 | no disponible | 94,20 % | 91,7 % (n=60) | no disponible | ~90,9 % | No |

Datos adicionales de rendimiento declarados por el autor:

- Compact: 100 % de acierto de VRAM a 15K de contexto con 155,1 tok/s; prefill en frío de 3.659 tok/s a 16K (+32 % frente al pack oficial de 19,6 GB); mediana de 181,5 tok/s en HumanEval.
- NVFP4: perplejidad 6,4754 frente a 6,4828 del `UD-Q8_K_XL` de 21,3 GiB.
- Aceleración de decodificación con DFlash 2: 1,88x–2,00x.

## Requisitos de hardware

- GPU NVIDIA Blackwell exclusivamente (`sm_120` / `sm_121`): RTX 50-series y RTX PRO Blackwell. No funciona en RTX 40-series ni anteriores.
- Variante NVFP4 (16,47 GiB): recomendada para 24 GB o más en multi-GPU, o 16 GB con contexto corto.
- Variante Compact (15,04 GiB): diseñada para una única GPU Blackwell de 16 GB con contexto de 16K a 64K; 100 % de acierto de VRAM a 15K de contexto.
- VRAM adicional: 0,49 GiB para el borrador DFlash 2; 0 GiB en reposo para la torre de visión (se carga dinámicamente).
- Motor de inferencia: exclusivamente Hadrian Aether compilado con `inkling2` (`-DAETHER_MODELS="qwen4exp;deepseek41;inkling2"`). No es compatible con llama.cpp, Ollama ni LM Studio.
- Alternativa universal: existe una build GGUF `Hadrian-Inkling-2-Mini-Compact` para GPUs no Blackwell.
- Throughput declarado: 155,1 tok/s a 15K de contexto (Compact), 181,5 tok/s de mediana en HumanEval, 3.659 tok/s de prefill en frío a 16K.

## Comparativa con modelos similares

| Modelo | Formato | Tamano | Contexto | HumanEval pass@1 | KLD vs. Q8 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---:|---|---|
| Hadrian-Inkling-2-Mini-NVFP4 | AETHERMF v2 | 16,47 GiB | 1.048.576 | 95,12 % | 0,01194 | apache-2.0 | Solo Blackwell + Hadrian Aether |
| Hadrian-Inkling-2-Mini-Compact | AETHERMF v2 | 15,04 GiB | 1.048.576 | 94,51 % | 0,02006 | apache-2.0 | Solo Blackwell + Hadrian Aether |
| Hadrian CAND-B (GGUF) | GGUF | 12,75 GiB | no disponible | 91,7 % (n=60) | 0,02011 | apache-2.0 | Universal (llama.cpp y compatibles) |
| thinkingmachines/Inkling-2-Mini | BF16 (base) | no disponible | 1.048.576 | no disponible | referencia | apache-2.0 | Universal |

No se dispone de datos de benchmarks de `thinkingmachines/Inkling-2-Mini` en la información proporcionada, por lo que la comparativa con el modelo base se limita a la arquitectura y la licencia.

## Limitaciones y advertencias

- Compatibilidad restringida: solo funciona en GPUs NVIDIA Blackwell (`sm_120` / `sm_121`) con el motor Hadrian Aether compilado con `inkling2`. No es ejecutable en llama.cpp, Ollama ni LM Studio.
- Idioma: solo inglés (`en`); no hay soporte multilingüe declarado.
- Benchmarks no verificados: todos los resultados del model-index tienen `verified: false` y fueron medidos por el autor en una única GPU.
- HumanEval con `effort=0`: los resultados de código se obtuvieron con el esfuerzo de razonamiento desactivado, por lo que no reflejan el rendimiento en modo de razonamiento extendido.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni de tasas de alucinación.
- Sesgos: no se ha publicado información sobre sesgos del modelo base ni de la cuantización.
- Contexto largo: aunque se preserva la ventana de 1.048.576 tokens, el rendimiento en contextos muy largos no está medido en la información disponible; la variante Compact está pensada para 16K–64K.
- Licencia Apache 2.0: permite uso comercial, pero la dependencia del motor Hadrian Aether y del hardware Blackwell condiciona el despliegue en producción.
- La variante Compact usa capas IQ2_S e IQ3_S en el tronco inferior (`L0–L11`), lo que introduce pérdida de fidelidad frente a NVFP4 (KLD 0,02006 frente a 0,01194).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HadrianLabs/Inkling-2-Mini-Hadrian-Aether
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build GGUF universal: https://huggingface.co/HadrianLabs/Inkling-2-Mini-Hadrian-Compact-GGUF
- Borrador especulativo DFlash 2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Motor de inferencia Hadrian Aether: https://github.com/hadrian-labs/aether
- Organización Hadrian Labs: https://github.com/hadrian-labs
