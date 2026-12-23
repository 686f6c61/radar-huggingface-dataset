# karwin7664/BX-Muse-Glimmer-1.5-30B-Uncensored-Win12G-NVFP4-VTQ

## Resumen

BX-Muse-Glimmer-1.5-30B-Uncensored-Win12G-NVFP4-VTQ es un paquete GGUF cuantizado de un modelo denso de 30B derivado de OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, una variante "abliterated" (sin mecanismos de rechazo) construida sobre la version oficial QAT NVFP4 de Meta. Lo publica el usuario karwin7664 y esta especificamente optimizado para ejecutarse integramente en VRAM en tarjetas consumer Blackwell de 12 GB (RTX 5070) bajo Windows WDDM, usando el runtime BlackwellXceed-Dense (bxd).

La propuesta tecnica es un empaquetado hibrido NVFP4 + VTQ (cuantizacion de precision variable) con dos variantes de 12 GB y un drafter DFlash-2 de 5 capas para decodificacion especulativa. El modelo base es denso (no MoE), con 52 capas de atencion y FFN, y el repo ocupa 22,8 GB en total aunque cada GGUF individual pesa entre 1,24 y 10,44 GiB.

Es relevante porque demuestra que un modelo de 30B sin censura puede caber en 12 GB de VRAM con contexto de hasta 64K (Windows) o 128K-256K (Linux), algo poco habitual en esta categoria de tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 52 capas (atencion + FFN), con drafter DFlash-2 de 5 capas |
| Parametros totales | 2.772.159.744 segun metadatos del Hub (el nombre del modelo indica 30B; discrepancia no resuelta en la informacion disponible) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | Hasta 64K en Windows WDDM y hasta 128K-256K en Linux 12 GB segun variante |
| Tipos de cuantizacion | NVFP4 (embeddings), VTQ_T3, VTQ_T3P5, VTQ_T2P5; precision efectiva 2,94-3,22 bpw |
| Idiomas soportados | Ingles, coreano, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 52 capas con atencion y FFN en todas ellas, mas un drafter DFlash-2 de 5 capas con atencion de ventana deslizante (all-SWA) para decodificacion especulativa. El backbone original es la version QAT NVFP4 de Meta (meta-models/Muse-Glimmer-1.5-30B-NVFP4), sobre la que se aplico una ablacion de direccion de rechazo ("abliterated") en OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored.

Segun la model card, la ablacion reduce las tasas de rechazo de 99/100 a 5/100 en niveles bajo y xhigh, manteniendo MMLU en 87,7% y con una divergencia KL de 0,017 en prompts benignos. La cuantizacion posterior (NVFP4 + VTQ) se verifico midiendo el residuo en la direccion de rechazo: 14,66% en o_proj y 14,13%-14,86% en down_proj para la variante win12g (SQNR medio 16,18 dB), valores compatibles con el ruido isotropico esperado. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en ingles, coreano y multilingue.
- Razonamiento y generacion de codigo (el ejemplo de la model card es una busqueda binaria en Python).
- Modo sin censura ("abliterated"): respuestas sin rechazos en niveles bajo y xhigh segun la verificacion del autor.
- Decodificacion especulativa mediante el drafter DFlash-2 incluido (5 capas, B=16).
- Soporte de contexto largo: 64K en Windows WDDM, hasta 128K-256K en Linux 12 GB segun variante.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision ni audio.

## Casos de uso

- Inferencia local en RTX 5070 12 GB bajo Windows: el paquete win12g ocupa 9,73 GiB de VRAM y permite ejecutar el modelo 100% en GPU sin spill a CPU/PCIe, algo critico en WDDM.
- Generacion de codigo asistida en estacion de trabajo: con 32K de contexto INT8 KV en Windows o 64K-128K en Linux, el modelo puede mantener conversaciones largas sobre un repositorio y generar funciones completas.
- Investigacion sobre alineacion y censura: la ablacion verificada (99/100 a 5/100 rechazos, KL 0,017) lo convierte en una referencia para estudiar el efecto de la ablacion de direccion de rechazo sobre modelos QAT NVFP4.
- Despliegue con contexto largo en Linux 12 GB: la variante win12g_dflash soporta hasta 256K de contexto en Pure AR, adecuada para analisis de documentos extensos.
- Prototipado de decodificacion especulativa: el drafter DFlash-2 de 5 capas con KV fijo de 50,8 MiB permite medir el impacto de la especulacion en latencia sobre hardware Blackwell consumer.
- Evaluacion de cuantizacion VTQ: las metricas SQNR (16,18 dB y 15,24 dB) y el residuo en la direccion de rechazo sirven como caso de estudio de perdida de calidad en cuantizacion de baja precision.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| MMLU | 87,7% (antes y despues de la ablacion) | Segun la model card del modelo base |
| Tasa de rechazo | 99/100 a 5/100 | Niveles low y xhigh |
| KL en prompts benignos | 0,017 | Tras la ablacion |
| SQNR medio (win12g) | 16,18 dB | Tras cuantizacion VTQ |
| SQNR medio (win12g_dflash) | 15,24 dB | Tras cuantizacion VTQ |
| Residuo direccion de rechazo (win12g) | 14,66% o_proj / 14,13%-14,86% down_proj | Frente a suelo de ruido 15,5% |
| Residuo direccion de rechazo (win12g_dflash) | 14,66% o_proj / 14,86% global down_proj / 20,48% local down_proj | Frente a suelo 22,9% en VTQ_T2P5 |

No se han publicado resultados de benchmarks estandar (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 9,73 GiB para win12g (Pure AR) y 10,57 GiB totales para win12g_dflash + drafter a 4K de contexto.
- GPU recomendadas: RTX 5070 12 GB (objetivo principal, sm_120a Blackwell); existe una variante Win16G para tarjetas de 16 GB.
- Cabe en GPU consumer: si, especificamente en RTX 5070 12 GB bajo Windows WDDM; en Linux 12 GB el margen es mayor (hasta 256K de contexto en Pure AR).
- Opciones de despliegue: runtime BlackwellXceed-Dense (bxd) del autor; el formato es GGUF, por lo que en teoria es compatible con llama.cpp/Ollama, aunque las recetas VTQ/NVFP4 estan pensadas para bxd.
- Latencia y throughput: no disponibles en la informacion proporcionada; la decodificacion especulativa con DFlash-2 busca reducir latencia pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| BX-Muse-Glimmer-1.5-30B-Uncensored-Win12G-NVFP4-VTQ | 30B (nombre) / 2,77B (metadatos) | 64K-256K segun variante | Apache-2.0 | Optimizado para RTX 5070 12 GB, GGUF NVFP4+VTQ |
| BX-Muse-Glimmer-1.5-30B-Uncensored-Win16G-NVFP4-VTQ | 30B | no disponible | Apache-2.0 | Variante del mismo autor para tarjetas de 16 GB |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B | no disponible | Apache-2.0 | Modelo base sin cuantizar para 12 GB |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 30B | no disponible | Apache-2.0 | Version oficial QAT NVFP4 de Meta, con censura |

## Limitaciones y advertencias

- Modelo "abliterated": la eliminacion de la direccion de rechazo implica que puede generar contenido sensible o inapropiado sin filtros; requiere politicas de uso propias en produccion.
- Discrepancia de parametros: los metadatos del Hub indican 2.772.159.744 parametros frente a los 30B del nombre; conviene verificar antes de planificar recursos.
- Cuantizacion agresiva: 2,94-3,22 bpw con SQNR de 15-16 dB implica perdida de calidad medible frente al modelo original.
- Dependencia de runtime especifico: las recetas NVFP4/VTQ y el drafter DFlash-2 estan disenadas para BlackwellXceed-Dense y GPU Blackwell (sm_120a); el soporte en otros runtimes no esta documentado.
- Contexto efectivo limitado en Windows WDDM (64K) frente a Linux (128K-256K).
- Idiomas: solo ingles, coreano y multilingue generico; el rendimiento en espanol no esta documentado.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Existe un USAGE_POLICY.md adicional al LICENSE Apache-2.0 que conviene revisar antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/BX-Muse-Glimmer-1.5-30B-Uncensored-Win12G-NVFP4-VTQ
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Base NVFP4 sin censura: https://huggingface.co/melkorvp/Muse-Glimmer-1.5-30B-Uncensored-NVFP4
- Base NVFP4 oficial: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Variante 16 GB: https://huggingface.co/karwin7664/BX-Muse-Glimmer-1.5-30B-Uncensored-Win16G-NVFP4-VTQ
- Runtime BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- README en coreano: https://huggingface.co/karwin7664/BX-Muse-Glimmer-1.5-30B-Uncensored-Win12G-NVFP4-VTQ/blob/main/README.ko.md
