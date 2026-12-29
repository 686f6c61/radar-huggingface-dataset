# AbrahamPJ/nightmare-sd15-swap-models

## Resumen

`AbrahamPJ/nightmare-sd15-swap-models` es un repositorio de checkpoints de Stable Diffusion 1.5 convertidos a formato Qualcomm QNN para ejecutarse en la NPU Hexagon de procesadores Snapdragon. Lo mantiene AbrahamPJ como conjunto de modelos por defecto de su aplicación Nightmare Mobile, y las conversiones se generan con su herramienta npuforge en el modo "SD1.5 Swap". No es un modelo nuevo: es una recopilación de conversiones de checkpoints de terceros (AbsoluteReality v1.8.1, CuteYukiMix Adorable y Anything V5) sin reentrenamiento.

La innovación reside en el formato de grafo: el UNet resultante recibe como entradas las residuales de LoRA (rango 64 sobre 160 objetivos) y de ControlNet, además de las claves y valores de IP-Adapter en cada capa de atención cruzada, de modo que esos adaptadores se eligen en tiempo de renderizado sin reconvertir el modelo. La versión Swap v2 añade IP-Adapter y amplía la ventana de cuantización del latente de ±4,5 a ±8; Swap v3 agrupa LoRA, ControlNet e IP-Adapter. El repositorio ocupa 14,1 GB e incluye compilaciones para Hexagon v79 (Snapdragon 8 Elite y 8 Elite Gen 5) y, desde el 24 de diciembre de 2026, para Hexagon v73 (8 Gen 2, 7+ Gen 3, 8 Gen 3 y 8s Gen 4).

Su relevancia es acotada pero específica: es una de las pocas distribuciones públicas de difusión generativa preparada para NPU móvil con soporte de adaptadores intercambiables en dispositivo, pensada para integrarse en la app Nightmare Mobile y en flujos de generación de imagen local en teléfono.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de Stable Diffusion 1.5 (difusion latente) convertido a contexto QNN con LoRA, ControlNet e IP-Adapter como entradas de grafo; VAE encoder/decoder en QNN y text encoder CLIP ViT-L/14 (clip_v2.mnn) en CPU |
| Parametros totales | no disponible (checkpoints SD 1.5 de ~860 M de parametros en el UNet; el dato exacto del grafo convertido no figura) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen); resolucion objetivo 512×512 |
| Tipos de cuantizacion | Cuantizacion interna QNN no especificada; variante `_nofp16` para NPU sin fp16 (Snapdragon 8s Gen 4) con VAE entero |
| Idiomas soportados | Prompts en ingles (checkpoints SD 1.5); no se declaran idiomas en la model card |
| Licencia | openrail (CreativeML OpenRAIL-M y restricciones de uso de cada checkpoint original) |
| Formato de pesos | Contenedores ZIP planos con `unet.bin`, `vae_encoder.bin` y `vae_decoder.bin` (contextos QNN), `clip_v2.mnn` + embeddings + `tokenizer.json`, `lora_targets.json` e `ip_targets.json` |

## Arquitectura y entrenamiento

Cada archivo es una conversión, no un entrenamiento: npuforge toma el checkpoint SD 1.5 indicado y lo compila a contextos QNN para la NPU Hexagon. En el grafo Swap, las residuales de LoRA (rango 64, 160 objetivos) y de ControlNet se exponen como entradas, y en Swap v2 también las K y V de cada capa de atención cruzada que consume el IP-Adapter (16 capas, IP-Adapter Plus / Plus Face). El IP-Adapter se calcula en la CPU del telefono a partir de `AbrahamPJ/nightmare-ip-adapter`. Cuando no se usa, Swap v2 penaliza un 3 % por paso.

Las compilaciones `_v79` se generaron en un Snapdragon 8 Elite con contextos de QAIRT 2.50 y requieren Hexagon v79 o superior. Las `_v73` y `_v73_nofp16` se produjeron con el kit de PC de npuforge para 8 MB de VTCM (compiladas para 8 Gen 2); la variante `_nofp16` está dirigida al 8s Gen 4, que carece de fp16 y usa un VAE entero, y no es compatible con el 8s Gen 3 por disponer este de 4 MB de VTCM. El autor advierte de que las builds `_v73` aún no se han confirmado en un teléfono real de esos chips. No se documenta composicion de dataset, número de tokens ni etapas de RLHF/DPO, porque no hubo entrenamiento.

## Capacidades

- Generación de imagen texto-a-imagen a 512×512 en estilo realista (AbsoluteReality v1.8.1) y anime (CuteYukiMix Adorable, Anything V5).
- Aplicación de LoRA intercambiables en tiempo de renderizado sin reconvertir el UNet (160 objetivos de LoRA, rango 64).
- Condicionamiento mediante ControlNet, con los modelos en el repositorio hermano `AbrahamPJ/nightmare-sd15-controlnet-qnn`.
- Condicionamiento por imagen de referencia mediante IP-Adapter Plus / Plus Face en Swap v2 y v3 (16 capas de atención cruzada).
- Ejecución de UNet y VAE en NPU Hexagon; text encoder CLIP en CPU.
- Compatibilidad con tres plantillas de grafo: Swap v1 (builds antiguas de la app), Swap v2 (IP-Adapter, ventana de latente ±8) y Swap v3 (LoRA + ControlNet + IP-Adapter).
- Sin capacidades de texto, razonamiento, código, tool calling, agentes ni audio.

## Casos de uso

- Generación de imagen local en Android de gama alta: la app Nightmare Mobile descarga el ZIP desde su pestaña Models y lo ejecuta en la NPU, sin nube y con latencia de dispositivo; encaja porque el grafo está compilado específicamente para Hexagon v79 y v73.
- Iteración de estilos sin reconversión: al exponer las residuales de LoRA como entradas, un desarrollador puede probar distintos LoRA de rango 64 sobre el mismo UNet desplegado, lo que reduce el ciclo de prueba a elegir el archivo en tiempo de renderizado.
- Control de composición con ControlNet: al aceptar las residuales de ControlNet como entradas de grafo, el mismo binario sirve para condicionamiento de pose, bordes o profundidad usando los modelos de `nightmare-sd15-controlnet-qnn`.
- Personalización por imagen de referencia (Swap v2/v3): con IP-Adapter Plus se puede fijar la identidad o el estilo de una foto de referencia calculando los embeddings en la CPU del teléfono, útil en apps de avatares o retoques.
- Prototipado de pipelines de difusión en NPU móvil: investigadores de eficiencia en dispositivo pueden usar estos contextos QAIRT 2.50 como referencia de un UNet SD 1.5 con adaptadores inyectados como entradas.
- Comparación realista frente a anime en un mismo entorno: el repositorio ofrece tres checkpoints de dos estilos con plantillas idénticas, lo que permite medir calidad y rendimiento por estilo con el mismo runtime.
- Pruebas en chips más antiguos: las builds `_v73` (8 Gen 2, 7+ Gen 3, 8 Gen 3) y `_v73_nofp16` (8s Gen 4) permiten validar el despliegue en dispositivos sin Hexagon v79.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No hay datos de FID, CLIP score, latencia por paso ni throughput en la model card; el único dato de rendimiento declarado es el sobrecoste del 3 % por paso de Swap v2 cuando el IP-Adapter no se utiliza.

## Requisitos de hardware

- Hardware objetivo: NPU Hexagon de Qualcomm. Builds `_v79` para Snapdragon 8 Elite y 8 Elite Gen 5; builds `_v73` para 8 Gen 2, 7+ Gen 3 y 8 Gen 3 (compiladas para 8 MB de VTCM); build `_v73_nofp16` para 8s Gen 4 (8 MB de VTCM, sin fp16, VAE entero).
- No compatible con el Snapdragon 8s Gen 3 (solo 4 MB de VTCM).
- VRAM dedicada: no aplica; el cómputo pesado va a la NPU y el text encoder CLIP a la CPU. Las builds `_v73` no están confirmadas en teléfono real.
- Runtime: contextos QNN generados con QAIRT 2.50 y el runtime de Nightmare Mobile; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje ni pesos GGUF/safetensors estándar.
- GPU de escritorio: no es el destino; el kit de PC de npuforge se emplea solo para compilar las builds `_v73`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Formato / destino | Adaptadores en tiempo de render | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AbrahamPJ/nightmare-sd15-swap-models | SD 1.5 convertido (3 checkpoints, 3 plantillas) | Contextos QNN para NPU Hexagon v79/v73 | LoRA (160 objetivos), ControlNet, IP-Adapter | OpenRAIL-M (y licencia de cada checkpoint) | HF, 0 descargas, 14,1 GB |
| Checkpoints originales (AbsoluteReality v1.8.1, CuteYukiMix Adorable, Anything V5) | SD 1.5 nativo | safetensors / .ckpt, GPU | No; requieren inyectar adaptadores en el runtime | Cada autor (OpenRAIL-M en derivados SD 1.5) | Páginas propias de cada checkpoint |
| AbrahamPJ/nightmare-sd15-controlnet-qnn | ControlNet SD 1.5 | Contextos QNN | N/A (es el ControlNet) | OpenRAIL-M | HF |
| AbrahamPJ/nightmare-ip-adapter | IP-Adapter Plus / Plus Face | Pesos para cálculo en CPU del teléfono | N/A (es el IP-Adapter) | OpenRAIL-M | HF |

No hay datos de rendimiento comparativo publicados, por lo que la comparación se limita a formato, capacidades y licencia.

## Limitaciones y advertencias

- Las builds `_v73` y `_v73_nofp16` no se han verificado en un dispositivo físico con esos chips; el autor lo indica explícitamente.
- Fijacion por chip: un ZIP compilado para una versión Hexagon concreta no carga en otras (v79 frente a v73, y `_nofp16` frente a variantes con fp16).
- Resolución limitada a 512×512 en las builds documentadas; no se menciona soporte de resoluciones mayores.
- Prompts en inglés, propios de SD 1.5; no se declara soporte multilingüe.
- Riesgo de sesgos y de contenido inapropiado heredado de los checkpoints SD 1.5 y de los datasets originales; la licencia OpenRAIL-M impone restricciones de uso basadas en el uso.
- Licencia efectiva: al ser conversiones sin reentrenamiento, se aplican la licencia de cada checkpoint y los permisos de su autor; verificar antes de uso comercial.
- La variante Swap v2 añade un 3 % de coste por paso si no se usa el IP-Adapter.
- Repositorio sin descargas ni valoraciones en el momento de la consulta y sin pipeline declarado; soporte comunitario y documentación dependen del proyecto Nightmare Mobile.

## Enlaces

- Hugging Face: https://huggingface.co/AbrahamPJ/nightmare-sd15-swap-models
- Repositorio de la app Nightmare Mobile: https://github.com/AbrahamPaulJ/nightmare-mobile
- Herramienta de conversión npuforge: https://github.com/AbrahamPaulJ/npuforge
- ControlNet QNN: https://huggingface.co/AbrahamPJ/nightmare-sd15-controlnet-qnn
- IP-Adapter: https://huggingface.co/AbrahamPJ/nightmare-ip-adapter
