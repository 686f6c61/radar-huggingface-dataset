# AI-KSK/10eros-beta5-dual-workflows-307

## Resumen

10Eros Beta5 Dual Workflows 307 es un repositorio publicado en Hugging Face por el usuario AI-KSK que no contiene pesos de un modelo de lenguaje propiamente dicho, sino dos flujos de trabajo JSON independientes para ComfyUI orientados a la refinación de vídeo generado con la familia MiniMax H3. El repositorio se presenta como un paquete de configuración reproducible (workflows, covers y referencias a LoRAs y VAEs) en lugar de un checkpoint entrenado, y su propio autor advierte que ambos flujos son borradores locales pendientes de revisión humana y que no son presets intercambiables entre sí.

El primer flujo, "Two-Pass Native-AV Refinement", plantea una ruta de refinamiento en dos pasadas con tres cargadores de imagen de referencia activos, upscaling latente aprendido (escala 1,5) y decodificación final de vídeo refinado más audio generado a 24 fps, H.265, yuv420p10le y CRF 22. El segundo, "SelfLift Source-Audio Conditioning", se centra en el acondicionamiento con audio fuente recortado (VAE-encoded, máscara de ruido cero) concatenado con la parte de vídeo de la plantilla de referencia, con salida de vídeo H.264 a CRF 12 y audio fuente entregado directamente a VHS.

La relevancia de esta ficha es limitada desde el punto de vista de modelos de lenguaje: no hay pipeline declarado, no hay licencia declarada, no hay idiomas declarados y el tamaño del repositorio es de 0,0 GB, lo que confirma que no se distribuyen pesos. Su interés práctico reside en documentar una configuración de inferencia para MiniMax H3 con LoRAs concretas y en las advertencias explícitas del autor sobre enlaces obsoletos, rutas de guardado múltiples y ausencia de verificación de resultados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio contiene workflows de ComfyUI para MiniMax H3, no pesos de un modelo) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible como modelo; los workflows referencian artefactos int8, nvfp4_awq, fp16 y fp32 (VAEs y codificadores) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (el autor indica que no existe licencia comercial global para workflows, nodos, modelos, LoRAs, imágenes, sonido y covers) |
| Formato de pesos | no disponible como pesos; el repositorio contiene archivos JSON de workflow y PNG de portada, con referencias a archivos .safetensors externos |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, sino de un paquete de dos grafos de ComfyUI que orquestan modelos de terceros. El flujo 01 utiliza tres cargadores de imagen de referencia activos, con las rutas de first/last-frame, vídeo fuente y audio fuente en bypass, y acondicionamiento nativo AUTO. Las dimensiones gruesas provienen de una relación 4:3, 1 MP y múltiplo de 32, y un upscaler latente aprendido con scale_by 1,5 proporciona las dimensiones refinadas; el autor aclara que los valores 736×416 y 1344×768 no son la especificación efectiva de resolución. El control de duración de 10 alcanza una expresión de alineación que da 243 frames solicitados aritméticamente, pero 243/24 = 10,125 segundos no es una duración de vídeo medida.

El flujo 02 conecta dos imágenes y usa un ResolutionSelector de 3:4, 1,5 MP y múltiplo de 32. TrimAudioDuration almacena start_index 14,63 y duration 20,46 (no un par inicio/fin), y el audio recortado se codifica con VAE, recibe una máscara de ruido cero y se concatena con la parte de vídeo de la plantilla de referencia antes del muestreo. La longitud de audio reportada pasa por una salida INT antes de la fórmula de frames, que alinea a 17n+5 y luego suma 24; el autor ofrece entradas ilustrativas 5/10/20 que dan 148/267/505 y advierte que no son salidas observadas. No hay NFE, velocidad ni memoria medidas, ni evidencia de entrenamiento, RLHF o DPO.

## Capacidades

- Orquestación de refinamiento de vídeo en dos pasadas con upscaling latente aprendido entre la pasada gruesa y la de refinado.
- Carga y uso de tres imágenes de referencia simultáneas en el flujo 01, con acondicionamiento nativo AUTO.
- Decodificación conjunta de vídeo refinado y audio generado en el flujo 01 (VHS 24 fps, H.265, yuv420p10le, CRF 22).
- Acondicionamiento con audio fuente recortado y codificado por VAE en el flujo 02, concatenado con la parte de vídeo de la plantilla de referencia.
- Salida de vídeo H.264 a CRF 12 en el flujo 02, con audio fuente recortado entregado directamente a VHS y trim_to_audio=false.
- Uso de LoRAs de estilización y reparación: Combat, aesthetic, FrameRush, Motion Repair y LMS, con pesos distintos por pasada.
- Programación de muestreo con Euler y parámetros SelfLift (CFG 1, transition 3, lowres_scale 0,5, rho 0, w_min 0,5, w_max 1) en el flujo 02.
- No se declaran capacidades de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo.

## Casos de uso

- Refinamiento de cara y piel en vídeo generado: el flujo 01 aplica una segunda pasada con pesos de refinado (Combat 0,49, aesthetic 0,5, FrameRush 0,5, Motion Repair 0,2, LMS 0,3) sobre un latente previamente escalado 1,5×, pensado para reducir el aspecto "aceitoso" en primeros planos; el autor advierte que las etiquetas no garantizan de-oiling ni preservación de identidad y que no hay ruta dedicada de face-crop/stitch.
- Generación de vídeo con audio nativo: el flujo 01 decodifica vídeo refinado y audio generado en la misma salida, útil para prototipos de clips cortos con banda sonora; conviene inspeccionar las dos ramas adicionales de decode/create/save porque hay varios destinos de guardado activos.
- Digital humano o talking head a partir de audio fuente: el flujo 02 recorta un fragmento de audio (por ejemplo, start_index 14,63 s y duración 20,46 s), lo codifica con VAE y lo concatena con la referencia visual para condicionar el muestreo; es adecuado para experimentar con sincronización labial, aunque el autor no certifica bit-perfect audio ni lip-sync correcto.
- Iteración de estilización con LoRAs: los flujos permiten comparar combinaciones de Combat, aesthetic, FrameRush y Motion Repair entre la pasada gruesa y la de refinado, con Turbo y ExposureSlider en bypass, para ajustar el aspecto visual antes de fijar una configuración.
- Investigación reproducible de grafos ComfyUI: al publicarse los JSON y las portadas, sirve como referencia para estudiar cómo se encadenan upscaler latente 3D, VAEs de vídeo y audio, y codificadores Qwen3-VL en un pipeline MiniMax H3.
- Auditoría de importación de workflows: el propio autor documenta siete referencias de salida obsoletas en el lado productor y cuatro en el flujo 01, lo que convierte el repositorio en un caso práctico para probar herramientas de validación de grafos antes de ejecutar en producción.
- Base para un pipeline interno de postproducción: los ajustes de VHS (24 fps, H.265, yuv420p10le, CRF 22 en el flujo 01; H.264, CRF 12 en el flujo 02) pueden servir de punto de partida para integrar el refinado en un sistema de renderizado por lotes, siempre que se revisen los enlaces obsoletos al importar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se incluye ninguna inferencia nueva, revisión visual o de audio, medición de tiempos ni aceptación de licencia, y que no se hace ninguna afirmación real de NFE, velocidad o memoria.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio no incluye pesos ni mediciones; los artefactos referenciados (VAEs fp16/fp32, upscaler 3D fp16, codificador Qwen3-VL de 32B en nvfp4_awq e int8_convrot, checkpoint int8) condicionan el consumo, pero no se aporta cifra alguna.
- GPU recomendadas: no disponible. No se documenta ninguna GPU probada.
- Compatibilidad con GPU de consumo: no disponible. No se confirma que quepa en ninguna GPU consumer concreta.
- Opciones de despliegue: ComfyUI, a partir de los dos workflows JSON; se referencian nodos VHS para la codificación de salida. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. El autor evita explícitamente cualquier afirmación de velocidad o memoria.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría, y el repositorio no distribuye pesos que permitan una comparación de parámetros, contexto o rendimiento con alternativas.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo: tamaño de 0,0 GB, sin pipeline declarado, sin licencia declarada y sin idiomas declarados.
- Ambos flujos son borradores locales pendientes de revisión humana y no son presets intercambiables; el autor pide elegir deliberadamente la ruta de audio y muestreo.
- Siete referencias de salida del lado productor están obsoletas (cuatro en el flujo 01 y tres en el flujo 02) y deben revisarse al importar; no se promete reparación silenciosa ni certificación en tiempo de ejecución.
- Las portadas seleccionadas no son resultados generados verificados.
- Las etiquetas de las LoRAs (Combat, aesthetic, FrameRush, Motion Repair, LMS) no demuestran de-oiling, restauración facial ni preservación de identidad, y no existe una ruta dedicada de face-crop/stitch.
- El audio generado en el flujo 01 no es un passthrough del audio fuente; en el flujo 02 no hay nodo explícito de recorte posterior a la decodificación y no se garantiza audio bit-perfect, lip-sync correcto ni igual duración de pistas.
- No se verifica la sincronización entre duración fuente fraccionaria, padding y salida; las cifras de frames ofrecidas son ilustrativas, no observadas.
- El flujo 01 tiene dos ramas adicionales de decode/create/save activas, por lo que hay que inspeccionar todos los destinos de guardado; las opciones del wrapper de Stage2 no son los ajustes principales de VHS.
- Los controles de paridad 9/4/5 y los knobs de tail, time-bias, STG y restart están desactivados pese a tener valores distintos de cero; la salida sigma antigua de 8 pasos del sampler base no se usa.
- No existe licencia comercial global: los derechos de workflow, nodos, modelos, LoRAs, imágenes, sonido y covers deben comprobarse por separado, y los pesos y medios externos no se incluyen en el repositorio.
- El tutorial enlazado por el autor no está verificado en vivo.
- Riesgo de alucinación y sesgos: no disponible, al no tratarse de un modelo de lenguaje con comportamiento descrito.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/10eros-beta5-dual-workflows-307
- Workflow 01 (JSON): workflows/10Eros+Beta5+++FL2VA_Ref2VA小脸去油二采精修流+++.json
- Portada 01 (PNG): covers/10Eros+Beta5+++FL2VA_Ref2VA小脸去油二采精修流+++.png
- Workflow 02 (JSON): workflows/10Eros+Beta5+SelfLift音频数字人精修流.json
- Portada 02 (PNG): covers/10Eros+Beta5+SelfLift音频数字人精修流.png
- Tutorial citado por el autor (no verificado en vivo): https://www.youtube.com/watch?v=KjHrHot5un8
- Entry point RunningHub internacional (flujo 01): https://www.runninghub.ai/post/21016984070009692
