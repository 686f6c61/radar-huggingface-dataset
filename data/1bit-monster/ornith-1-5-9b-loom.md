# 1bit-MONSTER/ornith-1.5-9b-loom

## Resumen

Ornith-1.5-9B-Loom es un paquete de despliegue (formato `.loom` más una tarjeta `model.json`) generado por 1bit-MONSTER sobre el checkpoint GGUF no modificado Ornith-1.5-9B-Q8_0 de ornith-ai, empaquetado específicamente para el runtime Loom en GPU AMD Ryzen AI Max+ 395 ("Strix Halo"). El modelo subyacente es un transformer multimodal image-text-to-text de 9B parámetros con licencia MIT, y esta variante se caracteriza por congelar el cuantizado Q8_0 como el más pequeño que supera el umbral interno del autor del 95 % de coincidencia top-1 frente a la referencia BF16.

Su relevancia es doble: por un lado, ofrece métricas reproducibles de degradación por cuantización (KLD y coincidencia top-1 sobre wikitext-2-raw) que permiten decidir qué fichero descargar con criterio cuantitativo; por otro, documenta un camino alternativo a llama.cpp ROCm con ganancias medidas de hasta +79 % en prefill con documentos largos y +27 % en decodificación corta, todo dentro del ecosistema de aceleración de AMD. El paquete incluye soporte de visión, decodificación especulativa y MTP en su etiquetado, así como la opción de activar o desactivar el modo de razonamiento mediante la etiqueta think.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (familia Ornith-1.5, detalles finos no disponibles) |
| Parámetros totales | 9B (según nomenclatura del modelo base) |
| Parámetros activos | No disponible (no se indica MoE) |
| Longitud de contexto | No disponible en la tarjeta; las pruebas de rendimiento llegan a 32k tokens de contexto y 32k de documento |
| Tipos de cuantización | Q8_0 (esta tarjeta); el repositorio base incluye BF16, Q6_K, Q5_K_M, Q4_K_M y Q3_K_M |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q8_0; 9,79 GB) dentro de paquete `.loom` + `model.json` |

## Arquitectura y entrenamiento

La tarjeta no documenta la arquitectura interna ni el proceso de entrenamiento del modelo Ornith-1.5-9B: no se indican número de tokens de entrenamiento, composición del dataset ni si hubo RLHF, DPO u otras fases de alineación. La información disponible se limita a que se trata de un modelo image-text-to-text con etiquetas que mencionan soporte de visión, decodificación especulativa y MTP (multi-token prediction), probablemente por herencia del modelo base ornith-ai/Ornith-1.5-9B.

La innovación técnica destacable está en el empaquetado para Loom, un runtime de ROCm/IREE: el paquete permite servir el GGUF con espera activa de completado en GPU (`completion_spin_ns=4294967295`) y un pool de memoria fijo (`--pool_backing=fixed`), lo que según las mediciones del autor mejora el throughput frente a llama.cpp ROCm con los mismos ficheros. El autor documenta además la selección del cuantizado mediante KLD frente a BF16 con `llama-perplexity --kl-divergence` sobre 16 ventanas de 512 tokens de wikitext-2-raw.

## Capacidades

- Generación de texto conversacional servida mediante API compatible con OpenAI (`/v1/chat/completions`).
- Entrada multimodal image-text-to-text (etiqueta `vision`).
- Modo de razonamiento opcional, controlable con la etiqueta think desactivándolo mediante `enable_thinking: false`.
- Etiquetado de decodificación especulativa y MTP (multi-token prediction); la tabla de rendimiento muestra el campo de tokens redactados aceptados como no disponible.
- Servicio multi-flujo: se reportan mediciones agregadas de 4 streams concurrentes.
- No se documentan idiomas soportados, ni tool calling, ni uso como agente en la información disponible.

## Casos de uso

- Despliegue local en equipos AMD Strix Halo: el paquete `.loom` está generado y medido sobre un Ryzen AI Max+ 395 (gfx1151); permite servir el modelo mediante `loom-fetch` y `loom-serve` sin compilar infraestructura propia.
- Evaluación de cuantización para producción: las tablas de KLD y coincidencia top-1 frente a BF16 permiten justificar la elección de Q8_0 (9,79 GB) frente a Q6_K o Q4_K_M cuando se exige una fidelidad mínima de logits.
- Procesamiento de documentos largos en GPU integrada: con 1637–1694 tok/s de prefill en ~1,1k–2,2k tokens y mediciones hasta 32k en el paquete Q4_K_M, es adecuado para resúmenes y preguntas sobre documentos extensos en un solo nodo.
- Atención al cliente multi-turno en local: el modelo se expone mediante una API compatible con OpenAI con plantilla de chat y razonamiento desactivable, lo que reduce latencia en conversaciones interactivas.
- Aplicaciones con input visual: la capacidad image-text-to-text permite clasificar o describir imágenes capturadas localmente sin enviar datos a terceros.
- Inferencia concurrente de baja escala: con 4 streams agregando 147 tok/s en Loom (paquete Q4_K_M), sirve para pequeños grupos de usuarios internos o pipelines de extracción de datos.
- Integración en flujos con requisitos de licencia permisiva: la licencia MIT del modelo base y del paquete facilita su incorporación a productos propietarios frente a alternativas con licencias más restrictivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K) en la información disponible. Sí se publican métricas de degradación por cuantización y de rendimiento del motor.

Degradación frente a BF16 (16 ventanas × 512 tokens de wikitext-2-raw):

| Fichero | Tamaño | KLD medio vs BF16 | Mismo top-1 |
|---|---|---|---|
| Ornith-1.5-9B-BF16.gguf (referencia) | 18,41 GB | 0,0000 | 99,97 % (frente a sus propios logits) |
| Ornith-1.5-9B-Q8_0.gguf (esta tarjeta) | 9,79 GB | 0,0041 | 98,06 ± 0,22 % |
| Ornith-1.5-9B-Q6_K.gguf | 7,56 GB | 0,0193 | 94,88 ± 0,34 % |
| Ornith-1.5-9B-Q5_K_M.gguf | 6,64 GB | 0,0220 | 93,85 ± 0,38 % |
| Ornith-1.5-9B-Q4_K_M.gguf | 5,78 GB | 0,0424 | 91,79 ± 0,43 % |
| Ornith-1.5-9B-local-Q3_K_M.gguf | 4,73 GB | 0,2226 | 79,53 ± 0,63 % |

Rendimiento del paquete Q8_0 en Loom (Ryzen AI Max+ 395, 2026-12-20):

| Modo | Decode tok/s (300 tokens) | Decode tok/s tras ~2k de prompt | Prefill tok/s (~1,1k) | Prefill tok/s (~2,2k) |
|---|---|---|---|---|
| Greedy sin drafter | 37,88 | 39,83 | 1637,3 | 1694,8 |

Rendimiento Loom vs llama.cpp ROCm (medido sobre el paquete Q4_K_M anterior, no re-medido en Q8_0):

| Métrica | llama.cpp | Loom | Margen | % del roofline |
|---|---|---|---|---|
| Decode tok/s, prompt corto | 47,2 | 60,0 | +27 % | 137 % |
| Decode tok/s, contexto 2k | 41,8 | 50,7 | +21 % | 117 % |
| Decode tok/s, contexto 32k | 38,6 | 45,5 | +18 % | 125 % |
| Prefill tok/s, documento 1k | 963,2 | 1488,5 | +55 % | 49 % |
| Prefill tok/s, documento 2k | 947,2 | 1494,2 | +58 % | 49 % |
| Prefill tok/s, documento 8k | 914,6 | 1577,3 | +72 % | 53 % |
| Prefill tok/s, documento 16k | 811,1 | 1450,5 | +79 % | 51 % |
| Prefill tok/s, documento 32k | 757,3 | 1357,9 | +79 % | 51 % |
| 4 streams, decode agregado | 116,9 | 147,0 | +26 % | 84 % |
| Speculative decoding, tokens aceptados | — | — | — | n/a |

## Requisitos de hardware

- VRAM/peso del fichero: 9,79 GB para Q8_0; 7,56 GB para Q6_K; 6,64 GB para Q5_K_M; 5,78 GB para Q4_K_M; 4,73 GB para Q3_K_M; 18,41 GB para BF16.
- Hardware medido: AMD Ryzen AI Max+ 395 (gfx1151, Strix Halo) con GPU integrada y memoria unificada; las medidas de KLD se hicieron solo en CPU (`-ngl 0 -t 4`).
- Compatibilidad con GPU de consumo: el paquete está orientado a Strix Halo con runtime Loom; no hay mediciones publicadas para NVIDIA (A100, H100, RTX 4090) ni para otras GPU de consumo.
- Opciones de despliegue: `loom-serve` mediante `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`; alternativamente el GGUF base es utilizable con llama.cpp (comparativa de referencia).
- Ajustes de sistema: en hosts con `memlock` de 8 MiB hay que lanzar `loom-serve` bajo `systemd-run` con `SystemCallFilter=~io_uring_setup` o elevar `ulimit -l`.
- Latencia y throughput: 37,88–39,83 tok/s de decodificación y ~1,64k–1,69k tok/s de prefill para Q8_0 en Loom; en Q4_K_M Loom alcanzó 60,0 tok/s en prompt corto y 147,0 tok/s agregados con 4 streams.
- Nota metodológica: las comparativas son la mediana de 1 sesión y sin barrido de ajustes; llama.cpp se cronometró en su servidor y Loom en el cliente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-9B-Loom (Q8_0) | 9B | No disponible | 37,88–39,83 tok/s decode, 1637–1695 tok/s prefill en Strix Halo | MIT | Hugging Face, paquete `.loom` |
| ornith-ai/Ornith-1.5-9B-GGUF (BF16/Q6_K/Q5/Q4/Q3) | 9B | No disponible | Referencia BF16; Q4_K_M alcanzó 47,2 tok/s con llama.cpp ROCm | MIT | Hugging Face |
| Ornith-1.5-9B-Q8_0 vía llama.cpp ROCm | 9B | No disponible | Comparativa solo disponible en Q4_K_M (Loom +18 % a +79 %) | MIT | Repositorio oficial |

No se dispone de datos de benchmarks de capacidades ni de otros modelos comparables de 9B multimodales en la información proporcionada.

## Limitaciones y advertencias

- La tarjeta no documenta arquitectura, datos de entrenamiento ni idiomas; no se puede inferir el rendimiento multilingüe ni el comportamiento en dominios específicos.
- Riesgo de alucinación no cuantificado: no hay benchmarks de fidelidad más allá de la KLD frente a BF16.
- La ventana de contexto no está declarada; las pruebas solo confirman funcionamiento hasta 32k tokens de contexto/documento en el paquete Q4_K_M, no necesariamente en Q8_0.
- Las mediciones son de una única sesión (mediana de 1) y sin barrido de ajustes; la comparativa Loom vs llama.cpp se hizo con el Q4_K_M anterior, no con el Q8_0 de esta tarjeta.
- El build de llama.cpp ROCm usado en la comparativa no se registró, lo que limita la reproducibilidad de los márgenes.
- Los porcentajes superiores al 100 % del roofline en decodificación indican que la métrica de roofline del autor no debe interpretarse como cota estricta.
- Restricciones de despliegue: el paquete `.loom` requiere el runtime Loom (hrx-loom 0.3.0) y está optimizado para gfx1151; en otros equipos habrá que usar el GGUF base.
- Licencia MIT sin restricciones comerciales conocidas, pero conviene verificar términos del modelo base ornith-ai, ya que la tarjeta no los reproduce.

## Enlaces

- Repositorio Hugging Face de este paquete: https://huggingface.co/1bit-MONSTER/ornith-1.5-9b-loom
- Modelo base GGUF: https://huggingface.co/ornith-ai/Ornith-1.5-9B-GGUF
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de generación loom-skills: https://github.com/loom-fun/loom-skills
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
