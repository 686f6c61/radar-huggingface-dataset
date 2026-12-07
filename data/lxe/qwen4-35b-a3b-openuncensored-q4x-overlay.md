# lxe/Qwen4-35B-A3B-OpenUncensored-q4x-overlay

## Resumen

`lxe/Qwen4-35B-A3B-OpenUncensored-q4x-overlay` no es un modelo completo, sino un overlay de runtime de muy pequeño tamano (1,24 MiB en safetensors, menos de 1 MiB de VRAM) disenado para el motor de inferencia `lxe/q4x` (version 0.2.3 o superior). Aplica una edicion de tipo abliteration sobre 52 escritores del flujo residual del modelo base Qwen4-35B-A3B, concretamente en las proyecciones `linear_attn.out_proj`, `self_attn.o_proj`, `mlp.experts.down_proj` y `mlp.shared_expert.down_proj` de las capas L08 a L33. La edicion procede del modelo `OpenUncensored/Qwen4-35B-A3B-Uncensored`, distribuida originalmente como `edit.safetensors` dentro de `Gryphe/Qwen4-35B-A3B-StyleTune`.

El overlay se compone de bases ortonormales de rango 2 con forma `[2048, 2]` por capa y una fuerza preajustada de `s = 1.5`. Su proposito es reproducir, sin recaptura de grafo computacional, la combinacion completa de StyleTune de Gryphe sobre el modelo cuantizado `qwen4-best.q4x`, emparejandolo con el overlay `lxe/Qwen4-35B-A3B-StyleTune-q4x-overlay`.

Es relevante porque demuestra un patron de personalizacion modular en inferencia: en lugar de redistribuir un modelo de 35B de parametros, se publica una correccion de rango bajo que se aplica en caliente sobre el motor, reduciendo drasticamente los requisitos de almacenamiento y permitiendo conmutar ediciones (abliteration, estilo) sin recargar pesos ni recompilar grafos. El modelo base Qwen4-35B-A3B es un MoE de 35B de parametros totales con 3B activos, aunque los detalles de contexto, idiomas y entrenamiento no se especifican en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Overlay de rango 2 sobre modelo base MoE (Qwen4-35B-A3B); no es un modelo autonomo |
| Parametros totales | 1,24 MiB en safetensors (overlay); modelo base 35B (segun nomenclatura) |
| Parametros activos | 3B en el modelo base (segun nomenclatura A3B); overlay sin parametros activos propios |
| Longitud de contexto | 1.048.576 tokens en el ejemplo de arranque del motor q4x (depende del motor, no del overlay) |
| Tipos de cuantizacion | Overlay en safetensors; el modelo base se ejecuta como `.q4x` (cuantizacion propietaria del motor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (overlay); `.q4x` para el modelo base en el motor q4x |

## Arquitectura y entrenamiento

El overlay no entrena un transformer, sino que modifica las salidas de 52 proyecciones escritoras del flujo residual del modelo base mediante una edicion de rango 2. Cada escritor recibe una base ortonormal de forma `[2048, 2]` y una fuerza de edicion preajustada `s = 1.5`, aplicada en las capas L08 a L33. La edicion afecta a las proyecciones de salida de atencion lineal (`linear_attn.out_proj`), atencion completa (`self_attn.o_proj`), down-projection de expertos (`mlp.experts.down_proj`) y down-projection del experto compartido (`mlp.shared_expert.down_proj`), lo que sugiere que el modelo base combina atencion lineal con atencion estandar y una capa MoE con experto compartido.

La tecnica de edicion es abliteration: se identifica una direccion en el espacio residual asociada al comportamiento de rechazo y se resta (o proyecta fuera) de las escrituras del modelo. Al empaquetarse como overlay de rango bajo, la edicion se aplica en el motor q4x sin recaptura de grafo y con un coste de VRAM inferior a 1 MiB. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni si hubo RLHF o DPO. La unica innovacion documentada es el mecanismo de overlay por capa con bases ortonormales y fuerza fija, que permite combinar varias ediciones (por ejemplo, StyleTune + OpenUncensored) de forma aditiva sobre el mismo modelo cuantizado.

## Capacidades

- Aplicacion en caliente de una edicion de abliteration sobre el modelo base Qwen4-35B-A3B sin recargar pesos.
- Composicion aditiva con otros overlays del mismo motor (por ejemplo, `lxe/Qwen4-35B-A3B-StyleTune-q4x-overlay`) para reproducir combinaciones completas de fine-tunes.
- Conmutacion de ediciones mediante el flag `--writer-overlay nombre=ruta:escala` del motor q4x.
- Compatibilidad con modo KV `nvfp4` y contexto de hasta 1.048.576 tokens segun el ejemplo de arranque.
- No aporta capacidades propias de generacion, razonamiento, codigo, vision o tool calling; estas dependen integramente del modelo base y del motor.
- Soporte multilingue: no disponible.
- No incluye modo thinking ni capacidades de audio o vision propias.

## Casos de uso

- Investigacion sobre abliteration: permite estudiar el efecto de una edicion de rechazo sobre un modelo de 35B sin necesidad de almacenar ni redistribuir pesos completos, aplicando el overlay sobre una copia cuantizada.
- Despliegue de variantes personalizadas en produccion: un mismo checkpoint `.q4x` puede servir distintas variantes (con o sin abliteration, con o sin estilo) cambiando solo el overlay en el arranque del motor, lo que simplifica la gestion de artefactos.
- Reproduccion de experimentos de terceros: emparejando este overlay con el de StyleTune se reproduce exactamente la combinacion de Gryphe sobre `qwen4-best.q4x`, util para validar resultados publicados.
- Evaluacion comparativa de sesgos: al poder activar y desactivar la edicion con una escala (`:1.0`), se pueden medir diferencias de comportamiento en pruebas de rechazo y seguridad sobre el mismo modelo base.
- Entornos con almacenamiento limitado: el overlay ocupa 1,24 MiB frente a decenas de GB de un fine-tune completo, adecuado para pipelines de CI que necesitan versiones alternativas del modelo sin duplicar pesos.
- Investigacion en mecanismos de interpretabilidad: las bases de rango 2 por capa permiten analizar que direcciones del flujo residual controlan el comportamiento de rechazo en un MoE con atencion hibrida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM del overlay: menos de 1 MiB adicional sobre el modelo base.
- VRAM del modelo base: no disponible en la informacion proporcionada; depende de la cuantizacion `.q4x` y del contexto configurado.
- GPU recomendadas: no disponible; el motor q4x y el modo KV `nvfp4` sugieren GPUs con soporte de formatos FP4 (generacion Blackwell o posterior), aunque no se confirma.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: exclusivamente el motor `lxe/q4x` version 0.2.3 o superior, con el flag `--writer-overlay`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lxe/Qwen4-35B-A3B-OpenUncensored-q4x-overlay | Overlay de abliteration para motor q4x | 1,24 MiB (overlay) | Depende del motor (1.048.576 en ejemplo) | Apache 2.0 | Hugging Face, requiere motor q4x |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | Fine-tune completo con abliteration | 35B (base) | no disponible | no disponible | Hugging Face |
| Gryphe/Qwen4-35B-A3B-StyleTune | Fine-tune de estilo | 35B (base) | no disponible | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B | Modelo base MoE | 35B totales / 3B activos | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- No es un modelo autonomo: sin el motor q4x y el checkpoint base `qwen4-best.q4x` no produce ninguna salida.
- Dependencia fuerte del motor: solo funciona con `lxe/q4x` 0.2.3 o superior; no hay soporte documentado para otros runtimes.
- La abliteration elimina o atenua el comportamiento de rechazo, lo que puede aumentar la probabilidad de generar contenido danino, sesgado o no filtrado; requiere salvaguardas externas en produccion.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del comportamiento real del overlay.
- La licencia Apache 2.0 se declara sobre el overlay, pero las condiciones de uso del modelo base y de los fine-tunes de origen no se detallan en la informacion disponible.
- No se especifican idiomas soportados ni evaluaciones de sesgo; el comportamiento multilingue heredado del modelo base es desconocido.
- El ejemplo de arranque usa un contexto de 1.048.576 tokens con KV en `nvfp4`, lo que puede no ser viable en hardware sin soporte de FP4 o con VRAM limitada.
- Riesgo de alucinacion: no evaluado en la informacion disponible; heredado del modelo base.

## Enlaces

- Hugging Face del overlay: https://huggingface.co/lxe/Qwen4-35B-A3B-OpenUncensored-q4x-overlay
- Modelo de origen de la edicion: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Fine-tune que distribuye `edit.safetensors`: https://huggingface.co/Gryphe/Qwen4-35B-A3B-StyleTune
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Overlay complementario de StyleTune: https://huggingface.co/lxe/Qwen4-35B-A3B-StyleTune-q4x-overlay
- Motor de inferencia q4x: https://github.com/lxe/q4x
