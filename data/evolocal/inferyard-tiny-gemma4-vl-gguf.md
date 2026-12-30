# evolocal/inferyard-tiny-gemma4-vl-GGUF

## Resumen

EvoLocal/inferyard-tiny-gemma4-vl-GGUF es un modelo multimodal de tipo vision-language, con 35.941.652 parametros registrados en el Hub (la model card indica 46,86 M en su descripcion), publicado por el usuario evolocal bajo licencia Apache 2.0. Se presenta como un modelo de pruebas (test model) construido para validacion de integracion y pruebas end-to-end (E2E) del framework InferYard entre distintos motores de inferencia, no como un modelo de proposito general.

El modelo combina un componente de texto `gemma4_text` de 4 capas con mezcla de expertos (MoE, 4 expertos y top-2) y un componente de vision `gemma4_vision` de 1 capa con patch=16 y pooling=3. Su interes practico radica en ser un artefacto ligero (repositorio de 0,1 GB) que permite verificar la compatibilidad de formatos GGUF, tokenizadores y pipelines multimodales en multiples motores (llama-cpp, mlx-lm, vllm, polystrata, ninfer) sin requerir hardware de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma4_text` (transformer MoE, 4 capas: 3 sliding + 1 full, hidden=512, 8Q/4KV/1GKV, MoE con 4 expertos top-2) + `gemma4_vision` (1 capa, hidden=1152, 16 cabezas, patch=16, pooling=3) |
| Parametros totales | 35.941.652 (metadatos del Hub); la model card indica 46,86 M |
| Parametros activos | no disponible (arquitectura MoE con 4 expertos top-2, sin cifra de activos publicada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 (pesos textuales); proyeccion multimodal mmproj en BF16 |
| Idiomas soportados | no disponible en metadatos; vocabulario nativo Gemma 4 SentencePiece-BPE de 24.576 tokens (24,296 tokens CJK/ASCII, 256 byte fallback) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8_0 + mmproj-BF16), source.json y tokenizador PolyStrata; formato `.ninfer` v3 soportado por el motor ninfer |

## Arquitectura y entrenamiento

El modelo sigue la clase `Gemma4ForConditionalGeneration` y se compone de dos submodelos. El backbone textual `gemma4_text` es un transformer de 4 capas con atencion hibrida (3 capas sliding attention y 1 capa full attention), dimension oculta 512, configuracion de cabezas 8Q/4KV/1GKV y una capa MoE con 4 expertos y top-2. El modulo de vision `gemma4_vision` tiene 1 capa, dimension oculta 1152, configuracion 16x72, patch de 16, pooling 3 y position_embedding_size=256. El vocabulario usa el tokenizador nativo SentencePiece-BPE de Gemma 4 con 24.576 tokens, incluyendo 24 tokens nativos de control/vision/tool/thinking y 256 tokens de byte fallback.

El entrenamiento se realizo exclusivamente sobre datos proceduralmente sintetizados: protocolo textual sintetico y datos de vision renderizados con Pillow. La model card declara explicitamente "zero benchmark contamination", sin elementos de los conjuntos `zh-vision`, `zh-core`, `zh-smoke` ni `zh-os-ops`. No se han publicado cifras de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO. La model card menciona que el tokenizador incluye tokens nativos de thinking, sin detallar mecanismos de decodificacion especulativa.

## Capacidades

- Generacion de texto a partir de entradas texto-imagen (pipeline `image-text-to-text`).
- Inferencia multimodal basica: procesa imagenes mediante el modulo `gemma4_vision` combinado con el backbone `gemma4_text`.
- Conversacional: el modelo esta etiquetado como `conversational` en el Hub.
- Tokens nativos de tool calling y thinking en el vocabulario (24 tokens nativos Gemma 4 de control/vision/tool/thinking).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidad de razonamiento y codigo: no disponible de forma verificable; al ser un modelo de pruebas de ~36-47 M de parametros, no se documentan capacidades funcionales avanzadas.
- Capacidades multilingues: no disponibles; el vocabulario cubre CJK y ASCII, pero no se declaran idiomas soportados.

## Casos de uso

- Pruebas end-to-end de motores de inferencia: validar que llama-cpp, mlx-lm (mlx-vlm), vllm (vllm-metal), omlx, polystrata y ninfer cargan correctamente un GGUF multimodal con mmproj-BF16 y producen salidas consistentes en pipelines de CI.
- Validacion de pipelines de tokenizacion: comprobar la integracion del tokenizador PolyStrata y el vocabulario SentencePiece-BPE de 24.576 tokens en herramientas de conversion y cuantizacion.
- Test de compatibilidad de formatos: verificar flujos de conversion GGUF (Q8_0 + mmproj) a formatos alternativos como `.ninfer` v3 con soporte `text,vision`.
- Bateria de regresion de APIs multimodales: emplear el modelo como fixture ligero (repositorio de 0,1 GB) para probar endpoints de chat con imagen sin consumir tiempo de GPU en modelos grandes.
- Validacion de routers de atencion hibrida: probar motores que implementan sliding attention y full attention en una misma pila de 4 capas.
- Pruebas de integracion MoE: verificar la correcta ejecucion de top-2 sobre 4 expertos en distintos backends y su impacto en memoria y latencia.
- Deteccion de incompatibilidades entre motores: documentar motores no soportados por diseno (`strata`, con geometria fija `qwen4exp`, y `splash`, con layouts fijos de produccion).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara cero contaminacion de benchmarks y describe el modelo como un artefacto de pruebas, sin cifras de MMLU, HumanEval, GSM8K ni evaluaciones de vision.

## Requisitos de hardware

- VRAM estimada: repositorio de 0,1 GB en formato GGUF Q8_0 con mmproj en BF16; la huella de inferencia cabe en menos de 1 GB de memoria en la practica.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) o incluso CPU; con ~36-47 M de parametros no requiere aceleradores de datacenter como A100 o H100.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna y en CPU via llama.cpp.
- Opciones de despliegue verificadas en la model card: llama-cpp, llama-cpp-prism, mlx-lm (mlx-vlm), omlx, vllm (vllm-metal), polystrata (strata-poly + strata-vision) y ninfer (`.ninfer` v3).
- Motores no soportados por diseno: `strata` (geometria fija `qwen4exp`) y `splash` (layouts fijos de produccion).
- Latencia y throughput: no disponibles; al tratarse de un modelo de pruebas no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EvoLocal/inferyard-tiny-gemma4-vl-GGUF | 35,9 M (Hub) / 46,86 M (model card) | no disponible | imagen + texto | Apache 2.0 | GGUF Q8_0 + mmproj, `.ninfer` v3 |
| Gemma 4 (modelo de referencia del que deriva la arquitectura) | no disponible | no disponible | texto / multimodal segun variante | no disponible | no disponible |
| Modelos MoE ligeros tipo GPT-2/Mixtral-tiny de pruebas | no disponible | no disponible | texto | variable | variable |

No se dispone de datos verificables de otros modelos de pruebas comparables en la informacion proporcionada; las comparativas de rendimiento no estan disponibles.

## Limitaciones y advertencias

- Es un modelo de pruebas (`e2e-test-model`): no esta destinado a uso en produccion ni a tareas reales de vision-language.
- La model card no declara idiomas soportados; el vocabulario cubre CJK/ASCII pero la calidad linguistica no esta garantizada.
- Riesgo de alucinacion alto por su tamano (decenas de millones de parametros) y entrenamiento sintetico procedural.
- Entrenamiento con datos sinteticos y renderizados con Pillow: la distribucion de entradas reales del mundo difiere sustancialmente.
- No se documentan sesgos conocidos; al no haber evaluaciones publicadas, no es posible medirlos.
- La longitud de contexto y los parametros activos reales no estan disponibles, lo que impide planificar cargas realistas.
- La licencia Apache 2.0 permite uso comercial, pero el proposito declarado del artefacto es la validacion de motores, no la generacion de contenido.
- Compatibilidad limitada: los motores `strata` y `splash` no funcionan por diseno, lo que conviene tener en cuenta antes de intentar desplegarlo.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/evolocal/inferyard-tiny-gemma4-vl-GGUF)
- [Pagina del autor en Hugging Face](https://huggingface.co/evolocal)
- Paper, blog, repositorio y demo: no disponibles en la informacion proporcionada.
