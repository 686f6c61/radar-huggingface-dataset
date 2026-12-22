# LiquidAI/LFM3-VL-2B-DFlash2-GGUF

## Resumen

LFM3-VL-2B-DFlash2-GGUF es la version cuantizada en formato GGUF del drafter de decodificacion especulativa DFlash2 de LiquidAI, disenado para acelerar la inferencia de LFM3-VL-2B, un modelo multimodal de vision e imagen-a-texto orientado a dispositivos edge. No es un modelo autonomo: funciona como modelo borrador (draft model) que propone tokens que el modelo objetivo verifica en paralelo, reduciendo la latencia de generacion en llama.cpp.

El repositorio se publica en el formato DFlash2 propio de llama.cpp (`general.architecture = dflash`, invocable con `--spec-type draft-dflash2`), con un peso total de unos 338,8 millones de parametros y un tamano de repo de 1,5 GB repartido entre distintas cuantizaciones. La relevancia actual radica en que permite desplegar decodificacion especulativa con modelos de vision en hardware modesto, algo historicamente reservado a modelos de texto de mayor tamano y a GPUs de datacenter.

La licencia es LFM 1.0 (etiquetada como `other` en el Hub) y el pipeline declarado es `image-text-to-text`. El modelo base sin cuantizar es `LiquidAI/LFM3-VL-2B-DFlash2`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion DFlash2 para decodificacion especulativa (arquitectura GGUF `dflash`); detalles internos no disponibles |
| Parametros totales | 338.797.824 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, Q8_0 (y otras variantes en el repo; listado completo no disponible) |
| Idiomas soportados | No disponible |
| Licencia | LFM 1.0 (`other`) |
| Formato de pesos | GGUF (`LFM3-VL-2B-DFlash2-BF16.gguf` de 686 MB, entre otros) |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificacion especulativa que acompania a LFM3-VL-2B. En decodificacion especulativa, un modelo pequeno propone varios tokens candidatos por paso y el modelo objetivo los verifica en una sola pasada, aceptando los correctos y corrigiendo el primero erroneo; el resultado es una reduccion de la latencia por token sin cambiar la distribucion de salida del modelo objetivo. La model card indica que el BF16 GGUF acepta una media de 3,24 tokens por borrador (accepted tokens per draft), metrica que mide la eficacia del drafter.

La arquitectura GGUF declarada es `dflash`, con relacion `base_model_relation: quantized` respecto a `LiquidAI/LFM3-VL-2B-DFlash2`. Los pesos BF16 se obtuvieron convirtiendo `model.safetensors` mediante el parche `llama-cpp-lfm3-dflash2.patch`, y el resto de cuantizaciones derivan de ese BF16. No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Decodificacion especulativa para LFM3-VL-2B en llama.cpp mediante `--spec-type draft-dflash2`.
- Propuesta de tokens candidatos para el modelo objetivo multimodal (imagen-a-texto y video, segun las etiquetas del repo).
- Aceleracion de generacion autoregresiva con una tasa media de aceptacion de 3,24 tokens por borrador en BF16.
- Compatibilidad con el ecosistema GGUF y llama.cpp.
- Integracion con endpoints compatibles (etiqueta `endpoints_compatible`).
- No se documentan capacidades autonomas de generacion, tool calling, agentes ni multilingues, al no ser un modelo independiente.

## Casos de uso

- Servidor de inferencia multimodal en edge: desplegar LFM3-VL-2B con llama.cpp y cargar este drafter para reducir la latencia por token en tareas de imagen-a-texto sobre hardware con recursos limitados.
- Transcripcion y descripcion de video en tiempo casi real: la combinacion objetivo+drafter permite generar descripciones de fotogramas con menor coste por token, adecuado para pipelines de analisis de video en dispositivos locales.
- Asistentes de vision en portatiles y mini-PC: al ocupar el drafter 686 MB en BF16 (y menos en Q8_0), cabe junto al modelo objetivo en GPUs de consumo, habilitando asistentes visuales sin conexion.
- Prototipado de aplicaciones de accesibilidad: generacion de descripciones de imagenes para lectores de pantalla en tiempo interactivo, donde la latencia percibida es critica.
- Evaluacion de decodificacion especulativa: banco de pruebas para medir tasas de aceptacion y throughput en distintos cuantizaciones (BF16 frente a Q8_0) con llama.cpp.
- Pipelines de moderacion de contenido visual: clasificacion y etiquetado de imagenes a gran volumen donde el ahorro por token se acumula en cargas de trabajo prolongadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento proporcionado es la tasa de aceptacion de 3,24 tokens por borrador para el fichero BF16.

## Requisitos de hardware

- VRAM estimada para el drafter: aproximadamente 0,7 GB en BF16 (686 MB de pesos) y menos en Q8_0; debe sumarse la VRAM del modelo objetivo LFM3-VL-2B.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores junto al modelo objetivo.
- Cabe en GPU de consumo: si, al ser un drafter de menos de 350 millones de parametros.
- Opciones de despliegue: llama.cpp con `--spec-type draft-dflash2`; otras herramientas (vLLM, Ollama, TGI) no estan confirmadas en la informacion disponible.
- Latencia y throughput estimados: no disponibles; la ganancia depende de la tasa de aceptacion (3,24 tokens por borrador en BF16) y del modelo objetivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B-DFlash2-GGUF | 338,8 M | No disponible | Drafter especulativo para LFM3-VL-2B | LFM 1.0 | GGUF en Hugging Face |
| LFM3-VL-2B-DFlash2 | No disponible | No disponible | Drafter especulativo (pesos originales) | LFM 1.0 | Hugging Face |
| LFM3-VL-2B | No disponible | No disponible | Modelo objetivo multimodal | LFM 1.0 | Hugging Face |
| Otros drafters GGUF para llama.cpp | No disponible | No disponible | Decodificacion especulativa | Variable | No disponible |

No se dispone de datos de benchmarks ni de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: debe usarse junto a LFM3-VL-2B; ejecutarlo solo no produce respuestas utiles.
- Requiere una version de llama.cpp con soporte para el formato DFlash2 (`general.architecture = dflash`, `--spec-type draft-dflash2`); versiones sin ese soporte no cargaran el fichero.
- La ganancia real depende de la tasa de aceptacion, que varia con la tarea y el dominio; 3,24 tokens por borrador es una media del BF16 y puede degradarse en otros contextos.
- Licencia LFM 1.0: revisar las condiciones de uso comercial antes de desplegar en produccion.
- No se documentan idiomas soportados ni sesgos conocidos en la informacion disponible.
- El repo tiene pocas descargas (4) y es reciente, por lo que la validacion comunitaria es limitada.
- Como componente de decodificacion especulativa, no introduce alucinaciones propias, pero hereda las del modelo objetivo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/LiquidAI/LFM3-VL-2B-DFlash2-GGUF
- Modelo base (drafter original): https://huggingface.co/LiquidAI/LFM3-VL-2B-DFlash2
- Modelo objetivo: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Blog de LiquidAI sobre DFlash2: https://www.liquid.ai/blog/lfm3-dflash2
- Documentacion de decodificacion especulativa: https://docs.liquid.ai/lfm/key-concepts/speculative-decoding
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Consola de API: https://console.liquid.ai/dashboard
- Playground: https://playground.liquid.ai/
- Paper referenciado (arXiv:2612.00514): https://arxiv.org/abs/2612.00514
