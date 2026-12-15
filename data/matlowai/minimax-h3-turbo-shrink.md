# MATLOWAI/minimax-h3-turbo-shrink

## Resumen

MiniMax-H3 Turbo Shrink es una colección de adaptadores LoRA de bajo rango publicada por MATLOWAI sobre el modelo base MiniMax-H3 (22B parámetros, pipeline text-to-video). Los adaptadores están diseñados para ComfyUI y comprimen drásticamente los LoRAs originales de destilación turbo de MiniMax-H3: por ejemplo, un LoRA de 1.866 MB se reduce a 3,94 MiB (477×), y el adaptador Pika Flex de 1.956 MB pasa a 21,4 MiB (91×). El repositorio ocupa 0,1 GB e incluye además guías de aceleración ("MiniJerkGuide v2", 4,0 MiB), técnicas de "DeTangle" y "DeRoPE", y utilidades para decodificación de vídeo sin artefactos de rejilla.

El interés del proyecto radica en que permite ejecutar generación de vídeo de alta definición (1280×704, 768p) en tiempos de 55–70 segundos con un modelo de 22B, manteniendo el audio nativo del paso 1 y mejorando la nitidez entre un +15% y un +47% según el autor. La licencia es "other" y hereda las condiciones del modelo base y del adaptador original, por lo que su uso comercial depende de las licencias upstream de MiniMax-H3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre MiniMax-H3, modelo de difusión de vídeo de 22B parámetros |
| Parametros totales | 22B (modelo base MiniMax-H3); los LoRA individuales van de ~463 KiB a 21,4 MiB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 con "dynamic-hook mode" (mencionado en la model card); bf16 para los pesos del adaptador |
| Idiomas soportados | no disponible |
| Licencia | other (hereda la licencia del modelo base y del adaptador upstream) |
| Formato de pesos | safetensors (inferido del tag LoRA y del tamaño del repo; no confirmado en la model card) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo completo, sino una familia de adaptadores LoRA y utilidades auxiliares para MiniMax-H3, un modelo de difusión de vídeo de 22B parámetros. Los LoRA se obtienen mediante poda de rango: el autor detecta que seis de ocho LoRAs turbo de 1,87 GB colapsan a rango 1 (PR = 1,00) a partir del bloque 26, con un pico de "AdaLN kick" en los bloques 43–44. Al podar el LoRA `ref2v_4s` a los bloques 28–49 con rango 1, el tamaño baja de 1.866 MB a 3,94 MiB (477× menor) y la inferencia es 1,66× más rápida en modo int8 con hooks dinámicos.

El repositorio también incluye componentes de "DeTangle" (un trío de LoRA de 463 KiB que, según el autor, transfiere zero-shot entre cuatro paradigmas de destilación: LightX2V, FastVideo VSA, FastH3 8s v2 y HyperFlow) y de "DeRoPE" (corrección de posición rotacional para vídeo HD 768p). Además, se aporta `H3AntiBrickVAEDecode`, un nodo de decodificación VAEDecode en float32 (~15 ms) que corrige la rejilla de unpatchify 16×16 del `ViT3DDecoder` de MiniMax-H3 (s16: 1,52 → 1,00), combinado con `MAIVideoOut crf=12`.

## Capacidades

- Generación de vídeo text-to-video con el modelo base MiniMax-H3 (22B).
- Aplicación de LoRA de destilación turbo para reducir pasos de muestreo (por ejemplo, 2 pasos en algunos adaptadores).
- Etapa 2 LCM ligera (`K=3`, `hold=4` a 12 fps para anime; `hold=2` a 24 fps para fantasía live-action).
- Audio nativo del paso 1 preservado sin modificar.
- Reparación de extremidades mediante máscara binaria `H3AutoBurstInpaintMask` (86–91 s, según el autor).
- Corrección de artefactos ("AntiBrick") y mejora de nitidez (+15% a +47% en 10 escenas HD no vistas).
- Compatibilidad con ComfyUI mediante los nodos `ComfyUI-Dials`.
- Capacidades de imagen: el repositorio menciona variantes para imagen 4MP y 9,44MP (Exp 36 y Exp 46B).
- No se documentan capacidades de tool calling, agentes ni multilingüismo; el pipeline es text-to-video.

## Casos de uso

- Generación rápida de vídeo HD en producción: con los LoRA turbo podados se pueden generar clips de 1280×704 en 55–70 segundos, lo que hace viable la iteración interactiva en flujos de creación de contenido.
- Animación de estilo anime a 12 fps: la combinación `MiniJerkGuide v2` + LCM `hold=4` está optimizada para escenas de anime con bordes nítidos y sin "bricking".
- Vídeo live-action fantástico a 24 fps: con `hold=2` se obtiene la tasa completa de 24 fps manteniendo el audio nativo del paso 1.
- Post-procesado de vídeo generado: el nodo `H3AntiBrickVAEDecode` corrige los artefactos de rejilla del decodificador ViT3D, útil en pipelines que ya generan con MiniMax-H3 y quieren mejorar la calidad sin regenerar.
- Reparación de extremidades en tomas generadas: `H3AutoBurstInpaintMask` permite enmascarar y regenerar zonas concretas (manos, brazos) en 86–91 s.
- Evaluación comparativa de LoRA de destilación: los adaptadores podados permiten probar múltiples paradigmas (LightX2V, FastVideo VSA, FastH3, HyperFlow) con un único conjunto de pesos de 463 KiB.
- Generación de imagen de alta resolución: las variantes de imagen 4MP y 9,44MP permiten generar stills de alta resolución dentro del mismo ecosistema MiniMax-H3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, VBench, etc.) en la información disponible. El autor reporta métricas internas cualitativas y cuantitativas parciales:

| Metrica | Valor reportado |
|---|---|
| Compresion LoRA `ref2v_4s` (B28–49 R1) | 1.866 MB → 3,94 MiB (477×) |
| Compresion Pika Flex R4 | 1.956 MB → 21,4 MiB (91×) |
| Aceleracion en modo int8 dynamic-hook | 1,66× (ref2v), 1,44× (Pika Flex) |
| Mejora de nitidez en 10 escenas HD no vistas | +15% a +47% |
| Tiempo de generacion HD 1280×704 | 55–58 s (rapido) / 70 s (ultra-crisp) |
| Reparacion de extremidades con mascara binaria | 86–91 s |
| Correccion de rejilla ViT3D (s16) | 1,52 → 1,00 |
| Transferencia zero-shot del trio DeTangle | 4 paradigmas de destilacion |

Estos datos provienen exclusivamente de la model card del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El modelo base MiniMax-H3 tiene 22B parámetros; en bf16 requeriría del orden de 44 GB solo para pesos, por lo que no cabe en GPU de consumo sin cuantización. El modo int8 mencionado en la model card reduciría el requisito aproximadamente a la mitad.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño del modelo base (22B) y el pipeline de vídeo, se espera que requiera GPUs de datacenter (A100 80 GB, H100) o, como mínimo, GPUs de gama alta con 24 GB o más en cuantización agresiva; el autor no lo confirma.
- Cabe en consumer GPU: no disponible. El repositorio en sí ocupa 0,1 GB, pero el modelo base MiniMax-H3 no se distribuye aquí.
- Opciones de despliegue: ComfyUI (con los nodos `ComfyUI-Dials`), modo int8 con dynamic hooks. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión de vídeo).
- Latencia y throughput: 55–58 s por clip HD 1280×704 en modo rápido y 70 s en modo ultra-crisp, según el autor; no se especifica el hardware empleado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3 Turbo Shrink (este repo) | LoRA sobre base 22B | no disponible | 55–70 s por clip HD; +15–47% nitidez (autor) | other (hereda upstream) | Hugging Face, 0 descargas, 0 likes |
| LTX-2.5 Turbo Shrink (MATLOWAI) | LoRA sobre base 22B audio-visual | no disponible | 14,8 s joint 2× HD DeRoPE (autor) | other (hereda upstream) | Hugging Face |
| Krea 2 Turbo Shrink (MATLOWAI) | LoRA sobre base 13B | no disponible | 9,1–31 MB delta LoRA (autor) | other (hereda upstream) | Hugging Face |
| MiniMax-H3 base (upstream) | 22B | no disponible | referencia de los LoRA | licencia upstream | Hugging Face (upstream) |

La comparativa se limita a modelos de la misma colección Turbo Shrink y al modelo base; no se dispone de datos de benchmarks comunes que permitan una comparación cuantitativa rigurosa con alternativas como Wan, HunyuanVideo o CogVideoX.

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente de los resultados reportados.
- Todos los datos de rendimiento (+15–47% nitidez, 55–70 s, 477× compresión) provienen exclusivamente de la model card del autor y no están verificados por terceros.
- Licencia "other" que hereda las condiciones del modelo base MiniMax-H3 y del adaptador upstream: es imprescindible revisar ambas licencias antes de cualquier uso comercial.
- El repositorio no contiene el modelo base MiniMax-H3 (22B), solo adaptadores LoRA y utilidades; el usuario debe obtener el base por separado y asumir sus requisitos de hardware.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinación.
- El pipeline es text-to-video; no se documentan capacidades de razonamiento, código, tool calling ni agentes.
- La terminología de la model card ("MiniJerkGuide", "AntiBrick", "DeTangle", "DeRoPE", "AdaLN kick") es propia del autor y carece de definiciones formales o publicación revisada por pares.
- Los tiempos de inferencia no especifican la GPU empleada, por lo que no son directamente comparables.
- Riesgo de dependencia de una versión concreta de ComfyUI y de los nodos `ComfyUI-Dials` para reproducir los resultados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MATLOWAI/minimax-h3-turbo-shrink
- Space interactivo Turbo Shrink: https://huggingface.co/spaces/MATLOWAI/turbo-shrink
- Metodología: https://huggingface.co/spaces/MATLOWAI/turbo-shrink#tab=t-method
- ComfyUI-Dials: https://github.com/matlowai/ComfyUI-Dials
- Código de investigación DeTangle: https://github.com/matlowai/DeTangle
- Repositorios de la colección: ideogram-4.6-turbo-shrink, moss-image-turbo-shrink, krea-2-turbo-shrink, z-image-turbo-shrink, ltx-2.5-turbo-shrink, qwen-image-2.1-turbo-shrink, flux2-klein-9b-turbo-shrink (todos bajo https://huggingface.co/MATLOWAI/)
