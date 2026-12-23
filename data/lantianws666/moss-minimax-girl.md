# lantianws666/moss-minimax-girl

## Resumen

`lantianws666/moss-minimax-girl` es un LoRA de personaje para generación de texto a imagen, entrenado sobre el modelo base `OpenMOSS-Team/MOSS-Image-Base` (familia MOSS-Image) y distribuido en la librería `diffusers`. Lo publica el usuario `lantianws666` y representa a un personaje original de estilo anime llamado MiniMax Girl / MiniMax 娘 (深海声影歌姬), con identidad visual muy definida: melena bob rosa rojiza con puntas coral-melocotón, dos moños redondos simétricos con lazos negros, ojos degradados rosa-dorado, una pinza en forma de onda de audio y seis tentáculos de pulpo coralinos.

El adaptador no es un modelo de lenguaje ni un modelo de difusión completo: es un conjunto de pesos LoRA de aproximadamente 0,2 GB que se aplica sobre el modelo base para fijar la apariencia del personaje y dos vestuarios entrenados (el traje principal `deep-sea diva outfit` y el casual `teal cardigan outfit`). Su relevancia es acotada: sirve como ejemplo de adaptación de bajo coste para consistencia de personaje en pipelines de generación de imágenes con modelos MOSS-Image, y como caso práctico de uso de etiquetas de activación y bloques de prompt estructurados.

La ficha se basa únicamente en la información pública disponible en la model card y en los metadatos del repositorio; muchos datos técnicos del modelo base no están detallados en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusión de texto a imagen de la familia MOSS-Image; arquitectura interna del modelo base no disponible |
| Parametros totales | No disponible (pesos del adaptador en un repositorio de 0,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen); longitud de prompt no disponible |
| Tipos de cuantizacion | El autor recomienda BF16 para el modelo base y el codificador de texto, y fp32 para la decodificación del VAE; desaconseja cuantización int8 del codificador de texto |
| Idiomas soportados | No disponible (las etiquetas del prompt están en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (archivos `.safetensors` de LoRA, según los ejemplos de la model card); librería `diffusers` |
| Modelo base | `OpenMOSS-Team/MOSS-Image-Base` (se recomienda `MOSS-Image-SFT` en BF16) |
| Codificador de texto | `Qwen3.5-9B` en BF16 |
| VAE | `flux2-vae` (decodificación en fp32 recomendada) |
| Pipeline | `text-to-image` |
| Peso LoRA recomendado | 0,85 en solitario; 0,80 combinado con `V6-1500` a 0,75 |
| Resoluciones recomendadas | 1216x1712, 1024x1536, 1024x1024 |
| Pasos de muestreo | 50 (rango 30-50) |
| CFG | 3,0 |
| Sampler | `flowmatch` (shift 5,0) o Euler Simple |
| SLG (`uncond_skip_layers`) | `[22]`; `[24]` para sillas reclinadas, miradas hacia atrás y escorzos complejos de piernas |
| Etiqueta de activación | `moss_minimaxgirl` |
| Etiquetas de vestuario | `deep-sea diva outfit` (70 % del dataset), `teal cardigan outfit` (30 %) |

## Arquitectura y entrenamiento

El artefacto es un LoRA de personaje, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas del modelo de difusión base `OpenMOSS-Team/MOSS-Image-Base` para desplazar su distribución de salida hacia la identidad del personaje. La model card no detalla el rango del LoRA, las capas objetivo, la tasa de aprendizaje, el número de pasos de entrenamiento ni la composición exacta del dataset; solo indica que el 70 % de las imágenes corresponden al vestuario `deep-sea diva outfit` y el 30 % al `teal cardigan outfit`.

El pipeline recomendado combina el LoRA con el modelo base en BF16, el codificador de texto `Qwen3.5-9B` en BF16 (el autor advierte explícitamente contra la cuantización int8) y el VAE `flux2-vae` con decodificación en fp32. El muestreo sugerido es de tipo flow matching (`flowmatch`, shift 5,0) con 50 pasos y CFG 3,0, y se recomienda el uso de SLG (skip layer guidance) con `uncond_skip_layers` en `[22]` o `[24]` según la pose. No se documenta si hubo entrenamiento con preferencias, RLHF/DPO ni técnicas de destilación; en un LoRA de imagen estos conceptos no aplican del mismo modo que en modelos de lenguaje.

La principal innovación práctica del artefacto es la organización del prompt en bloques reutilizables: un bloque de identidad central (pelo, moños, ojos, pinza y tentáculos) que debe mantenerse en todos los vestuarios, y bloques de vestuario intercambiables. Esta estructura reduce la deriva de identidad entre generaciones y permite componer variantes (por ejemplo, adaptar el cárdigan a variantes indoor desabrochadas).

## Capacidades

- Generación de imágenes de texto a imagen de un personaje anime concreto con identidad visual consistente.
- Fijación de atributos anatómicos y de vestuario mediante etiquetas de activación (`moss_minimaxgirl`) y bloques de prompt estructurados.
- Dos vestuarios entrenados conmutables: `deep-sea diva outfit` (traje principal, 70 % del dataset) y `teal cardigan outfit` (casual, 30 %).
- Control de poses y encuadres mediante prompts descriptivos (cuerpo completo, planos medios, miradas hacia atrás, escorzos de piernas) con ajuste de SLG para poses complejas.
- Compatibilidad con apilamiento de LoRAs: el autor documenta el uso conjunto con `V6-1500` a peso 0,75 y el LoRA principal a 0,80.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni multilingüismo, al no ser un modelo de lenguaje.

## Casos de uso

- Ilustración de personaje para proyectos de ficción: generar láminas consistentes de MiniMax Girl en distintas poses y escenarios (terraza junto al mar, estudio nocturno, habitación) manteniendo el bloque de identidad central para que pelo, ojos, pinza y tentáculos no varíen entre imágenes.
- Creación de hojas de personaje y referencias de diseño: producir variantes con los dos vestuarios entrenados para documentar el diseño en fichas de personaje, guiones o bible de arte.
- Generación de arte promocional para proyectos musicales o de streaming: el personaje tiene una estética de "diva del mar" con motivos de onda de audio, adecuada para portadas, banners y fondos de canal.
- Integración en pipelines de `diffusers`: al ser un LoRA en safetensors, puede cargarse mediante `load_lora_weights` en un flujo de generación por lotes para producir catálogos de imágenes con parámetros fijos (50 pasos, CFG 3,0, resoluciones 1024x1536 o 1216x1712).
- Exploración de variantes de vestuario: el bloque `teal cardigan outfit` admite adaptaciones indoor (cárdigan desabrochado, camisola marfil, falda plisada) sin perder la identidad del personaje, útil para escenas cotidianas dentro de una misma narrativa visual.
- Prototipado rápido de conceptos de personaje para estudios pequeños: un LoRA de 0,2 GB sobre un modelo base permite iterar diseños sin reentrenar el modelo completo, con un coste de almacenamiento y distribución bajo.
- Pruebas de composición con otros LoRAs: el autor documenta el apilamiento con `V6-1500`, lo que permite combinar el personaje con estilos o escenarios adicionales en un mismo pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas cuantitativas (FID, CLIP score, evaluaciones humanas) ni comparaciones numéricas con otros LoRAs o modelos base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio del LoRA ocupa 0,2 GB, pero la inferencia requiere cargar el modelo base MOSS-Image en BF16, el codificador de texto `Qwen3.5-9B` en BF16 y el VAE `flux2-vae` en fp32; el consumo conjunto depende del tamaño del modelo base, que no se detalla en la información proporcionada.
- GPU recomendadas: no disponibles. Por el uso de BF16 y un codificador de texto de 9B, se requiere una GPU con suficiente memoria para el modelo base más el codificador; no se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Compatibilidad con GPU de consumo: no disponible. El autor desaconseja la cuantización int8 del codificador de texto, lo que limita las opciones de reducción de memoria en GPUs con poca VRAM.
- Opciones de despliegue: `diffusers` (librería declarada en el repositorio). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un LoRA de difusión.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas en la información proporcionada. La comparación se limita a características estructurales conocidas:

| Modelo | Tipo | Modelo base | Licencia | Disponibilidad |
|---|---|---|---|---|
| `lantianws666/moss-minimax-girl` | LoRA de personaje | `OpenMOSS-Team/MOSS-Image-Base` | Apache 2.0 | Hugging Face, 47 descargas, 0 likes |
| `lantianws666/V6-1500` | LoRA complementario (apilable) | No disponible | No disponible | Hugging Face (referenciado en la model card) |
| `OpenMOSS-Team/MOSS-Image-Base` | Modelo base de texto a imagen | No aplica | No disponible | Hugging Face |
| `OpenMOSS-Team/MOSS-Image-SFT` | Variante ajustada del modelo base | No aplica | No disponible | Hugging Face (recomendado por el autor) |

No se conocen en la información disponible otros LoRAs de personaje comparables en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- El artefacto es un LoRA de personaje, no un modelo autónomo: sin el modelo base `MOSS-Image-Base` o `MOSS-Image-SFT` y el codificador `Qwen3.5-9B`, no puede ejecutarse.
- La identidad del personaje depende de mantener el bloque de prompt central; omitir atributos como la pinza de onda de audio, los moños o los tentáculos provoca deriva visual.
- El autor advierte contra la cuantización int8 del codificador de texto, lo que restringe las estrategias de ahorro de memoria.
- Las poses complejas (sillas reclinadas, miradas hacia atrás, escorzos de piernas) requieren ajustar `uncond_skip_layers` a `[24]`; con el valor por defecto `[22]` la calidad puede degradarse.
- El peso del LoRA debe ajustarse si se apila con otros adaptadores (0,80 con `V6-1500` a 0,75); ignorar esta interacción puede saturar el estilo.
- No se documentan sesgos conocidos, tasas de alucinación ni evaluación de calidad; al ser un modelo de imagen, el riesgo de artefactos anatómicos (manos, tentáculos, extremidades) no está cuantificado.
- La licencia Apache 2.0 del LoRA no cubre necesariamente las condiciones de uso del modelo base `OpenMOSS-Team/MOSS-Image-Base`, cuya licencia no se detalla en la información proporcionada; conviene verificarla antes de uso comercial.
- El repositorio tiene un uso muy bajo (47 descargas, 0 likes) y no consta validación externa de la comunidad.
- La model card está redactada en inglés y los prompts de ejemplo también; no se documenta soporte multilingüe del codificador de texto para este LoRA.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lantianws666/moss-minimax-girl
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- LoRA complementario V6-1500: https://huggingface.co/lantianws666/V6-1500
- Librería diffusers: https://github.com/huggingface/diffusers
