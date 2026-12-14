# anhdungdinh/spec-vla-drafts

## Resumen

`spec-vla-drafts` es un repositorio de checkpoints de modelos borrador (draft models) diseñados para acelerar la decodificación especulativa del razonamiento de cadena de causalidad en modelos visión-lenguaje-acción (VLA) orientados a conducción autónoma. Lo publica el usuario de Hugging Face `anhdungdinh` y no contiene los modelos objetivo, sino únicamente los borradores que se emparejan con cada uno de ellos.

Técnicamente, combina dos familias de decodificación especulativa: DFlash (block-diffusion) y EAGLE-3, con variantes que incorporan FlatRoPE y, en algunos casos, AARL. El objetivo declarado es acelerar la inferencia sin alterar las salidas del modelo objetivo: la verificación es voraz (greedy) y el texto resultante es idéntico al de la decodificación autorregresiva.

Los modelos objetivo son NVIDIA Alpamayo-R1 (10B), Alpamayo-R1.5 (10B), Alpamayo-2 Edge (2B, backbone Cosmos3-Edge), AutoVLA y ORION. El repositorio ocupa 7,7 GB y contiene cinco checkpoints, uno por modelo objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borradores de decodificación especulativa: DFlash (block-diffusion) y EAGLE-3; variantes con FlatRoPE y AARL |
| Parametros totales | No disponible (no se declara el tamaño de los borradores) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los checkpoints se distribuyen en PyTorch `.pt`) |
| Idiomas soportados | No disponible |
| Licencia | `other`, con nombre `see-licence-of-each-target-model` (remite a la licencia de cada modelo objetivo) |
| Formato de pesos | PyTorch (`.pt`); el diccionario contiene `state_dict`, `mask_token_id`, `num_draft_layers`, `block_size` y otros campos |

## Arquitectura y entrenamiento

Los checkpoints son modelos borrador para decodificación especulativa. La familia DFlash emplea block-diffusion con un tamaño de bloque configurable (16 o 8 según el checkpoint) y un número de capas de borrador variable (L2, L3 o L4). Algunas variantes añaden FlatRoPE y AARL. El repositorio también etiqueta EAGLE-3 como técnica soportada, aunque los cinco ficheros subidos corresponden a DFlash. La verificación es voraz, de modo que el texto generado coincide con el de la decodificación autorregresiva del modelo objetivo.

El entrenamiento se realiza por modelo objetivo, con recetas de ajuste supervisado (SFT) identificadas en los nombres de fichero por época y paso (por ejemplo, `e15_s18750`, `e8_s8250`, `e11`, `s2500`). No se proporcionan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La carga de los checkpoints se documenta mediante `load_draft_checkpoint` en `alpamayo/src/alpamayo_r1/models/dflash_draft.py` (para R1 y R1.5) o `dflash_draft_cosmos3.py` (para Alpamayo-2 Edge); los ficheros AARL envuelven el mismo contenido bajo `state_dict`.

## Capacidades

- Aceleración de la decodificación especulativa del razonamiento de cadena de causalidad en modelos VLA de conducción autónoma.
- Verificación voraz que preserva la salida del modelo objetivo (texto idéntico a la decodificación autorregresiva).
- Soporte de block-diffusion con bloques de 16 o 8 tokens y borradores de 2 a 4 capas.
- Integración con los modelos objetivo Alpamayo-R1 (10B), Alpamayo-R1.5 (10B), Alpamayo-2 Edge (2B, Cosmos3-Edge), AutoVLA y ORION.
- Variantes con FlatRoPE y AARL para mejorar la tasa de aceptación de tokens.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo propias del borrador; estas residen en el modelo objetivo.

## Casos de uso

- Aceleración de inferencia en conducción autónoma: emparejar cada borrador con su modelo objetivo para reducir la latencia de la cadena de razonamiento sin cambiar las decisiones del modelo, algo crítico en bucles de control en tiempo real.
- Despliegue en vehículo con recursos limitados: para Alpamayo-2 Edge (2B) el borrador DFlash L2 con bloque 16 permite acelerar el razonamiento en plataformas embebidas manteniendo la salida del modelo de 2B.
- Evaluación comparativa de técnicas de decodificación especulativa: los checkpoints permiten medir tokens aceptados por paso (por ejemplo, 5,03 en test-on para Alpamayo-R1 y 6,66 en test-off para Alpamayo-R1.5) frente a decodificación autorregresiva.
- Integración en pipelines de investigación sobre VLA: usar los borradores como base para reproducir los experimentos del paper asociado y entrenar nuevas variantes con las recetas de SFT.
- Servicio de razonamiento offline para análisis de escenarios de conducción: procesar clips de razonamiento con AutoVLA u ORION acelerando la generación de explicaciones causales.
- Validación de fidelidad de salida: al ser verificación voraz, el borrador sirve para comprobar que la aceleración no introduce cambios en el texto generado por el modelo objetivo en producción.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los tokens aceptados por paso en conjuntos held-out para cada checkpoint:

| Fichero | Objetivo | Borrador | Tokens aceptados / paso |
|---|---|---|---|
| `alpamayo_r1/dflash_L4_b16_flatrope_aarl_e15_s18750.pt` | Alpamayo-R1 (10B) | DFlash L4, bloque 16, FlatRoPE + AARL | test-on 5,03 / test-off 5,38 (SFT época 15: on 5,06 / off 5,31) |
| `alpamayo_r15/dflash_L4_b16_flatrope_aarl_e8_s8250_offshelf.pt` | Alpamayo-R1.5 (10B) | DFlash L4, bloque 16, FlatRoPE + AARL | test-off 6,66 (SFT época 8: on 5,80 / off 6,62) |
| `alpamayo2_edge/dflash_L2_b16_flatrope_sft_e11.pt` | Alpamayo-2 Edge (2B) | DFlash L2, bloque 16, FlatRoPE | test 5,64 / test-off 6,00 (clips de razonamiento) |
| `autovla/dflash_L3_b8_flatrope_aarl_s2500.pt` | AutoVLA | DFlash L3, bloque 8, FlatRoPE + AARL | test-off 2,74 (SFT: on 3,07 / off 2,73) |
| `orion/dflash_L4_b16_flatrope_aarl_final.pt` | ORION | DFlash L4, bloque 16, FlatRoPE + AARL | test-on 6,31 / test-off 4,04 |

La tabla 1 del paper asociado reporta medias sobre tres semillas de entrenamiento; los valores anteriores son los medidos para cada fichero liberado. No se publican resultados de MMLU, HumanEval, GSM8K ni benchmarks estándar de LLM en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; depende del modelo objetivo (10B para Alpamayo-R1/R1.5, 2B para Alpamayo-2 Edge, tamaño de AutoVLA y ORION no disponible) más el borrador, que es de 2 a 4 capas.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño de los objetivos de 10B se requiere al menos una GPU con VRAM suficiente para el modelo objetivo y el borrador.
- Cabe en GPU de consumo: no disponible; para el objetivo de 2B (Alpamayo-2 Edge) es plausible en GPUs de consumo, pero no se confirma en la documentación.
- Opciones de despliegue: carga mediante código PyTorch con `load_draft_checkpoint`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles; solo se reportan tokens aceptados por paso como proxy de la aceleración.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `spec-vla-drafts` (este repo) | Borradores de decodificación especulativa (DFlash/EAGLE-3) | No disponible (2-4 capas) | No disponible | `other` (licencia de cada modelo objetivo) | Hugging Face, 5 checkpoints |
| EAGLE-3 (implementaciones públicas) | Borrador de decodificación especulativa | No disponible | No disponible | Varía según implementación | Repositorios públicos |
| DFlash (block-diffusion) | Borrador de decodificación especulativa | No disponible | No disponible | Varía | No disponible |
| Alpamayo-R1 / R1.5 / 2 Edge | Modelos objetivo VLA | 10B / 10B / 2B | No disponible | No disponible | Fuentes originales de NVIDIA |

No se dispone de datos comparativos de rendimiento entre estos borradores y alternativas genéricas de decodificación especulativa en la información proporcionada.

## Limitaciones y advertencias

- Los modelos objetivo no están incluidos en el repositorio; es necesario descargarlos de sus fuentes originales.
- La licencia remite a la de cada modelo objetivo (`see-licence-of-each-target-model`), por lo que las restricciones de uso comercial dependen del modelo objetivo correspondiente y deben revisarse caso por caso.
- Cada checkpoint está entrenado para un único modelo objetivo; no son intercambiables entre objetivos.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de contexto o idioma en la información disponible.
- No se publican recetas de entrenamiento, código ni paper enlazado en la información disponible (el README indica que el enlace al repositorio de código y la cita están pendientes de añadir).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- Los ficheros se distribuyen en PyTorch `.pt`, no en formatos estándar de despliegue como GGUF o safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/anhdungdinh/spec-vla-drafts
- Repositorio de código, recetas de entrenamiento y scripts de evaluación: enlace pendiente de añadir según el README
- Paper y cita: pendientes de añadir según el README
- Modelos objetivo (Alpamayo-R1, Alpamayo-R1.5, Alpamayo-2 Edge, AutoVLA, ORION): descargar desde sus fuentes originales; enlaces no disponibles en la información proporcionada
