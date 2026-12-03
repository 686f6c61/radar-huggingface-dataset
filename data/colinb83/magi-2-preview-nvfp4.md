# colinb83/MAGI-2-preview-NVFP4

## Resumen

MAGI-2-preview-NVFP4 es una cuantización del transformer de previsualización del modelo `sand-ai/MAGI-2-preview`, un modelo de difusión multimodal capaz de generar vídeo con audio sincronizado a partir de texto o imágenes. La publica el usuario `colinb83` como derivado cuantizado del release original de Sand AI, y su aportación principal es comprimir los pesos del mezclador de expertos (MoE) a NVFP4 para reducir el espacio en disco y el tiempo de carga sin cambiar el resto de la red, que se mantiene en bf16.

El modelo base es un transformer de difusión con arquitectura MoE de gran escala: 36 capas con 3.072 expertos cada una, lo que da un total de 228,1 GB en bf16. Esta versión reduce los tensores de expertos de 217,4 GB a 61,2 GB mediante códigos E2M1 de 4 bits con escalas FP8 por bloque de 16 pesos, dejando el repositorio completo en 71,8 GB. El resto de tensores (1.263) son copias idénticas byte a byte del original.

Es relevante ahora porque permite ejecutar un modelo de generación de vídeo con audio de escala industrial en una sola GPU de 96 GB (probado en RTX PRO 6000 Blackwell), algo imposible con los pesos bf16 originales. Incluye además un paquete de nodos para ComfyUI (`comfyui-magi2-native`) que integra el tipo de modelo MAGI-2 en el ecosistema estándar de difusión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión con mezcla de expertos (MoE); 36 capas con 3.072 expertos por capa |
| Parametros totales | No disponible (el repositorio declara 1.695 tensores y 71,8 GB en NVFP4; el original bf16 pesa 228,1 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (E2M1 de 4 bits, escala FP8 E4M3 por bloque de 16 pesos, escala fp32 por experto, 4,5 bits por peso); resto de tensores en bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (39 shards en `preview/`; archivo único para ComfyUI en `comfyui/diffusion_models/`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de difusión para generación conjunta de vídeo y audio. La innovación arquitectónica central es el uso de mezcla de expertos a gran escala: 36 capas, cada una con 3.072 expertos, lo que explica el tamaño descomunal de los pesos (217,4 GB solo en tensores de expertos en bf16). La cuantización NVFP4 se aplica exclusivamente a esos tensores (`W_gate`, `W_up`, `W_down`), mientras que los 1.263 tensores restantes se copian sin modificar en bf16.

El esquema de cuantización usa códigos E2M1 de 4 bits con una escala FP8 E4M3 por bloque de 16 pesos a lo largo de la dimensión de entrada, más una escala fp32 por experto, resultando en 4,5 bits por peso. Las escalas de bloque se eligen por bloque para minimizar el error cuadrático, buscando dentro de 6 códigos E4M3 de la escala de máximo absoluto, con redondeo al más cercano y sin datos de calibración. El autor documenta que el error relativo de pesos es del 8,13-8,39 % frente al 2,62 % de una cuantización FP8 con escala por canal, y el error de salida de capa MoE sobre activaciones reales es del 6,2-10,9 % frente al 2,3-3,6 % de FP8. No se han publicado detalles sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con audio sincronizado.
- Generación de vídeo a partir de imagen (image-to-video) con audio.
- Guiado separado de vídeo y audio durante la generación.
- Refinado a 1080p mediante un modelo refiner independiente (`magi2_refiner.safetensors`, 13,5 GB en bf16).
- Carga de LoRA sobre pesos no pertenecientes a expertos mediante el cargador estándar de ComfyUI.
- Integración nativa en ComfyUI mediante el paquete de nodos `comfyui-magi2-native`, que añade el tipo de modelo MAGI-2 y permite usar los nodos estándar *Load Diffusion Model* y *Load VAE*.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni soporte multilingüe explícito.

## Casos de uso

- **Generación de vídeo publicitario con audio:** el modelo produce clips de vídeo con pista de audio sincronizada a partir de un prompt de texto, adecuado para prototipos rápidos de anuncios o contenido para redes sociales, con la ventaja de que el audio se genera en el mismo paso de difusión.
- **Animación de imágenes fijas:** mediante image-to-video, se puede dar movimiento y sonido a una fotografía o ilustración, útil para presentaciones, material educativo o contenido de archivo.
- **Previsualización de storyboards en producción audiovisual:** con 540p y 100 pasos en unos 33 minutos en una RTX PRO 6000 Blackwell, permite iterar sobre conceptos visuales antes de pasar a producción real.
- **Renderizado final a 1080p con refiner:** la ruta de 3 pasos de preview más 5 de refiner a 1080p tarda unos 18 minutos y medio en la misma GPU, lo que hace viable la entrega de clips finales sin salir del flujo de ComfyUI.
- **Investigación en modelos de difusión multimodal:** el repositorio `preview/` con 39 shards y el `nvfp4_manifest.json` (hash de origen, ajustes del cuantizador, error por tensor, mapeo de claves) sirven como base para estudiar el efecto de la cuantización NVFP4 en modelos MoE de difusión.
- **Entrenamiento de adaptadores (LoRA):** el formato `preview/` está pensado también para entrenamiento de adaptadores, de modo que se puede afinar el modelo sobre un estilo o dominio concreto y cargar el LoRA resultante en ComfyUI.
- **Despliegue en infraestructura de una sola GPU:** al caber en 96 GB con un consumo máximo medido de 90,2 GiB a 540p, permite ofrecer un servicio de generación de vídeo con audio en una única tarjeta profesional, sin necesidad de clústeres multi-GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni métricas de calidad de vídeo) en la información disponible. El autor sí documenta métricas de eficiencia y error de cuantización:

| Metrica | FP8 con escala por canal | Este archivo (NVFP4) |
|---|---|---|
| Error relativo de pesos (108 tensores de expertos) | 2,62 % | 8,13-8,39 % |
| Error de salida de capa MoE sobre activaciones reales (7 capas) | 2,3-3,6 % | 6,2-10,9 % |

Rendimiento medido en 2x RTX PRO 6000 Blackwell (96 GB, sm_120), 540p, 100 pasos:

| Metrica | Expertos FP8 | Este archivo |
|---|---|---|
| Tiempo de carga de pesos | 60,5 s | 9,5 s |
| Memoria pico por GPU | 83,3 / 86,4 GiB | 60,6 / 64,2 GiB |
| Tiempo por paso de denoising | 12,6 s | 11,7 s |

Rendimiento medido en una sola GPU (RTX PRO 6000 Blackwell) a través de la API `/prompt` de ComfyUI, con la tarjeta también gestionando un escritorio:

| Ejecucion | Tiempo | Pico en la tarjeta |
|---|---|---|
| 540p, 100 pasos | 32 min 47 s | 90,2 GiB |
| 1080p, 3 pasos preview + 5 refiner | 18 min 31 s | 87,9 GiB |

## Requisitos de hardware

- **VRAM:** una GPU con 96 GB es requisito estricto; ambos modelos deben residir completamente en la GPU, sin offload parcial. Pico medido de 90,2 GiB a 540p y 87,9 GiB a 1080p.
- **RAM de host:** aproximadamente 64 GB libres.
- **GPU recomendadas:** RTX PRO 6000 Blackwell (probada por el autor); cualquier GPU profesional de 96 GB con sm_120. No se documenta compatibilidad con A100 (80 GB) ni H100 (80 GB), que no alcanzan el requisito de VRAM.
- **GPU de consumo:** no cabe en ninguna GPU de consumo actual (RTX 4090 con 24 GB, RTX 5090 con 32 GB quedan muy lejos del requisito).
- **Despliegue:** ComfyUI con el paquete de nodos `comfyui-magi2-native`; también es posible usar el código de inferencia del fork `Abbara/MAGI-2-preview-2gpu` con `MAGI2_MOE_QUANT=nvfp4` para los shards de `preview/`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas de LLM, no aplicables a este modelo de difusión).
- **Latencia y throughput:** a 540p y 100 pasos, unos 11,7 s por paso de denoising en configuración de 2 GPU; en una sola GPU, 32 min 47 s por clip completo. A 1080p con refiner, 18 min 31 s por clip.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MAGI-2-preview-NVFP4 (este) | No disponible (71,8 GB en NVFP4) | No disponible | Apache-2.0 | Hugging Face, ComfyUI | Vídeo con audio, MoE de 36 capas x 3.072 expertos, cabe en 96 GB |
| sand-ai/MAGI-2-preview (original) | No disponible (228,1 GB en bf16) | No disponible | Apache-2.0 | Hugging Face | Mismo modelo sin cuantizar; requiere mucha más VRAM y tiempo de carga (60,5 s frente a 9,5 s con expertos FP8) |
| Wan2.2 (VAE usado por este modelo) | No disponible | No disponible | No disponible | Hugging Face | Solo se usa su VAE de vídeo (2,8 GB); no es un modelo comparable en generación completa |

No se dispone de datos de benchmarks que permitan comparar la calidad de generación con alternativas de la misma categoría.

## Limitaciones y advertencias

- **Pérdida de calidad por cuantización:** el error relativo de pesos sube del 2,62 % (FP8) al 8,13-8,39 %, y el error de salida de capa MoE del 2,3-3,6 % al 6,2-10,9 %. El autor indica que la diferencia visual y auditiva es pequeña, pero no se ha ejecutado ninguna métrica formal de calidad.
- **Requisito de hardware extremo:** 96 GB de VRAM en una sola GPU y unos 64 GB de RAM de host; no hay offload parcial, por lo que no es desplegable en hardware de consumo.
- **Formato de almacenamiento, no de ejecución:** el cargador descomprime cada capa de expertos a bf16 antes del kernel original, de modo que el ahorro es de disco y de tiempo de carga, no de cómputo en 4 bits.
- **Dependencia de un paquete de nodos externo:** para ComfyUI se necesita `comfyui-magi2-native`; el text encoder (Qwen3.5, 52 GB) y el VAE de audio (`stable-audio-open-1.0`) deben tomarse del repositorio original y ubicarse en el directorio indicado por `MAGI2_CKPT_ROOT`.
- **Componentes no incluidos en `preview/`:** el text encoder, los VAE y el refiner de 1080p no están en esa carpeta; el refiner y el VAE de Wan2.2 están en `comfyui/`, y el resto debe descargarse del repositorio original.
- **Riesgo de alucinación y sesgos:** no se documentan evaluaciones de sesgo ni de fidelidad de la generación; al ser un modelo de difusión, el riesgo se traduce en contenido visual o sonoro incoherente o no solicitado, no en alucinación textual.
- **Idiomas:** no se especifican los idiomas soportados por el text encoder ni por el modelo.
- **Licencia:** Apache-2.0, igual que los pesos originales, lo que permite uso comercial; el refiner y el VAE de Wan2.2 se redistribuyen sin cambios de contenido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/colinb83/MAGI-2-preview-NVFP4
- Modelo base: https://huggingface.co/sand-ai/MAGI-2-preview
- Paquete de nodos ComfyUI: https://github.com/Colnb83/comfyui-magi2-native
- Código de inferencia del fork: https://github.com/Abbara/MAGI-2-preview-2gpu
- Código de inferencia incluido en el paquete de nodos: https://github.com/Colnb83/comfyui-magi2-native/tree/master/vendor/magi2
