# BombyxNetwork/Qwen3.5-2B-bombyx

## Resumen

Qwen3.5-2B-bombyx es una configuración certificada de pesos y manifiesto de pasarela para el modelo base Qwen/Qwen3.5-2B (revisión fijada `15852e8c16360a2fea060d615a32b45270f8a8fc`), publicada por BombyxNetwork. No es un modelo reentrenado: se trata de una cuantización simétrica por fila en `int7` (`w8a8-int7-pouw-all`) aplicada a todas las capas lineales del transformer, pensada para ejecutarse dentro de la red de proveedores Bombyx con prueba de trabajo útil (PoUW, NoisyGEMM) sobre CUDA (sm61+), Metal y CPU x86/ARM.

El repositorio contiene un `manifest.json` y la configuración de inferencia, no los pesos completos (tamaño del repo: 0.0 GB); el proveedor debe descargar los pesos originales de Qwen/Qwen3.5-2B en la revisión indicada. Su relevancia es de nicho: sirve a operadores que quieran minar bloques de la red Bombyx mientras sirven inferencia con resultados bit-exactos respecto a la cuantización de referencia.

Los límites operativos publicados son 8.192 tokens de entrada, 512 tokens de salida máxima y 64 líneas por lote, con precios de pasarela de 0,01 BOMX/1k tokens de entrada y 0,04 BOMX/1k tokens de salida.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-2B) |
| Parámetros totales | 2B (modelo base; no se detalla desglose) |
| Parámetros activos | no disponible |
| Longitud de contexto | 8.192 tokens de entrada (límite de la pasarela Bombyx); 512 tokens de salida máxima |
| Tipos de cuantización | int7 simétrico por fila (`w8a8-int7-pouw-all`, perfil `pouw-int7-all-profile4`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | No se distribuyen pesos en el repo (0.0 GB); manifiesto `manifest.json` que referencia los pesos de Qwen/Qwen3.5-2B en la revisión `15852e8c16360a2fea060d615a32b45270f8a8fc` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen/Qwen3.5-2B, un transformer de 2B parámetros; esta ficha no aporta detalles adicionales sobre capas, atención o composición del dataset de entrenamiento del modelo base. Lo específico de esta publicación es la capa de cuantización: cuantización simétrica por fila a `int7` sobre todas las capas lineales del transformer, con kernel NoisyGEMM que ejecuta la prueba de trabajo útil (PoUW) de Bombyx de forma simultánea a la inferencia, con resultado bit-exacto frente a la referencia int7.

No consta información sobre datos de entrenamiento, RLHF, DPO ni innovaciones de atención o decodificación especulativa en esta publicación. El perfil de kernel es `pouw-int7-pouw-all-profile4` y el tokenizer se fija por SHA-256 (`5f9e4d4901a92b997e463c1f46055088b6cca5ca61a6522d1b9f64c4bb81cb42`), lo que garantiza reproducibilidad entre proveedores. La relación con el modelo base es de cuantización (`base_model_relation: quantized`).

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tags `conversational`).
- Inferencia bit-exacta en int7 respecto al perfil de referencia, en CUDA (sm61+), Apple Metal y CPU x86/ARM.
- Ejecución simultánea de PoUW (minado de bloques Bombyx) mientras se sirve tráfico, mediante kernels NoisyGEMM con `__dp4a` en CUDA.
- Servicio a través de pasarela con precios, límites de contexto y de salida definidos por el manifiesto.
- Soporte de tool calling, agentes, visión, audio, razonamiento explícito o modo thinking: no disponible en la información proporcionada.
- Multilingüismo: no disponible.

## Casos de uso

- Operación de un proveedor Bombyx: desplegar el contenedor `ghcr.io/bombyxnetwork/bombyx-worker:cuda` con el `manifest.json` de este repo y los pesos de Qwen/Qwen3.5-2B en la revisión fijada, sirviendo peticiones de la red a la vez que se minan bloques.
- Monetización de GPU de escritorio: en una RTX 4090 el perfil mide 184 tok/s en modo plano y 148 tok/s con minado activo, lo que permite cubrir carga de inferencia pequeña con retorno adicional.
- Inferencia en Mac con Apple Silicon: la ruta `bombyx-metal` ofrece 15,0 tok/s en un único flujo en M4 Max, con una mejora de 3,8x en GEMM frente a CPU, adecuada para prototipos locales y nodos ligeros.
- Verificación de reproducibilidad de cuantización: el tokenizer fijado por SHA-256 y la cuantización bit-exacta permiten validar que dos proveedores devuelven salidas idénticas para el mismo prompt, útil para auditoría de operadores.
- Chat conversacional de longitud acotada: los límites de 8.192 tokens de entrada y 512 de salida encajan en asistentes y resúmenes de documentos breves servidos por la pasarela a 0,01/0,04 BOMX por 1k tokens.
- Evaluación de costes de pasarela: con precio por token fijo, es un banco de pruebas para estimar el coste de cargas del tipo preguntas frecuentes o clasificación de texto antes de migrar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K ni similares) en la información disponible. Los únicos datos medidos son de rendimiento del kernel:

| Hardware | Backend | Throughput | Notas |
|---|---|---:|---|
| NVIDIA RTX 4090 | `bombyx-worker:cuda` (`__dp4a`, device-direct) | 148 tok/s con minado / 184 tok/s en modo plano (batch=16) | int7 bit-exacto, mina bloques mientras sirve |
| Apple M4 Max | `bombyx-metal` (Metal) | 15,0 tok/s (flujo único) | int7 bit-exacto, 3,8x de mejora en GEMM frente a CPU |

## Requisitos de hardware

- VRAM estimada para inferencia: no publicada. Para un modelo de 2B en int7 puede estimarse por cálculo propio (aproximadamente 2 GB de pesos más activaciones y overhead del runtime), pero el autor no aporta cifra.
- GPU soportadas: NVIDIA con CUDA sm61+ (la RTX 4090 es la única medida) y Apple Silicon con Metal (M4 Max medido).
- CPU: x86 y ARM soportados; el manifiesto cita la ruta CPU como respaldo.
- Cabe en GPU de consumo: sí, cualquier NVIDIA sm61+ con memoria suficiente para un 2B en 7 bits y Apple Silicon compatibles con Metal.
- Opciones de despliegue: contenedor oficial `ghcr.io/bombyxnetwork/bombyx-worker:cuda` y runtime `bombyx-metal`; no consta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 148/184 tok/s en RTX 4090 con batch 16; 15,0 tok/s por flujo en M4 Max. Latencia por token no publicada.

## Comparativa con modelos similares

No hay datos de calidad publicados para esta variante que permitan comparar rendimiento con otros modelos. A nivel estructural:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BombyxNetwork/Qwen3.5-2B-bombyx | 2B | 8.192 entrada / 512 salida (pasarela) | Apache-2.0 | Manifiesto de cuantización; pesos no incluidos |
| Qwen/Qwen3.5-2B (modelo base) | 2B | El del modelo base (no disponible aquí; valores de la pasarela no aplican) | Apache-2.0 | Pesos originales en Hugging Face |
| Otras cuantizaciones de Qwen3.5-2B | 2B | Las del runtime elegido | Según cuantización | no disponible en la información proporcionada |

## Limitaciones y advertencias

- Los pesos no están en el repositorio (0.0 GB): este repo solo puede usarse junto con los pesos originales de Qwen/Qwen3.5-2B en la revisión fijada; no carga ni funciona de forma autónoma.
- El contexto efectivo queda recortado a 8.192 tokens de entrada y 512 de salida máxima por petición, por debajo de lo que normalmente ofrece un modelo de 2B, lo que descarta tareas de documentos largos.
- Licencia Apache-2.0, permisiva para uso comercial, pero el modelo base pertence a Qwen; conviene verificar condiciones del modelo base y de la pasarela Bombyx por separado.
- Al ser una cuantización int7 con kernel propio, la salida puede diferir de la del modelo en fp16/bf16; la garantía de bit-exactitud es frente a la referencia int7 de Bombyx, no frente al modelo original.
- Riesgo de alucinación inherente a un modelo de 2B; no hay benchmarks de calidad que permitan acotarlo.
- Idiomas soportados no publicados: no hay garantía de comportamiento en castellano específicamente.
- Dependencia de la pasarela y del runtime: la inferencia fuera del worker de Bombyx no está documentada.
- Cero descargas y cero likes en el momento de la recogida; proyecto reciente (creado y actualizado el 2026-12-28), sin evidencias externas de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/BombyxNetwork/Qwen3.5-2B-bombyx
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Documentación de proveedores: https://docs.bombyx.network
- Imagen de contenedor: ghcr.io/bombyxnetwork/bombyx-worker:cuda
