# FiditeNemini/MossForge

## Resumen

MossForge es un paquete de pesos (bundle) publicado en Hugging Face por el usuario FiditeNemini que reúne todo lo necesario para ejecutar el modelo de generación de imágenes MOSS-Image de OpenMOSS-Team dentro de MossForge, un estudio de imagen nativo para macOS, y en concreto en la librería MLX de Apple. No es un modelo nuevo: se trata de un espejo de pesos de terceros (MOSS-Image SFT y MOSS-Image Base, cuantizados y empaquetados, más LoRAs de aceleración, eliminación de rayas y edición) organizados según la carpeta `models/` que espera la aplicación.

El repositorio pesa 64,0 GB e incluye un `mossforge-manifest.json` que la configuración inicial de MossForge lee para descargar por grupos los pesos elegidos y verificar el SHA-256 de cada archivo. Por defecto, el grupo `essentials` (15,5 GB) permite generar imágenes en 4 pasos; el resto de grupos (SFT en bf16, Base en bf16, LoRAs turbo de 2, 4 y 8 pasos, Control LoRAs y el modelo de "Find region") son descargas opcionales.

Su relevancia es práctica: todo el pipeline usa componentes Apache-2.0 (salvo el modelo de lineart, MIT), está orientado a Apple Silicon mediante MLX y Core ML, y resuelve dos problemas habituales de MOSS-Image en producción local: la lentitud del muestreo de 50 pasos y las rayas verticales tenues que el modelo deja en zonas lisas como cielos o paredes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión basado en DiT (diffusion transformer) con text encoder Qwen3.5-9B, VAE FLUX.2 y LoRAs; ejecución sobre MLX/Core ML |
| Parametros totales | No disponible (el repo es un bundle de 64 GB con varios modelos y LoRAs; no se publica el conteo de parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje con ventana de contexto; la entrada es un prompt de texto) |
| Tipos de cuantizacion | Text encoder Qwen3.5-9B en int8 ConvRot; DiTs en bf16; LoRAs en bf16; extractores de mapa de control en Core ML y FP/BF según fichero |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (lineart: MIT) |
| Formato de pesos | safetensors (DiTs, LoRAs, text encoder, VAE), Core ML (depth), JSON de manifiesto y sidecars `.mfmeta.json` |

## Arquitectura y entrenamiento

MossForge no entrena nada: empaqueta y redistribuye pesos preexistentes. El componente central son los DiT de MOSS-Image en variantes SFT y Base, procedentes del repack de Comfy-Org/MOSS-Image y de OpenMOSS-Team/MOSS-Image-SFT. El text encoder es Qwen3.5-9B en int8 ConvRot con su tokenizador, el VAE es el de FLUX.2 (`ae.safetensors`) y el formato de ejecución es safetensors leído por MLX, con extractores de mapa de control (depth en Core ML, lineart y HED) para condicionamiento tipo ControlNet.

Sobre esa base se añaden LoRAs: `lodestones-8step-sft` y `lodestones-8step-base` (extraídos de lodestones/MOSS-Image-SFT-8-steps-dmd y lodestones/MOSS-Image-Base-8-steps-dmd), `nynxz-destripe-sft` (pesos sin modificar de nynxz/MOSS-Image) y un LoRA de estudiante de VisualInference/MOSS-Image-SFT-Turbo-MLX. No se publican en la información disponible datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) ni innovaciones propias del autor; el único ajuste técnico documentado es el uso del scheduler Simple con shift 10 para el LoRA de 2 pasos de akhaliq, en lugar del shift 5 habitual de MOSS-Image.

## Capacidades

- Generación de imágenes a partir de texto con MOSS-Image (SFT y Base), en resoluciones como 1024×1024.
- Muestreo rápido mediante LoRAs: 2 pasos (experimental, borrador), 4 pasos (Turbo) y 8 pasos (DMD), frente a los 50 pasos del modelo completo.
- Perfil "High quality" (15 pasos): un LoRA estudiante compone la imagen y el modelo SFT completo la termina, acercándose al resultado de 50 pasos.
- Eliminación de rayas verticales (Destripe) aplicada por defecto en generación para los modelos SFT estándar en MossForge 0.2.28 o superior.
- Edición de imágenes mediante el grupo "Find region", que integra un modelo de grounding (`caption_grounding_2B`, cajas) y uno de segmentación (`WeVisOne-VL-4B`, contornos).
- Condicionamiento por mapas de control (Control LoRAs, extracción de profundidad en Core ML, lineart y HED).
- Soporte de LoRAs de terceros en formato de claves de ComfyUI; MossForge lee los ajustes de los sidecars `.mfmeta.json`.
- No se documentan capacidades de tool calling, agentes, razonamiento multilingüe ni visión general: es un pipeline de difusión de imágenes.

## Casos de uso

- Generación rápida de imágenes en local en Mac con Apple Silicon: el perfil Turbo de 4 pasos genera una imagen de 1024×1024 en unos 16 s en un M2 Ultra (incluyendo carga), lo que permite iterar prompts sin depender de la nube.
- Bocetado de prompts con el perfil Draft de 2 pasos: unos 11 s en M2 Ultra con detalle más suave, útil para probar composiciones y textos antes de lanzar la generación final.
- Producción de imágenes de calidad con el perfil de 15 pasos: unos 40 s por imagen de 1024×1024 en M2 Ultra y resultados cercanos a los 50 pasos, evitando las texturas repetidas que a veces produce el Turbo.
- Limpieza de fondos lisos: el LoRA Destripe reduce entre un 36 % y un 93 % las rayas verticales en cielos, paredes y fondos de estudio (cinco de seis escenas al menos un 67 %), sin coste de tiempo adicional.
- Edición basada en regiones: con el grupo "Find region" (grounding de cajas y segmentación de contornos) se pueden localizar objetos en una imagen y aplicar ediciones dirigidas.
- Condicionamiento estructural: usando los extractores de profundidad, lineart o HED con los Control LoRAs se puede guiar la composición de la imagen a partir de un boceto, esbozo o mapa de profundidad.
- Integración en estudios de imagen propias: el bundle replica la estructura `models/` de MossForge y permite añadir pesos y LoRAs adicionales posteriormente, facilitando flujos de trabajo reproducibles con verificación SHA-256.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos cuantitativos facilitados por el autor son tiempos de ejecución en un M2 Ultra y mediciones internas de reducción de rayas:

| Medición | Valor |
|---|---|
| 1024×1024, 4 pasos (Turbo), M2 Ultra | 16 s (incluyendo carga) |
| 1024×1024, perfil 15 pasos, M2 Ultra | 40 s (incluyendo carga) |
| 1024×1024, 50 pasos, M2 Ultra | más de 3 minutos |
| 1024×1024, 2 pasos (Draft), M2 Ultra | 11 s (incluyendo carga) |
| Reducción de rayas con Destripe | 36–93 % (5 de 6 escenas ≥ 67 %) |

Seis escenas lisas con Turbo de 4 pasos y una semilla por escena; High quality evaluado con cuatro prompts y una semilla; Draft probado con un único prompt de escaparate y tres semillas, solo a 1024×1024.

## Requisitos de hardware

- VRAM/memoria unificada: el grupo mínimo `essentials` ocupa 15,5 GB en disco; el bundle completo 64,0 GB. Añadir SFT o Base en bf16 supone 10,2 GB cada uno; los LoRAs turbo, 1,2 GB; "Find region", 14,3 GB; Control, 1,9 GB.
- GPU recomendadas: Apple Silicon (los tiempos reportados son con M2 Ultra). No se documentan pruebas en A100, H100 o RTX 4090, y el backend MLX Core ML está orientado a macOS.
- Cabe en equipos consumer: sí, en Mac con memoria unificada suficiente para cargar el grupo `essentials` más el text encoder; no hay datos sobre cuantizaciones menores que redujeron esa huella.
- Opciones de despliegue: MossForge (versión 0.2.28 o posterior para Destripe y High quality; 0.2.29 o posterior para Draft), la librería MLX y ComfyUI para el LoRA de 2 pasos (ajustes: modelo SFT, 2 pasos, sampler Euler, scheduler Simple, shift 10, CFG 1, fuerza LoRA 1.0). No se documenta soporte de vLLM, llama.cpp ni TGI.
- Latencia y throughput: ver tabla anterior; el LoRA de 2 pasos solo se ha probado en MossForge y a 1024×1024.

## Comparativa con modelos similares

No se dispone en la información proporcionada de comparativas con modelos de la misma categoría (por ejemplo, otros bundles de generación de imágenes para Apple Silicon). Los únicos elementos comparables documentados internamente son los perfiles de muestreo del propio MossForge:

| Perfil | Pasos | Disco componente principal | Tiempo 1024×1024 (M2 Ultra) | Observaciones |
|---|---|---|---|---|
| Draft (experimental) | 2 | LoRA 1,2 GB + SFT bf16 10,2 GB | 11 s | Detalle más suave; requiere MossForge 0.2.29+ |
| Turbo SFT (akhaliq) | 4 | LoRA 1,2 GB + Essentials | 16 s | Perfil por defecto; puede repetir texturas |
| High quality | 15 | LoRA 0,6 GB + SFT bf16 + Essentials | 40 s | Fiel al resultado de 50 pasos; no edita imágenes |
| SFT completo | 50 | SFT bf16 10,2 GB + Essentials | >3 min | Referencia de calidad |

## Limitaciones y advertencias

- MossForge no es un modelo original: es un espejo de pesos de terceros. Cada fichero conserva su licencia original (Apache-2.0, y MIT para el modelo de lineart), por lo que los requisitos de atribución deben verificarse en las fuentes de cada componente.
- MOSS-Image SFT deja rayas verticales tenues en zonas lisas (cielos, paredes, fondos de estudio), más visibles al iluminar o etiquetar color; solo se mitigan si se instala el LoRA Destripe y en modelos SFT estándar (el bundle no lo aplica a modelos fusionados).
- El perfil Draft de 2 pasos es experimental, produce detalle más suave y solo se ha probado a 1024×1024 con un prompt; con los ajustes por defecto de MOSS-Image (shift 5) el texto pequeño se corrompe.
- El perfil High quality no aporta ganancias claras sobre modelos fusionados y no puede editar imágenes.
- No se documentan idiomas soportados ni evaluación de sesgos o riesgo de alucinación para una pipeline de difusión.
- Restricciones de ejecución: MLX y Core ML atan el despliegue a macOS con Apple Silicon; no hay soporte documentado para CUDA ni para servidores de inferencia como vLLM o TGI.
- Compatibilidad de versiones estricta: Destripe y High quality requieren MossForge 0.2.28 o posterior; Draft exige 0.2.29 o posterior, y con versiones anteriores la imagen se emborrona.
- El LoRA de 2 pasos de akhaliq solo se ha probado en MossForge; en otras aplicaciones hay que configurar manualmente el shift y el scheduler.

## Enlaces

- Hugging Face: https://huggingface.co/FiditeNemini/MossForge
- GitHub de MossForge: https://github.com/FiditeNemini/MossForge
- Modelo base SFT: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Repack de pesos: https://huggingface.co/Comfy-Org/MOSS-Image
- Text encoder: https://huggingface.co/Qwen/Qwen3.5-9B
- LoRA 8 pasos (SFT): https://huggingface.co/lodestones/MOSS-Image-SFT-8-steps-dmd
- LoRA 8 pasos (Base): https://huggingface.co/lodestones/MOSS-Image-Base-8-steps-dmd
- LoRA Destripe: https://huggingface.co/nynxz/MOSS-Image
- LoRA estudiante Turbo MLX: https://huggingface.co/VisualInference/MOSS-Image-SFT-Turbo-MLX
