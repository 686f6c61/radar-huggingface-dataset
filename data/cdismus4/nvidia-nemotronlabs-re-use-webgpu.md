# cdismus4/NVIDIA-NemotronLabs-RE-USE-WebGPU

## Resumen

NVIDIA-NemotronLabs-RE-USE-WebGPU es un port del modelo de mejora de voz `nvidia/NVIDIA-NemotronLabs-RE-USE` de NVIDIA al entorno WebGPU, desarrollado por el usuario cdismus4 (proyecto Voivent). El modelo original es una red SEMamba (Mamba bidireccional tiempo-frecuencia) de 30 bloques y 9,6 millones de parametros que realiza mejora universal de voz: eliminacion de ruido, desreverberacion, eliminacion de clipping y restauracion de ancho de banda. Este port reempaqueta el checkpoint original en un binario hibrido FP16/FP32 de 21,1 MB y ejecuta la inferencia mediante shaders WGSL escritos a mano, sin dependencias de ONNX Runtime, PyTorch ni Python.

La relevancia de este proyecto reside en que resuelve dos problemas tecnicos concretos que impiden ejecutar modelos Mamba/SSM en navegador: la imposibilidad de exportar los kernels CUDA de `mamba-ssm` a un grafo ONNX estatico eficiente, y el limite de `maxComputeWorkgroupsPerDimension = 65.535` que imponen las GPU moviles (Adreno, Mali, Apple GPU) y que hace fallar los dispatches 1D sobre espectrogramas densos. El resultado es un modelo de audio-audio que corre integramente en el dispositivo, tanto en escritorio como en movil.

El modelo esta pensado para limpieza de voz en flujos de produccion musical (el autor lo integra en su DAW movil Voivent Satellite) y para cualquier aplicacion web que necesite procesar audio sin enviar datos a un servidor. Soporta ingles y japones segun los metadatos, y se distribuye bajo licencia OpenMDW-1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SEMamba: 30 bloques Mamba bidireccionales tiempo-frecuencia (SSM selectivo), `hid_feature=64`, `d_state=16`, `d_conv=4`, `expand=4`, `d_inner=256` |
| Parametros totales | 9.607.747 (1.416 tensores) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, procesa espectrogramas; no aplica ventana de tokens de texto) |
| Tipos de cuantizacion | Hibrida FP16/FP32: 437 tensores grandes en FP16, 979 tensores criticos en FP32; checkpoint original en FP32 |
| Idiomas soportados | en, ja |
| Licencia | OpenMDW-1.1 (Open Model License Agreement) |
| Formato de pesos | Binario propietario `nvidia-reuse-fp16.bin` (cabecera magica "REUS" + directorio JSON de tensores + payload contiguo); checkpoint base en PyTorch; no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es una red SEMamba, una variante de Mamba (State Space Model selectivo) adaptada al dominio tiempo-frecuencia con procesamiento bidireccional. Consta de 30 bloques que operan sobre representaciones espectrales, con dimension oculta de 64, estado SSM de 16, convolucion depthwise de 4 y expansion interna de 256. La bidireccionalidad permite al modelo considerar contexto temporal en ambos sentidos del espectrograma, lo que resulta adecuado para tareas de restauracion de audio donde la informacion futura y pasada son igualmente relevantes.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de horas de audio utilizadas, la composicion del corpus ni si hubo etapas de ajuste fino supervisado o preferencias. El checkpoint original (`clean_data_ckpt`) pesa 38,4 MB en FP32. La innovacion tecnica de este port no esta en el entrenamiento sino en la implementacion: los 60 bloques Mamba (120 pasadas direccionales) se ejecutan con solo 4 pipelines WGSL fusionados, reutilizados mediante offsets de `GPUBuffer` alineados a 256 bytes (555.776 bytes por bloque), lo que evita recompilaciones de shaders. El binario separa tensores por criticidad numerica: las proyecciones y convoluciones 2D van en FP16, mientras que `A_log`, `D`, `dt_proj`, convoluciones depthwise, biases y normalizaciones se mantienen en FP32 para preservar la estabilidad de la recurrencia del estado SSM. `A_log` se pre-exponentia a `A = -exp(A_log)` en la inicializacion.

## Capacidades

- Mejora de voz universal en una sola pasada: eliminacion de ruido, desreverberacion, eliminacion de clipping y restauracion de ancho de banda.
- Procesamiento audio-a-audio sobre espectrogramas, sin transcripcion ni generacion de texto.
- Ejecucion 100% on-device en navegador mediante WebGPU, con fallback automatico a Web Worker en CPU si WebGPU no esta disponible.
- Compatibilidad con GPU moviles modernas (Adreno, Mali, Apple GPU) gracias al dispatch 2D de workgroups limitado a 65.535 por dimension.
- Soporte declarado de ingles y japones.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente de senal de audio.
- No dispone de modo thinking, vision ni audio de entrada distinto del audio a mejorar.

## Casos de uso

- Limpieza de voces en produccion musical movil: integrado en el DAW Voivent Satellite, permite aplicar limpieza vocal con un toque directamente en el dispositivo, sin subir pistas a un servidor y sin latencia de red.
- Edicion de podcast y locucion en el navegador: un editor web puede cargar el binario de 21 MB y aplicar desreverberacion y denoising a grabaciones de invitados remotos antes de la mezcla final.
- Restauracion de archivos de audio historicos o de baja calidad: la capacidad de declipping y restauracion de ancho de banda permite recuperar grabaciones saturdas o con codecs agresivos sin herramientas de escritorio.
- Preprocesado en pipelines de ASR: limpiar la senal antes de enviarla a un motor de reconocimiento de voz reduce errores en entornos ruidosos, y al ejecutarse en el cliente se evita transmitir audio crudo.
- Videollamadas y notas de voz en aplicaciones web: mejora en tiempo de captura o post-proceso de mensajes de voz grabados en el navegador, con procesamiento local que preserva la privacidad.
- Aplicaciones de accesibilidad: mejora de audio para personas con dificultades auditivas en contenido web, aplicando denoising y restauracion de banda antes de la reproduccion.
- Demostraciones y prototipado sin infraestructura: investigadores pueden evaluar el modelo en cualquier navegador con WebGPU sin instalar CUDA, PyTorch ni dependencias de Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas objetivas (PESQ, STOI, SI-SDR, DNSMOS ni similares) ni comparaciones cuantitativas con otros modelos de mejora de voz. Tampoco se documentan latencias ni throughput medidos en los dispositivos soportados.

## Requisitos de hardware

- VRAM estimada: el binario de pesos ocupa 21,1 MB; con buffers de activacion y estado SSM el consumo deberia mantenerse en el rango de decenas a pocos cientos de MB, aunque no se proporcionan cifras exactas.
- GPU de escritorio compatibles: NVIDIA RTX, AMD Radeon, Intel Arc y Apple Silicon M1-M5 mediante Chrome, Edge, Safari 26+ o Firefox con WebGPU.
- GPU moviles compatibles: Snapdragon 8 Elite y generaciones recientes de Adreno, Google Tensor G3-G5, y GPU Apple en iOS/iPadOS 26+ con Safari 26+.
- Cabe en cualquier GPU de consumo con soporte WebGPU; no requiere GPU de datacenter (A100, H100) porque el objetivo es ejecucion en cliente.
- Opciones de despliegue: exclusivamente navegador mediante WebGPU y shaders WGSL; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Fallback: Web Worker en CPU cuando WebGPU no esta disponible, con rendimiento presumiblemente mucho menor (no cuantificado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Entorno de ejecucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-NemotronLabs-RE-USE-WebGPU (este) | 9,6 M | SEMamba audio-audio | Navegador (WebGPU/WGSL) | OpenMDW-1.1 | Hugging Face, demo web |
| nvidia/NVIDIA-NemotronLabs-RE-USE | 9,6 M | SEMamba audio-audio | PyTorch/CUDA | OpenMDW-1.1 | Hugging Face |
| Alternativas de mejora de voz en navegador | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables de la misma categoria (mejora de voz on-device en navegador) en la documentacion proporcionada, por lo que la comparativa se limita al modelo base del que deriva este port.

## Limitaciones y advertencias

- No se han publicado evaluaciones de sesgo; al ser un modelo de audio, los riesgos de sesgo se relacionan con el tipo de voces y condiciones acusticas representadas en el entrenamiento, dato no disponible.
- Riesgo de artefactos o sobre-suavizado en la senal mejorada: la cuantizacion hibrida FP16/FP32 y la ausencia de metricas publicadas impiden descartar degradacion perceptible en casos limite.
- La licencia OpenMDW-1.1 impone condiciones especificas para uso comercial; debe revisarse el texto completo antes de integrarlo en productos.
- El modelo solo declara soporte de ingles y japones; su comportamiento con otras lenguas no esta documentado.
- Depende de WebGPU: en navegadores o dispositivos sin soporte, el fallback a CPU puede ser demasiado lento para uso interactivo.
- El formato de pesos es propietario (binario "REUS"), lo que limita la portabilidad a otros runtimes distintos del motor WGSL incluido.
- El repositorio tiene un tamano declarado de 0.0 GB en Hugging Face, lo que sugiere que los pesos podrian no estar alojados en el repo o gestionarse por separado; conviene verificar la disponibilidad real de `nvidia-reuse-fp16.bin`.
- Proyecto de un autor individual (cdismus4) con 28 descargas y 1 like en el momento de la consulta: madurez y mantenimiento no garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cdismus4/NVIDIA-NemotronLabs-RE-USE-WebGPU
- Modelo base: https://huggingface.co/nvidia/NVIDIA-NemotronLabs-RE-USE
- Demo interactiva (PC y movil WebGPU): https://daw.voivent.com/lab/reuse
- Producto Voivent DAW Satellite: https://daw.voivent.com/satellite
- Licencia OpenMDW-1.1 (SPDX): https://spdx.org/licenses/OpenMDW-1.1.html
