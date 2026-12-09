# cebeuq/krea-2-omni-v1

## Resumen

Krea 2 Omni v1 es un adaptador LoRA de rango 128 en BF16 desarrollado por el usuario cebeuq que transforma el modelo de difusión de texto a imagen Krea 2 (12.800 millones de parámetros) en un editor de imágenes unificado. Concretamente, convierte un transformer de difusión puramente texto-a-imagen en un sistema capaz de realizar edición en contexto, composición multi-referencia de rostros y sujetos, y edición fotográfica con alta preservación del original, todo ello dentro de un único adaptador de 858,8 MB (429,4 millones de parámetros entrenables).

La innovación técnica central reside en el aprovechamiento del eje `frame` de la codificación posicional RoPE de tres ejes `(frame, row, col)` del modelo base. Krea 2 original deja ese eje fijo a cero en todas partes; este LoRA lo utiliza para inyectar tokens de referencia limpios con `t = 0` dentro de una única secuencia de atención, lo que permite tres modos operativos (edición en rejilla, reencuadre y composición de nueva imagen) sin modificar la ruta de texto-a-imagen pura.

El adaptador está pensado para ejecutarse sobre Krea 2 Turbo en 8 pasos con sampler Euler y scheduler simple, manteniendo una invariancia absoluta de 0.0 en la delta máxima cuando se desactiva para trabajos de solo texto. Se distribuye como un único archivo `safetensors` compatible con ComfyUI mediante un nodo personalizado específico que asigna las posiciones RoPE exactas de cada modo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango 128 en BF16 sobre transformer de difusion (DiT) Krea 2 |
| Parametros totales | 429.391.872 (adaptador); modelo base Krea 2 de 12.800 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusion, no de texto) |
| Tipos de cuantizacion | BF16 para el adaptador; el modelo base admite cuantizaciones de Krea 2 Turbo |
| Idiomas soportados | No disponible (modelo de imagen) |
| Licencia | No disponible |
| Formato de pesos | safetensors (`krea2_omni_v1.safetensors`, 858.839.088 bytes) |
| Rango del adaptador | 128 |
| Capas lineales cubiertas | 8 por bloque (`wq, wk, wv, gate, wo, mlp.gate, mlp.up, mlp.down`) |
| Bloques DiT | 28 |
| Tensores | 448 |
| Modelo base recomendado | `krea/Krea-2-Turbo` (8 pasos, Euler simple, shift 1.15, CFG 1.0) |
| Modelo base alternativo | `krea/Krea-2-Raw` (28 pasos, CFG 4.0) |
| Codificador de texto | Qwen3-VL-4B-Instruct congelado |
| VAE | `qwen_image_vae` (VAE estándar de Krea 2) |
| Entradas soportadas | Modo edicion: 1 foto lienzo + 0-4 referencias; modo nueva imagen: 1-4 referencias |
| Invariancia T2I sin referencias | 0.0 delta absoluta maxima al desactivar |
| SHA-256 | `38c5f6cec18314a96876ae557f0c3883a461191da79b1fb38e25652c46b3e7dd` |

## Arquitectura y entrenamiento

El adaptador se entrena sobre `krea/Krea-2-Raw` manteniendo congelado el codificador de texto `Qwen/Qwen3-VL-4B-Instruct`. La arquitectura del modelo base es un transformer de difusion (DiT) de 12.800 millones de parametros con atencion multimodal y RoPE de tres ejes `(frame, row, col)`. El LoRA cubre las 8 capas lineales de cada uno de los 28 bloques DiT, sumando 448 tensores y 429,4 millones de parametros entrenables con rango 128.

La innovacion tecnica clave es el uso del eje `frame` de RoPE, que en Krea 2 original permanece fijo a cero. Krea 2 Omni v1 lo reutiliza para colocar tokens de referencia limpios con `t = 0` dentro de la misma secuencia de atencion que los tokens de salida, dando lugar a lo que el autor denomina "rejilla veraz en contexto unificada". Este diseno permite tres modos: `GRID` (edicion en el mismo lienzo, con referencias a la derecha de la salida), `SHIFTED` (reencuadre, zoom, extension o cambio de angulo, con la imagen 1 desplazada a la derecha) y `COMPOSE` (generacion de una escena nueva a partir de 1-4 referencias, sin lienzo en el frame 1). El enrutamiento entre modos lo realiza un mecanismo de enrutamiento acotado por clausulas.

El adaptador se entrena sin modificar la ruta de texto-a-imagen pura: cuando se desactiva, la delta absoluta maxima es 0.0, de modo que los trabajos de solo texto siguen funcionando bit a bit como el modelo base. Se incluye un add-on opcional de realismo fotografico (LARP) compuesto por dos LoRAs: `larp_realism.safetensors` (rango 384, 2,55 GiB, entrenado sobre 7.483 fotos reales, sin trigger) y `larp_deslop.safetensors` (rango 32, 204,8 MiB, refinamiento anti-slop), que se apilan antes del adaptador principal.

## Capacidades

- Edicion de imagen en contexto con preservacion del original: eliminacion, adicion, reemplazo de objetos, cambios de ropa, pelo o expresion, y ajustes de color e iluminacion.
- Composicion multi-referencia de rostros y sujetos: hasta 4 referencias adicionales (imagenes 2-5) ademas del lienzo, con coincidencia de rostro, ojos, nariz, labios y pelo.
- Intercambio de caras (face swap) multi-referencia dentro de una escena existente.
- Generacion de una imagen nueva a partir de 1-4 fotos de referencia de personas, objetos o ropa (modo `COMPOSE`).
- Reencuadre, zoom out, outpainting, extension de lienzo y cambios de angulo o perfil de camara (modo `SHIFTED`).
- Preservacion de la ruta de texto-a-imagen original al desactivar el adaptador (delta 0.0).
- Integracion con ComfyUI mediante nodo personalizado `Krea2OmniConditioning` que asigna posiciones RoPE exactas.
- Compatibilidad con LoRAs de realismo apilables (LARP) para fotorrealismo sin retoques.
- Ejecucion en 8 pasos Euler con scheduler simple sobre Krea 2 Turbo, o en 28 pasos con CFG 4.0 sobre Krea 2 Raw.

## Casos de uso

- Edicion de producto en catalogo de e-commerce: eliminar un objeto del fondo, cambiar el color de un articulo o sustituir un modelo por otro usando la foto del producto como lienzo y las fotos del nuevo modelo como referencias, manteniendo intactos el resto de pixeles de la escena.
- Retoque fotografico profesional con preservacion: cambiar la expresion, el peinado o la ropa de un retrato conservando pose, fondo, iluminacion y angulo de camara, gracias al modo `GRID` que mantiene la rejilla de salida exacta.
- Composicion de personajes para narrativa visual o storyboards: generar una escena nueva a partir de 1-4 fotos de referencia de los personajes (modo `COMPOSE`), util para mantener consistencia de identidad entre viñetas.
- Face swap en produccion audiovisual: sustituir el rostro de un actor por el de otro usando varias referencias (imagenes 2-4) para maximizar la coincidencia de rasgos, con el resto de la escena intacto.
- Reencuadre y extension de fotografia de stock: ampliar el lienzo, hacer zoom out o cambiar el angulo de una foto existente mediante el modo `SHIFTED`, sin regenerar la escena desde cero.
- Generacion de variaciones de vestuario en moda: tomar una foto de cuerpo completo como lienzo y aplicar prendas de referencia (fotos de la ropa) manteniendo la pose y el entorno.
- Prototipado rapido en ComfyUI: flujos de trabajo de edicion iterativa en 8 pasos con Krea 2 Turbo, adecuados para equipos que ya trabajan con el ecosistema ComfyUI y quieren anadir edicion multi-referencia sin cambiar de pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 858,8 MB en disco (819 MiB) en BF16; el modelo base Krea 2 (12.800 millones de parametros) es el que determina los requisitos reales de VRAM.
- El modelo base Krea 2 Turbo en BF16 requiere del orden de decenas de GB de VRAM; se recomienda GPU de datacenter (A100 80 GB, H100) para BF16 sin cuantizar.
- En GPUs de consumo (RTX 4090 24 GB, RTX 3090 24 GB) es necesario recurrir a builds cuantizados de Krea 2 Turbo; la model card menciona explicitamente "o una build cuantizada de Krea 2 Turbo".
- El codificador de texto Qwen3-VL-4B anade requisitos adicionales de VRAM y debe cargarse junto al VAE `qwen_image_vae`.
- Despliegue principal mediante ComfyUI con el nodo personalizado `krea2_omni` (obligatorio para asignar posiciones RoPE `GRID`/`SHIFTED`/`COMPOSE`); los nodos estandar de latent de referencia de ComfyUI no funcionan porque colocan todas las referencias en `(frame i, 0, 0)`.
- Si se usa el add-on LARP, anadir 2,55 GiB (`larp_realism`) y 204,8 MiB (`larp_deslop`) al presupuesto de VRAM.
- Latencia y throughput estimados: no disponibles; la model card solo indica 8 pasos Euler simple con shift 1.15 y CFG 1.0 para Turbo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entradas | Licencia | Disponibilidad |
|---|---|---|---|---|
| Krea 2 Omni v1 (este) | 429,4 M (LoRA) + 12,8 B base | 1 lienzo + 0-4 referencias; 1-4 referencias en modo compose | No disponible | Hugging Face (cebeuq/krea-2-omni-v1) + GitHub |
| Krea 2 Turbo (base) | 12,8 B | Solo texto-a-imagen | No disponible | Hugging Face (krea/Krea-2-Turbo) |
| Krea 2 Raw (base) | 12,8 B | Solo texto-a-imagen | No disponible | Hugging Face (krea/Krea-2-Raw) |

No se dispone de informacion sobre otros adaptadores de edicion multi-referencia comparables para Krea 2 en la documentacion proporcionada.

## Limitaciones y advertencias

- Requiere obligatoriamente el nodo personalizado de ComfyUI del repositorio del autor; sin el, los nodos estandar de referencia no reproducen el layout entrenado y el adaptador no funciona correctamente.
- El adaptador solo se ha entrenado sobre Krea 2 Raw y Turbo; no hay garantia de compatibilidad con otros modelos de la familia ni con fine-tunes no documentados.
- La licencia no esta disponible en la informacion proporcionada, por lo que no se puede confirmar el uso comercial; es imprescindible verificar la licencia del modelo base Krea 2 y del adaptador antes de produccion.
- El modelo es de imagen, no de texto: no soporta tool calling, agentes ni razonamiento multi-paso; los idiomas soportados no estan documentados.
- Riesgo de alucinacion visual y de artefactos en rostros o manos en composiciones multi-referencia; el autor incluye un add-on anti-slop (`larp_deslop`) precisamente para mitigar el aspecto artificial.
- Los ejemplos de la model card se generaron con escenas 100% sinteticas y el add-on LARP; los resultados sin ese add-on pueden diferir en fotorrealismo.
- El presupuesto compartido de referencias es de `2 x 768²` en modo edicion y `768²` maximo por referencia, lo que limita la resolucion de las imagenes de entrada.
- El adaptador debe desactivarse (strength 0.0) para trabajos de solo texto; dejarlo activo puede alterar la generacion texto-a-imagen aunque la invariancia medida sea 0.0 al desactivarlo.
- No se han publicado benchmarks cuantitativos (FID, CLIP, similitud de identidad) en la informacion disponible, por lo que la evaluacion de calidad es cualitativa.

## Enlaces

- Hugging Face: https://huggingface.co/cebeuq/krea-2-omni-v1
- Repositorio GitHub (codigo, nodo ComfyUI e informe tecnico): https://github.com/cebeuq/krea-2-omni
- Informe tecnico completo: https://github.com/cebeuq/krea-2-omni/blob/main/TECHNICAL_REPORT.md
- Perfil del autor: https://github.com/cebeuq
- Modelo base Krea 2 Raw: https://huggingface.co/krea/Krea-2-Raw
- Modelo base Krea 2 Turbo: https://huggingface.co/krea/Krea-2-Turbo
- Codificador de texto Qwen3-VL-4B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Galeria de prompts usada en los ejemplos: https://promptlibrary.space
