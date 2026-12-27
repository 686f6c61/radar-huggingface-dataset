# cjjhshy/sdxl-studio-mt6991-4step

## Resumen

SDXL Studio MT6991 4-step es un paquete de modelos precompilados en formato LiteRT 2.2.0 AOT dirigido exclusivamente al SoC MediaTek MT6991 (Dimensity 9400 / 9400+), que habilita generación de imagen a texto (text-to-image) totalmente offline en dispositivos Android. El pack incluye la dualidad de codificadores CLIP (CLIP-L y CLIP-G con BPE), un UNet SDXL dividido en 14 segmentos operados por la NPU (MDLA 5.5), y el VAE completo de SDXL o el TAESDXL rápido.

El modelo base es una fusión de WAI-Illustrious-SDXL v1.7 (fine-tune de SDXL 1.0 orientado a ilustración) combinado con el adaptador de destilación Hyper-SDXL de ByteDance para generación en 4 pasos con CFG = 1.0, más un LoRA de estilo (`illustrious_masterpieces_v3`, fuerza 0.8) fusionado estáticamente. El pack soporta tres resoluciones (1024×1024, 768×1024 y 1024×768) con un presupuesto de contexto de 154 tokens de prompt (2×77 efectivos) y cuantización heterogénea W8A16/FP16 en l capas del UNet.

Es relevante porque demuestra un pipeline de difusión SDXL completo ejecutándose en la NPU de un SoC móvil sin conexión a la nube, con latencias medidas de ~54–56 s por imagen 1024×1024 y ~44–48 s en resoluciones 768×1024/1024×768 (con VAE completo). El repositorio ocupa ~19.1 GB e incluye 68 artefactos; la descarga selectiva permite bajar únicamente la resolución 1024×1024 (4.7 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión latente SDXL: UNet segmentado (14 segmentos, s00..s13) + Dual CLIP (L + G) + VAE (Full SDXL o TAESDXL) |
| Parametros totales | no disponible (repositorio de pesos con empaquetado AOT por segmentos; no se declara el recuento total) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 154 tokens de prompt (2×77 chunks, ~150 tokens efectivos) |
| Tipos de cuantizacion | UNet W8A16 (min_max_update) en segmentos intermedios; FP16 en s00/s12/s13; W8A16 con elw_fp y residual scaling en s07/s09/s11; clipping int16 en activaciones L2 (`1.35×` headroom) |
| Idiomas soportados | no disponible (CLIP BPE entrenado en inglés; el pack no declara lista de idiomas) |
| Licencia | FAIPL-1.0-SD (upstream SDXL 1.0 CreativeML Open RAIL++-M) + ByteDance Hyper-SD License (destilación) + licencia del autor del LoRA |
| Formato de pesos | LiteRT/TFLite AOT (`.tflite`), BPE binarias, manifiestos; no safetensors/GGUF (a pesar de los tags del repo) |

## Arquitectura y entrenamiento

El pack integra un pipeline SDXL clásico dimensionado y compilado específicamente para la NPU MediaTek MDLA 5.5 del MT6991 mediante LiteRT 2.2.0/NeuroPilot. La parte frontal (BPE + CLIP-L + CLIP-G) corre en CPU; el UNet se trocea en 14 segmentos por lote de bloques. Los segmentos terminales (`s00`, `s12`, `s13`) se mantienen en FP16, mientras que los segmentos intermedios usan cuantización W8A16. La calibración de los segmentos `s01..s11` en 1024×1024 se realizó con activaciones reales de múltiples prompts. La salida CLIP-G se exportó con una variante `ExactGeluAS7127` sin ramas y sin exp, reduciendo el error relativo penúltimo del 4,54 % al 0,40 %.

El entrenamiento hereda de WAI-Illustrious-SDXL v1.7 (SDXL 1.0 fine-tuneado sobre ilustraciones) y aplica destilación Hyper-SD 4-step con DDIM trailing `[999, 749, 499, 249]` y CFG = 1.0. El LoRA de estilo `illustrious_masterpieces_v3` (strength 0.8) está fusionado estáticamente para las tres resoluciones, con capas de atención compartidas por zero-copy entre 768×1024 y 1024×768. No se dispone de detalles del numero de tokens de entrenamiento ni de si hubo RLHF o DPO, ya que el pack es únicamente de despliegue y no expone el entrenamiento upstream.

## Capacidades

- Generación de imagen a texto (text-to-image) en tres resoluciones: 1024×1024, 768×1024 y 1024×768.
- Generación rápida en 4 pasos por imagen (DDIM trailing con CFG = 1.0), pensada para dispositivos móviles.
- Ejecución totalmente offline en Android: no requiere red, los archivos viven bajo `/sdcard/Android/data/com.local.sdxlstudio/files/`.
- Prompts de hasta ~150 tokens efectivos (ctx = 154, dos bloques de 77).
- Dos opciones de decodificación VAE: Full SDXL VAE (mayor fidelidad, ~3.5–5.2 s) y TAESDXL (rápido, ~0.4–0.5 s).
- LoRA de estilo `illustrious_masterpieces_v3` (strength 0.8) fusionado para las tres resoluciones.
- Aceleración NPU mediante LiteRT AOT y librerías (MediaTek Dispatch/Compiler) específicas del SoC.
- No dispone de visión, audio, tool calling ni capacidades de agente.

## Casos de uso

- Procesos de diseño gráfico sin conexión en smartphone: artistas que generan ilustraciones con orientación fija (vertical u horizontal) usando la resolución nativa seleccionada y el VAE completo para mejor fidelidad.
- Aplicaciones de creación de stickers o avatares: 768×1024 o 1024×1024 con el VAE rápido (TAESDXL), reduciendo el coste por imagen en ~4 s para sesiones interactivas.
- Demostraciones y pruebas de concepto de IA generativa en dispositivo: valida pipelines de difusión SDXL en NPU Android sin costo de API en la nube.
- Herramientas de personalización de imagen offline en dispositivos sin conectividad (modo avión, zonas rurales, entornos aislados).
- Evaluación y benchmarking de cuantización W8A16 con LiteRT en SoCs MediaTek: uso por equipos de investigación y fabricantes para comparar latencia y calidad frente a versiones FP16.
- Integración en apps distribuidas como paquete local (por ejemplo, instalador de APK que descomprime los binarios bajo el almacenamiento de la app) con verificación SHA-256.
- Aplicaciones de estudio de prompts y moda ilustrativa: el LoRA de estilo permite fijar estéticas consistentes sin runtime de LoRA adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta tiempos de inferencia extremo a extremo en el OnePlus Ace (MT6991 / Dimensity 9400):

| Escenario | Tiempo total (4 steps + Full VAE) | Frontend CLIP |
|---|---|---|
| 1024×1024 | ~54–56 s | ~6.7–7.4 s |
| 768×1024 | ~44–48 s | ~6.2–7.4 s |
| 1024×768 | ~44–48 s | ~6.2–7.4 s |
| TAESDXL Fast VAE | Ahorro ~3.5–4.7 s por imagen | — |

## Requisitos de hardware

- SoC: obligatoriamente MediaTek MT6991 (Dimensity 9400 o 9400+). No compatible con Snapdragon, Exynos ni versiones anteriores de Dimensity.
- RAM del dispositivo: ≥ 12 GB recomendados; ≥ 4.0 GB libres antes de la generación y ≥ 6.0 GB para precarga completa de segmentos.
- GPU/VRAM: no aplica; el UNet corre en NPU (MDLA 5.5). No es ejecutable en GPU consumer ni en servidores x86 convencionales (los binarios son AOT para MT6991).
- Almacenamiento: ~19.1 GB si se descarga el repositorio completo; selección por resolución: 4.7 GB (solo 1024×1024), ~8.3 GB (tres resoluciones base), +2.3 GB de LoRA para 1024×1024, +2.7 GB de LoRA para 768p.
- Despliegue: transferencia por ADB a `/sdcard/Android/data/com.local.sdxlstudio/files/` y verificación con `sha256sum -c SHA256SUMS.txt`; no es compatible con vLLM, llama.cpp, Ollama ni TGI (no son pesos GGUF ni un LLM).
- Latencia medida: ~54–56 s por imagen 1024×1024 con VAE completo; ~44–48 s en 768×1024/1024×768; TAESDXL reduce 3.5–4.7 s. Throughput no disponible más allá de estos valores.
- El tag `gguf` aparece en el repo pero la documentación indica paquete LiteRT/TFLite AOT; no se debe asumir soporte GGUF.

## Comparativa con modelos similares

| Modelo | Tipo | Resoluciones | Estrategia de cómputo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SDXL Studio MT6991 4-step (este) | SDXL destilado 4 pasos | 1024×1024, 768×1024, 1024×768 | NPU MediaTek MDLA 5.5, LiteRT AOT | FAIPL-1.0-SD + Hyper-SD + LoRA | Repo HF (autor `cjjhshy`) |
| SDXL 1.0 original | SDXL base | 1024×1024 | GPU (PyTorch/diffusers) | CreativeML Open RAIL++-M | Público (Stability AI) |
| Hyper-SDXL 4-step (ByteDance) | Adaptador de destilación | 1024×1024 | GPU (PyTorch/diffusers) | ByteDance Hyper-SD License | Público (ByteDance/Hyper-SD) |
| WAI-Illustrious-SDXL v1.7 | SDXL fine-tune ilustración | 1024×1024 | GPU (PyTorch/diffusers) | FAIPL-1.0-SD | Público (HF) |

La ventaja diferencial de este pack es la ejecución local en NPU Android sin dependencias de GPU ni red; a cambio, pierde portabilidad frente a las versiones de PyTorch, que sí corren en cualquier GPU. No se dispone de datos comparativos de calidad (FID, CLIP score, etc.).

## Limitaciones y advertencias

- **Compatibilidad hardware estricta**: solo MT6991 (Dimensity 9400 / 9400+). No ejecutable en otros SoCs ni en ordenadores sin adaptar los binarios.
- **Formato de pesos y licencia**: los tags incluyen `gguf`, pero la documentación describe LiteRT/TFLite AOT; no debe asumirse ejecución con `llama.cpp`.
- **Licencias múltiples encadenadas**: es necesario cumplir simultáneamente FAIPL-1.0-SD, la licencia de SDXL 1.0 (Open RAIL++-M), la ByteDance Hyper-SD License (con restricciones de uso) y la licencia del autor del LoRA. La licencia `other`/`faipl-1.0-sd-and-hyper-sd` puede limitar usos comerciales; consultar cada upstream antes de producción.
- **Idioma del prompt**: el codificador CLIP está entrenado en inglés; el pack no declara lista de idiomas y se recomienda usar prompts en inglés, aunque los prompts en español funcionan con calidad degradada.
- **Prompt corto**: 150 tokens efectivos (ctx = 154) frente a SDXL estándar, lo que limita descripciones muy largas.
- **Alucinación y calidad**: al ser un SDXL destilado en 4 pasos con CFG = 1.0 y cuantización W8A16 en 11 de 14 segmentos, la fidelidad puede degradarse frente a SDXL FP16 de más pasos; no hay evaluación objetiva publicada.
- **Sin benchmarks**: no hay métricas FID/CLIP/HPS públicas, lo que dificulta comparar calidad de forma rigurosa.
- **Almacenamiento**: 19.1 GB en el dispositivo (o descargas parciales), no trivial en móviles con gestión ajustada.
- **Reputación del repo**: 0 descargas y 0 likes en HF en el momento de la consulta; conviene validar integridad con `SHA256SUMS.txt` antes de ejecutar en dispositivo.
- **Etiquetas de razonamiento**: el repo no incluye etiquetas think ni flujo de razonamiento; es un pipeline de generación de imagen, no un LLM conversacional pese al tag `conversational`.

## Enlaces

- Hugging Face: https://huggingface.co/cjjhshy/sdxl-studio-mt6991-4step
- Licencia FAIPL-1.0-SD: https://freedevproject.org/faipl-1.0-sd/
- ByteDance/Hyper-SD (adaptador de destilación): https://huggingface.co/ByteDance/Hyper-SD
- Base checkpoint upstream WAI-Illustrious-SDXL v1.7: no disponible como enlace directo en la informacion proporcionada
- LoRA `illustrious_masterpieces_v3`: no disponible como enlace directo en la informacion proporcionada
- LiteRT (documentación general): no disponible como enlace directo en la informacion proporcionada
