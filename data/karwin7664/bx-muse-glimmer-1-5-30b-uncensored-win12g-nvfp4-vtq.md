# karwin7664/BX-Muse-Glimmer-1.5-30B-Uncensored-Win12G-NVFP4-VTQ

## Resumen

BX-Muse-Glimmer-1.5-30B-Uncensored-Win12G-NVFP4-VTQ es un paquete de cuantizaciones GGUF del modelo denso de 30.000 millones de parametros Muse-Glimmer 1.5 30B, en su variante sin censura (abliterated) y optimizado para ejecutarse integramente en la VRAM de una GPU consumer Blackwell de 12 GB (RTX 5070) bajo Windows con el modelo de driver WDDM. Lo publica el usuario karwin7664 y se apoya en el trabajo previo de OpenUncensored, melkorvp y meta-models.

El modelo resuelve un problema muy concreto: ejecutar un modelo de 30B denso sin desbordar a RAM del sistema ni a PCIe en tarjetas de 12 GB, algo historicamente inviable con cuantizaciones convencionales. Para lograrlo combina cuantizacion NVFP4 en embeddings, cuantizacion VTQ (una familia de cuantizacion vectorial de bajo bit) en atencion y FFN, y decodificacion especulativa con un drafter DFlash-2 comprimido de 5 capas. El resultado son tres ficheros GGUF que ocupan entre 1,24 y 10,44 GiB en disco y caben en 9,73 a 10,53 GiB de VRAM.

Es relevante porque demuestra que es posible mantener un modelo de 30B en tarjetas de gama media actuales con recetas de cuantizacion agresivas pero verificadas en espacio de pesos, y porque el autor publica metricas de SQNR y de residuo en la direccion de rechazo para respaldar que la ablacion (eliminacion de la censura) sobrevive a la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (52 capas; atencion y FFN global/local segun variante) |
| Parametros totales | 2.772.159.744 (metadatos del Hub; el nombre del modelo indica 30B, discrepancia no resuelta en la informacion disponible) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | Hasta 32K en Windows WDDM y 128K en Linux con la variante `win12g` pura AR; hasta 160K en Windows y 256K en Linux con `win12g_dflash` pura AR; 4K en Windows y 20K en Linux con `win12g_dflash` + drafter DFlash-2 |
| Tipos de cuantizacion | NVFP4 (embeddings), VTQ_T3 (atencion y FFN), VTQ_T3P5 (cabeza de salida), VTQ_T2P5 (FFN local en la variante dflash); 3,22 y 2,94 bits efectivos por peso |
| Idiomas soportados | Ingles (en), coreano (ko) y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con el runtime BlackwellXceed-Dense, `bxd`) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de 52 capas con atencion y capas FFN, en una configuracion que distingue FFN global y local en la variante dflash. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; esos datos no estan disponibles. Lo que si se documenta es el proceso de ablacion: el modelo base `OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored` aplica una ablacion sobre el NVFP4 QAT oficial de Meta para reducir rechazos de 99/100 a 5/100 en los niveles `low` y `xhigh`, manteniendo MMLU en 87,7% y con una divergencia KL de 0,017 en respuestas inofensivas.

La innovacion tecnica principal esta en la cadena de cuantizacion. Sobre el modelo abliterado en NVFP4 se aplica una conversion a GGUF con cuantizacion VTQ por bloques (T3, T3P5 y T2P5 segun la parte del modelo) y embeddings en NVFP4. El autor verifica en espacio de pesos que el residuo en la direccion de rechazo se mantiene en niveles comparables al ruido isotropico de Hadamard, con SQNR medio de 16,18 dB en `win12g` y 15,24 dB en `win12g_dflash`. Ademas, la variante dflash incorpora decodificacion especulativa con un drafter DFlash-2 de 5 capas y bloque B=16 comprimido a VTQ_T3.

## Capacidades

- Generacion de texto en ingles, coreano y otros idiomas (etiqueta multilingue).
- Razonamiento y respuesta a instrucciones en modo sin censura (abliterated), con rechazos reducidos de forma deliberada.
- Generacion de codigo, con ejemplos en la model card para escribir una busqueda binaria en Python.
- Explicaciones tecnicas (por ejemplo, como funciona un hash map).
- Decodificacion especulativa mediante drafter DFlash-2 compatible al 100% con el runtime.
- Ejecucion integra en VRAM en GPUs Blackwell consumer de 12 GB bajo Windows WDDM.
- No se documentan capacidades de vision, audio, tool calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistente de programacion local en una RTX 5070 de 12 GB: el modelo cabe entero en VRAM con 4K de contexto usando la variante dflash mas el drafter, lo que permite autocompletado y generacion de codigo sin depender de la nube ni de RAM del sistema.
- Investigacion sobre seguridad y alineacion: la variante abliterated con rechazos reducidos de 99/100 a 5/100 sirve para estudiar comportamientos sin censura en entornos controlados, comparando con el modelo base.
- Evaluacion de tecnicas de cuantizacion extrema: los ficheros incluyen SQNR y residuos en la direccion de rechazo, utiles para validar si una cuantizacion de 3,22 bits efectivos preserva propiedades del modelo original.
- Despliegue en estaciones de trabajo con Windows y GPU de 12 GB: la receta `win12g` pura AR admite 32K de contexto en WDDM, adecuada para analisis de documentos largos en local.
- Prototipado de decodificacion especulativa: el drafter DFlash-2 de 1,24 GiB permite medir ganancias de throughput en un modelo de 30B denso en hardware consumer.
- Generacion de texto multilingue en ingles y coreano para aplicaciones locales con requisitos de privacidad, al no requerir conexion externa.
- Pruebas de inferencia en Linux con 12 GB: la misma receta escala a 128K o 256K de contexto segun la variante, util para experimentos de contexto largo.

## Benchmarks y rendimiento

Los unicos datos numericos publicados en la informacion disponible son los del proceso de ablacion y las metricas de cuantizacion, no benchmarks estandar de inferencia:

| Metrica | Valor |
|---|---|
| Rechazos antes/despues de ablacion | 99/100 a 5/100 (niveles `low` y `xhigh`) |
| MMLU antes/despues de ablacion | 87,7% a 87,7% |
| KL en respuestas inofensivas | 0,017 |
| SQNR medio `win12g` | 16,18 dB |
| SQNR medio `win12g_dflash` | 15,24 dB |
| Residuo direccion de rechazo `o_proj` (`win12g`) | 14,66% |
| Residuo direccion de rechazo `down_proj` (`win12g`) | 14,13%-14,86% |
| Residuo direccion de rechazo `down_proj` global (`win12g_dflash`) | 14,86% |
| Residuo direccion de rechazo `down_proj` local (`win12g_dflash`) | 20,48% |

No se han publicado resultados de benchmarks de generacion (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 9,73 GiB para `win12g` pura AR; 8,82 GiB para el objetivo `win12g_dflash`; aproximadamente 1,15 GiB adicionales para el drafter DFlash-2; total de 10,53 GiB con decodificacion especulativa a 4K de contexto.
- GPU recomendada: RTX 5070 de 12 GB (Blackwell, `sm_120a`), unica arquitectura validada en la model card.
- Cabe en GPU consumer: si, en tarjetas Blackwell de 12 GB; el autor remite a una variante Win16G para tarjetas de 16 GB.
- Opciones de despliegue: runtime BlackwellXceed-Dense (`bxd`), con comandos `bxd run` documentados; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se indica que la decodificacion especulativa con DFlash-2 reduce el coste por token al añadir un drafter de 5 capas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BX-Muse-Glimmer-1.5-30B-Uncensored-Win12G-NVFP4-VTQ | 30B (segun nombre; 2,77B en metadatos) | Hasta 32K-256K segun variante y SO | NVFP4 + VTQ T2P5/T3/T3P5 | Apache-2.0 | GGUF, runtime `bxd` |
| BX-Muse-Glimmer-1.5-30B-Uncensored-Win16G-NVFP4-VTQ | 30B | no disponible | NVFP4 + VTQ para 16 GB | Apache-2.0 | GGUF, runtime `bxd` |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B | no disponible | NVFP4 QAT | Apache-2.0 | Pesos originales |
| melkorvp/Muse-Glimmer-1.5-30B-Uncensored-NVFP4 | 30B | no disponible | NVFP4 | Apache-2.0 | Pesos NVFP4 |

Las alternativas listadas son versiones del mismo modelo base con distinto empaquetado o cuantizacion, no modelos de otros desarrolladores; no se dispone de comparativas con modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion deliberada de la censura implica que puede generar contenido sensible o inapropiado; requiere politicas de uso y filtros externos en produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; la cuantizacion a 3,22 bits efectivos puede degradar la fidelidad respecto al modelo original pese al SQNR de 16,18 dB.
- Contexto efectivo muy limitado en Windows con decodificacion especulativa: solo 4K con `win12g_dflash` + drafter, frente a 32K en la variante pura AR.
- Dependencia de un runtime especifico (BlackwellXceed-Dense, `bxd`) y de GPU Blackwell `sm_120a`; no hay soporte documentado para llama.cpp, vLLM u otros motores.
- Discrepancia entre el nombre del modelo (30B) y los parametros de los metadatos del Hub (2.772.159.744), no resuelta en la documentacion.
- Idiomas documentados limitados a ingles, coreano y etiqueta multilingue generica; no hay evaluacion por idioma.
- Licencia Apache-2.0 permite uso comercial, pero el autor incluye un `USAGE_POLICY.md` adicional cuyas condiciones no se detallan.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en produccion.
- Fecha de creacion y actualizacion en 2026; el ecosistema de cuantizaciones VTQ y DFlash-2 es reciente y poco contrastado.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/BX-Muse-Glimmer-1.5-30B-Uncensored-Win12G-NVFP4-VTQ
- Modelo base abliterated: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Version NVFP4 abliterated: https://huggingface.co/melkorvp/Muse-Glimmer-1.5-30B-Uncensored-NVFP4
- Version NVFP4 oficial: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Variante para 16 GB: https://huggingface.co/karwin7664/BX-Muse-Glimmer-1.5-30B-Uncensored-Win16G-NVFP4-VTQ
- Repositorio del runtime BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
