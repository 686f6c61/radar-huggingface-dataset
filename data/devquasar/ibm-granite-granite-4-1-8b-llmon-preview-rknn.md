# DevQuasar/ibm-granite.granite-4.1-8b-llmon-preview-RKNN

## Resumen

Este repositorio contiene una conversion del modelo base `ibm-granite/granite-4.1-8b-llmon-preview` al formato RKNN3 de Rockchip, realizada por el usuario DevQuasar. No es un checkpoint generico en safetensors ni GGUF utilizable en GPUs convencionales: es un artefacto compilado especificamente para ejecutarse sobre coprocesadores NPU Rockchip RK182x (familia RK1828) mediante el SDK RKNN3 y el runtime `rkllm3-server`.

El modelo subyacente es un decoder-only denso de la familia Granite 4.1 de IBM, con 40 capas, dimension oculta de 4096 y un vocabulario de 100352 tokens. La conversion aplica cuantizacion W4A16 (pesos en 4 bits, activaciones en 16 bits) con grupo de 32 y divide el modelo en dos etapas (21 + 19 capas) para ejecutarlo en cascada sobre dos tarjetas RK1828, con una longitud de contexto de 32768 tokens y cache KV en Int4_to_F16.

Su relevancia es acotada pero concreta: permite desplegar un LLM de 8 mil millones de parametros en hardware embebido Rockchip con NPU, algo impracticable con un checkpoint estandar, a costa de perder portabilidad y de asumir la perdida de precision propia de la cuantizacion W4A16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (GraniteForCausalLM), 40 capas, hidden 4096 |
| Parametros totales | 8B (segun nombre del modelo base; no se detalla cifra exacta) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32768 tokens |
| Tipos de cuantizacion | W4A16, normal, group32; KV cache Int4_to_F16 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | RKNN3 compilado (`.rknn` + `.weight`), embeddings FP16 (`.embed.bin`), tokenizer en GGUF, rope cache externa en safetensors |
| Vocabulario | 100352 tokens |
| Toolkit de conversion | RKNN3 Toolkit 1.1.0 |
| Plataforma objetivo | Rockchip RK1828 (RK182x), 2 tarjetas, 8 nucleos NPU por tarjeta |
| Runtime probado | RKNN3 runtime 1.2.0 (`rkllm3-server`) |
| Tamano del repo | 5.8 GB |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base `ibm-granite/granite-4.1-8b-llmon-preview`: un transformer decoder-only denso de 40 capas con dimension oculta 4096 y vocabulario de 100352 tokens. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO en la informacion proporcionada.

La innovacion tecnica de este repositorio no esta en el modelo sino en el proceso de conversion: se compila el grafo a RKNN3 para ejecutarse en NPU Rockchip, se cuantiza a W4A16 con group32, se parte el modelo en dos segmentos (capas 0-20 y capas 21-39 mas norm y LM head) para repartirlos entre dos tarjetas RK1828 en cascada, y se externaliza la rope cache a ficheros safetensors en host. El prompt se formatea con la plantilla Granite LLMON (LLM Object Notation) incluida en el tokenizer GGUF.

## Capacidades

- Generacion de texto conversacional en formato chat mediante la plantilla LLMON.
- Razonamiento y generacion de codigo heredados del modelo base Granite 4.1 (no se detallan capacidades especificas en la informacion disponible).
- Servidor compatible con la API de OpenAI (`/v1/chat/completions`) a traves de `rkllm3-server`.
- Contexto de hasta 32768 tokens.
- Ejecucion en cascada multi-tarjeta (stage-count 2).
- No se documenta soporte de tool calling, agentes, vision, audio ni modo thinking en la informacion proporcionada.

## Casos de uso

- Inferencia en hardware embebido Rockchip: despliegue de un LLM de 8B en dispositivos con dos modulos NPU RK1828, sin GPU dedicada, usando `rkllm3-server` como servidor local compatible con OpenAI.
- Asistentes conversacionales en el borde: atencion al cliente o asistentes de dispositivo que necesitan un modelo de 8B con contexto de 32768 tokens ejecutandose en un SoC Rockchip.
- Procesamiento de documentos largos en local: resumen o extraccion sobre entradas de hasta 32K tokens en un entorno sin conexion a la nube.
- Integracion en pipelines internos mediante la API OpenAI-compatible: el endpoint `/v1/chat/completions` permite sustituir un cliente OpenAI por el servidor local sin cambiar el codigo de aplicacion.
- Evaluacion de cuantizacion W4A16 en NPU: comparar la salida del modelo cuantizado frente al checkpoint original para medir la degradacion introducida por la conversion.
- Prototipado de soluciones de IA en el borde para investigacion en sistemas embebidos con aceleradores NPU Rockchip.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Dos modulos NPU Rockchip RK1828 (familia RK182x), con 8 nucleos NPU por tarjeta.
- Runtime RKNN3 1.2.0, paquete `rknn3-rk182x-m2` (`librknn3_api`, `rkllm3_server`).
- Reparto de capas: 21 capas en la tarjeta 0 y 19 capas mas norm y LM head en la tarjeta 1.
- No es ejecutable en GPU NVIDIA, AMD ni en CPU con llama.cpp, vLLM, Ollama o TGI: solo funciona con el runtime RKNN3.
- Tamano del repositorio: 5.8 GB (pesos cuantizados W4A16, embeddings FP16, tokenizer y rope cache).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| DevQuasar/ibm-granite.granite-4.1-8b-llmon-preview-RKNN | 8B | 32768 | RKNN3 | No disponible | NPU Rockchip RK1828 x2 |
| ibm-granite/granite-4.1-8b-llmon-preview | 8B | No disponible | safetensors (presumible) | No disponible | GPU/CPU estandar |
| ibm-granite/granite-4.1-8b-llmon-preview (GGUF) | 8B | No disponible | GGUF | No disponible | CPU/GPU via llama.cpp |

La diferencia clave frente al modelo base y sus versiones GGUF es la portabilidad: este checkpoint solo es utilizable en hardware Rockchip RK182x, mientras que el original y las conversiones GGUF se ejecutan en plataformas convencionales.

## Limitaciones y advertencias

- La cuantizacion W4A16 es con perdida: las salidas pueden diferir ligeramente respecto al modelo original, segun advierte el propio autor.
- No es un checkpoint generico: no funciona con llama.cpp, vLLM, Ollama, TGI ni GPUs convencionales; requiere RKNN3 y dos tarjetas RK1828.
- La licencia no esta disponible en la informacion proporcionada, por lo que no se puede confirmar el uso comercial.
- Los idiomas soportados no estan documentados.
- El modelo depende de ficheros auxiliares externos (rope cache safetensors, embeddings, tokenizer GGUF) que deben colocarse junto a los `.rknn` y `.weight` correspondientes.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero aplicables al modelo base Granite 4.1.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/DevQuasar/ibm-granite.granite-4.1-8b-llmon-preview-RKNN
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-8b-llmon-preview
- Sitio del autor: https://devquasar.com
- Repositorio del autor: https://github.com/csabakecskemeti/devquasar
