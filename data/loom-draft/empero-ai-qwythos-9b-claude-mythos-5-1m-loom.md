# loom-draft/empero-ai-Qwythos-9B-Claude-Mythos-5-1M-loom

## Resumen
Empero-ai-Qwythos-9B-Claude-Mythos-5-1M-loom es un paquete de despliegue para el runtime Loom (ecosistema ROCm/hrx-system) que empaqueta el checkpoint GGUF Q4_K_M del modelo empero-ai/Qwythos-9B-Claude-Mythos-5-1M-GGUF. No es un modelo nuevo: es una conversión de formato que genera programas `.loom` y una tarjeta `model.json` mediante la herramienta loom-port, sin intervención de un LLM en el proceso. El objetivo es servir el GGUF sin modificar sobre GPUs AMD, en concreto en la plataforma Strix Halo.

La relevancia de esta ficha es acotada: se trata de un borrador de runtime (draft runtime) publicado por el usuario loom-draft con 144 descargas y 0 likes, pensado para validar el rendimiento de Loom frente a llama.cpp ROCm. Los datos de rendimiento publicados se centran en throughput de decodificación y prefill, no en calidad del modelo. El propio autor advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servir estos programas.

El modelo subyacente tiene 9B parámetros según su nombre, contexto declarado de 40.960 tokens por petición en el preset de Loom y licencia MIT. No hay información disponible sobre arquitectura interna, datos de entrenamiento ni benchmarks de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de 9B; arquitectura interna no documentada) |
| Parametros totales | 9B (según el nombre del modelo; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición (límite del preset de Loom); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponibles (la model card no declara idiomas) |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) empaquetado como programas `.loom` y `model.json` |

## Arquitectura y entrenamiento
La model card no describe la arquitectura del modelo base Qwythos-9B-Claude-Mythos-5-1M: no se especifica si es un transformer denso, MoE o híbrido, ni el número de capas, cabezas de atención o dimensión de embeddings. Tampoco hay información sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF, DPO o similares.

Lo que sí documenta la tarjeta es la capa de despliegue: loom-port genera los programas `.loom` a partir del GGUF sin modificarlo, y el runtime Loom expone una API compatible con OpenAI (`/v1/chat/completions`). El preset fija 40.960 tokens de contexto por petición, 1 petición concurrente y un máximo de 4.096 tokens de salida. No hay cabeza MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificación especulativa no está disponible.

## Capacidades
- Generación de texto conversacional mediante API compatible con OpenAI.
- Contexto de hasta 40.960 tokens por petición según el preset de Loom.
- Salida limitada a 4.096 tokens por respuesta (valor `max_tokens` del preset).
- Concurrencia: 1 petición simultánea.
- Tool calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado; el modelo base tiene "Claude-Mythos" en el nombre, pero no se documenta si usa etiquetas think.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la soporta según la tarjeta.
- Entrada/salida de audio: no aplicable.
- Muestreo: no determinado.
- Capacidades multilingües: no documentadas.

## Casos de uso
- Evaluación de rendimiento de Loom frente a llama.cpp ROCm: el paquete sirve para reproducir los benchmarks publicados (decode y prefill en Strix Halo a 85 W) y comparar motores con el mismo GGUF y los mismos prompts.
- Servicio local de chat en GPUs AMD Strix Halo: permite levantar un endpoint `/v1/chat/completions` en una APU con memoria unificada, útil para prototipos de asistente conversacional en local.
- Procesamiento de documentos largos hasta 40k tokens: el prefill medido a 32k tokens es de 1.053,9 tok/s, lo que hace viable resumir o consultar documentos extensos en una sola petición.
- Integración en Lemonade: el paquete se puede descargar con `lemonade pull`, aunque el autor advierte de que las versiones actuales de Lemonade no pueden servirlo todavía; sirve para preparar la integración futura.
- Pruebas de regresión de kernels y runtime: el paquete incluye puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) pensadas para validar la fidelidad de Loom frente a la referencia de llama.cpp.
- Desarrollo de herramientas del ecosistema Loom: los programas `.loom` generados por loom-port sirven como caso de prueba para quien contribuya a hrx-system o a loom-port.
- Prototipado de agentes con tool calling: no recomendable todavía, porque la tarjeta marca el soporte de tool calling como "not determined".

## Benchmarks y rendimiento
Los únicos datos publicados son de throughput en AMD Strix Halo (DevLab Dispatch runner X2-LA03-S03-D08, límite de 85 W), comparando Loom con llama.cpp ROCm `llamacpp-rocm/b1412` usando el mismo GGUF y los mismos prompts. Mediana de 3 sesiones.

| Métrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 39,8 | +1 % |
| Decode, contexto 2k | 39,0 | +0 % |
| Decode, contexto 32k | 32,4 | -1 % |
| Prefill, documento 1k | 1.538,2 | +54 % |
| Prefill, documento 2k | 1.617,4 | +53 % |
| Prefill, documento 8k | 1.552,6 | +43 % |
| Prefill, documento 16k | 1.385,7 | +32 % |
| Prefill, documento 32k | 1.053,9 | +10 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence" en la tarjeta.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita. Un GGUF Q4_K_M de 9B ocupa aproximadamente 5-6 GB de pesos, pero la tarjeta no lo confirma.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), según los benchmarks publicados.
- GPU recomendadas: no se documentan otras; el runtime Loom usa el backend `amdgpu://`.
- Cabe en GPU consumer: no confirmado; Strix Halo es una APU, no una GPU discreta.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde el commit `85a695125d` de loom-port) y Lemonade (`lemonade pull`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: decode de 32,4-39,8 tok/s y prefill de 1.053,9-1.617,4 tok/s en Strix Halo a 85 W, según la tabla anterior.
- Nota de despliegue: el autor indica que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde el commit indicado.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye datos de modelos comparables de la misma categoría (9B, cuantización Q4_K_M, despliegue en Strix Halo). La única comparación documentada es de motor de inferencia (Loom frente a llama.cpp ROCm), no de modelo.

## Limitaciones y advertencias
- Es un borrador de runtime: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; se requiere compilar `loom-serve` desde un commit concreto de loom-port.
- Las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) figuran sin evidencia, por lo que no hay garantía publicada de que la salida coincida con la referencia de llama.cpp.
- Tool calling y razonamiento marcados como "not determined": no se debe asumir su funcionamiento en producción.
- Entrada de imagen no soportada por Loom, aunque el modelo upstream sí la soporta.
- Concurrencia limitada a 1 petición simultánea en el preset.
- Salida limitada a 4.096 tokens por respuesta.
- No hay datos de sesgos, alucinación ni comportamiento multilingüe.
- La licencia MIT del paquete no necesariamente cubre los pesos del modelo base; no se documenta la licencia del checkpoint upstream.
- El repositorio ocupa 0,0 GB según la API de Hugging Face, lo que sugiere que los pesos no están incluidos o no se han indexado; hay que verificar antes de usar.
- Los benchmarks se midieron en runners de DevLab que varían entre sesiones, con una muestra por fila en la mayoría de los casos.

## Enlaces
- Paquete en Hugging Face: https://huggingface.co/loom-draft/empero-ai-Qwythos-9B-Claude-Mythos-5-1M-loom
- Modelo base GGUF: https://huggingface.co/empero-ai/Qwythos-9B-Claude-Mythos-5-1M-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmarks en DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50554622503
- `info.json` con throughput y fuentes de medición: https://huggingface.co/loom-draft/empero-ai-Qwythos-9B-Claude-Mythos-5-1M-loom/blob/main/info.json
