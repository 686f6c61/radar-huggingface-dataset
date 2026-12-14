# KSTRLAI/Figment-1

## Resumen

Figment 1 es un modelo de generación de vídeo texto-a-vídeo desarrollado por KSTRL, con 1.300 millones de parámetros y distribuido bajo licencia Apache 2.0. Convierte indicaciones de texto en clips cinematográficos cortos, combinando un estilo visual característico (iluminación dramática, atmósfera cuidada y movimiento de cámara deliberado) con un tamaño reducido que permite ejecutarlo en GPUs de consumo. Su arquitectura es de difusión y se distribuye como checkpoint fusionado listo para cargar, además de un adaptador LoRA opcional.

La relevancia de Figment 1 reside en su huella compacta: el modelo completo ocupa unos 2,84 GB en fp16 y, según el autor, puede ejecutarse en tarjetas con 8 GB de VRAM. Esto lo sitúa en la categoría de modelos de vídeo accesibles para entornos de desarrollo locales, prototipado e integración en ComfyUI, frente a alternativas de mayor tamaño que requieren hardware de centro de datos.

El modelo no incluye el codificador de texto ni el VAE; para generar vídeo es necesario emparejarlo con el codificador umT5-XXL y el VAE de Wan 2.1. Se activa mediante la frase disparadora `kstrl figment, ` al inicio del prompt.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión (text-to-video) |
| Parámetros totales | 1.300 millones (1,3B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp16 (checkpoint publicado); otras cuantizaciones no documentadas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Figment 1 es un modelo de difusión para generación de vídeo condicionada por texto. Se distribuye como checkpoint fusionado (`figment-1.safetensors`, 2,84 GB en fp16) y como adaptador LoRA independiente (`lora/figment-1-lora.safetensors`, 175 MB), que permite aplicar el estilo Figment sobre el modelo de difusión original. El modelo depende de un codificador de texto externo (umT5-XXL) y del VAE de Wan 2.1, lo que lo vincula a la familia de modelos de vídeo Wan 2.1.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.). El autor indica únicamente que el modelo responde bien a indicaciones sobre iluminación, estado de ánimo y movimiento de cámara, y que su estilo característico se activa con la frase disparadora `kstrl figment, `.

## Capacidades

- Generación de vídeo a partir de texto: produce clips cortos con dirección cinematográfica (iluminación, atmósfera, movimiento de cámara como push-in lento, cámara en mano o tomas aéreas con dron).
- Control de estilo mediante la frase disparadora `kstrl figment, ` al inicio del prompt.
- Seguimiento de instrucciones sobre cámara y luz: el autor destaca la respuesta a indicaciones de iluminación, mood y movimiento.
- Compatibilidad con ComfyUI como modelo de difusión drop-in.
- Uso como checkpoint fusionado o como adaptador LoRA sobre el modelo base.
- Soporte de prompt negativo (el autor recomienda uno con términos como blurry, low quality, distorted face, deformed hands, etc.).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni multilingüismo.

## Casos de uso

- Prototipado de vídeo generativo en local: con 2,84 GB en fp16 y ejecución viable en GPUs de 8 GB, permite iterar prompts y ajustes de cámara sin depender de infraestructura cloud.
- Creación de clips cinematográficos de estilo coherente: la frase disparadora `kstrl figment, ` unifica la estética de una serie de clips, útil para storyboards o pruebas de concepto visuales.
- Integración en flujos ComfyUI: se carga como modelo de difusión en el nodo Load Diffusion Model, lo que facilita incorporarlo a pipelines existentes de la familia Wan 2.1 con umT5-XXL y VAE de Wan 2.1.
- Generación de material de referencia para previsualización: clips de ~1,4 segundos a 624 × 352 con 33 fotogramas y 20 iteraciones sirven como referencias rápidas para equipos de dirección de arte o montaje.
- Personalización de estilo mediante LoRA: el adaptador de 175 MB permite aplicar el look Figment sobre el modelo base en flujos propios sin sustituir el checkpoint completo.
- Experimentación académica con modelos de difusión de vídeo compactos: su tamaño reducido y licencia Apache 2.0 facilitan la reproducción de experimentos y la comparación con modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el autor indica que el modelo puede ejecutarse en GPUs de 8 GB de VRAM; el checkpoint fp16 ocupa 2,84 GB, a lo que hay que sumar el codificador umT5-XXL y el VAE de Wan 2.1.
- GPU recomendadas: no se especifican modelos concretos; por la indicación de 8 GB de VRAM, encajan tarjetas de consumo como RTX 3060 Ti, RTX 3070, RTX 4060 Ti o superiores.
- Cabe en GPU de consumo: sí, según el autor, en tarjetas con 8 GB de VRAM.
- Opciones de despliegue: ComfyUI (flujo estándar de la familia Wan 2.1 con Load Diffusion Model, Load CLIP y Load VAE). No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de difusión de vídeo).
- Latencia y throughput: no disponibles. La configuración de referencia usa 20 iteraciones de muestreo, guidance scale 6.0 y flow shift 3.0 a 624 × 352 y 33 fotogramas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. La siguiente tabla recoge únicamente los datos disponibles de Figment 1; el resto de campos se marcan como no disponibles.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Figment 1 | 1,3B | no disponible | Apache 2.0 | Hugging Face (KSTRLAI/Figment-1) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Genera clips cortos y de resolución modesta (referencia: 624 × 352, 33 fotogramas, ~1,4 s a 24 fps); mayor duración o resolución puede degradar la calidad o exigir más memoria.
- Los detalles finos como manos, caras y texto en pantalla pueden aparecer distorsionados.
- Como todo modelo generativo de vídeo, puede producir artefactos o no seguir partes del prompt; el autor recomienda revisar las salidas antes de usarlas.
- No se documentan sesgos conocidos ni cobertura idiomática; no hay datos sobre idiomas soportados.
- Requiere componentes externos (umT5-XXL y VAE de Wan 2.1) cuyas licencias deben verificarse por separado.
- No se debe apilar el LoRA sobre el checkpoint fusionado, según indica el autor.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los componentes externos y de los datos de entrenamiento, no documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KSTRLAI/Figment-1
- Checkpoint: https://huggingface.co/KSTRLAI/Figment-1/resolve/main/figment-1.safetensors
- LoRA: https://huggingface.co/KSTRLAI/Figment-1/resolve/main/lora/figment-1-lora.safetensors
- Muestra 1: https://huggingface.co/KSTRLAI/Figment-1/resolve/main/samples/cliff-woman-storm.mp4
- Muestra 2: https://huggingface.co/KSTRLAI/Figment-1/resolve/main/samples/chef-flambe-kitchen.mp4
- Muestra 3: https://huggingface.co/KSTRLAI/Figment-1/resolve/main/samples/desert-canyon-rider.mp4
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
