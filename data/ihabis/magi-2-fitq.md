# IHaBiS/MAGI-2-FITQ

## Resumen

MAGI-2-FITQ es una distribucion cuantizada de `sand-ai/MAGI-2`, un Diffusion Transformer de 482.000 millones de parametros (482B) para generacion conjunta de audio y video a partir de texto. La publica el usuario IHaBiS de Hugging Face, aplicando la metodologia FITQ 2.0 (una cuantizacion con asignacion de precision mixta por sensibilidad) que reduce el checkpoint BF16 original de aproximadamente 960 GB a 152,26 GB (141,80 GiB), una compresion de unas 6,3 veces con un presupuesto objetivo de 2,25 bits por peso (bpw).

El interes practico de esta distribucion es que acercan un modelo de video de escala 482B al hardware de consumo: incluye nodos personalizados para ComfyUI y un cargador con carga en streaming desde NVMe por `os.pread`, de modo que puede ejecutarse con tarjetas de 4-6 GB de VRAM apoyandose en RAM del sistema (32 GB) y almacenamiento NVMe, o en modo residente si se dispone de 192 GB o mas de RAM. El modelo base es un Transformer de difusion con 40 capas, 4 densas y 36 capas MoE latent multi-cabeza con 16 cabezas y 256 expertos por cabeza y `top_k=4`, y flujo de emparejamiento (flow matching) de 16 pasos sin CFG.

El repositorio se publico el 29 de diciembre de 2026 y actualizo el 30 de diciembre de 2026, con licencia comunitaria propietaria `magi-community-license-1.0` y sin resultados de benchmarks publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer con capas MoE (MAGI-2 Flagship, 40 capas: 4 densas + 36 MoE Latent MoE; 16 cabezas x 256 expertos/cabeza, top_k=4; flow matching de 16 pasos sin CFG) |
| Parametros totales | 482B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de generacion de video; usa codificacion de texto con Qwen3.5-27B, `hidden_states[-3]`) |
| Tipos de cuantizacion | FITQ 2.0 a 2,25 bpw objetivo (precision mixta por sensibilidad: bancos de expertos MoE 3D en `fq2` / `fq2p5` / `fq3`; 216 lineales del nucleo cuantizados; normas, routers, mHC, `linear_g`, sinks y adaptadores pre/post en precision completa) |
| Idiomas soportados | no disponible |
| Licencia | `magi-community-license-1.0` (MAGI Model Community License Agreement v1.0) |
| Formato de pesos | safetensors (archivo unico `magi2_flagship_fitq2_2p25bpw.safetensors` de 152,26 GB / 141,80 GiB, o directorio con shards `2.25bpw/`: `core.safetensors`, `config.json`, `magi2_fitq_manifest.json` y 36 shards `moe_layer_02.safetensors` .. `moe_layer_37.safetensors`) |

Datos adicionales del repositorio: tamano total del repo 304,8 GB (incluye el archivo unificado, el directorio de shards y la cache de calibracion); SHA-256 del archivo unificado `fbbec4b4b73b12c3b58dc0503c8aa2d06a965a3e40df0efef277a36b0c307709`; pipeline `text-to-video`.

## Arquitectura y entrenamiento

El modelo base es una arquitectura de difusion con flow matching compuesta por 40 capas: 4 capas densas y 36 capas MoE latent multi-cabeza con 16 cabezas y 256 expertos por cabeza, seleccionando `top_k=4` expertos por token. La generacion se realiza con un muestreo de flow matching de 16 pasos sin classifier-free guidance (CFG). La cuantizacion FITQ 2.0 aplica LDLQ por capa con Hessiano W2 completo (`--gptaq-w2 full`), con bancos de expertos MoE tridimensionales centrados en cero y asignacion de precision por sensibilidad dentro de un presupuesto de 2,25 bpw; 216 lineales del nucleo se cuantizan, mientras que las normas, routers, mHC, `linear_g`, sinks y adaptadores pre/post se mantienen en precision completa.

La calibracion se realizo con 6 clips reales de audio y video de 5,0 segundos a 896x512, diversificados y evaluados en 3 niveles de ruido de flow matching (sigma en {0,15, 0,50, 0,85}), sumando 1.056.603 tokens de calibracion. La codificacion empleo el VAE de video oficial Wan2.2, el VAE de audio EAR y Qwen3.5-27B (`hidden_states[-3]`). El directorio `calib_and_probe/` incluye la tabla de sensibilidad de 40 capas (`flagship_sensitivity.json`), el mapa de codigos a 2,25 bpw (`flagship_code_map_2p25bpw.json`) y los paquetes de calibracion cifrados para recuantizar a otros bitrates objetivo sin repetir el sondeo de sensibilidad. No se especifica en la informacion disponible el numero de tokens de entrenamiento del modelo original ni la composicion de su dataset.

## Capacidades

- Generacion texto-a-video: produce clips de video a partir de prompts de texto, con pipeline declarado `text-to-video`.
- Generacion audio-video conjunta: la model card indica que es un modelo de difusion de audio y video (audio-video), es decir, genera video y audio sincronizados en una misma pasada.
- Muestreo por flow matching en 16 pasos sin CFG, lo que reduce el numero de evaluaciones del modelo por clip.
- Carga en memoria flexible: modo residente o streaming desde NVMe con `os.pread`, con opciones `core_offload` y `activation_offload` por capa o automaticas.
- Soporte de LoRA en tiempo de ejecucion via `MAGI2FITQLoRALoader`, que enlaza LoRA de PEFT, Kohya o ComfyUI sin desquantizar los pesos FITQ 2.0.
- Integracion con ComfyUI mediante los nodos `MAGI2ModelLoader` / `MAGI-2 FITQ2 Model Loader (Resident / NVMe)`.
- Capacidades de tool calling, agentes, razonamiento textual, codigo, matematicas o vision clasica: no disponibles (el modelo es generativo de video y audio, no un LLM de proposito general).

## Casos de uso

- Prototipado de clips cortos en ComfyUI: con los nodos `ComfyUI-MAGI2-FITQ` y el cargador `MAGI-2 FITQ2 Model Loader`, un flujo de nodos puede generar clips de 5 segundos con audio en una estacion con 8-24 GB de VRAM usando `nvme_streaming` y `core_offload="layer"`.
- Iteracion creativa con LoRA: el cargador `MAGI-2 FITQ2 LoRA Loader (Runtime Bypass)` permite aplicar estilos, personajes o dominios concretos sin desquantizar el checkpoint de 152 GB, util para comparar variantes de LoRA sobre el mismo modelo base.
- Generacion de audio y video sincronizados para piezas publicitarias cortas: el modelo produce ambas modalidades en una sola pasada de 16 pasos, lo que evita la necesidad de alinear por separado una pista de audio generada con otro sistema.
- Experimentacion de investigacion en cuantizacion: el directorio `calib_and_probe/` permite reevaluar el mapa de codigos y recuantizar a otros bitrates objetivo (por ejemplo, por encima o por debajo de 2,25 bpw) sin repetir el sondeo de sensibilidad de 40 capas.
- Despliegue en estaciones de trabajo con poca VRAM: el modo `nvme_streaming` con almacenamiento NVMe y 32 GB de RAM permite cargar un modelo de 482B en tarjetas de 4-6 GB, lo que habilita demos locales educativas o de evaluacion rapida.
- Reprocesado por lotes en infraestructura con RAM abundante: con 192 GB o mas de RAM se puede usar `load_mode="resident"` para evitar el coste de streaming por capa en generaciones repetidas, util para conjuntos de prompts por lotes.
- Verificacion de integridad y descarga reanudable en entornos con conexiones lentas: la variante de directorio con 36 shards y el archivo `.sha256` acompanante permiten descargar de forma reanudable y comprobar la integridad del archivo unificado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay tablas comparativas de FVD, CLIP score, VBench ni metricas de calidad de audio en la model card proporcionada.

## Requisitos de hardware

- Tamano de pesos: 152,26 GB (141,80 GiB) en cuantizacion FITQ 2.0 a 2,25 bpw, frente a unos 960 GB del checkpoint BF16 (reduccion de ~6,3 veces).
- 4-6 GB de VRAM: configuracion `load_mode="nvme_streaming"`, `core_offload="layer"`, `activation_offload="cpu"`, `core_streaming="nvme_streaming"`, con 32 GB de RAM y SSD NVMe como requisito adicional.
- 8-24 GB de VRAM: `load_mode="nvme_streaming"` (o `"resident"` si se dispone de >= 192 GB de RAM), `core_offload="layer"` o `"auto"`, `activation_offload="auto"`.
- Modo residente: requiere >= 192 GB de RAM segun la model card.
- GPU recomendadas especificas (A100, H100, RTX 4090, etc.): no disponible en la informacion proporcionada.
- Opciones de despliegue: ComfyUI con los nodos `ComfyUI-MAGI2-FITQ` y el backend `comfyui-fitq`; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI (no son adecuados para un Diffusion Transformer de este tamano).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Formato cuantizado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAGI-2-FITQ (IHaBiS) | 482B | clips de 5,0 s a 896x512 en calibracion; contexto no disponible | FITQ 2.0 2,25 bpw, 152,26 GB | magi-community-license-1.0 | Hugging Face, 0 descargas, 2 likes |
| sand-ai/MAGI-2 (base) | 482B | no disponible | BF16, ~960 GB | MAGI Model Community License Agreement v1.0 | Hugging Face (modelo base referenciado) |
| Otros modelos texto-a-video comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Licencia propietaria comunitaria: `magi-community-license-1.0` (MAGI Model Community License Agreement v1.0), con archivos `LICENSE` y `NOTICE` en el repositorio. No es una licencia de codigo abierto permisiva; antes de uso comercial hay que revisar las condiciones de la licencia comunitaria.
- Modelo derivado de `sand-ai/MAGI-2`: las obligaciones de atribucion y las restricciones del modelo base se heredan en la distribucion cuantizada.
- Cuantizacion agresiva (2,25 bpw): la asignacion de bits por sensibilidad mitiga la perdida, pero no hay metricas publicadas de calidad (FVD, CLIP score, etc.) que permitan cuantificar la degradacion frente al BF16 original.
- Calibracion reducida: solo 6 clips de 5,0 segundos a 896x512 en 3 niveles de ruido, lo que implica que el mapa de sensibilidad puede no representar otros dominios visuales, resoluciones o duraciones.
- Requiere dependencias personalizadas: la carga solo funciona con `comfyui-fitq` y `ComfyUI-MAGI2-FITQ`; no es un checkpoint utilizable directamente en librerias estandar de difusion sin esos nodos.
- Requisito de almacenamiento alto: 304,8 GB para el repositorio completo; el archivo unificado ocupa 152,26 GB y necesita NVMe para el modo streaming.
- Modo residente con requisito de >= 192 GB de RAM: fuera del alcance de muchas estaciones de trabajo.
- Idiomas soportados no disponibles: se desconoce si los prompts de texto estan limitados al ingles u otros idiomas.
- Riesgo de alucinacion visual y artefactos: como todo modelo generativo de video, puede producir incoherencias temporales, anatomia incorrecta o desalineacion entre audio y video; no se han publicado evaluaciones al respecto.
- Sesgos conocidos: no disponible (no hay informacion sobre el dataset de entrenamiento del modelo base).
- Repositorio sin traccion demostrada: 0 descargas y 2 likes en el momento del analisis, por lo que no existe evidencia de comunidad ni validacion externa del resultado cuantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IHaBiS/MAGI-2-FITQ
- Modelo base: https://huggingface.co/sand-ai/MAGI-2
- Nodos de ComfyUI para MAGI-2 FITQ: https://github.com/IHaBiS02/ComfyUI-MAGI2-FITQ
- Backend de cuantizacion y kernels FITQ 2.0: https://github.com/IHaBiS02/comfyui-fitq
- Archivo de licencia (relativo en el repositorio): LICENSE
- Archivo de notificacion (relativo en el repositorio): NOTICE
- Checksum del archivo unificado (relativo en el repositorio): magi2_flagship_fitq2_2p25bpw.safetensors.sha256
- Papers, blogs y demos adicionales: no disponibles en la informacion proporcionada.
