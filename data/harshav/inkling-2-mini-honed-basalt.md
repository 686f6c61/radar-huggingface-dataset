# harshav/Inkling-2-Mini-Honed-Basalt

## Resumen

Inkling-2-Mini-Honed-Basalt es un paquete de pesos autocontenido en formato `.basalt` derivado de `nokeepai/Inkling-2-Mini-Honed`, un ajuste fino del modelo base `thinkingmachines/Inkling-2-Mini` desarrollado por Thinking Machines Lab. Este paquete no es un modelo nuevo, sino una conversión y empaquetado específico para el motor Basalt sobre GPUs NVIDIA Blackwell (`sm_120`), preservando la cuantización nativa del checkpoint original y manteniendo las proyecciones de atención de texto en BF16 de origen.

El modelo subyacente es un transformer con arquitectura MoE y mecanismo de "looped transformer" (capas centrales 6-17 reutilizadas en 3 pasadas), con 24 capas, 128 expertos enrutados por capa y top-8 activos. La variante Honed incorpora un LoRA anti-atasco/anti-sobrepensamiento que reduce drásticamente los turnos estancados en tareas de depuración multi-turno y mejora el cumplimiento de instrucciones de sistema largas.

La relevancia de este paquete es operativa: ofrece un artefacto verificado (SHA-256), con expertos NVFP4 en capas 0-19 y MXFP8 en capas 20-23 copiados bit a bit, atención en BF16 y un drafter DSpark de 3 capas incluido, todo listo para servir con el motor Basalt en hardware Blackwell con ventanas de contexto de hasta 262.144 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con looped transformer (capas 6-17 en 3 pasadas), vision encoder incluido |
| Parametros totales | no disponible |
| Parametros activos | 128 expertos enrutados por capa, top-8 activos (total por capa no disponible) |
| Longitud de contexto | 262.144 tokens (configuración de servido `--max-context 262144`) |
| Tipos de cuantizacion | NVFP4 (capas 0-19), MXFP8 tipo 46 (capas 20-23), BF16 (atención de texto, loop controllers, visión), F32 (norms, routers, biases, escalas) |
| Idiomas soportados | en, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (18,82 GiB / 20.210.354.220 bytes), SHA-256 `75eedd2d9e2fc5245de992bfcfff8d29e663d3f62ece56404162628ab279d795` |

## Arquitectura y entrenamiento

El modelo base `thinkingmachines/Inkling-2-Mini` emplea una arquitectura MoE con 24 capas, 128 expertos enrutados por capa y enrutamiento top-8. Las capas centrales (6-17) funcionan como loop controllers con 3 pasadas de reutilización, una variante de "looped transformer" que incrementa la profundidad efectiva sin aumentar el número de parámetros. Incluye un encoder de visión y proyector multimodal (`vision/mmproj`), además de un drafter DSpark de 3 capas con cabeza Markov para decodificación especulativa.

El ajuste fino Honed (autor `nokeepai`) fusiona un LoRA pequeño entrenado en tareas inocuas para reducir el atascamiento y el sobrepensamiento. Según métricas reportadas por el autor del fine-tune (effort 0.9, temp 0.6): la resolución de depuración multi-turno difícil pasa del 80% al 100% (15 tareas), los turnos estancados sin código escrito caen del 86,2% al 0,0%, el cumplimiento de instrucciones de sistema largas sube del 70,0% (112/160) al 92,5% (148/160), y la mediana de tokens de pensamiento por prompt baja de 318 a 174. La deriva KL frente al modelo stock es de 0,0049 (96,84% de coincidencia top-1).

Este paquete Basalt no re-cuantiza: copia bit a bit los expertos NVFP4 (capas 0-19) y MXFP8 (capas 20-23), mantiene la atención de texto en BF16 de origen (1,66 GiB de pesos densos en GPU frente a 1,10 GiB en Q8_0) y conserva tokenizer, plantilla de chat, encoder de visión y drafter DSpark. Verificación directa: cero tensores NaN/Inf en 710 tensores GGUF y 24 capas de expertos, cero escalas UE8M0 defectuosas y cero NaN E4M3 en capas MXFP8. Deltas de peso pequeños: `blk.*.attn_output.weight` con delta L2 relativo medio de 0,00231 (máximo 0,00262).

## Capacidades

- Generación de texto conversacional multi-turno con contexto largo (hasta 262.144 tokens).
- Razonamiento multi-paso con modo de pensamiento (el fine-tune reduce la mediana de tokens de pensamiento de 318 a 174 por prompt).
- Comprensión de imagen y texto (pipeline `image-text-to-text`, encoder de visión incluido).
- Capacidades multilingües (etiqueta `multilingual`, aunque el entrenamiento principal es en inglés).
- Depuración de código en escenarios multi-turno: el fine-tune reporta 100% de resolución en 15 tareas difíciles.
- Cumplimiento estricto de instrucciones de sistema largas (92,5% de reglas seguidas en 160 casos).
- Decodificación especulativa integrada mediante drafter DSpark de 3 capas.
- Soporte de tool calling y uso de herramientas: no evaluado por los autores del fine-tune (caveat explícito).
- Control opcional de rechazo por petición mediante sidecar de ablación Fisher-LDA con `--ablation` (el modelo no es "uncensored" por defecto).

## Casos de uso

- Depuración de código multi-turno en asistentes de IDE: el modelo mantiene el hilo de conversación y escribe código en cada turno sin estancarse, gracias al LoRA anti-atasco que elimina los turnos sin código (86,2% a 0,0%) y al contexto de 262.144 tokens para arrastrar ficheros y trazas completas.
- Cumplimiento de políticas en agentes con system prompt extenso: la mejora del 70,0% al 92,5% en seguimiento de reglas lo hace adecuado para agentes que deben respetar restricciones operativas largas (formatos de salida, límites de herramientas, políticas de seguridad).
- Análisis de documentos con imágenes: al ser `image-text-to-text` con encoder de visión, puede procesar capturas, diagramas o páginas escaneadas junto a texto en la misma ventana de contexto.
- Servicio de chat de baja latencia en hardware Blackwell: con el drafter DSpark y `--spec 16` alcanza ~310-772 tok/s de decodificación en una RTX 5090 a 600 W, adecuado para atención al cliente interactiva.
- Procesamiento por lotes de prompts largos: ~20,7K tok/s en `pp16384` permite prefill rápido de documentos extensos en pipelines de resumen o extracción.
- Razonamiento con presupuesto de tokens controlado: la reducción de tokens de pensamiento (318 a 174 de mediana) abarata el coste por consulta en tareas de razonamiento sin degradar la resolución de problemas.
- Investigación en arquitecturas looped transformer y MoE: el paquete expone la estructura de loop controllers y el enrutamiento top-8 sobre 128 expertos, útil para experimentos de interpretabilidad y eficiencia.

## Benchmarks y rendimiento

Métricas reportadas por el autor del fine-tune upstream (effort 0.9, temp 0.6):

| Metrica | Base (Inkling-2-Mini) | Honed |
|---|---|---|
| Depuración multi-turno difícil resuelta (15 tareas) | 80% | 100% |
| Turnos estancados sin código escrito | 86,2% | 0,0% |
| Cumplimiento de system prompt largo (reglas seguidas) | 70,0% (112/160) | 92,5% (148/160) |
| Mediana de tokens de pensamiento por prompt | 318 | 174 |
| Deriva KL vs. stock | — | 0,0049 (96,84% top-1) |

Rendimiento de inferencia (mismo layout que `harshav/Inkling-2-Mini-Basalt`, RTX 5090 @ 600 W, `--kv fp16 --spec 16`):

| Metrica | Valor |
|---|---|
| Prefill (`pp16384`) | ~20,7K tok/s |
| Decodificación | ~310-772 tok/s (según aceptación del drafter) |

No se ejecutaron barridos específicos de WikiText-2 KLD ni `basalt-bench` sobre este paquete concreto. No hay resultados publicados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero pesa 18,82 GiB; se requiere una GPU con al menos ~20-24 GiB libres para cargar pesos más KV cache y overhead del motor.
- GPU objetivo: NVIDIA Blackwell `sm_120` (RTX 5090, B200, etc.). El paquete usa NVFP4 y MXFP8 nativos, que requieren soporte Blackwell.
- Cabe en GPU consumer: sí, en RTX 5090 (32 GiB) según las pruebas del autor; no cabe en GPUs de 16 GiB o menos.
- Motor de despliegue: Basalt con soporte `BF16-ATTN` (`bf16_sm120`). La build upstream estándar de `jesdga95/basalt` espera atención en `Q8_0` y no cargará este paquete.
- Comando de servido: `bin/basalt serve <fichero>.basalt --gpu 0 --max-context 262144 --kv fp16 --spec 16 --parallel 1 --vision dynamic`.
- Throughput: ~20,7K tok/s en prefill de 16K tokens y ~310-772 tok/s en decodificación con decodificación especulativa en RTX 5090 a 600 W.
- No compatible con vLLM, llama.cpp, Ollama ni TGI: el formato `.basalt` es específico del motor Basalt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Honed-Basalt (este) | no disponible (MoE, 128 expertos top-8) | 262.144 | NVFP4 + MXFP8 + BF16 | Apache 2.0 | Solo motor Basalt, Blackwell |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | safetensors | no disponible en la informacion | Hugging Face |
| nokeepai/Inkling-2-Mini-Honed | no disponible | no disponible | safetensors (NVFP4/MXFP8 nativo) | Apache 2.0 | Hugging Face |
| harshav/Inkling-2-Mini-Basalt | no disponible | 262.144 | NVFP4 + MXFP8 + Q8_0 attn | Apache 2.0 | Solo motor Basalt, Blackwell |

La diferencia clave frente a `harshav/Inkling-2-Mini-Basalt` es que este paquete mantiene la atención en BF16 en lugar de Q8_0, lo que requiere una build de Basalt con `BF16-ATTN` y añade ~0,56 GiB de pesos densos en GPU. Frente al checkpoint safetensors upstream, este paquete está listo para servir sin conversión adicional, pero queda atado al motor Basalt y a hardware Blackwell.

## Limitaciones y advertencias

- No es un modelo "uncensored": el comportamiento de rechazo coincide con el modelo base. El control de rechazo por petición requiere un sidecar de ablación externo.
- Riesgo de alucinación inherente a modelos generativos; no se han publicado evaluaciones de factualidad específicas.
- Los autores del fine-tune no evaluaron por separado contexto largo, visión ni uso de herramientas: verificar en la carga de trabajo objetivo antes de desplegar.
- Idiomas: entrenamiento principal en inglés; el soporte multilingüe está etiquetado pero no cuantificado.
- Dependencia dura del motor Basalt con soporte `BF16-ATTN`; la build upstream estándar no carga este paquete.
- Requiere GPU NVIDIA Blackwell (`sm_120`); no funciona en arquitecturas anteriores (Ampere, Hopper) por el uso de NVFP4 y MXFP8 nativos.
- El rendimiento de decodificación depende de la aceptación del drafter DSpark; el rango 310-772 tok/s es amplio y sensible a la carga.
- No se ejecutaron barridos de KLD ni `basalt-bench` específicos sobre este paquete, por lo que la calidad frente al checkpoint original está verificada solo por deltas de pesos y comprobaciones de NaN/Inf.
- Licencia Apache 2.0 permite uso comercial, pero el ecosistema de herramientas (Basalt) puede tener sus propias condiciones; revisar el repositorio del motor.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/harshav/Inkling-2-Mini-Honed-Basalt
- Modelo base del fine-tune: https://huggingface.co/nokeepai/Inkling-2-Mini-Honed
- Modelo original de Thinking Machines Lab: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Paquete Basalt de referencia: https://huggingface.co/harshav/Inkling-2-Mini-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
