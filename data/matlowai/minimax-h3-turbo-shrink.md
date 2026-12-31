# MATLOWAI/minimax-h3-turbo-shrink

## Resumen

MiniMax-H3 Turbo Shrink es una colección de LoRA de baja magnitud (del orden de kilobytes a decenas de megabytes) que se aplican sobre el modelo base MiniMax-H3, un modelo de generación de vídeo texto-a-vídeo de 22B de parámetros, para acelerar y afinar la inferencia en flujos de destilación existentes (LightX2V, FastVideo VSA, FastH3 8s v2, HyperFlow 14B, Pika Flex). Lo publica el usuario MATLOWAI en Hugging Face el 14 de diciembre de 2026, con el identificador `MATLOWAI/minimax-h3-turbo-shrink`, y el repositorio pesa 0,1 GB, coherente con la naturaleza de adaptadores ligeros y no con pesos completos.

El problema que resuelve es doble: por un lado, reduce drásticamente el tamaño de los LoRA de turbo destilación (por ejemplo, de 1.866 MB a 3,94 MiB en el caso `ref2v_4s` podado a `B28–49`, una reducción de 477×), aprovechando una colapso de rango 1 en los bloques tardíos de la red; por otro lado, corrige artefactos característicos del decodificador `ViT3DDecoder` de MiniMax-H3 (rejilla de unpatchify `16×16` disjunta, "bricking") y mejora la nitidez entre un 15 % y un 47 % en escenas HD. Es relevante ahora porque permite ejecutar generación de vídeo de alta resolución (1280×704) en tiempos de 55–70 s con adaptadores de pocos megabytes, sin necesidad de cargar checkpoints de casi 2 GB adicionales.

La ficha describe la colección de adaptadores, no el modelo base MiniMax-H3 completo: los parámetros del modelo base (22B) son los del checkpoint sobre el que se aplican los LoRA, y los datos propios de los adaptadores son el tamaño de fichero, los bloques objetivo y los modos de ejecución.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre el modelo base MiniMax-H3 (difusión vídeo/imagen, 22B, con decodificador `ViT3DDecoder`); adaptadores de rango 1 y de rango bajo (R1/R4) |
| Parametros totales | No disponible para los adaptadores; el modelo base MiniMax-H3 tiene 22B |
| Parametros activos | No disponible (no es un MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en pesos; los adaptadores se documentan para ejecución en `bf16` y en modo dinámico `int8_convrot` |
| Idiomas soportados | No disponibles |
| Licencia | `other`, heredada (`inherits-upstream-base-and-adapter-license`): sujeta a la licencia del modelo base aguas arriba y del adaptador original |
| Formato de pesos | LoRA (safetensors); repositorio de 0,1 GB; se usa vía ComfyUI y librería `minimax-h3` |

## Arquitectura y entrenamiento

Los artefactos publicados son LoRA adaptados sobre MiniMax-H3, un modelo de generación texto-a-vídeo de 22B. La técnica central del autor es el análisis de colapso de rango: seis de los ocho LoRA de turbo de 1,87 GB de MiniMax-H3 muestran un rango efectivo `PR = 1.00` a partir del bloque 26, con un pico de "kick" AdaLN (sin muestreo) en los bloques 43–44. Podando el LoRA `ref2v_4s` a los bloques `B28–49` en rango 1, el fichero pasa de 1.866 MB a 3,94 MiB (reducción de 477×) y la ejecución en modo `int8_convrot` con hooks dinámicos es 1,66× más rápida.

Sobre ese análisis se construyen varios componentes: `MiniJerkGuide v2` (4,0 MiB, bloques `B30+38+44`, `strength=0.85`, coste añadido de 0,1 s en el paso 1); un LoRA Pika Flex R4 de 21,4 MiB (reducción de 91× desde 1.956 MB), que iguala o supera en movimiento y diversidad al checkpoint completo de 1,96 GB y es 1,44× más rápido en modo `int8` con hooks dinámicos; un trío DeTangle "Zero-Hook" de 463 KiB que, compilado una vez sobre LightX2V, transfiere en zero-shot a FastVideo VSA, FastH3 8s v2 y al HyperFlow 14B remapeado de 47 bloques. En el pipeline de inferencia se añade un etapa LCM de 158 fotogramas (rejilla `17×9+5`, `K=3`) con `hold=4` a 12 fps para anime y `hold=2` a 24 fps completos para fantasía de acción real, junto con un nodo `H3AntiBrickVAEDecode` de unos 15 ms en GPU en float32 que corrige la rejilla de unpatchify `16×16` disjunta del `ViT3DDecoder` (`s16: 1,52 → 1,00`) emparejado con `MAIVideoOut crf=12`. También se documenta un generador binario de máscaras `H3AutoBurstInpaintMask` para reparación de extremidades en 86–91 s sin intervención humana.

No hay información sobre los datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO; los adaptadores son destilaciones y podas sobre checkpoints existentes, y el detalle metodológico remite a la web del autor.

## Capacidades

- Generación de vídeo texto-a-vídeo sobre MiniMax-H3 con inferencia rápida en 55–58 s (modo rápido) o 70 s (modo ultra-crisp HD según `ManualSigmas='0.65, 0.571429, 0.333333, 0.0'`).
- Generación de imagen con MiniMax-H3-Image en resolución nativa de 4 MP y 9,44 MP (escenas OOD de 20 imágenes y recortes 1:1 en `Exp 46B`).
- Control temporal por `hold`: 12 fps con `hold=4` para anime y 24 fps completos con `hold=2` para fantasía de acción real.
- De-smearing y corrección anti-bricking mediante `H3AntiBrickVAEDecode`, con rejilla VAE consistente (`s16` de 1,52 a 1,00) y salida a `crf=12`.
- Reparación automática de extremidades con máscara binaria `0/1` generada por `H3AutoBurstInpaintMask` (86–91 s).
- Transferencia zero-shot de adaptadores DeTangle entre distintos paradigmas de destilación (LightX2V, FastVideo VSA, FastH3 8s v2, HyperFlow 14B).
- Audio nativo intacto del paso 1 en las salidas de vídeo.
- Integración con ComfyUI mediante el repositorio `ComfyUI-Dials`.
- No hay constancia de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: son modelos de generación visual, no de texto conversacional.

## Casos de uso

- Generación de clips anime HD en producción: con `hold=4` a 12 fps y el guía `MiniJerkGuide v2`, se obtiene vídeo 1280×704 en 55–58 s, un tiempo compatible con colas interactivas de renderizado.
- Creación de vídeo de fantasía de acción real a 24 fps completos: con `hold=2` y la etapa LCM de 158 fotogramas se conserva cadencia completa sin aumentar el coste en más de ~15 s respecto al modo rápido.
- Superresolución estilística y sharpening en postproducción: aplicar los LoRA y el `H3AntiBrickVAEDecode` para eliminar la rejilla brick del decodificador y subir nitidez entre un 15 % y un 47 % en escenas vistas y no vistas.
- Corrección de artefactos anatómicos en vídeo generado: `H3AutoBurstInpaintMask` permite regenerar extremidades con máscaras binarias deterministas en 86–91 s, útil en pipelines que necesitan retoque automatizado sin revisión manual.
- Servidores de imagen multi-resolución: usar MiniMax-H3-Image para generar escenas nativas de 4 MP y recortes 9,44 MP 1:1, con los LoRA de spotless crops de la colección.
- Ahorro de memoria en despliegues ComfyUI: sustituir checkpoints LoRA de 1,87 GB por adaptadores de 3,94–21,4 MiB en máquinas con VRAM limitada, manteniendo calidad comparable en movimiento y diversidad.
- Portabilidad entre backends de destilación: el trío DeTangle de 463 KiB se aplica en LightX2V, FastVideo VSA, FastH3 8s v2 y HyperFlow 14B, lo que permite cambiar de pipeline sin recalibrar adaptadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos cuantitativos publicados son internos a la colección y no benchmark estándar: reducción de tamaño de 477× (1.866 MB → 3,94 MiB), aceleración de 1,66× en `int8_convrot` con hooks dinámicos, 91× de reducción en Pika Flex (1.956 MB → 21,4 MiB) con 1,44× de aceleración en modo `int8`, mejora de nitidez de +15 % a +47 % en 10 escenas HD no vistas, +30,9 % de pico de des-enfoque en Native HD 1280×704 con DeRoPE temporal, 53,6× de "quietud" de late-step en LightX2V, y métricas OOD DINO y CLIP de otras familias de la colección (no de este repositorio).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita para el modelo base de 22B; los adaptadores ocupan de 463 KiB a 21,4 MiB, por lo que no añaden VRAM significativa respecto a MiniMax-H3.
- GPU recomendadas: el material menciona ejecución en GPU en float32 para el nodo `H3AntiBrickVAEDecode` (~15 ms) y modo `int8_convrot`, pero no especifica modelos concretos (A100, H100, RTX 4090, etc.); no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI (repositorio `ComfyUI-Dials`), librería `minimax-h3`; la colección se apoya en los pipelines LightX2V, FastVideo VSA, FastH3 8s v2 y HyperFlow 14B.
- Latencia y throughput: 55–58 s por clip 1280×704 en modo rápido (`hold=4`, 12 fps), 70 s en modo ultra-crisp HD, 86–91 s para reparación con `H3AutoBurstInpaintMask`; no se especifican GPU ni hardware de referencia.

## Comparativa con modelos similares

No hay modelos comparables publicados en la información disponible (se desconoce si existen adaptadores equivalentes para MiniMax-H3 fuera de la colección del autor).

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3 Turbo Shrink (este repo) | Adaptadores 463 KiB–21,4 MiB sobre base 22B | No disponible | 55–70 s por clip HD 1280×704, nitidez +15 %..+47 % | `other` (heredada del base y del adaptador) | Público en Hugging Face, 1.247 descargas, 1 like |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia `other` con nombre `inherits-upstream-base-and-adapter-license`: el uso comercial depende íntegramente de las condiciones del modelo base MiniMax-H3 y del adaptador original, que no se detallan en la model card; hay que verificar las licencias aguas arriba antes de usar en producción.
- Los resultados se presentan como evaluación "eyeballed" (inspección visual del autor) con métricas propias (DINO, CLIP, nitidez) sobre conjuntos OOD internos; no hay benchmarks estándar ni validación por terceros.
- Riesgo de alucinación visual y de artefactos propios de los modelos de difusión: el propio autor documenta el bricking del decodificador `ViT3DDecoder` y el peaking de AdaLN en bloques 43–44, que las palancas publicadas mitigan pero no eliminan por completo.
- Las cifras de tiempo (55–70 s, 86–91 s) y de aceleración (1,44×, 1,66×) están ligadas a modos específicos (`int8_convrot`, hooks dinámicos, `hold`, sigmas manuales) y pueden no trasladarse a otros backends o hardware.
- Compatibilidad restringida: los adaptadores están pensados para la librería `minimax-h3` y ComfyUI; no hay formatos alternativos publicados.
- No soporta texto conversacional, tool calling ni agentes: es un pipeline de generación visual.
- El repositorio es reciente (creado el 14 de diciembre de 2026 y actualizado el 31 de diciembre de 2026) y tiene poca validación de la comunidad (1 like, 1.247 descargas).
- La model card contiene nombres de parámetros y experimentos no documentados de forma exhaustiva fuera de la web del autor; conviene reproducir los resultados en la propia instalación antes de adoptar los ajustes recomendados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MATLOWAI/minimax-h3-turbo-shrink
- Espacio interactivo A/B de la colección Turbo Shrink: https://huggingface.co/spaces/MATLOWAI/turbo-shrink
- Pestaña de metodología: https://huggingface.co/spaces/MATLOWAI/turbo-shrink#tab=t-method
- ComfyUI-Dials: https://github.com/matlowai/ComfyUI-Dials
- Código de investigación DeTangle: https://github.com/matlowai/DeTangle
- Repositorio Ideogram 4.6 Turbo Shrink: https://huggingface.co/MATLOWAI/ideogram-4.6-turbo-shrink
- Repositorio MOSS-Image Turbo Shrink: https://huggingface.co/MATLOWAI/moss-image-turbo-shrink
- Repositorio Krea 2 Turbo Shrink: https://huggingface.co/MATLOWAI/krea-2-turbo-shrink
- Repositorio Z-Image Turbo Shrink: https://huggingface.co/MATLOWAI/z-image-turbo-shrink
- Repositorio LTX-2.5 Turbo Shrink: https://huggingface.co/MATLOWAI/ltx-2.5-turbo-shrink
- Repositorio Qwen-Image 2.1 Turbo Shrink: https://huggingface.co/MATLOWAI/qwen-image-2.1-turbo-shrink
- Repositorio FLUX.2-Klein Turbo Shrink: https://huggingface.co/MATLOWAI/flux2-klein-9b-turbo-shrink
- Reproductor de vídeo HD 768p DeRoPE: https://huggingface.co/spaces/MATLOWAI/turbo-shrink#tab=t-derope&derope=hd768
- Comparativa Pika 21 MB DeRoPE: https://huggingface.co/spaces/MATLOWAI/turbo-shrink#tab=t-derope&derope=pika3
- Comparativa HyperFlow 14B: https://huggingface.co/spaces/MATLOWAI/turbo-shrink#tab=t-derope&derope=hfcal
- Pareto OOD de H3 22B (Exp 38): https://huggingface.co/spaces/MATLOWAI/turbo-shrink#suite=h3_exp38_vid_ood12
- Showdown de calidad 5 pasos (Exp 21): https://huggingface.co/spaces/MATLOWAI/turbo-shrink#suite=h3_exp21_vid_graft
- Pareto OOD 4 MP de H3-Image (Exp 36): https://huggingface.co/spaces/MATLOWAI/turbo-shrink#suite=h3img_exp36_4mp_ood20
- Recortes 1:1 de 9,44 MP (Exp 46B): https://huggingface.co/spaces/MATLOWAI/turbo-shrink#suite=h3img_exp46b_9mp_calibrated
- Galería de escenas anime y fantasía de acción real: https://huggingface.co/spaces/MATLOWAI/turbo-shrink#tab=t-gems
