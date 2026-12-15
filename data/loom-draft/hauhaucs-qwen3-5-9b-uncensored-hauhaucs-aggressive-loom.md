# loom-draft/HauhauCS-Qwen3.5-9B-Uncensored-HauhauCS-Aggressive-loom

## Resumen

Este repositorio no contiene un modelo entrenado desde cero, sino un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado automáticamente con la herramienta loom-port a partir del checkpoint GGUF `HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive` en cuantización Q4_K_M. El autor del paquete es `loom-draft` y el modelo subyacente es un fine-tune de Qwen3.5-9B de 9.000 millones de parámetros, orientado a eliminar los filtros de rechazo del modelo original (variante "uncensored" y "aggressive").

El interés de esta publicación es fundamentalmente de infraestructura: demuestra cómo portar un GGUF a un runtime alternativo (Loom, sobre ROCm/hrx-system) para GPUs AMD, en concreto Strix Halo (APU con memoria unificada). Incluye mediciones comparativas frente a llama.cpp ROCm en decodificación y prefill. Es un artefacto en estado de borrador (draft runtime): requiere compilar `loom-serve` desde un commit concreto de loom-port y no funciona con las versiones publicadas de hrx-loom 0.3.0 ni con Lemonade.

El repositorio tiene 0 descargas, 0 likes, tamaño de 0,0 GB y se creó el 15 de diciembre de 2026, por lo que debe considerarse un artefacto experimental sin validación comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B; detalles de capas no disponibles) |
| Parametros totales | 9.000 millones (aproximado, segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado en programas `.loom` y `model.json`) |

## Arquitectura y entrenamiento

El modelo subyacente es un fine-tune de Qwen3.5-9B, un transformer denso de aproximadamente 9.000 millones de parámetros. La variante `Uncensored-HauhauCS-Aggressive` procede de un ajuste fino orientado a reducir los rechazos del modelo base ante peticiones sensibles, lo que suele implicar entrenamiento adicional con datasets filtrados para eliminar comportamientos de negativa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO.

La innovación técnica de este repositorio no está en el entrenamiento sino en el runtime: loom-port compila el GGUF a programas `.loom` ejecutables sobre ROCm/hrx-system, con un preset que fija `max_tokens` a 4.096, concurrencia de 1 petición y una ventana de 40.960 tokens. El paquete se generó sin un LLM en el bucle (generación puramente determinista a partir del GGUF). No hay cabeza MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificación especulativa no está disponible.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento y modo de pensamiento: estado "no determinado" en la model card (el modelo base Qwen3.5 soporta etiquetas think, pero no se ha verificado en este paquete).
- Tool calling / function calling: estado "no determinado".
- Agentes y razonamiento multi-paso: no verificado en este paquete.
- Capacidades multilingües: no disponibles en la información del repositorio (el modelo base Qwen3.5 es multilingüe, pero no se documenta aquí).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la tiene.
- Entrada/salida de audio: no aplicable.
- Muestreo: estado "no determinado".
- Concurrencia: 1 petición simultánea.
- Salida máxima: 4.096 tokens (preset `max_tokens`).

## Casos de uso

- Evaluación de runtimes alternativos en GPUs AMD: el paquete sirve para medir el rendimiento de Loom frente a llama.cpp ROCm en Strix Halo, con cifras de prefill (1.142 tok/s en documentos de 1k) y decodificación (39,5 tok/s en prompt corto) que permiten decidir si merece la pena migrar un pipeline de inferencia a este stack.
- Despliegue local en APUs Strix Halo: al tratarse de una cuantización Q4_K_M de 9B, cabe en la memoria unificada de una APU de gama alta y permite servir un asistente conversacional local con hasta 40.960 tokens de contexto por petición.
- Generación de texto sin filtros de contenido en entornos de investigación: la variante "uncensored" es adecuada para estudios sobre seguridad de modelos, análisis de sesgos o generación creativa donde los rechazos del modelo original resultan problemáticos, siempre que se cumplan las obligaciones legales aplicables.
- Integración vía API compatible con OpenAI: el endpoint `/v1/chat/completions` permite sustituir un backend OpenAI por este servidor local sin reescribir el cliente, útil para prototipos de aplicaciones de chat.
- Pruebas de portabilidad de GGUF: el repositorio documenta el flujo completo (`loom-fetch`, `loom-serve`, Lemonade) y sirve como referencia para portar otros checkpoints Qwen3.5-9B al ecosistema Loom.
- Benchmarking reproducible en CI: los enlaces a DevLab Dispatch (run 49463830669) y la metodología detallada permiten reproducir las mediciones en runners de AMD DevLab para comparar versiones del runtime.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo a 85 W, comparado con llama.cpp ROCm `llamacpp-rocm/b1408` usando el mismo GGUF y los mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 39,5 | +1 % |
| Decode tok/s, contexto 2k | 38,7 | +0 % |
| Decode tok/s, contexto 32k | 32,5 | +0 % |
| Prefill tok/s, documento 1k | 1142,1 | +11 % |
| Prefill tok/s, documento 2k | 1151,1 | +7 % |
| Prefill tok/s, documento 8k | 1106,3 | +1 % |
| Prefill tok/s, documento 16k | 1038,9 | -1 % |
| Prefill tok/s, documento 32k | 920,3 | -4 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Metodología: mediana de 3 sesiones, Loom servido con espera activa (`completion_spin_ns=4294967295`) y `--pool_backing=fixed`; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Un margen dentro de ±3 % se considera empate. No se publican resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia".

## Requisitos de hardware

- VRAM/memoria: al ser Q4_K_M de un modelo de 9B, la estimación razonable es de 5,5 a 6,5 GB de pesos, más overhead de contexto (hasta 40.960 tokens de ventana). No se proporciona una cifra oficial en la información disponible.
- GPU medidas: AMD Strix Halo (APU con memoria unificada), runner X2-LA03-S01-D07 en DevLab Dispatch, a 85 W.
- GPU recomendadas: el paquete está orientado a AMD con ROCm (Strix Halo). No se documenta soporte para NVIDIA ni para GPUs de consumo discretas en esta publicación.
- Cabe en GPU de consumo: sí, por tamaño (9B en Q4_K_M), pero el runtime Loom solo está validado en el hardware AMD mencionado; para NVIDIA o consumer GPU habría que usar llama.cpp con el GGUF original.
- Opciones de despliegue: `loom-serve` compilado desde el commit `40c6eb6cf9` de loom-port, o Lemonade (`lemonade pull loom-draft/...`), aunque la model card advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servir estos programas.
- Latencia y throughput: 39,5 tok/s de decode en prompt corto y 1.142 tok/s de prefill en documento de 1k, según las mediciones anteriores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Loom, Q4_K_M) | 9B | 40.960 tokens | 39,5 tok/s decode; 1.142 tok/s prefill (Strix Halo) | MIT | Experimental, 0 descargas, requiere build de loom-serve |
| HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive (GGUF original) | 9B | no disponible en esta informacion | No medido aqui; es la referencia frente a la que se compara | MIT | Publicado en Hugging Face (modelo base del paquete) |
| llama.cpp ROCm `b1408` con el mismo GGUF | 9B | 65.536 tokens configurados (`-c 65536`) | Base de comparacion: margenes de +11 % a -4 % para Loom | MIT | Runtime estable y ampliamente usado |
| Qwen3.5-9B (modelo original de Qwen) | 9B | no disponible | no disponible | no disponible | Publicado por Qwen; referencia del linaje |

No se dispone de datos de benchmarks de calidad para comparar frente a otros modelos de 9B como Llama 3.1 8B o Mistral 7B; la comparativa se limita a rendimiento de inferencia y disponibilidad del runtime.

## Limitaciones y advertencias

- Estado de borrador: los programas se generaron con loom-port `40c6eb6cf9` y requieren un `loom-serve` compilado desde ese commit; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavía.
- Sin evidencia de corrección: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia", por lo que no hay garantía de que las salidas coincidan con las de llama.cpp más allá de la comparación de rendimiento.
- Concurrencia limitada a 1 petición simultánea y salida máxima de 4.096 tokens por preset.
- Sin soporte de imagen en Loom, aunque el modelo upstream sí la tiene.
- Tool calling, modo de razonamiento y muestreo no determinados; no deben asumirse en producción.
- La variante "uncensored/aggressive" elimina filtros de rechazo: mayor riesgo de generar contenido sensible, sesgado o inapropiado; requiere supervisión y políticas de uso claras.
- Licencia MIT: permite uso comercial, pero el modelo subyacente deriva de Qwen3.5-9B y conviene revisar las condiciones del modelo original de Qwen antes de desplegarlo comercialmente.
- Sin validación comunitaria: 0 descargas y 0 likes en el momento de la consulta; el repositorio tiene 0,0 GB, lo que sugiere que los artefactos pueden no estar completamente subidos.
- Riesgo de alucinación estándar en modelos de 9B sin verificación de benchmarks de calidad; no se han publicado métricas de MMLU, HumanEval ni GSM8K.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/HauhauCS-Qwen3.5-9B-Uncensored-HauhauCS-Aggressive-loom
- Modelo base: https://huggingface.co/HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive
- Loom / hrx-system (ROCm): https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de DevLab Dispatch con las mediciones: https://github.com/loom-fun/loom-port/actions/runs/49463830669
- `info.json` con throughput y fuentes de medición: incluido en el repositorio (referenciado en la model card)
