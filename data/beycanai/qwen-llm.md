# beycanai/Qwen-LLM

## Resumen

`beycanai/Qwen-LLM` es un repositorio de empaquetado, no un modelo con entrenamiento propio: reúne 13 archivos single-file en formato safetensors con codificadores de texto de la familia Qwen (Qwen3.5-4B, Qwen3.5-9B, Qwen3-VL-8B y Qwen3.8-27B) destinados a su uso dentro de ComfyUI. Lo publica el usuario `beycanai` y combina re-uploads byte-idénticos de builds oficiales de Comfy-Org, de las versiones abliterated de wangzhang y DreamFast, y cuatro conversiones a INT8 ConvRot más un merge a BF16 realizados por el propio autor.

El interés práctico del repositorio es la reducción de memoria: los archivos `int8_convrot` de Qwen3.5-9B y Qwen3-VL-8B ocupan unos 10 GB de VRAM en ejecución frente a los 18–19,5 GB de sus equivalentes BF16, y Qwen3.8-27B pasa de 55,6 GB a 17,3 GB en su build W4A8. Todo el material es Apache-2.0.

El repositorio ocupa 229,5 GB en total, acumula 19.548 descargas y 17 likes, y se actualizó por última vez el 30 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5 / Qwen3-VL / Qwen3.8; Qwen3.5 incluye atención lineal y cabeza MTP) |
| Parametros totales | 4B, 8B, 9B y 27B segun el archivo del repositorio |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, INT8 ConvRot, W4A8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors single-file (libreria `diffusion-single-file`) |

Desglose de archivos del repositorio:

| Archivo | Modelo origen | Origen del archivo | Tamano |
|---|---|---|---|
| `Qwen3.5-9B_bf16.safetensors` | Qwen3.5-9B | Comfy-Org (re-upload) | 19,31 GB |
| `Qwen3.5-9B_int8_convrot.safetensors` | Qwen3.5-9B | conversion propia | 9,96 GB |
| `Qwen3.5-9B-abliterated_bf16.safetensors` | Qwen3.5-9B-abliterated | wangzhang (re-upload) | 18,82 GB |
| `Qwen3.5-9B-abliterated_int8_convrot.safetensors` | Qwen3.5-9B-abliterated | conversion propia | 9,47 GB |
| `Qwen3-VL-8B-Instruct_bf16.safetensors` | Qwen3-VL-8B-Instruct | Comfy-Org (re-upload) | 17,53 GB |
| `Qwen3-VL-8B-Instruct_int8_convrot.safetensors` | Qwen3-VL-8B-Instruct | Comfy-Org (re-upload) | 9,35 GB |
| `Qwen3-VL-8B-Instruct-abliterated_bf16.safetensors` | Qwen3-VL-8B-Instruct abliterated (Heretic 1.3.0) | DreamFast (re-upload) | 17,53 GB |
| `Qwen3-VL-8B-Instruct-abliterated_int8_convrot.safetensors` | Qwen3-VL-8B-Instruct abliterated | craftingmod (re-upload) | 10,98 GB |
| `Qwen3.5-4B_bf16.safetensors` | Qwen3.5-4B | Comfy-Org (re-upload) | 9,32 GB |
| `Qwen3.5-4B_int8_convrot.safetensors` | Qwen3.5-4B | conversion propia | 4,82 GB |
| `Qwen3.8-27B_bf16.safetensors` | Qwen3.8-27B | merge propio de los shards oficiales | 55,56 GB |
| `Qwen3.8-27B_int8_convrot.safetensors` | Qwen3.8-27B | conversion propia | 29,57 GB |
| `Qwen3.8-27B_w4a8.safetensors` | Qwen3.8-27B | Comfy-Org (re-upload) | 17,29 GB |

## Arquitectura y entrenamiento

No hay entrenamiento ni ajuste por parte del autor del repositorio: los pesos provienen íntegramente de los modelos base de Qwen (Qwen3.5-4B, Qwen3.5-9B, Qwen3-VL-8B-Instruct y Qwen3.8-27B), en un caso con el paso adicional de abliteration realizado por terceros (wangzhang para la versión 9B; DreamFast con Heretic 1.3.0 para la versión VL de 8B). No se documentan en el repositorio datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO.

La innovación técnica está en el empaquetado y la cuantización. Los archivos INT8 ConvRot se generan a partir del BF16 siguiendo una receta que replica el layout de las referencias de Comfy-Org, con dos particularidades propias: los 15 tensores `mtp.*` de la cabeza de multi-token prediction se conservan en BF16 tal cual venían en el origen (ComfyUI activa decodificación especulativa MTP cuando detecta `mtp.fc.weight`), y los tensores `linear_attn.A_log` y `linear_attn.norm.weight` permanecen en F32, mientras que la referencia los almacena en BF16. El archivo `Qwen3.8-27B_bf16.safetensors` es la fusión de los shards oficiales en un único safetensors. Los re-uploads conservan el sha256 del objeto LFS de su repositorio de origen.

## Capacidades

- Codificación de texto condicionante para grafos de ComfyUI (nodos `CLIPLoader` / Load CLIP), con detección automática de arquitectura por parte de ComfyUI entre Qwen3.5-4B, Qwen3.5-9B, Qwen3-VL-8B y Qwen3.8-27B.
- Soporte multimodal en la variante Qwen3-VL-8B-Instruct (visión y lenguaje).
- Decodificación especulativa mediante la cabeza MTP presente en los archivos Qwen3.5-9B.
- Variantes abliterated que eliminan los rechazos aprendidos del modelo base.
- Integración con comfy-kitchen para los formatos INT8 ConvRot y W4A8.
- No se documentan en la información disponible capacidades de tool calling, razonamiento multi-paso ni soporte multilingüe específico.

## Casos de uso

- Generación de imagen en ComfyUI: usar los archivos como codificador de texto en flujos Qwen Image (`qwen_image`) cargándolos con el nodo Load CLIP, reduciendo el consumo de VRAM a unos 10 GB con las variantes INT8 ConvRot.
- Inferencia en GPU de consumo: desplegar Qwen3.5-9B o Qwen3-VL-8B en su build INT8 ConvRot en GPUs de 12–16 GB (por ejemplo, RTX 3060 12 GB o RTX 4070 Ti Super) donde el BF16 de 18–19,5 GB no entra, manteniendo el mismo layout que las referencias de Comfy-Org.
- Flujos con Qwen3.8-27B en un único archivo: el merge BF16 y los builds INT8 ConvRot / W4A8 evitan gestionar shards y permiten servir el modelo de 27B con 17,3 GB (W4A8) en GPUs con compute capability 8.0 o superior.
- Prompts sin filtro de contenido: las variantes abliterated de Qwen3.5-9B y Qwen3-VL-8B-Instruct sirven para proyectos creativos o de investigación donde los rechazos del modelo base son un obstáculo, disponible cada una en BF16 e INT8 ConvRot.
- Pipelines de difusión con poca memoria de sistema: el formato single-file (librería `diffusion-single-file`) simplifica el traslado y la carga de modelos en entornos con almacenamiento limitado.
- Verificación reproducible de cuantizaciones: los sha256 publicados por archivo y la conservación del sha256 original en los re-uploads permiten auditar que las conversiones son fieles a los pesos de origen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM observada por el autor (builds INT8 ConvRot): ~10 GB para Qwen3.5-9B y Qwen3-VL-8B, frente a 18–19,5 GB para sus BF16.
- Qwen3.5-4B INT8 ConvRot: archivo de 4,82 GB, apto para GPUs de 8 GB con margen para el grafo.
- Qwen3.8-27B: 55,56 GB en BF16 (requiere GPU de 80 GB o descarga a CPU), 29,57 GB en INT8 ConvRot y 17,29 GB en W4A8.
- El build W4A8 exige una GPU con compute capability 8.0 o superior (Ampere, Ada o Hopper); no funciona en Turing o anteriores.
- Despliegue: ComfyUI con la extensión ComfyUI-BCNodes y una versión reciente de comfy-kitchen con soporte INT8 ConvRot y W4A8. No se documentan otros motores (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Criterio | Qwen3.5-9B (repositorio) | Qwen3-VL-8B-Instruct (repositorio) | Qwen3.8-27B (repositorio) |
|---|---|---|---|
| Parametros | 9B | 8B (VL) | 27B |
| Formatos incluidos | BF16, INT8 ConvRot | BF16, INT8 ConvRot | BF16, INT8 ConvRot, W4A8 |
| Tamano minimo de archivo | 9,96 GB (INT8 ConvRot) | 9,35 GB (INT8 ConvRot) | 17,29 GB (W4A8) |
| Licencia | Apache-2.0 | Apache-2.0 | Apache-2.0 |
| Variante abliterated | Si | Si | No incluida |
| Destino | ComfyUI single-file | ComfyUI single-file | ComfyUI single-file |

Frente a los modelos base originales de Qwen (que ofrecen formatos estándar de la librería Transformers, no compatibles directamente con los nodos de ComfyUI), este repositorio aporta el layout single-file y las cuantizaciones INT8 ConvRot / W4A8 que reducen a la mitad o menos el requisito de VRAM. No hay datos de rendimiento para comparar calidad frente a los originales.

## Limitaciones y advertencias

- No es un modelo entrenado por el autor: la calidad depende íntegramente de los pesos base de Qwen y de los pasos de abliteration de terceros, cuyos efectos sobre el equilibrio del modelo no están evaluados en el repositorio.
- Los archivos W4A8 no funcionan en GPU con compute capability inferior a 8.0 (Turing o anteriores).
- Los archivos INT8 ConvRot requieren una versión actual de ComfyUI con comfy-kitchen y soporte específico; sin él no cargan.
- La cabeza MTP se conserva en BF16 en las conversiones propias, lo que añade unos pocos GB de diferencia respecto a las referencias de Comfy-Org; ComfyUI activará decodificación especulativa MTP al detectarla.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; los modelos abliterated eliminan los rechazos aprendidos, lo que puede degradar la seguridad del contenido generado incluso fuera del uso creativo.
- Licencia Apache-2.0: uso comercial permitido con las obligaciones estándar de atribución y redistribución del aviso.
- No hay resultados de benchmarks publicados para ninguna de las cuantizaciones; las pérdidas de calidad frente a BF16 no están cuantificadas.

## Enlaces

- Repositorio: https://huggingface.co/beycanai/Qwen-LLM
- Extensión de ComfyUI: https://github.com/0xBeycan/ComfyUI-BCNodes
- Modelos base y fuentes citadas:
  - https://huggingface.co/Qwen/Qwen3.5-9B
  - https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
  - https://huggingface.co/Qwen/Qwen3.5-4B
  - https://huggingface.co/Qwen/Qwen3.8-27B
  - https://huggingface.co/wangzhang/Qwen3.5-9B-abliterated
  - https://huggingface.co/DreamFast/Qwen3-VL-8B-Heretic-1.3.0
  - https://huggingface.co/Comfy-Org/Qwen3.5
