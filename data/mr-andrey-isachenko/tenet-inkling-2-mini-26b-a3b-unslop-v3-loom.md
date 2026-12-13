# mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Unslop-v3-loom

## Resumen

Tenet-Inkling-2-Mini-26B-A3B-Unslop-v3-loom es un paquete de despliegue en formato AMD Loom (`hrx-loom`) derivado de `thinkingmachines/Inkling-2-Mini`, un modelo Mixture-of-Experts (MoE) de 26B parametros totales con aproximadamente 3B activos por token (designacion A3B). Lo publica el desarrollador independiente mr-andrey-isachenko dentro de su linea "Tenet v3", que aplica una cirugia de pesos sobre el checkpoint base para eliminar comportamientos residuales no deseados ("unslop") y lo empaqueta para ejecutarse en sistemas AMD Ryzen AI Max+ 395 con memoria unificada de 128 GB, conocidos como "Strix Halo" (objetivo `gfx1151`).

El paquete no es un modelo nuevo entrenado desde cero, sino un artefacto de inferencia: incluye programas de kernel `.loom` y un manifiesto `model.json` con bloqueo SHA-256, y su proposito es permitir ejecutar el modelo derivado `Tenet-26B-A3B-Inkling2-Unslop-v3` (distribuido en GGUF) sobre hardware AMD sin GPU discreta. La relevancia actual radica en que aborda uno de los cuellos de botella practicos del ecosistema open source: llevar un MoE de 26B a un equipo de sobremesa con memoria unificada, manteniendo paridad de layout binario con los GGUF de referencia y decodificacion especulativa.

El modelo declara soporte para ingles, chino y ruso, licencia MIT y una arquitectura MoE con decodificacion especulativa mediante un drafter MTP acoplado ("H22"). No se han publicado en la informacion disponible datos de contexto maximo, numero de tokens de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, derivada de `thinkingmachines/Inkling-2-Mini`; empaquetada como kernels AMD Loom (`hrx-loom`) |
| Parametros totales | 26B (segun nomenclatura del modelo) |
| Parametros activos | ~3B por token (designacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el paquete referencia la distribucion GGUF `Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-GGUF`); niveles concretos no disponibles |
| Idiomas soportados | en, zh, ru |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) y paquete AMD Loom (`.loom` + `model.json` con manifiesto SHA-256) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con capas Mixture-of-Experts, segun la designacion 26B-A3B (26.000 millones de parametros totales, aproximadamente 3.000 millones activos por token). El paquete anade dos componentes propios de la linea Tenet v3: por un lado, una cirugia de pesos denominada `H21` "Strata Tier-Aware MoE Lancet", que segun la model card congela 144 claves de loop/router con deriva 0.0; por otro, `H22` "Coupled MTP/Looped Drafter Sync", que sincroniza un drafter de decodificacion especulativa basado en Multi-Token Prediction con el modelo principal. El resultado es un MoE con bucle K=3 y decodificacion especulativa integrada.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO. Los datasets citados en la model card (`Tenet-Contrast-TriAnchor`, `Tenet-Unslop-Arena-Bench`, `Tenet-Incident-SQL-RLVR`) corresponden al proceso de cirugia y evaluacion de Tenet Lab, no necesariamente al preentrenamiento del modelo base. La innovacion tecnica destacable es la verificacion de paridad de layout binario: cada tensor GGUF y su `ggml_type` se comprueba contra `loom-fun/unsloth-Inkling-2-Mini-loom` con 0 diferencias, lo que garantiza compatibilidad con el ecosistema de inferencia existente.

## Capacidades

- Generacion de texto y razonamiento general en ingles, chino y ruso.
- Modo de razonamiento con etiquetas think (el CLI de Tenet se describe como "think-safe", es decir, preserva el comportamiento de dichas etiquetas durante la cirugia).
- Decodificacion especulativa integrada mediante drafter MTP acoplado, orientada a reducir latencia en hardware AMD.
- Inferencia sobre memoria unificada de 128 GB en APU AMD Ryzen AI Max+ 395 (`gfx1151`), sin GPU discreta.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue local en estaciones de trabajo AMD Strix Halo: el paquete esta disenado especificamente para ejecutarse con `loom-serve` sobre un Ryzen AI Max+ 395 con 128 GB de memoria unificada, lo que permite tener un MoE de 26B en un equipo de sobremesa sin GPU dedicada.
- Asistencia de codigo y generacion de SQL en local: la existencia del dataset `Tenet-Incident-SQL-RLVR` sugiere un enfoque en tareas de generacion y correccion de SQL; el modelo puede usarse como asistente de consultas en entornos con requisitos de privacidad donde no se permite enviar datos a la nube.
- Procesamiento multilingue ingles-chino-ruso: util para equipos que gestionan documentacion o atencion al cliente en esos tres idiomas con un unico modelo desplegado en infraestructura propia.
- Prototipado e investigacion en MoE: al incluir kernels y manifiesto reproducible, sirve para estudiar el efecto de la cirugia de pesos y de la decodificacion especulativa sobre un MoE real, comparando con el checkpoint base.
- Evaluacion de pipelines de cuantizacion GGUF: el paquete verifica paridad de layout binario, por lo que es un banco de pruebas para validar exportaciones GGUF y recetas de cuantizacion (`cka_quant_recipe.json`).
- Despliegue en entornos aislados (air-gapped): la distribucion como paquete con manifiesto SHA-256 permite instalar y verificar integridad sin conexion, adecuado para laboratorios con restricciones de red.
- Servicio de chat sobre API local: `loom-serve` expone el modelo como endpoint de chat, lo que facilita integrarlo en aplicaciones internas sin depender de proveedores externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el paquete esta pensado para 128 GB de memoria unificada (Ryzen AI Max+ 395, "Strix Halo", `gfx1151`). No se especifica el consumo real en otros niveles de cuantizacion.
- GPU recomendadas: APU AMD Ryzen AI Max+ 395 con 128 GB de memoria unificada. No se documenta soporte para A100, H100 ni RTX 4090.
- GPU de consumo: el modelo esta orientado a memoria unificada, no a GPU discreta; el autor distribuye variantes "Compact/Edge" separadas de menos de 10 GiB para GPUs de 4-16 GB, pero no corresponden a este paquete.
- Despliegue: `hrx-loom==0.3.0` con `loom-fetch` y `loom-serve`; el ecosistema general admite llama.cpp y GGUF, pero la informacion disponible no detalla compatibilidad con vLLM, Ollama o TGI para este paquete concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Tenet-Inkling-2-Mini-26B-A3B-Unslop-v3-loom | 26B totales, ~3B activos | no disponible | MIT | GGUF + AMD Loom | Paquete especifico para Strix Halo con decodificacion especulativa |
| `thinkingmachines/Inkling-2-Mini` (base) | 26B totales, ~3B activos | no disponible | no disponible en esta ficha | no disponible | Checkpoint original sin cirugia Tenet |
| `loom-fun/unsloth-Inkling-2-Mini-loom` | 26B totales, ~3B activos | no disponible | MIT (kernels adaptados) | AMD Loom | Referencia de paridad binaria; sin cirugia Unslop |

No se dispone de datos de rendimiento comparado (benchmarks) entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La model card tiene un marcado caracter promocional (enlaces a packs de pago, creditos y servicios B2B); conviene tratar las afirmaciones de calidad con cautela hasta verificar de forma independiente.
- No hay benchmarks publicados que respalden mejoras de rendimiento frente al modelo base.
- La cirugia "unslop" modifica pesos del checkpoint original; puede alterar comportamientos no documentados y no existe una evaluacion exhaustiva publicada de sus efectos.
- El soporte de idiomas declarado es limitado (en, zh, ru); el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, comun a todos los modelos de este tamano.
- La licencia MIT del paquete se aplica a los kernels adaptados y al artefacto; la licencia del modelo base debe verificarse por separado antes de uso comercial.
- El despliegue esta fuertemente acoplado a hardware AMD Strix Halo y a la version `hrx-loom==0.3.0`; no se documenta soporte para otras plataformas.
- El repositorio tiene 0.0 GB y 278 descargas, lo que sugiere que los pesos reales se obtienen mediante `loom-fetch` desde artefactos referenciados, no incluidos directamente.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Unslop-v3-loom
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo derivado GGUF: https://huggingface.co/mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-GGUF
- Modelo derivado (pesos): https://huggingface.co/mr-andrey-isachenko/Tenet-26B-A3B-Inkling2-Unslop-v3
- Referencia de kernels Loom: https://huggingface.co/loom-fun/unsloth-Inkling-2-Mini-loom
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- PyPI: https://pypi.org/project/tenet-lab/
- Web del proyecto: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- AMD Loom: https://loom-fun.dev
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Coleccion HF Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
