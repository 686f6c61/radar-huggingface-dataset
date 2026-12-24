# 1bit-MONSTER/Uni-Merge-Qwen3.5-2B-DomainMix-16in1-GGUF

## Resumen

Uni-Merge-Qwen3.5-2B-DomainMix-16in1-GGUF es la version cuantizada en formato GGUF del checkpoint inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1, un modelo denso de 1.942.653.248 parametros (~2B) construido sobre Qwen/Qwen3.5-2B mediante la fusion de dieciseis checkpoints comunitarios con ModuleFit. Lo publica el usuario 1bit-MONSTER convirtiendo los safetensors BF16 del autor original a GGUF y aplicando cuantizacion con llama.cpp.

La relevancia de esta ficha esta en la trazabilidad de la cuantizacion: el autor reporta metricas de fidelidad frente a su propia conversion BF16 (porcentaje de same top-1 con `llama-perplexity --kl-divergence` sobre wikitext-2), lo que permite decidir entre Q8_0 (98,843 % de coincidencia top-1, 1,98 GiB) y Q4_K_M (90,098 %, por debajo del umbral de calidad declarado del 95 %, 1,26 GiB). Es un modelo solo texto con ventana de contexto declarada de 262.144 tokens y arquitectura hibrida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (`qwen35`): hibrida de atencion lineal gated delta-net + atencion completa; 24 capas, hidden 2048, 8 cabezas de atencion / 2 cabezas KV, 16 cabezas key/value de atencion lineal |
| Parametros totales | 1.942.653.248 (~2B), modelo denso |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (segun la model card) |
| Tipos de cuantizacion | Q8_0 (cuantizacion pico anunciada) y Q4_K_M (con advertencia explicita de calidad inferior al 95 %) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0, sujeta a las licencias upstream de los checkpoints fusionados |
| Formato de pesos | GGUF (convertido desde safetensors BF16); sin mmproj ni archivo MTP separado |

## Arquitectura y entrenamiento

El modelo es denso y sigue la arquitectura `qwen35`: 24 capas con hidden de 2048, 8 cabezas de atencion y 2 cabezas KV, mas 16 cabezas key/value de atencion lineal. Combina atencion lineal gated delta-net con atencion completa, lo que reduce el coste del contexto largo respecto a un transformer integralmente atendido por atencion cuadratica. El vocabulario tiene 248.320 tokens y el tokenizer y la plantilla conversacional son identicos a los del modelo base Qwen3.5 en la revision de origen.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. El checkpoint procede de una fusion modular (ModuleFit) de dieciseis especialistas comunitarios sobre Qwen/Qwen3.5-2B, todos bajo Apache-2.0. La variante GGUF excluye la torre de vision multimodal, de modo que es un modelo solo texto, e incluye el bloque MTP base dentro del propio GGUF.

## Capacidades

- Generacion de texto conversacional (`pipeline_tag: text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: no disponible en la informacion proporcionada.
- Vision: excluida en esta conversion (torre multimodal no incluida).
- Capacidad multilingue: no disponible en los metadatos.
- Tool calling / function calling: no disponible.
- Uso en agentes y razonamiento multi-paso: no disponible.
- Modo de pensamiento: la model card menciona pruebas con "thinking off", pero no detalla su funcionamiento.
- Ventana de contexto larga de 262.144 tokens declarada por el autor.

## Casos de uso

- Procesamiento de documentos largos: con 262.144 tokens de contexto declarados, el modelo puede resumir o extraer informacion de contratos, informes o transcripciones extensas en una sola pasada, siempre validando la salida por el riesgo de alucinacion propio de un modelo de 2B.
- Asistente conversacional local en CPU: el archivo Q8_0 ocupa 1,98 GiB y el Q4_K_M 1,26 GiB, por lo que puede servirse con `llama-server` en equipos sin GPU, en escenarios con requisitos de privacidad o sin acceso a red.
- Prototipado rapido de pipelines de generacion: permite evaluar en local el comportamiento del checkpoint Uni-Merge fusionado antes de adoptar la version BF16 completa (4,55 GB en safetensors) en produccion.
- Despliegue como endpoint compatible: el repo esta marcado como `endpoints_compatible`, lo que simplifica su exposicion tras un servidor compatible con la API de transformadores o con llama.cpp.
- Clasificacion y etiquetado de texto en lote: para tareas de moderacion, extraccion de entidades o clasificacion de tickets, un modelo de 2B cuantizado a Q8_0 ofrece un coste por token bajo y se ejecuta en una sola maquina.
- Servir de base para experimentos de cuantizacion: las metricas de same top-1 publicadas (98,843 % en Q8_0 y 90,098 % en Q4_K_M) permiten calibrar umbrales de calidad en pipelines propios de cuantizacion de modelos Qwen3.5.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Solo se reportan metricas de fidelidad de cuantizacion frente a la conversion BF16 de referencia:

| Metrica | Q8_0 | Q4_K_M |
|---|---|---|
| Tamano del archivo | 2.076.676.992 B (1980,47 MiB) | 1.322.980.224 B (1261,69 MiB) |
| Same top-1 vs BF16 | 97,843 ± 0,322 % | 90,098 ± 0,661 % |
| Peor bloque de los 8 medidos | 97,451 % | 90,098 % |
| Veredicto | PASS (>= 95 %) | FAIL (< 95 %) |

Las mediciones se hicieron con `llama-perplexity --kl-divergence` sobre wikitext-2, 8 bloques de 512 tokens (2.040 tokens evaluados), en CPU con 4 hilos y con el commit `ba8cc9a5a2155a051af9c2b2cec977bc6ffd44df` de llama.cpp. Ademas, el autor reporta una prueba de ruta local con una copia Q4_K_M de diseno dividido: 96,13 % (522/543) de same top-1 por posicion, 24/24 en la posicion 0, sobre 24 prompts de 24 tokens en modo greedy y con "thinking off".

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 2 GiB con Q8_0 (archivo de 1980,47 MiB) y en torno a 1,3-1,5 GiB con Q4_K_M (1261,69 MiB), mas el margen de la cache KV segun la longitud de contexto; con 262.144 tokens de contexto el coste de KV domina el presupuesto.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM, como RTX 3050, RTX 3060, RTX 4060 o superiores, y tambien en modo CPU puro.
- GPU de datacenter: no es necesario; el modelo no aprovecha A100, H100 o similares salvo por paralelismo de lotes.
- Opciones de despliegue: llama.cpp (`llama-server -m ... -c 4096`), el motor propio del autor (`1bit serve -m ... --device hrx`) y cualquier loader GGUF compatible; el tag `endpoints_compatible` facilita el despliegue como endpoint.
- Latencia y throughput: no se han publicado cifras de tokens por segundo; las unicamente medidas son de perplexidad en CPU con 4 hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Uni-Merge-Qwen3.5-2B-DomainMix-16in1-GGUF (Q8_0) | 1,94B denso | 262.144 tokens | Apache-2.0 | Solo texto, cuantizacion verificada al 97,843 % de same top-1 |
| inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1 (BF16) | 1,94B denso | 262.144 tokens | Apache-2.0 | Checkpoint de referencia, 4,55 GB en safetensors, conserva el multimodal |
| Qwen/Qwen3.5-2B | no disponible | no disponible | Apache-2.0 (segun el autor) | Base sobre la que se fusionaron los 16 especialistas |
| Qwen2.5-1.5B-Instruct (GGUF Q8_0) | ~1,5B denso | 32.768 tokens | Apache-2.0 | Alternativa madura en despliegue local; contexto mucho menor |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documenta la composicion de datos de los dieciseis especialistas fusionados, por lo que el origen de sesgos es opaco.
- Riesgo de alucinacion: propio de un modelo de 2B, agravado si se usa Q4_K_M en el limite inferior del umbral de calidad.
- La model card advierte explicitamente de que Q4_K_M queda por debajo del 95 % de fidelidad (90,098 % de same top-1) y no es la cuantizacion principal recomendada; la indicada como pico es Q8_0.
- Longitud de contexto: se declara 262.144 tokens, pero el ejemplo de arranque usa `-c 4096`; no se han publicado pruebas de rendimiento del modelo en rangos de contexto extremos.
- Idiomas soportados no documentados; el comportamiento fuera de los idiomas vistos en los datos de los especialistas es desconocido.
- La conversion GGUF excluye la torre de vision, por lo que no debe esperarse capacidad multimodal a pesar de derivar de un `ForConditionalGeneration`.
- Licencia: Apache-2.0 en el modelo fusionado, pero sujeta a las licencias upstream de los dieciseis checkpoints comunitarios; conviene conservar atribucion y terminos al redistribuir.
- Metadatos pobres: 0 descargas, 0 likes, sin datos de contexto en la ficha de Hugging Face; el contexto de 262.144 proviene de la model card del repo GGUF.
- La prueba de calidad de ruta local (96,13 %) se hizo sobre una copia Q4_K_M con diseno dividido que no esta publicada en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/1bit-MONSTER/Uni-Merge-Qwen3.5-2B-DomainMix-16in1-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1
- Repositorio del autor de la cuantizacion: https://github.com/1bit-MONSTER
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B (referenciado en la model card)
