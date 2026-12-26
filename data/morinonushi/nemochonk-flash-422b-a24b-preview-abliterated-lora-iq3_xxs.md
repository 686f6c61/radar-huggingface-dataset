# MorinoNushi/NemoChonk-Flash-422B-A24B-Preview-abliterated-LoRA-IQ3_XXS

## Resumen

Este repositorio no contiene un modelo completo, sino un adaptador LoRA en formato GGUF de rango 1 (aproximadamente 1,29 MiB) que reproduce, en tiempo de ejecucion con llama.cpp, la edicion de "abliteration" publicada por mrfakename sobre el checkpoint Mistral `mistralai/NemoChonk-Flash-422B-A24B-Preview`. La edicion elimina la direccion de rechazo de un conjunto acotado de pesos del modelo, de modo que el comportamiento de censura desaparece sin reentrenar ni modificar los ficheros del modelo base.

El trabajo original (calculo de la direccion de rechazo mediante SVD, busqueda de fuerza por bloque y checkpoint ablacionado) pertenece a mrfakename y se genero con la herramienta Lucid. La contribucion de MorinoNushi es exclusivamente la conversion de ese parche, expresado como `W' = W - s·QQᵀW`, a factores LoRA que llama.cpp aplica en tiempo de ejecucion sobre la cuantizacion concreta IQ3_XXS del NemoChonk Flash de 422B parametros totales y 24B activos (MoE).

Es relevante para desarrolladores e investigadores que quieran aplicar una edicion de alineacion sobre un GGUF cuantizado sin necesidad de recomputar o redistribuir una copia completa de los pesos, y como ejemplo practico de como traducir una edicion de pesos mineralizada en un NPZ a un adaptador LoRA compatible con llama.cpp y con el modelo base intacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango 1 aplicada sobre modelo MoE (base: NemoChonk Flash 422B-A24B) |
| Parametros totales | no disponible (el recuento del repo no esta verificado; el adaptador pesa ~1,29 MiB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo base) |
| Tipos de cuantizacion | IQ3_XXS (adaptador construido especificamente contra esta cuantizacion del base) |
| Idiomas soportados | no disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (Mistral 5 Ecosystem Open-Weight License) |
| Formato de pesos | GGUF (adaptador LoRA, 128 factores F16 que representan 64 pesos editados) |

## Arquitectura y entrenamiento

El adaptador preserva la edicion rank-1 del parche original de mrfakename, generado con Lucid, como factores LoRA aplicados en tiempo de ejecucion por llama.cpp. La edicion actua sobre tres familias de pesos: escalas del mixer dirigidas a `attn_output.weight`, escalas del FFN denso dirigidas a `ffn_down.weight`, y escalas del FFN MoE que actuan conjuntamente sobre `ffn_latent_up.weight` y `ffn_down_shexp.weight`. Los bloques 38 a 51 permanecen sin tocar.

No hay entrenamiento adicional ni datos nuevos: el NPZ de origen contiene una direccion unitaria `Q` y fuerzas por bloque (trial 38, `svd:4:16-38`), y la conversion unicamente materializa esa resta de rango 1 como factores LoRA F16. No se dispone de informacion sobre el regimen de entrenamiento del modelo base en esta ficha.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base MoE NemoChonk Flash 422B-A24B (sin cambios funcionales, salvo la reduccion de rechazos).
- Reduccion de respuestas de rechazo ("uncensored") en los bloques editados, mediante la sustraccion de la direccion de rechazo.
- Compatibilidad con llama.cpp, incluyendo uso de plantilla de chat propia (`NemoChonk_template.jinja`) y la bandera `--jinja`.
- Soporte de tool calling, agentes y capacidades multilingues: no disponibles de forma especifica en la informacion del adaptador; dependen del modelo base.
- No se documentan capacidades de vision, audio ni modo de pensamiento en el adaptador.

## Casos de uso

- Reproduccion de investigacion sobre abliteration: aplicar el adaptador sobre el GGUF IQ3_XXS oficial permite reproducir la edicion de mrfakename sin descargar ni redistribuir un checkpoint completo editado.
- Despliegue en llama.cpp con control de cambios: el modelo base se mantiene intacto y el efecto de la edicion se activa o desactiva cargando o no `--lora`, lo que facilita comparaciones A/B en produccion.
- Evaluacion de robustez de alineacion: permite medir el efecto de eliminar la direccion de rechazo en un MoE grande con un sobrecoste minimo de disco y de memoria.
- Pipelines de inferencia experimentales: util cuando se necesita un modelo sin sesgo de rechazo para tareas de redaccion ofensiva/investigacion controlada dentro de un entorno con las garantias legales adecuadas.
- Distribucion ligera de ediciones de comunidad: al pesar ~1,29 MiB, el adaptador se comparte facilmente junto con la licencia `LICENSE.md` sin replicar los cuatro shards del base.
- Educacion tecnica: ejemplo de como convertir una edicion de pesos expresada como `W' = W - s·QQᵀW` en factores LoRA compatibles con llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base y de su cuantizacion IQ3_XXS (que el repo no detalla en Gbytes porque el adaptador no incluye los pesos del base).
- GPU recomendadas: no disponibles; la propia model card indica que hay que anadir las opciones de `context-length`, `tensor-split` y `expert-offload` segun el hardware disponible.
- Uso en GPU de consumo: no determinado; con 422B parametros totales y 24B activos en un MoE, el ajuste en GPU de consumo depende del offload de expertos y de la cuantizacion, y no se aportan numeros.
- Opciones de despliegue: llama.cpp / `llama-server` (comando documentado en la model card con `--lora`, `--chat-template-file` y `--jinja`); otras herramientas no documentadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MorinoNushi/NemoChonk-Flash-422B-A24B-Preview-abliterated-LoRA-IQ3_XXS | Adaptador LoRA ~1,29 MiB sobre MoE con modelo base indicado en 422B/24B; recuento no verificado | no disponible | sin benchmarks | mistral-5-ecosystem-open-weight-license | Hugging Face (MorinoNushi) |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | segun el propio nombre: 422B totales / 24B activos | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face (Mistral) |
| mrfakename/NemoChonk-Flash-422B-A24B-Preview-abliterated | checkpoint completo ablacionado | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face (mrfakename) |

La diferencia principal entre los tres es el formato: el de MorinoNushi es un delta LoRA de ~1,29 MiB aplicable sobre el GGUF IQ3_XXS oficial, mientras que las dos alternativas son checkpoints completos. No hay modelos con los que exista una comparativa cuantitativa publicada en la informacion disponible.

## Limitaciones y advertencias

- El adaptador solo es valido sobre el GGUF IQ3_XXS original (no ablacionado) del base: no debe aplicarse sobre un checkpoint ya ablacionado.
- La edicion no toca los bloques 38-51; el efecto sobre la conducta es parcial y no garantiza la eliminacion sistematica de rechazos.
- Riesgo de alucinacion y sesgos: no documentados; el adaptador no cambia la distribucion de conocimiento del base.
- Al eliminar la direccion de rechazo, el modelo puede producir contenido ofensivo o inseguro; la licencia permite su uso bajo responsabilidad del desplegador.
- Licencia `mistral-5-ecosystem-open-weight-license`: restricciones y condiciones de uso comercial deben consultarse en `LICENSE.md`; el adaptador se distribuye bajo la misma licencia que el modelo base.
- Idiomas soportados no disponibles en la informacion del adaptador (dependen del base).
- El campo `tags` incluye `uncensored`, `abliteration` y `lora`; el repositorio se presenta como "conversion" y no aporta resultados propios de evaluacion.
- Sin benchmarks publicados ni confirmacion del pipeline; descargas y likes son 0 en el momento del registro.

## Enlaces

- Repositorio HG: https://huggingface.co/MorinoNushi/NemoChonk-Flash-422B-A24B-Preview-abliterated-LoRA-IQ3_XXS
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Checkpoint ablacionado de origen: https://huggingface.co/mrfakename/NemoChonk-Flash-422B-A24B-Preview-abliterated
- Autor original de la edicion: https://huggingface.co/mrfakename
- Herramienta Lucid: https://github.com/fakerybakery/lucid
