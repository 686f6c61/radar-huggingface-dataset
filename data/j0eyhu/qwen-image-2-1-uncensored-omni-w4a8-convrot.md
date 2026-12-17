# j0eyhu/Qwen-Image-2.1-Uncensored-Omni-W4A8-ConvRot

## Resumen

Qwen-Image-2.1-Uncensored-Omni-W4A8-ConvRot es una cuantización comunitaria en formato W4A8 ConvRot del transformer de difusión BF16 publicado por ChatR Labs como `Qwen-Image-2.1-Uncensored-Omni-Quantized`. El checkpoint original de ChatR Labs corresponde al paso 90.000 de entrenamiento y fusiona un adaptador Omni de rango 128 sobre el modelo base `Qwen/Qwen-Image-2.1` con fuerza LoRA 1.0. Este artefacto es una derivada cuantizada, no un fine-tune nuevo ni un LoRA de aceleración, y no procede de Qwen ni de ChatR Labs.

El modelo resuelve generación de imagen a partir de texto y edición de imagen mediante el path nativo de condicionamiento por imagen de referencia de Qwen-Image-2.1, con la particularidad de estar etiquetado como "uncensored", lo que implica que el filtrado de contenido se ha relajado en el modelo fuente. La relevancia práctica del artefacto es el ahorro de memoria: reduce el transformer BF16 de 13,25 GiB a 3,91 GiB, aproximadamente el 29,5 % del original y en torno al 54 % de la build INT8 ConvRot oficial, lo que facilita su uso en GPUs de gama media dentro de ComfyUI.

El repositorio solo contiene el transformer de difusión cuantizado. Es necesario aportar por separado el text encoder, el processor y el VAE compatibles de Qwen-Image-2.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (componente `transformer` de Qwen-Image-2.1) con 32 bloques |
| Parametros totales | 6,98 B en el plan de cuantización (224 capas cuantizadas); el BF16 de origen no reporta el total de forma explícita |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A8 ConvRot nativo de ComfyUI (`asym_w4a8_int8`), `group_size` 16 en almacenamiento y `convrot_groupsize` 256 en las 224 capas; 73 tensores permanecen en BF16 |
| Idiomas soportados | no disponible |
| Licencia | `other` / `qwen-research` (enlace a la licencia del modelo base de ChatR Labs) |
| Formato de pesos | safetensors, 1193 tensores: 224 capas × 5 tensores (peso empaquetado I8, `weight_s_rel` F8_E4M3, `weight_s_channel` F32, `weight_codebook` F32, `comfy_quant` U8) más 73 tensores BF16 passthrough |

## Arquitectura y entrenamiento

El artefacto es una cuantización del transformer de difusión de Qwen-Image-2.1, que en el checkpoint fuente de ChatR Labs incorpora un adaptador Omni de rango 128 fusionado a fuerza 1.0 sobre el modelo base. Se cuantizaron 224 matrices de peso de atención y MLP distribuidas en 32 bloques: `attn.to_q`, `attn.to_k`, `attn.to_v` y `attn.to_out.0` (4096 × 4096), además de `img_mlp.gate_layer` y `img_mlp.proj` (12288 × 4096) e `img_mlp.out` (4096 × 12288). Todas las capas usan `group_size` 256 y W4A8 ConvRot, sin fallback a int8. Los 73 tensores restantes (65 no bidimensionales y 8 fuera de los bloques indexados) conservan la precisión BF16 del origen.

La conversión se realizó con `Comfy-Org/comfy-model-tools` (`quant_int8_convrot.py`, commit `0888f980c2300daddfc417a30f8b4a54308e4f03`) con las opciones `--w4a8`, `--group-size 16` y `--min-gemm 256`, en un entorno con NVIDIA L4 (sm_89), Python 3.12.1, `torch 2.15.0+cu132` y `comfy-kitchen 0.2.44`. El resultado es un único fichero de 3,91 GiB (4.203.415.840 bytes). El autor no documenta datos de entrenamiento, composición del dataset ni uso de RLHF o DPO para este artefacto, ya que no es un entrenamiento sino una conversión de pesos.

## Capacidades

- Generación de imagen a partir de texto (pipeline `text-to-image`) mediante el transformer cuantizado.
- Edición de imagen mediante el path nativo de condicionamiento por imagen de referencia de Qwen-Image-2.1 (modo edit del Text Encoder), aunque el autor indica que la edición con este artefacto W4A8 no se ha probado.
- Modelo etiquetado como "uncensored": el filtrado de contenido del modelo fuente está relajado.
- Compatibilidad con LoRAs Turbo de 8 y 4 pasos documentados por ChatR Labs para la familia (fuerza 1.0, CFG 1.0), si bien su compatibilidad con este checkpoint W4A8 no está verificada.
- Integración en ComfyUI mediante el nodo Load Diffusion Model con `weight_dtype: default`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo, al tratarse de un modelo de generación de imagen.

## Casos de uso

- Generación de imágenes en ComfyUI con VRAM limitada: el transformer cuantizado ocupa 3,91 GiB frente a los 13,25 GiB del BF16, lo que permite cargar el modelo en GPUs de gama media junto con el text encoder, el VAE y el resto de componentes.
- Prototipado rápido de pipelines text-to-image: con los ajustes recomendados (35 pasos, CFG real 5.0, sampler `er_sde`, scheduler `simple`, resolución 768 × 1152 o 1024 × 1024 y KV cache activada) se puede iterar sobre prompts sin necesidad de hardware de centro de datos.
- Edición de imágenes con imagen de referencia: usando el path nativo de Qwen-Image-2.1 en modo edición se pueden aplicar transformaciones guiadas por una imagen de entrada, siempre que se valide previamente la calidad con este checkpoint cuantizado.
- Despliegue en entornos con restricciones de memoria o de ancho de banda: el fichero único de 3,91 GiB simplifica la distribución y el almacenamiento en comparación con el BF16 o con la build INT8 ConvRot oficial.
- Experimentación con contenido sin filtrado: al tratarse de una variante "uncensored", encaja en proyectos de investigación sobre generación de imagen con políticas de contenido relajadas, sujeto a la licencia `qwen-research`.
- Integración en flujos de trabajo de ComfyUI ya existentes: al usar el formato nativo `asym_w4a8_int8`, se puede sustituir el transformer en grafos ya montados para Qwen-Image-2.1 sin cambiar el resto de nodos, siempre que el runtime `comfy-kitchen` sea >= 0.2.42.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir el impacto de W4A8 ConvRot frente a BF16 e INT8 en calidad visual, aunque el autor advierte de que esa comparación controlada de calidad de imagen no se ha realizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de imagen en la información disponible. El autor indica explícitamente que la calidad visual, la adherencia al prompt, la calidad de edición, la compatibilidad con LoRAs Turbo, la latencia y el pico de memoria no se han evaluado para este checkpoint W4A8, y que los benchmarks publicados por ChatR Labs se ejecutaron sobre el modelo fuente.

Los únicos datos numéricos disponibles son de validación estructural y de reconstrucción de pesos:

| Metrica | Resultado |
|---|---|
| Capas cuantizadas válidas | 224/224 con configuración `comfy_quant` válida; 0 claves ausentes, 0 partes cuantizadas ausentes, 0 escalas no finitas |
| Error relativo medio de dequantización frente al BF16 | 7,312 % (mínimo 7,291 %, máximo 7,317 %), coseno ≈ 1,000 |
| Capas por encima del umbral de aviso del 10 % | 0 |
| Error relativo en tres capas muestreadas en CPU | 7,31–7,33 %, coseno ≈ 1,0 |
| Tiempo de conversión | 30,0 s y 32,7 s en dos ejecuciones independientes en NVIDIA L4, con SHA256 idéntico (salida determinista) |
| Tiempo de dry-run del plan de cuantización | 9,7 s en NVIDIA L4 |

El error relativo se define como `||dequant - source|| / ||source||` y mide la reconstrucción de pesos frente al BF16, no una comparación controlada de calidad de imagen.

## Requisitos de hardware

- VRAM estimada para el transformer: 3,91 GiB de pesos en disco; el pico de memoria en inferencia no ha sido medido por el autor.
- Memoria adicional necesaria: hay que sumar el text encoder, el processor y el VAE de Qwen-Image-2.1, que no están incluidos en el repositorio.
- GPU recomendadas: el autor validó la conversión en NVIDIA L4 (sm_89); no se documentan pruebas de inferencia en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: el tamaño de pesos (3,91 GiB) es compatible con GPUs de consumo de 8 GB o más una vez añadidos los componentes auxiliares, aunque no hay mediciones publicadas que lo confirmen.
- Opciones de despliegue: ComfyUI con `comfy-kitchen` >= 0.2.42 (construido y validado con 0.2.44). El autor advierte de que este fichero único está pensado para ComfyUI y no para carga directa con Diffusers `from_pretrained`; no se debe asumir soporte en otros loaders.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2.1-Uncensored-Omni-W4A8-ConvRot (este) | 6,98 B cuantizados (224 capas) | no disponible | safetensors W4A8 ConvRot, 3,91 GiB | `qwen-research` | Hugging Face, 0 descargas, 0 likes |
| chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized (base) | no disponible | no disponible | safetensors cuantizado | `qwen-research` | Hugging Face |
| Qwen/Qwen-Image-2.1 (modelo original) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Build INT8 ConvRot oficial (referenciada por el autor) | no disponible | no disponible | INT8 ConvRot, ~7,2 GiB (54 % del BF16 según el autor) | no disponible | no disponible |

El autor indica que el artefacto ocupa aproximadamente el 29,5 % del transformer BF16 (13,25 GiB) y en torno al 54 % de la build INT8 ConvRot oficial. No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- El artefacto no se ha ejecutado de extremo a extremo en ComfyUI ni para text-to-image ni para edición de imagen; la calidad visual, la adherencia al prompt, la latencia y el pico de memoria no están evaluados.
- Los números de error relativo miden reconstrucción de pesos frente al BF16 y no constituyen una comparación controlada de calidad de imagen.
- La compatibilidad con los LoRAs Turbo de 8 y 4 pasos de ChatR Labs no ha sido probada con este checkpoint W4A8.
- La edición de imagen con este artefacto no ha sido probada.
- Solo se incluye el transformer; sin text encoder, processor y VAE compatibles el modelo no es funcional.
- Requiere un runtime que soporte el layout nativo `asym_w4a8_int8` (`comfy-kitchen` >= 0.2.42); no se debe asumir compatibilidad con Diffusers `from_pretrained` ni con loaders antiguos.
- Licencia `qwen-research`: restricciones para uso comercial no detalladas en la información disponible, pero la denominación indica uso de investigación; conviene revisar el enlace de licencia del modelo base antes de cualquier despliegue productivo.
- El modelo está etiquetado como "uncensored", lo que implica riesgo de generar contenido no filtrado y responsabilidad adicional para el operador.
- Riesgo de sesgos y de alucinación visual no documentado en la información disponible.
- Idiomas soportados no disponibles.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que reduce la evidencia comunitaria de funcionamiento.

## Enlaces

- Hugging Face: https://huggingface.co/j0eyhu/Qwen-Image-2.1-Uncensored-Omni-W4A8-ConvRot
- Modelo base: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized
- Licencia del modelo base: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized/raw/main/LICENSE
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen-Image-2.1
- Herramienta de conversión: https://github.com/Comfy-Org/comfy-model-tools
