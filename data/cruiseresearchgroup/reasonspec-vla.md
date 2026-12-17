# CRUISEResearchGroup/ReasonSpec-VLA

## Resumen

ReasonSpec-VLA es un conjunto de checkpoints de modelos borrador (*draft models*) diseñados para acelerar la decodificacion especulativa de modelos vision-language-action (VLA) orientados a conduccion autonoma. Lo desarrolla CRUISEResearchGroup (UNSW Sydney, en colaboracion con la Air Force Research Laboratory) y se publica junto al articulo arXiv:2606.31160, "VLAs Acceleration with Reasoning-Aware Speculative Decoding". El problema que resuelve es el coste computacional de la cadena de razonamiento (*chain-of-causation*) en VLAs de conduccion: mediante verificacion voraz, los borradores aceleran la generacion sin alterar las salidas del modelo objetivo (texto identico al de la decodificacion autorregresiva).

El repositorio no contiene modelos completos, sino borradores DFlash (block-diffusion) y EAGLE-3 que acompanan a cinco modelos objetivo: NVIDIA Alpamayo-R1 (10B), Alpamayo-R1.5 (10B), Alpamayo-2 Edge (2B, backbone Cosmos3-Edge), AutoVLA y ORION. Los pesos se organizan como `<target>/<draft>.pt` y suman 9,4 GB en total. Es relevante porque publica checkpoints entrenados para varios objetivos heterogeneos con metricas de tokens aceptados por paso, una medida directa del factor de aceleracion que puede esperarse en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borradores DFlash (block-diffusion, L2/L3/L4, block 8/16) y EAGLE-3; FlatRoPE y AARL en la mayoria de variantes |
| Parametros totales | No disponible (son borradores ligeros; el tamano exacto no se publica en la model card) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | other (`see-licence-of-each-target-model`) |
| Formato de pesos | `.pt` (PyTorch `state_dict`), un checkpoint por modelo objetivo |

## Arquitectura y entrenamiento

Los checkpoints son modelos borrador para decodificacion especulativa. La variante principal es DFlash, un esquema de *block diffusion* que propone bloques de tokens de forma paralela (block size 8 o 16) y con un numero reducido de capas de borrador (L2, L3 o L4 segun el objetivo). Varias configuraciones incorporan FlatRoPE (una variante de RoPE para el borrador) y AARL, un mecanismo de razonamiento que la model card envuelve bajo la misma clave `state_dict`. Tambien se menciona EAGLE-3 como familia de borradores soportada.

El entrenamiento se realiza por modelo objetivo (SFT con epocas y pasos concretos: por ejemplo, epoca 15 y paso 18750 para Alpamayo-R1, epoca 8 y paso 8250 para Alpamayo-R1.5, paso 2500 para AutoVLA). La verificacion es voraz, de modo que la salida generada es identica a la decodificacion autorregresiva del modelo objetivo; el borrador solo reduce el numero de pasos necesarios. La model card reporta tokens aceptados por paso en conjuntos held-out, con variantes "on" y "off" (probablemente con y sin el componente de razonamiento activado) y valores especificos por checkpoint liberado.

## Capacidades

- Aceleracion de decodificacion especulativa para VLAs de conduccion autonoma, con verificacion voraz que preserva exactamente la salida del modelo objetivo.
- Propuesta de bloques de tokens en paralelo (DFlash block-diffusion) con tamanos de bloque de 8 y 16.
- Compatibilidad con cinco objetivos: Alpamayo-R1 (10B), Alpamayo-R1.5 (10B), Alpamayo-2 Edge (2B, Cosmos3-Edge), AutoVLA y ORION.
- Soporte de razonamiento (*chain-of-causation*) acelerado, con metricas separadas para modos on/off.
- Integracion mediante cargadores (`load_draft_checkpoint` en `dflash_draft.py` y `dflash_draft_cosmos3.py`) que descargan los ficheros automaticamente si faltan en local.
- No es un modelo generativo autonomo: no genera texto por si mismo, requiere el modelo objetivo correspondiente.

## Casos de uso

- Despliegue en vehiculo de Alpamayo-R1 o R1.5: usar el borrador DFlash L4 (block 16) para reducir la latencia de la cadena de razonamiento en el bucle de planificacion, manteniendo la salida identica al modelo autorregresivo (5,03-5,38 tokens aceptados por paso en held-out).
- Sistemas embebidos con Alpamayo-2 Edge (2B): el borrador L2 con block 16 (5,64-6,00 tokens aceptados por paso) encaja en plataformas con presupuesto de computo reducido donde el modelo objetivo ya es pequeno.
- Evaluacion comparativa de estrategias de decodificacion especulativa: el repositorio incluye recetas de entrenamiento y scripts de evaluacion para reproducir los numeros de tokens aceptados por paso en los cinco objetivos.
- Integracion en pipelines de investigacion sobre VLA: los cargadores del repositorio GitHub descargan los checkpoints automaticamente, lo que facilita experimentar con distintos objetivos sin gestionar rutas manualmente.
- Aceleracion de AutoVLA en entornos de simulacion: el borrador L3 (block 8) reporta 2,74 tokens aceptados por paso en modo off, util cuando el margen de latencia es ajustado y el block size debe ser menor.
- Aceleracion de ORION con modo de razonamiento activado: el borrador L4 (block 16) alcanza 6,31 tokens aceptados por paso en modo on, adecuado para escenarios donde prima la calidad del razonamiento y se quiere amortizar el coste adicional.
- Auditoria de seguridad en conduccion autonoma: al garantizar salidas identicas al modelo autorregresivo, los borradores pueden introducirse en pipelines ya validados sin revalidar el comportamiento del modelo objetivo.

## Benchmarks y rendimiento

La model card no incluye benchmarks clasicos (MMLU, HumanEval, GSM8K, etc.); reporta tokens aceptados por paso en conjuntos held-out para cada checkpoint liberado.

| Fichero | Objetivo | Borrador | Tokens aceptados / paso (held-out) |
|---|---|---|---|
| `alpamayo_r1/dflash_L4_b16_flatrope_aarl_e15_s18750.pt` | Alpamayo-R1 (10B) | DFlash L4, block 16, FlatRoPE + AARL | test-on 5,03 / test-off 5,38 (SFT epoca 15: on 5,06 / off 5,31) |
| `alpamayo_r15/dflash_L4_b16_flatrope_aarl_e8_s8250_offshelf.pt` | Alpamayo-R1.5 (10B) | DFlash L4, block 16, FlatRoPE + AARL | test-off 6,66 (SFT epoca 8: on 5,80 / off 6,62) |
| `alpamayo2_edge/dflash_L2_b16_flatrope_sft_e11.pt` | Alpamayo-2 Edge (2B) | DFlash L2, block 16, FlatRoPE | test 5,64 / test-off 6,00 (clips de razonamiento) |
| `autovla/dflash_L3_b8_flatrope_aarl_s2500.pt` | AutoVLA | DFlash L3, block 8, FlatRoPE + AARL | test-off 2,74 (SFT: on 3,07 / off 2,73) |
| `orion/dflash_L4_b16_flatrope_aarl_final.pt` | ORION | DFlash L4, block 16, FlatRoPE + AARL | test-on 6,31 / test-off 4,04 |

La Tabla 1 del articulo reporta medias sobre tres semillas de entrenamiento; los valores anteriores corresponden a cada fichero liberado. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Los borradores son ligeros (L2-L4 capas) frente a objetivos de 2B-10B, pero el coste dominante es el del modelo objetivo, que debe cargarse por separado.
- GPU recomendadas: no disponible de forma explicita. Por el tamano de los objetivos (hasta 10B) y el uso de PyTorch, son razonables GPU de datacenter (A100, H100) o consumer de gama alta (RTX 4090) para los objetivos de 10B en precision reducida; no se especifica soporte oficial.
- Cabe en consumer GPU: no confirmado; depende del modelo objetivo y de la precision de carga.
- Opciones de despliegue: los cargadores del repositorio GitHub (`alpamayo/src/alpamayo_r1/models/dflash_draft.py` y `dflash_draft_cosmos3.py`) cargan los `.pt` directamente en PyTorch. No se menciona integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en terminos absolutos; la aceleracion se expresa como tokens aceptados por paso (2,74-6,66 segun objetivo y checkpoint).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ReasonSpec-VLA (DFlash/EAGLE-3) | Borrador de decodificacion especulativa para VLAs de conduccion | No disponible (ligero, L2-L4 capas) | No disponible | 2,74-6,66 tokens aceptados / paso en 5 objetivos | other (segun modelo objetivo) | Hugging Face + GitHub |
| EAGLE-3 | Borrador de decodificacion especulativa generico para LLM | No disponible | No disponible | No disponible en esta informacion | No disponible | Repositorios academicos |
| DFlash (block-diffusion) | Borrador de decodificacion especulativa | No disponible | No disponible | No disponible en esta informacion | No disponible | Referenciado como base |

No se dispone de comparativas numericas con alternativas en la informacion proporcionada. La unica referencia cuantitativa es la propia tabla de tokens aceptados por paso del repositorio, que no se compara contra otros borradores en la model card.

## Limitaciones y advertencias

- Solo son borradores: los modelos objetivo (Alpamayo-R1, R1.5, Alpamayo-2 Edge, AutoVLA, ORION) no estan incluidos y deben descargarse de sus fuentes originales.
- Licencia `other` con nombre `see-licence-of-each-target-model`: los terminos de uso dependen de la licencia de cada modelo objetivo, lo que condiciona el uso comercial y la redistribucion. No se detallan restricciones concretas.
- Las metricas de tokens aceptados por paso varian notablemente entre objetivos (de 2,74 en AutoVLA a 6,66 en Alpamayo-R1.5), por lo que el factor de aceleracion real depende del objetivo y del modo (on/off).
- No hay informacion sobre sesgos, riesgo de alucinacion ni comportamiento multilingue; al heredar la salida del modelo objetivo, estos riesgos son los del objetivo, no los del borrador.
- No se especifican requisitos de hardware, cuantizaciones soportadas ni integracion con servidores de inferencia estandar (vLLM, TGI, llama.cpp), lo que limita el despliegue fuera de los cargadores propios.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto de investigacion reciente (creado el 2026-12-14) sin validacion comunitaria.
- La fecha del articulo (arXiv:2606.31160) y del repositorio corresponde a 2026; verificar la disponibilidad y vigencia de los enlaces antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/CRUISEResearchGroup/ReasonSpec-VLA
- Articulo: https://arxiv.org/abs/2606.31160
- Codigo, recetas de entrenamiento y evaluacion: https://github.com/cruiseresearchgroup/spec_reasoning_auto_driving
- Checkpoint Alpamayo-R1: https://huggingface.co/CRUISEResearchGroup/ReasonSpec-VLA/blob/main/alpamayo_r1/dflash_L4_b16_flatrope_aarl_e15_s18750.pt
- Checkpoint Alpamayo-R1.5: https://huggingface.co/CRUISEResearchGroup/ReasonSpec-VLA/blob/main/alpamayo_r15/dflash_L4_b16_flatrope_aarl_e8_s8250_offshelf.pt
- Checkpoint Alpamayo-2 Edge: https://huggingface.co/CRUISEResearchGroup/ReasonSpec-VLA/blob/main/alpamayo2_edge/dflash_L2_b16_flatrope_sft_e11.pt
- Checkpoint AutoVLA: https://huggingface.co/CRUISEResearchGroup/ReasonSpec-VLA/blob/main/autovla/dflash_L3_b8_flatrope_aarl_s2500.pt
- Checkpoint ORION: https://huggingface.co/CRUISEResearchGroup/ReasonSpec-VLA/blob/main/orion/dflash_L4_b16_flatrope_aarl_final.pt
