# loom-draft/ggml-org-Qwen3.6-35B-A3B-loom

## Resumen

Este repositorio no contiene un modelo de IA en sentido estricto, sino un paquete de despliegue para el runtime AMD Loom. Se trata de una conversión del checkpoint GGUF `Qwen3.6-35B-A3B-Q4_K_M.gguf`, publicado originalmente por ggml-org, empaquetado como programas `.loom` y una tarjeta `model.json` para ejecutarse sobre las GPU AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y Radeon AI PRO R9700 (gfx1201). El autor del paquete es `loom-draft`, y el modelo subyacente es Qwen3.6-35B-A3B, un transformer con arquitectura Mixture of Experts (MoE) de 35.000 millones de parámetros totales y 3.000 millones activos por token, según indica su denominación.

El interés de este paquete reside en el rendimiento medido frente a llama.cpp ROCm sobre hardware AMD. Según la model card, Loom alcanza 89,8 tok/s en decodificación de prompt corto frente a 56,6 de llama.cpp (+59 %), y 2.709 tok/s en prefill de documentos de 8k frente a 1.353,6 (+100 %). El paquete incorpora decodificación especulativa mediante un drafter DFlash y está orientado a servir el modelo con una ventana de contexto de 65.536 tokens.

La relevancia es doble: por un lado, demuestra que el ecosistema AMD puede competir en eficiencia de inferencia con implementaciones consolidadas; por otro, la licencia MIT del paquete y del checkpoint facilita su uso comercial. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su tamaño declarado es de 0,0 GB, lo que sugiere que el paquete no incluye los pesos y los descarga en tiempo de ejecución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), según la denominación Qwen3.6-35B-A3B; detalles internos no disponibles |
| Parámetros totales | 35.000 millones (35B) |
| Parámetros activos | 3.000 millones (3B) |
| Longitud de contexto | 65.536 tokens (`-c 65536` en la configuración de llama.cpp de referencia) |
| Tipos de cuantización | Q4_K_M (checkpoint empaquetado); drafter DFlash en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json`) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.6-35B-A3B, un transformer con mezcla de expertos que activa 3.000 millones de parámetros por token sobre un total de 35.000 millones. Esta relación de activación (aproximadamente 1:11,7) es la que permite que un modelo de 35B se sirva en GPU de consumo y semiprofesionales como la Radeon AI PRO R9700 de 32 GB con cuantización Q4_K_M. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica del paquete no está en el modelo sino en el runtime. Loom emplea decodificación especulativa con un drafter DFlash (`Qwen3.6-35B-A3B-DFlash-Q8_0.gguf`) y una profundidad de borrador de 3 tokens, frente a los 7 de llama.cpp en la comparativa. Además, el servidor permite `completion_spin_ns=4294967295` (espera activa de las finalizaciones de GPU consumiendo CPU), `pool_backing=fixed` (reserva previa del pool de memoria) y `parameter_mode=preload` (carga anticipada de pesos en host). Estas opciones explican parte de las ganancias medidas, por lo que no son comparables a un despliegue estándar sin ajuste.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (`image-text-to-text`), es decir, capacidades de visión según el pipeline declarado.
- Modo de pensamiento opcional, controlable mediante `chat_template_kwargs: {"enable_thinking": false}` en la API compatible con OpenAI.
- Decodificación especulativa integrada mediante drafter DFlash para acelerar la generación.
- Servicio concurrente: la comparativa incluye una prueba de 4 streams con decodificación agregada de 165,4 tok/s.
- Soporte de contexto largo de hasta 65.536 tokens para documentos y conversaciones extensas.
- Compatibilidad con la API `/v1/chat/completions` de estilo OpenAI.
- No se especifican capacidades de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Asistencia conversacional en local sobre estación de trabajo AMD: el modelo puede atender chat multi-turno con 65.536 tokens de contexto, suficiente para sesiones largas sin truncar el historial, sirviéndose con `loom-serve` en una Strix Halo o R9700.
- Procesamiento de documentos largos: con 2.709 tok/s de prefill en documentos de 8k y 2.100 tok/s en 32k, resulta adecuado para resumir o extraer información de informes extensos en pocos segundos.
- Análisis de imágenes en flujos de trabajo técnicos: el pipeline `image-text-to-text` permite describir capturas, diagramas o documentación escaneada junto con preguntas en lenguaje natural.
- Servicio multiusuario ligero: los 165,4 tok/s agregados con 4 streams permiten atender a un pequeño equipo de desarrollo con una sola GPU R9700 de 32 GB.
- Evaluación de hardware AMD para inferencia: el paquete sirve como referencia reproducible para comparar Loom frente a llama.cpp ROCm con el mismo GGUF y los mismos prompts.
- Prototipado de aplicaciones con API OpenAI: al exponer `/v1/chat/completions`, se puede integrar en clientes y frameworks existentes sin adaptadores adicionales, con el modo de pensamiento desactivable para reducir latencia.
- Generación de código y tareas de razonamiento en entornos con requisitos de soberanía de datos: al ejecutarse íntegramente en local con licencia MIT, es apto para equipos que no pueden enviar datos a la nube.

## Benchmarks y rendimiento

Rendimiento medido en AMD Strix Halo (gfx1151) el 2026-11-27, mediana de 3 sesiones, según la model card:

| Métrica | llama.cpp ROCm b1374 | Loom | Margen |
|---|---|---|---|
| Decodificación tok/s, prompt corto | 56,6 | 89,8 | +59 % |
| Decodificación tok/s, contexto 2k | 50,4 | 72,0 | +43 % |
| Decodificación tok/s, contexto 32k | 45,2 | 51,4 | +14 % |
| Prefill tok/s, documento 1k | 1.236,7 | 2.252,3 | +82 % |
| Prefill tok/s, documento 2k | 1.334,1 | 2.458,5 | +84 % |
| Prefill tok/s, documento 8k | 1.353,6 | 2.709,0 | +100 % |
| Prefill tok/s, documento 16k | 1.247,3 | 2.419,2 | +94 % |
| Prefill tok/s, documento 32k | 1.061,5 | 2.100,6 | +98 % |
| 4 streams, decodificación agregada tok/s | 128,3 | 165,4 | +29 % |
| Decodificación especulativa, tokens aceptados | no disponible | no disponible | — |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores son exclusivamente de rendimiento de inferencia y no comparan capacidades del modelo.

## Requisitos de hardware

- VRAM estimada: el checkpoint Q4_K_M de un modelo de 35B ocupa aproximadamente 20-22 GB, más el drafter DFlash Q8_0 y las estructuras del runtime. La Radeon AI PRO R9700 dispone de 32 GB, suficiente para el preset completo.
- GPU soportadas explícitamente: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB). No se mencionan GPU NVIDIA ni otras AMD.
- GPU de consumo: no se confirma compatibilidad con RTX 4090 u otras GPU consumer; el paquete está orientado a hardware AMD con ROCm.
- Despliegue: runtime Loom mediante `pipx install "hrx-loom[hf]==0.2.0"`, seguido de `loom-fetch` y `loom-serve`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en este paquete, aunque el GGUF original sí puede ejecutarse en llama.cpp.
- Latencia y throughput: 89,8 tok/s en decodificación de prompt corto y hasta 2.709 tok/s de prefill en Strix Halo; 165,4 tok/s agregados con 4 streams. Las cifras para R9700 no se detallan en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Despliegue |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B (este paquete, Loom) | 35B | 3B | 65.536 | MIT | Loom en AMD Strix Halo / R9700 |
| Qwen3.6-35B-A3B (GGUF original, llama.cpp) | 35B | 3B | 65.536 | MIT | llama.cpp ROCm, multiplataforma |
| Alternativas MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación más directa es la del mismo checkpoint servido con llama.cpp ROCm, cuyos resultados se incluyen en la tabla de benchmarks. No se dispone de información sobre otros modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El repositorio empaqueta un modelo de terceros; la calidad y los sesgos del modelo subyacente Qwen3.6-35B-A3B no se documentan en esta ficha.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad para este checkpoint.
- Compatibilidad restringida a dos GPU AMD concretas (gfx1151 y gfx1201); no hay garantía de funcionamiento en otro hardware.
- Las ventajas de rendimiento dependen de opciones de servidor no estándar (`completion_spin_ns`, `pool_backing=fixed`), que consumen CPU de forma activa y pueden no ser adecuadas en entornos con CPU limitada.
- El repositorio declara 0,0 GB de tamaño, por lo que los pesos se descargan en tiempo de ejecución; requiere conectividad a Hugging Face durante el `loom-fetch`.
- No se especifican los idiomas soportados; el soporte multilingüe del modelo base no está verificado en esta información.
- La licencia MIT se aplica al paquete, pero conviene verificar los términos del checkpoint original de ggml-org antes de un despliegue comercial.
- El paquete tiene 0 descargas y 0 likes, sin validación comunitaria; trátese como material experimental.
- El drafter DFlash se referencia con dos rutas distintas en la model card (`magnitudedev/...` y `ggml-org/...`), lo que puede provocar errores de resolución al configurar la decodificación especulativa.

## Enlaces

- Repositorio del paquete: https://huggingface.co/loom-draft/ggml-org-Qwen3.6-35B-A3B-loom
- Checkpoint GGUF original: https://huggingface.co/ggml-org/Qwen3.6-35B-A3B-GGUF
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Generador loom-next: https://github.com/loom-fun/loom-next
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Ejecución de referencia (DevLab Dispatch): https://github.com/loom-fun/loom-next/actions/runs/46034839344
