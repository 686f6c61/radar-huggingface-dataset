# MATLOWAI/moss-image-turbo-shrink

## Resumen

MOSS-Image-SFT Turbo Shrink es un micro-LoRA de 1,83 MiB (1,91 MB) desarrollado por MATLOWAI para el modelo base MOSS-Image, un transformer de difusion (DiT) de 5.000 millones de parametros orientado a text-to-image. El adaptador reduce drasticamente el coste de inferencia: comprime un LoRA de 4 pasos de 1.134 MB a 1,83 MiB (una reduccion de 621x) mediante poda de bloques tempranos (B00-B24) y descomposicion SVD de rango 1 sobre los bloques tardios (B25-B41), manteniendo la funcionalidad de generacion en 4 pasos.

La innovacion tecnica principal es el descubrimiento de un unico escalar por capa, M = v1ᵀ mean(h_inp), que controla el colapso de diversidad en modo turbo. Ajustando M = 0,25 se recupera el 82% de la brecha DINO respecto al modelo teacher de 25 pasos, con un tiempo de ejecucion de 0,98 s por imagen (1,82x mas rapido en modo hook dinamico int8 y 8,9x frente al teacher de 25 s). El repositorio incluye tambien un adaptador FFN-only de 1,01 MiB que demuestra causalmente que las capas FFN tardias concentran todo el mecanismo de 4 pasos, y unos basins DeTangle de 265 KiB sin hooks.

El modelo es relevante ahora porque demuestra que es posible destilar el comportamiento de un LoRA turbo de gran tamano a un micro-adaptador de menos de 2 MB con perdida minima de calidad, lo que facilita el despliegue en entornos con VRAM y almacenamiento limitados, y abre la puerta a tecnicas de control fino de diversidad mediante un solo escalar por capa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre DiT de 5B (MOSS-Image) |
| Parametros totales | No disponible (adaptador de 1,83 MiB en bf16; el modelo base tiene 5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16, fp32 (pesos del adaptador); int8 en modo hook dinamico |
| Idiomas soportados | No disponible |
| Licencia | other (hereda la licencia del modelo base y del adaptador upstream) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 1 aplicado sobre los bloques B25-B41 del DiT MOSS-Image de 5B. Se obtiene podando los bloques B00-B24 de un LoRA turbo de 4 pasos de 1.134 MB (atribuido a akhaliq) y aplicando SVD de rango 1 a los bloques restantes. El resultado son 1,83 MiB en bf16 (1,91 MB), con una variante FFN-only de 1,01 MiB que demuestra que las capas FFN tardias son suficientes para el comportamiento de 4 pasos, mientras que un adaptador solo de atencion "se derrite" (pierde coherencia).

La innovacion central es el descubrimiento de un escalar unico por capa, M = v1ᵀ mean(h_inp), que resulta necesario y suficiente para explicar el 100% del colapso de diversidad en modo turbo. La tabla de verdad AdaLN 2³ = 8 (rel_L2 = 0,000000, identidad exacta) valida esta formulacion. Ajustando M = 0,25 en el adaptador R1 de 1,83 MiB se alcanza 0,98 s por imagen y se recupera el 82% de la brecha DINO del teacher de 25 pasos en 20 prompts OOD no vistos (CLIP 30,04 frente a 30,06, delta de -0,02). Los basins DeTangle de 265 KiB (Exp 7) son LoRAs Kohya de auto-gating en paso 1 en forma cerrada, 10,3x mas silenciosos en los pasos 2-4 y sin hooks, que eliminan el efecto de doble pizarra.

## Capacidades

- Generacion de imagenes text-to-image en 4 pasos sobre el modelo base MOSS-Image (DiT de 5B).
- Control de diversidad mediante un unico escalar por capa (M = 0,25) en modo turbo.
- Compatible con ComfyUI mediante `LoraLoaderModelOnly` estandar o el nodo `MAIDialTurboUnclamp` con `mean_clamp=0.25` y `gate_steps=1`.
- Variante FFN-only que conserva la coherencia de 4 pasos sin pesos de atencion.
- Basins DeTangle sin hooks para eliminar el ghosting de doble pizarra.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un adaptador de generacion de imagen).
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Generacion de imagenes en produccion con VRAM limitada: el adaptador de 1,83 MiB se carga junto al DiT de 5B y permite renderizar en 4 pasos a 0,98 s por imagen, adecuado para pipelines de generacion masiva donde el almacenamiento y el ancho de banda de carga importan.
- Despliegue en ComfyUI para flujos de trabajo de diseno grafico: se integra con `LoraLoaderModelOnly` a fuerza 1,0 y CFG 1,0, sin necesidad de nodos personalizados, lo que simplifica la adopcion en estudios pequenos.
- Control fino de diversidad en generacion creativa: ajustando el escalar `mean_clamp` entre 0,25 y valores mayores se puede modular el compromiso entre velocidad (4 pasos) y diversidad de salidas, util para exploracion de variaciones de un mismo prompt.
- Investigacion en destilacion de LoRAs: el adaptador sirve como caso de estudio reproducible de poda de bloques y SVD de rango 1, con espacio interactivo de pruebas A/B y codigo de investigacion DeTangle disponible.
- Prototipado rapido de conceptos visuales: con 0,98 s por imagen y 82% de la diversidad del teacher de 25 pasos, es viable iterar sobre prompts en sesiones interactivas sin sacrificar demasiada calidad.
- Evaluacion comparativa de tecnicas de compresion: los basins DeTangle de 265 KiB y la variante FFN-only permiten comparar enfoques de adaptacion (hooks explicitos frente a auto-gating en forma cerrada) en condiciones controladas.
- Integracion en pipelines de CI/CD de generacion de assets: el peso reducido (1,83 MiB) facilita versionar y distribuir el adaptador junto al codigo, con tiempos de carga minimos.

## Benchmarks y rendimiento

| Metrica | Resultado | Referencia |
|---|---|---|
| Tamano del adaptador | 1,83 MiB (1,91 MB) | LoRA original de 1.134 MB (621x menor) |
| Tiempo por imagen (modo hook int8) | 0,98 s | Teacher de 25 pasos: 25 s (8,9x mas rapido) |
| Aceleracion en modo hook int8 | 1,82x | Respecto a modo sin hook |
| Recuperacion de diversidad DINO | 82% de la brecha del teacher | 20 prompts OOD no vistos |
| CLIP score (M=0,25) | 30,04 | Teacher: 30,06 (delta -0,02) |
| Variante FFN-only | 1,01 MiB | Demuestra causalidad FFN en 4 pasos |
| Basins DeTangle | 265,2 KiB | 10,3x mas silenciosos en pasos 2-4 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, al tratarse de un adaptador de generacion de imagen.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base MOSS-Image de 5B (DiT), que en bf16 requiere aproximadamente 10-12 GB solo para pesos, mas overhead de activaciones y VAE.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano del base (5B) son razonables GPUs con 16 GB o mas (RTX 4090, A100, H100).
- Cabe en consumer GPU: previsiblemente si en RTX 4090 (24 GB) y GPUs de 16 GB con cuantizacion del base; el adaptador en si ocupa 1,83 MiB.
- Opciones de despliegue: ComfyUI (via `LoraLoaderModelOnly` o `MAIDialTurboUnclamp`), con soporte de modo hook dinamico int8.
- Latencia y throughput: 0,98 s por imagen en modo hook int8 con M = 0,25; 1,82x mas rapido que el modo sin hook; 8,9x mas rapido que el teacher de 25 pasos.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS-Image Turbo Shrink (este) | 1,83 MiB (adaptador) | No disponible | 0,98 s/img, 82% DINO del teacher | other (hereda upstream) | Hugging Face, 0 descargas, 1 like |
| LoRA turbo original (akhaliq) | 1.134 MB | No disponible | 4 pasos, referencia de calidad | No disponible | Upstream |
| Variante FFN-only (mismo repo) | 1,01 MiB | No disponible | 4 pasos, ~2x diversidad nativa | other | Incluida en el repo |
| Basins DeTangle (mismo repo) | 265,2 KiB | No disponible | Sin hooks, elimina ghosting | other | Incluida en el repo |

No se dispone de comparativas con adaptadores equivalentes de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia "other" que hereda las condiciones del modelo base MOSS-Image y del adaptador upstream; es necesario revisar ambas antes de uso comercial.
- El adaptador depende del modelo base MOSS-Image de 5B; no es autonomo y no funciona sin el.
- La recuperacion de diversidad es del 82% respecto al teacher de 25 pasos, no del 100%; en prompts OOD puede haber perdida de variedad.
- El modo turbo de 4 pasos puede inducir colapso de diversidad si no se aplica el escalar M = 0,25; sin el nodo `MAIDialTurboUnclamp` el comportamiento por defecto puede diferir.
- No hay datos publicados de sesgos, alucinacion visual ni cobertura idiomatica de prompts.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica validacion comunitaria minima.
- El tamano del repo aparece como 0.0 GB en los metadatos, aunque la model card describe 8 archivos verificados; conviene comprobar los archivos reales antes de descargar.
- No se especifican requisitos de hardware ni versiones de ComfyUI compatibles.

## Enlaces

- Hugging Face: https://huggingface.co/MATLOWAI/moss-image-turbo-shrink
- Space interactivo Turbo Shrink: https://huggingface.co/spaces/MATLOWAI/turbo-shrink
- Metodologia: https://huggingface.co/spaces/MATLOWAI/turbo-shrink#tab=t-method
- ComfyUI-Dials: https://github.com/matlowai/ComfyUI-Dials
- Codigo de investigacion DeTangle: https://github.com/matlowai/DeTangle
- Suite OOD 20 prompts: https://huggingface.co/spaces/MATLOWAI/turbo-shrink#suite=moss_exp17_ood20
- Tabla de verdad AdaLN: https://huggingface.co/spaces/MATLOWAI/turbo-shrink#suite=moss_exp4c_truth_table
- Poda y causalidad FFN-only: https://huggingface.co/spaces/MATLOWAI/turbo-shrink#suite=moss_exp3b_4s_speedup
- Basins DeTangle 265 KB: https://huggingface.co/spaces/MATLOWAI/turbo-shrink#suite=moss_exp7_detangle_265kb
- Showdown Sunset Beach: https://huggingface.co/spaces/MATLOWAI/turbo-shrink#suite=moss_beach_8arm
