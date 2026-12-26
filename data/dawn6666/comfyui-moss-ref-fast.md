# dawn6666/ComfyUI-MOSS-Ref-Fast

## Resumen

ComfyUI-MOSS-Ref-Fast es un adaptador de referencia (reference adapter) en formato LoRA para ComfyUI, orientado a generacion de imagen a partir de texto (text-to-image) con alta consistencia de identidad y estilo a partir de una imagen de referencia. Lo publica el usuario dawn6666 en Hugging Face el 22 de diciembre de 2026, con actualizacion el 26 de diciembre de 2026, y se distribuye como nodo personalizado de ComfyUI junto con los pesos LoRA.

El proposito declarado por el autor es sustituir el uso de miles de LoRA por personaje: en lugar de entrenar un LoRA especifico por cada personaje, el adaptador toma una imagen de referencia (personaje, ropa, expresion o estilo artistico) y la aplica durante la generacion, manteniendo consistencia facial y de texturas. Segun la model card, funciona sobre el modelo base MOSS-Image y esta pensado para flujos rapidos de 8 pasos con el LoRA Turbo `moss_base_8step_dmd2` y `cfg = 1.0`.

La relevancia practica es acotada pero util para quien ya trabaja con el ecosistema MOSS-Image en ComfyUI: aporta un mecanismo de condicionamiento por referencia con parametros de control fino (fuerza de referencia, fidelidad CFG, corte del rango de denoise, cache de K/V de referencia) y admite estilos fotorrealistas y anime. El repositorio ocupa 1,3 GB y contiene tres variantes de pesos de aproximadamente 430 MB cada una.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de rango r64) sobre MOSS-Image; nodo personalizado de ComfyUI |
| Parametros totales | No disponible (pesos del adaptador de unos 430 MB por variante) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de generacion de imagen) |
| Tipos de cuantizacion | Peso int8 en el modelo base citado en el ejemplo de flujo (`moss_image_base_int8_convrot`); cuantizaciones del LoRA no disponibles |
| Idiomas soportados | No disponible (prompts en el ecosistema MOSS-Image; la model card esta en ingles y chino) |
| Licencia | No disponible |
| Formato de pesos | safetensors (LoRA) |
| Tamano del repositorio | 1,3 GB |
| Pipeline | text-to-image |
| Libreria | comfyui |

## Arquitectura y entrenamiento

El componente publicado es un adaptador LoRA de rango 64 (`r64`) que se inserta en el modelo base MOSS-Image mediante el nodo `MOSS Ref Fast` (categoria `MOSS Ref Fast`). El nodo ofrece dos formatos de adaptador reconocidos automaticamente: `v2` (`moss-asym-dual/1`) y `TA` (`snapref-moss/1`). El diseno del condicionamiento es asimetrico y dual segun el parametro `fidelity`: con `fidelity = 1.0` y `cfg > 1`, solo la rama positiva lee la referencia, mientras que con `fidelity < 1.0` ambas ramas la leen; en flujos Turbo con `cfg = 1.0` la rama positiva lee siempre la referencia completa.

La model card documenta tres puntos de control de entrenamiento, todos de `v2` con `r64`: la version `ep02 best` en el paso 6500 (loss 4,3969), la `ep06 latest` en el paso 21000 (loss 5,0781) y la `ep11 best` en el paso 44810 (loss 4,3050), presentada como la mas reciente. No se detallan el numero de imagenes de entrenamiento, la composicion del dataset, ni si hubo RLHF/DPO, tecnicas de alineacion o decodificacion especulativa: no disponibles. El uso previsto es con el modelo base (no con la version SFT) y con el LoRA Turbo `moss_base_8step_dmd2` en el flujo recomendado: `UNETLoader` -> `LoraLoaderModelOnly` -> `MOSS Ref Fast` -> `KSampler` (8 pasos, `cfg = 1.0`, sampler euler, scheduler simple).

## Capacidades

- Generacion de imagen a partir de texto con condicionamiento por una imagen de referencia: personaje, ropa, expresion o estilo artistico.
- Replicacion de texturas y coherencia de rasgos faciales segun la referencia, declarada por el autor como de alta consistencia.
- Soporte de estilos fotorrealista y anime.
- Aceleracion a 8 pasos mediante el flujo DMD2 Turbo con `cfg = 1.0`.
- Control de la intensidad de la referencia mediante `strength` (0 = comportamiento del modelo base, 1.0 = intensidad estandar).
- Control del rango de pasos de denoise en los que se aplica la referencia mediante `ref_end` (por ejemplo 0,75-0,85 para volver a detalle nativo en los ultimos pasos y acelerar).
- Limite configurable del area en megapixeles de la imagen de referencia mediante `ref_megapixels` (recomendado 0,5-0,6, con ratio original conservado y alineacion a 16).
- Cache de K/V de la referencia entre encolados (`cache_ref_kv = True`), de modo que cambiar prompt, semilla o resolucion de salida no obliga a recodificar la referencia.
- Los ejemplos del repositorio estan embebidos como workflows de ComfyUI (arrastrables directamente a ComfyUI), 20 imagenes individuales mas una vision general 20 en 1.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada arbitraria, audio ni modo de pensamiento: no aplica a este tipo de modelo.

## Casos de uso

- Consistencia de personaje en series de ilustracion: usando una sola imagen de referencia del personaje y el nodo con `strength = 1.0`, se generan multiples escenas manteniendo rasgos faciales y vestuario, evitando entrenar un LoRA por personaje.
- Generacion de variaciones de producto y bodegon: con una foto de referencia de un objeto o material, el adaptador replica textura y acabado en nuevas composiciones fotorrealistas, util para catalogos y mockups.
- Produccion de estilo artistico coherente en anime: condicionando con una ilustracion de referencia se conserva la paleta y el trazo del estilo en nuevas escenas, lo que sirve para entregas serializadas de un mismo ilustrador.
- Diseno de personajes para videojuego o narrativa visual: se fija una hoja de referencia y se producen poses, expresiones y planos distintos (la model card incluye ejemplos de primer plano de gesto, paisajes con personaje y estudios de color).
- Prototipado rapido de campanas de imagen: con el flujo de 8 pasos y `cfg = 1.0` y la cache de K/V de referencia, se itera sobre prompt y semilla sin recodificar la referencia, reduciendo el tiempo por iteracion en comparacion con un flujo sin adaptador.
- Flujos de trabajo iterativos dentro de ComfyUI: los workflows de ejemplo estan embebidos en las imagenes del repositorio, por lo que se pueden cargar arrastrandolas a ComfyUI y reutilizar como plantilla de produccion interna.
- Investigacion comparativa sobre adaptadores de referencia: el repositorio aporta tres checkpoints con loss reportada, util para evaluar el efecto del numero de pasos de entrenamiento sobre la consistencia facial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta valores de loss de entrenamiento para tres checkpoints: 4,3969 en el paso 6500 (ep02 best), 5,0781 en el paso 21000 (ep06 latest) y 4,3050 en el paso 44810 (ep11 best). No hay metricas cuantitativas de fidelidad de identidad, FID, CLIP score ni comparativas publicadas frente a otros adaptadores.

## Requisitos de hardware

- VRAM del adaptador: no disponible como cifra propia; los LoRA r64 de 430 MB se suman a la memoria del modelo base MOSS-Image. El ejemplo del autor carga el modelo base en int8 (`moss_image_base_int8_convrot`), lo que reduce el requisito respecto a precision completa.
- VRAM del modelo base: no disponible en la informacion proporcionada; depende del checkpoint MOSS-Image y de la cuantizacion empleada.
- GPU recomendadas concretas: no disponibles en la informacion proporcionada.
- Los ejemplos de la model card usan rutas de una instalacion local `ComfyUI-aki-v3` en unidad `D:`; no se especifica la GPU empleada.
- Opciones de despliegue: entorno ComfyUI con el nodo personalizado `MOSS Ref Fast` y los pesos LoRA en `ComfyUI/models/loras/moss/` (formato `v2`) o `ComfyUI/models/snapref_moss/` (formato `TA`). No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.
- VAE: `flux2-vae_small.safetensors` o `moss-image-sft-vae.safetensors` (obligatorio en el nodo).
- Latencia y throughput: no disponibles. El flujo de referencia usa 8 pasos con sampler euler y `cfg = 1.0`, y `ref_megapixels = 0.5` por defecto, lo que limita el coste de codificacion de la referencia; `ref_end` entre 0,75 y 0,85 permite recortar los ultimos pasos de denoise.

## Comparativa con modelos similares

No se dispone de datos comparativos verificables en la informacion proporcionada: la model card no compara el adaptador con alternativas de referencia (por ejemplo, adaptadores tipo IP-Adapter o LoRA de personaje) ni ofrece metricas. Se presentan los unicos datos objetivos disponibles:

| Aspecto | ComfyUI-MOSS-Ref-Fast (v2) | Alternativas de la misma categoria |
|---|---|---|
| Tipo | LoRA de referencia r64 sobre MOSS-Image | No disponible |
| Parametros | Adaptador de unos 430 MB | No disponible |
| Contexto | No aplica | No disponible |
| Licencia | No disponible | No disponible |
| Disponibilidad | Hugging Face, repositorio de 1,3 GB | No disponible |
| Rendimiento | Solo loss de entrenamiento (4,3050 en el mejor checkpoint) | No disponible |

## Limitaciones y advertencias

- Debe usarse el modelo base MOSS-Image: el autor advierte explicitamente que la version SFT puede provocar inconsistencias evidentes en los rasgos faciales.
- Licencia no declarada: no se detallan condiciones de uso comercial, redistribucion ni atribucion, por lo que no deberia emplearse en produccion sin aclararlo con el autor.
- El repositorio tiene 0 descargas y 1 like, creado el 22 de diciembre de 2026: es una publicacion muy reciente y sin validacion externa publica.
- Los checkpoints disponibles tienen perdidas de entrenamiento dispares (4,3969 en el paso 6500, 5,0781 en el paso 21000 y 4,3050 en el paso 44810); la seleccion del mejor checkpoint conviene hacerla con evaluacion propia.
- El parametro `fidelity` altera el comportamiento con `cfg > 1`: si se usa fuera del flujo Turbo con `cfg = 1.0`, conviene revisar el efecto de la rama negativa sobre la referencia.
- `ref_megapixels` por defecto es 0,5: referencias de detalle fino (texturas, caras pequenas) pueden perder informacion si se reduce mas; el autor recomienda el rango 0,5-0,6.
- La documentacion esta en ingles y chino, y las rutas de ejemplo son absolutas de la maquina del autor (`D:\ComfyUI-aki-v3\...`), por lo que hay que reubicar las carpetas en una instalacion propia.
- No se documentan sesgos, cobertura idiomatica de prompts ni pruebas de robustez; no disponibles.
- Riesgo de alucinacion y de deriva estilistica no cuantificado: la consistencia se afirma de forma cualitativa por el autor y no se respalda con metricas publicadas.
- Depende del nodo personalizado de ComfyUI: la compatibilidad futura con versiones de ComfyUI, MOSS-Image y el LoRA Turbo `moss_base_8step_dmd2` no esta garantizada por la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dawn6666/ComfyUI-MOSS-Ref-Fast
- Imagen de vision general 20 en 1: samples/00-overview-20in1.webp (dentro del repositorio)
- Imagenes de ejemplo individuales: samples/01-seaside-dusk.webp a samples/20-study-lamp.webp (dentro del repositorio, con el workflow de ComfyUI embebido)
- Pesos LoRA `v2`: lora/moss_ref_fast_v2_r64_ep11_best_step044810_loss43050.safetensors, lora/moss_ref_fast_v2_r64_ep06_latest_step021000_loss50781.safetensors, lora/moss_ref_fast_v2_r64_ep02_best_step006500_loss43969.safetensors
- Paper, blog, repositorio de codigo y demos adicionales: no disponibles en la informacion proporcionada
