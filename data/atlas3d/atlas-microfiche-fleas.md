# Atlas3D/atlas-microfiche-fleas

## Resumen

Atlas Microfiche & Fleas es un paquete de adaptadores de solo lectura y 4 bits ("microfiche") desarrollado por Atlas 3DSS que se acoplan a modelos base congelados sin modificar ni engordar sus pesos. El repositorio `Atlas3D/atlas-microfiche-fleas` declara como modelo base `Qwen/Qwen3.5-4B` y se etiqueta como pipeline de síntesis de voz (`text-to-speech`), con un tamaño de repo de 0,0 GB y un peso anunciado de 11 MB para los pesos precompilados.

La propuesta tecnica es sustituir adaptadores LoRA de varios gigabytes por tarjetas SHA-256 de 26 KB con cuantizacion int4, enrutadas mediante un indice rapido que se abstiene cuando el tema es desconocido. El autor reporta una reduccion de `2.254 MB -> 22,2 MB` (101x) en pilas LoRA y un sintetizador de voz y canto de 224 KB (1,8 KB por voz) bajo licencia Apache 2.0.

Es relevante ahora porque propone un modelo de gobernanza de modelos congelados y auditables: los adaptadores son inspeccionables, reversibles y verificables por hash, en lugar de quedar fundidos en una malla densa. No obstante, la disponibilidad real de artefactos, datos de entrenamiento e idiomas sigue sin estar documentada en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores de bajo rango sobre modelo base congelado; el modelo base declarado es `Qwen/Qwen3.5-4B` |
| Parametros totales | No disponible (el repo pesa 0,0 GB; se anuncian 11 MB de pesos y tarjetas de 26 KB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int4 (tarjetas microfiche de 4 bits); LoRA comprimido con QR-SVD |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (no se especifica safetensors, GGUF ni otro formato) |

## Arquitectura y entrenamiento

El modelo se describe como un conjunto de adaptadores de bajo rango (LoRA) comprimidos mediante QR-SVD y empaquetados en tarjetas de solo lectura cuantizadas a int4, de unos 26 KB cada una. Las tarjetas se sellan con SHA-256 y se acoplan a un modelo base congelado en microsegundos, de modo que la habilidad especializada reside en el adaptador y no en los pesos base. El autor menciona seis primitivas Python independientes y un indice de enrutado con abstencion limpia (drift 0,000000) ante temas no familiares.

No hay informacion sobre volumen de tokens de entrenamiento, composicion del dataset, ni sobre si se empleo RLHF o DPO. Se menciona un mecanismo de comprobacion de manipulacion oculta de pesos con AUROC 1,0000, denominado `MultiTapPlatoKey`, y una advertencia explicita `full_sft_warning` cuando se intenta comprimir diferencias de SFT completo en lugar de LoRA (solo se retiene el 2,03 % de la energia). Tambien se documenta que la cuantizacion a INT2 colapsa en todos los modelos de 4B probados. Los benchmarks de GPU citados se midieron en NVIDIA RTX PRO 6000 Blackwell, RTX 3090 y Tesla V100-32GB, sobre `Qwen3.5-4B`, `Llama-3-3B`, `Qwen2.5-7B` y `Gemma-4-E4B`, y sobre las pilas de difusion `MiniMax-H3`, `Krea 2` y `Qwen-Image 2.1`.

## Capacidades

- Adaptacion de modelos base congelados mediante tarjetas de 4 bits de bajo coste en disco y memoria.
- Compresion de adaptadores LoRA de bajo rango (reduccion reportada de 2.254 MB a 22,2 MB, 101x).
- Sintesis de voz y canto (etiquetas `speech-synthesis` y `audio`, 1,8 KB por voz).
- Reconocimiento de voz sin alucinacion, segun la model card.
- Enrutado con abstencion ante dominios desconocidos.
- Verificacion de integridad de pesos y adaptadores mediante hash SHA-256.
- Generacion de video e imagen mediante adaptadores sobre `MiniMax-H3`, `Krea 2` y `Qwen-Image 2.1`.
- Anclaje de idiomas y guiones no vistos mediante tarjetas de rango 1 en `o_proj` (ejemplo de griego: PER de 0,6047 a 0,3003 con deriva 0,0 en ingles).
- No hay documentacion sobre tool calling, function calling, agentes, capacidades multilingues declaradas ni modo de razonamiento.

## Casos de uso

- Sintonizacion de voz para locucion y canto con huella minima: cada voz ocupa 1,8 KB sobre un sintetizador de 224 KB, lo que permite distribuir y versionar voces como artefactos pequenos y auditables.
- Despliegue de especialistas en modelos base congelados: las tarjetas de 26 KB se acoplan en microsegundos, lo que reduce el almacenamiento frente a adaptadores LoRA de cientos de megas.
- Auditoria de integridad en cadena de suministro de modelos: el sellado SHA-256 y la deteccion de manipulacion de pesos (AUROC 1,0000) permiten verificar que un adaptador en produccion no ha sido alterado.
- Recuperacion de rendimiento en idiomas poco representados: el anclaje con una tarjeta de rango 1 en `o_proj` (13,52 KB) recupera PER en griego no visto de 0,6047 a 0,3003 sin deriva en ingles.
- Compresion de pilas LoRA existentes para entornos con almacenamiento limitado: QR-SVD reduce adaptadores de bajo rango de 2.254 MB a 22,2 MB.
- Ajuste de generacion de video e imagen sobre pilas de difusion: los ejemplos publicados reproducen el comportamiento de una pila LoRA completa sobre `MiniMax-H3`, `Krea 2` y `Qwen-Image 2.1` con 11,1 a 22,2 MB.
- Pruebas offline en CPU: la model card declara que los tests unitarios y demos se ejecutan en CPU en menos de 2 segundos, util para integracion continua.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Reduccion de pila LoRA | 2.254 MB -> 22,2 MB (101x) | Sobre `MiniMax-H3` |
| Reduccion adicional | 11,1 MB (203x) | Variante optimizada |
| Tamano de tarjeta microfiche | 26 KB | Solo lectura, int4, sellada SHA-256 |
| Tamano del sintetizador | 224 KB | 1,8 KB por voz |
| PER en griego no visto | 0,6047 -> 0,3003 | Con anclaje de tarjeta `o_proj` de 13,52 KB |
| Deriva en ingles | 0,0 | Con anclaje |
| Deteccion de manipulacion de pesos | AUROC 1,0000 | `MultiTapPlatoKey` |
| Energia retenida en diffs de SFT completo | 2,03 % | Emite `full_sft_warning` |
| Colapso a INT2 | Si, en todos los 4B probados | Guardrail de `compute_damped_awq_thin_svd` |

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: no disponible. El repo declara 0,0 GB y los pesos anunciados suman 11 MB, pero no se especifica el consumo de inferencia del modelo base `Qwen3.5-4B` junto con los adaptadores.
- GPUs de referencia para los benchmarks del autor: NVIDIA RTX PRO 6000 Blackwell, RTX 3090 y Tesla V100-32GB.
- Cabe en GPU de consumo: si, si el modelo base lo permite; el autor cita pruebas reales en RTX 3090.
- Pruebas en CPU: los tests unitarios y demos se ejecutan 100 % offline en CPU en menos de 2 segundos.
- Opciones de despliegue: no se documentan servidores especificos (ni vLLM, llama.cpp, Ollama o TGI); la model card menciona la libreria `minimax-h3` y seis primitivas Python propias.
- Latencia y throughput: no disponibles, salvo el dato de menos de 2 segundos para los tests en CPU.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atlas Microfiche & Fleas | Tarjetas de 26 KB, pesos de 11 MB, base `Qwen3.5-4B` | No disponible | Compresion 101x de LoRA, PER 0,3003 en griego anclado | Apache 2.0 | Hugging Face (repo de 0,0 GB, 0 descargas) |
| LoRA estandar sobre `Qwen3.5-4B` | Depende del adaptador (ejemplo citado: 2.254 MB) | Hereda del base | No disponible | Segun el autor del adaptador | Ampliamente disponible |
| Alternativas equivalentes de adaptadores de voz | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos publicados de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No comprime diferencias de SFT completo: solo retiene el 2,03 % de la energia y emite `full_sft_warning`; solo es valido para LoRA de bajo rango.
- No supera los acantilados de cuantizacion INT4: INT2 colapsa en todos los modelos de 4B probados.
- No detecta inyeccion de prompt en texto puro mediante subespacio de activaciones; solo detecta manipulacion de pesos o adaptadores. Para prompt injection se necesitan puertas de ejecucion deterministas externas.
- No mejora prompts debiles ni modelos base de video flojos: un adaptador de 22 MB reproduce lo que hacia la pila LoRA de 2.254 MB, no la supera.
- Idiomas y scripts sin anclar permanecen irrecuperables por distribucion: el autor cita Etrusco (p = 0,554) y Linear A como `NOT_KNOWABLE_FROM_DISTRIBUTIONAL_MANIFOLD_ALONE`.
- No se documentan sesgos conocidos, riesgo de alucinacion en generacion de texto, ni limites de contexto o idioma declarados.
- Licencia Apache 2.0 explicita y permisiva, sin restricciones adicionales indicadas en la model card.
- El repositorio tiene 0 descargas, 0 likes y un tamano de 0,0 GB en el momento del registro, por lo que la verificacion independiente de los artefactos no esta acreditada en la ficha.
- Advertencia de calidad documental: la model card incluye secciones extensas sobre axiomas informacionales, derechos de exclusion y geometria del espacio de rangos que no aportan especificacion tecnica verificable; conviene tratarlas como literatura del autor y no como especificacion de ingenieria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Atlas3D/atlas-microfiche-fleas
- Datasets de demos (videos, WAV sin comprimir, placas): https://huggingface.co/datasets/Atlas3D/atlas-microfiche-fleas-demos
- Repositorio `1-bit-palooza`: https://github.com/Atlas3DSS/1-bit-palooza
- Repositorio `monkey-fleas` (ledger verificado y subespacios): https://github.com/Atlas3DSS/monkey-fleas
- Modelo base declarado: https://huggingface.co/Qwen/Qwen3.5-4B
- Video comparativo completo 2.254 MB frente a 22 MB: https://huggingface.co/datasets/Atlas3D/atlas-microfiche-fleas-demos/resolve/main/videos/atlas_h3_ref2va_5sec_full_vs_flea_sbs_09.mp4
- Placa comparativa de `MiniMax-H3` 768x448: https://huggingface.co/datasets/Atlas3D/atlas-microfiche-fleas-demos/resolve/main/plates/h3_ref2va_5sec_124f_4col_plate.png
