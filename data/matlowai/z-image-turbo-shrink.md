# MATLOWAI/z-image-turbo-shrink

## Resumen

`MATLOWAI/z-image-turbo-shrink` es un paquete de adaptadores LoRA y "basins" (atlas de intervenciones contrafactuales) para el modelo de generacion de imagen Z-Image, un transformer de difusion de 6.150 millones de parametros con arquitectura Zero-Shift. Lo publica el usuario MATLOWAI dentro de su coleccion "Turbo Shrink", una serie de adaptadores de bajo rango y ficheros de intervencion de muy pocos megas que modifican el comportamiento de modelos de difusion sin necesidad de reentrenar los pesos completos.

El problema que aborda es el coste computacional de la inferencia en modelos de difusion de alta calidad: el autor afirma que con sus adaptadores de 4 pasos se obtienen metricas superiores a la configuracion estandar de 8 pasos del modelo base, reduciendo el tiempo de generacion aproximadamente a la mitad (1,19 s frente a 2,43 s por imagen segun sus mediciones). El repo pesa 0,2 GB e incluye once ficheros verificados, entre ellos atlas de "basins" espaciales y de estilo de 4,48 MiB y LoRAs "Zero-Hook" de 331 KiB.

Es relevante porque propone una via de optimizacion barata (adaptadores de decenas o cientos de kilobytes) para acelerar y mejorar modelos de difusion grandes, ademas de documentar hallazgos arquitectonicos concretos sobre donde se concentra el colapso de rango en Z-Image. No obstante, las afirmaciones proceden unicamente del autor y no hay verificacion independiente ni benchmarks publicados por terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA y atlas de intervencion ("basins") sobre el modelo base Z-Image (transformer de difusion Zero-Shift, 6.15B) |
| Parametros totales | 6.150 millones en el modelo base Z-Image (los adaptadores son de bajo rango; no se especifica el numero exacto de parametros de cada LoRA) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-image; no se especifica longitud de prompt maxima) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (prompts de texto; no se detallan idiomas) |
| Licencia | `other` — hereda la licencia del modelo base y del adaptador upstream (`inherits-upstream-base-and-adapter-license`) |
| Formato de pesos | safetensors (`.safetensors`) |

## Arquitectura y entrenamiento

El modelo base Z-Image es un transformer de difusion de 6.150 millones de parametros con arquitectura denominada Zero-Shift, orientado a generacion de imagen a partir de texto. Los ficheros de este repo no son pesos completos, sino adaptadores: LoRAs de bajo rango y "basins" que actuan como atlas de intervenciones contrafactuales sobre capas concretas del modelo base. El autor describe dos familias de ficheros: atlas de "basins" espaciales tempranos y de estilo/iluminacion tardios (4,48 MiB cada uno, usados con el nodo `MAIDialBasinRack` de ComfyUI-Dials) y LoRAs "Zero-Hook" tardios de 331 KiB que se cargan con el nodo estandar `LoraLoaderModelOnly` sin hooks personalizados.

En cuanto a entrenamiento, la model card no detalla el dataset, el numero de tokens ni el proceso de ajuste (RLHF/DPO no aplica a un modelo de difusion). Si documenta hallazgos tecnicos del autor: que el diferencial de pesos completos de Z-Image permanece de rango alto en `qkv/mlp` (rango practico 889–1.676) mientras el colapso se concentra en `adaLN` (83 % en el bloque 28), y que la RMSNorm posterior al MLP (`ffn_norm2`) autolimita los LoRA tempranos sobre `w2`, lo que explicaria por que los hooks tempranos superan a los LoRA tempranos y por que los LoRA "Zero-Hook" tardios alcanzan el mejor CLIP fuera de distribucion (29,39). Tambien menciona un "Training Adapter" que se acopla al detector de entrada tardio `v1` (13σ) con una salida ortogonal `u1` (coseno +0,001).

## Capacidades

- Generacion de imagen a partir de texto (pipeline `text-to-image`) mediante el modelo base Z-Image potenciado por los adaptadores.
- Aceleracion de la inferencia: el autor reporta que la configuracion de 4 pasos con sus basins iguala o supera a la de 8 pasos del modelo base.
- Control de profundidad espacial y de estilo/iluminacion mediante atlas de "basins" encadenables (temprano + tardio).
- Escalado independiente de resolucion: se menciona funcionamiento desde 1024 px hasta 2K y en formato 16:9.
- Integracion con ComfyUI: nodos `MAIDialBasinRack` (repo ComfyUI-Dials) y `LoraLoaderModelOnly` estandar.
- Ajuste de intensidad de los adaptadores (rango recomendado -1,5 a +1,5 para los LoRA Zero-Hook; `strength=1.5` y `gate_steps=1` para los basins).
- No se documentan capacidades de tool calling, agentes, vision de entrada, audio ni modo de razonamiento.

## Casos de uso

- Generacion de imagenes en produccion con presupuesto de latencia ajustado: usar Z-Image con los basins espaciales tempranos en 4 pasos permite, segun el autor, reducir el tiempo por imagen de 2,43 s a 1,19 s manteniendo o mejorando metricas de calidad, lo que encaja en pipelines de generacion masiva donde el coste por render es critico.
- Prototipado rapido de conceptos visuales en ComfyUI: cargar los LoRA Zero-Hook de 331 KiB con `LoraLoaderModelOnly` permite explorar variaciones de estilo e iluminacion sin descargar checkpoints adicionales ni modificar el grafo con hooks.
- Control de composicion espacial: el atlas de basins espaciales 4x4 permite dirigir la distribucion de profundidad de la escena y escalar de 1024 px a 2K, util para generar fondos o ilustraciones con jerarquia de planos definida.
- Ajuste fino de iluminacion y estilo: el atlas tardio de estilo/iluminacion, encadenado tras el espacial, se usa para variaciones de luz y acabado (el autor reporta +34 % en LumD fuera de distribucion).
- Investigacion sobre adaptadores de bajo rango en modelos de difusion: los ficheros y la metodologia DeTangle sirven para reproducir experimentos sobre donde intervenir en la red (hooks tempranos frente a LoRA tardios) con un coste de almacenamiento minimo.
- Evaluacion comparativa de tecnicas de aceleracion: el espacio interactivo con sliders A/B y los conjuntos de prompts OOD permiten comparar visualmente 4 pasos frente a 8 pasos antes de adoptar la tecnica en un flujo de trabajo.

## Benchmarks y rendimiento

Los datos siguientes proceden exclusivamente del autor y no han sido verificados de forma independiente.

| Metrica | Z-Image Turbo 4 pasos + basins (1,19 s/img) | Z-Image Turbo 8 pasos estandar (2,43 s/img) |
|---|---|---|
| CLIP (OOD, 400 renders) | 29,38 | 29,28 |
| DINO | Superior segun el autor (sin cifra) | Referencia |
| PatD | Superior segun el autor (sin cifra) | Referencia |
| LumD | +17 % | Referencia |
| Nitidez (lap) | 24,00 | No disponible |
| CLIP OOD con LoRA Zero-Hook tardio | 29,39 | No disponible |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de las cifras anteriores reportadas por el autor en su model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Z-Image de 6.150 millones de parametros y de la precision de carga, que no se especifica.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el modelo base de 6,15B sugiere que se requiere una GPU con VRAM suficiente para un transformer de difusion de ese tamano, pero no hay datos confirmados.
- Opciones de despliegue: ComfyUI (con los nodos `MAIDialBasinRack` de ComfyUI-Dials y `LoraLoaderModelOnly` estandar). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion.
- Latencia y throughput: el autor reporta 1,19 s por imagen en 4 pasos con basins frente a 2,43 s en 8 pasos estandar; no se especifica el hardware empleado para esas mediciones.

## Comparativa con modelos similares

| Modelo | Parametros base | Tipo de adaptador | Tamano del adaptador | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Z-Image Turbo Shrink (este repo) | 6,15B | LoRA + basins | 331 KiB – 4,48 MiB | Hereda licencia upstream | Hugging Face (MATLOWAI) |
| MOSS-Image Turbo Shrink | 5B (DiT) | LoRA + basins | 265 KiB – 1,91 MiB | Hereda licencia upstream | Hugging Face (MATLOWAI) |
| FLUX.2-Klein Turbo Shrink | 9B (8D+24S) | LoRA + basins | 481 KiB | Hereda licencia upstream | Hugging Face (MATLOWAI) |
| Qwen-Image 2.1 Turbo Shrink | 32 bloques | Basins Zero-Hook | 385 KiB | Hereda licencia upstream | Hugging Face (MATLOWAI) |

Todos los comparables pertenecen a la misma coleccion del mismo autor y comparten metodologia; no se dispone de comparativas independientes con adaptadores de terceros.

## Limitaciones y advertencias

- Las metricas y afirmaciones de rendimiento proceden unicamente del autor; no hay evaluacion independiente ni revision por pares.
- La licencia es `other` y hereda las restricciones del modelo base y del adaptador upstream, que no se detallan en la informacion disponible; es imprescindible revisar la licencia de Z-Image antes de cualquier uso comercial.
- Los adaptadores dependen de la arquitectura concreta del modelo base Z-Image; no son transferibles a otros modelos de difusion.
- El uso de los basins requiere el nodo `MAIDialBasinRack` de ComfyUI-Dials, una dependencia externa mantenida por el mismo autor.
- No se documentan sesgos, tasas de alucinacion visual ni limitaciones de idioma en los prompts.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad.
- Los resultados de calidad se miden con metricas automaticas (CLIP, DINO, PatD, LumD, nitidez) sobre conjuntos OOD del propio autor; no se reportan evaluaciones humanas ni FID.
- No se especifican requisitos de hardware ni precision de carga, lo que dificulta planificar el despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MATLOWAI/z-image-turbo-shrink
- Espacio interactivo Turbo Shrink (A/B con sliders y metodologia): https://huggingface.co/spaces/MATLOWAI/turbo-shrink
- Pestana de metodologia: https://huggingface.co/spaces/MATLOWAI/turbo-shrink#tab=t-method
- Repositorio ComfyUI-Dials: https://github.com/matlowai/ComfyUI-Dials
- Codigo de investigacion DeTangle: https://github.com/matlowai/DeTangle
- Conjunto OOD de 20 prompts (Exp 42): https://huggingface.co/spaces/MATLOWAI/turbo-shrink#suite=zimage_exp42_ood20
- Rejilla 2D 4x4 (Exp 40C): https://huggingface.co/spaces/MATLOWAI/turbo-shrink#suite=zimage_exp40c_2d_grid
- Triple apilado de estilo (Exp 45B): https://huggingface.co/spaces/MATLOWAI/turbo-shrink#suite=zimage_exp45b_style_triple_stack
- Escalado 16:9 y 2K (Exp 45C): https://huggingface.co/spaces/MATLOWAI/turbo-shrink#suite=zimage_exp45c_16x9_2k
