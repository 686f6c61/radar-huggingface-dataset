# IxMxAMAR/Huihui-Qwen3-4B-abliterated-v2-fp8_scaled

## Resumen

Huihui-Qwen3-4B-abliterated-v2-fp8_scaled es una cuantizacion en FP8 escalado del modelo Huihui-Qwen3-4B-abliterated-v2, un fine-tune abliterado de Qwen3-4B publicado por el usuario IxMxAMAR. El checkpoint se distribuye como un unico fichero safetensors de 4.022.775.126 bytes (aproximadamente 4,0 GB) pensado para su uso como text encoder en ComfyUI, en particular con el nodo `CLIPLoader` y modelos como Z-Image/Lumina2.

La relevancia practica de este repositorio es el empaquetado: convierte los shards BF16 originales a pesos `float8_e4m3fn` con escalas F32 por tensor y metadatos `.comfy_quant`, un formato nativo de ComfyUI (`TensorCoreFP8Layout`) que reduce el peso en memoria sin salir del ecosistema de ComfyUI. La licencia declarada es apache-2.0, heredada del modelo base Qwen3.

No se dispone de informacion de pipeline, idiomas soportados ni resultados de benchmarks en los datos proporcionados; el repositorio aparece con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B, fine-tune abliterado); 36 bloques transformer segun el detalle de cuantizacion |
| Parametros totales | No disponible en la informacion proporcionada (el nombre indica 4B; el checkpoint pesa 4.022.775.126 bytes) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 escalado (`float8_e4m3fn`) con escalas F32 por tensor; 253 capas cuantizadas (1 embedding + 252 proyecciones lineales); RMSNorm, `q_norm` y `k_norm` permanecen en BF16 |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (checkpoint unico, 904 tensores) |

## Arquitectura y entrenamiento

El modelo es un derivado de Qwen3-4B en su variante abliterada de huihui-ai, es decir, un fine-tune que elimina direcciones de rechazo del modelo original. El checkpoint distribuido aqui no incluye el entrenamiento del modelo base ni detalles del proceso de abliteracion; unicamente documenta la conversion de los dos shards BF16 originales a un unico fichero FP8 escalado.

La cuantizacion aplica `TensorCoreFP8Layout` nativo de ComfyUI: pesos F8_E4M3 con una escala escalar F32 `weight_scale` por tensor y metadatos `.comfy_quant` con `{"format":"float8_e4m3fn"}`. Se cuantizaron 253 capas (el embedding y 252 proyecciones lineales repartidas en 36 bloques transformer) y se dejaron en BF16 todas las normas RMSNorm, incluidas `q_norm` y `k_norm`. El autor publica los SHA-256 de los shards fuente (`model-00001-of-00002.safetensors` y `model-00002-of-00002.safetensors`) para verificar la trazabilidad de la conversion.

## Capacidades

- Generacion de texto y actuacion como text encoder condicionado en ComfyUI.
- Uso integrado en el nodo `CLIPLoader` de ComfyUI (tipo `lumina2` para Z-Image).
- Fine-tune abliterado: el modelo base de huihui-ai elimina mecanismos de rechazo, lo que cambia el comportamiento ante peticiones filtradas.
- Capacidades de razonamiento, codigo, matematicas o tool calling de Qwen3-4B no verificadas en la informacion proporcionada.
- Soporte multilingue no disponible.
- No se documentan modos especiales (thinking, vision, audio) en esta ficha.

## Casos de uso

- Generacion de imagenes en ComfyUI con Z-Image/Lumina2: el modelo se carga como text encoder en `CLIPLoader` (tipo `lumina2`) desde `ComfyUI/models/text_encoders/`, aprovechando el empaquetado FP8 nativo para reducir memoria frente a los shards BF16.
- Pipelines de difusion en produccion con VRAM limitada: al tratarse de un unico fichero de ~4 GB en FP8 en lugar de dos shards BF16, simplifica el despliegue y reduce la huella en memoria del codificador de texto.
- Investigacion sobre ablacion de rechazo: el modelo base abliterado permite estudiar como cambia el comportamiento del text encoder en prompts que normalmente se rechazan.
- Experimentacion con cuantizacion FP8 en ComfyUI: sirve como referencia de `TensorCoreFP8Layout` con escalas por tensor y normas en BF16 frente a alternativas GGUF o FP16.
- Prototipado de aplicaciones de generacion condicionada por texto en local: el checkpoint unico se integra directamente en flujos de trabajo de ComfyUI sin pasos de conversion adicionales.
- Evaluacion comparativa de cuantizaciones: util para medir perdida de calidad de FP8 escalado frente al BF16 original en tareas de codificacion de prompts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El checkpoint ocupa 4.022.775.126 bytes (~4,0 GB) en disco; la VRAM para inferencia depende del framework y del overhead de activaciones, no disponible en la informacion proporcionada.
- No se han publicado GPU recomendadas ni mediciones de latencia o throughput.
- No se indica si cabe en GPU de consumo; el tamano del fichero es compatible con GPUs de 8 GB o mas, pero esto no esta confirmado por el autor.
- Despliegue previsto: ComfyUI (nodo `CLIPLoader`, tipo `lumina2`). Soporte en vLLM, llama.cpp, Ollama o TGI no disponible para este formato FP8 nativo de ComfyUI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| IxMxAMAR/Huihui-Qwen3-4B-abliterated-v2-fp8_scaled | No disponible (nombre indica 4B) | No disponible | apache-2.0 | Hugging Face, formato safetensors FP8 para ComfyUI |
| huihui-ai/Huihui-Qwen3-4B-abliterated-v2 | No disponible (nombre indica 4B) | No disponible | No disponible | Hugging Face, shards BF16 originales |
| Qwen3-4B | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

Los dos primeros comparten modelo base; la diferencia es el formato (BF16 en dos shards frente a FP8 escalado en un fichero). No hay datos de rendimiento para comparar.

## Limitaciones y advertencias

- La abliteracion elimina mecanismos de rechazo del modelo base; el comportamiento ante contenido sensible puede ser inapropiado para productos dirigidos al publico general sin filtros adicionales.
- Riesgo de alucinacion no evaluado en la informacion proporcionada.
- No hay datos sobre idiomas soportados ni longitud de contexto, por lo que no se puede garantizar el funcionamiento en castellano ni en contextos largos.
- El formato `TensorCoreFP8Layout` es especifico de ComfyUI; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- La cuantizacion FP8 puede introducir perdida de calidad respecto al BF16 original; no se publican evaluaciones que la cuantifiquen.
- El repositorio no tiene descargas ni likes en el momento de la consulta; no existe validacion comunitaria documentada.
- Licencia apache-2.0 declarada, pero las condiciones del modelo base y del fine-tune abliterado no se detallan en la ficha.

## Enlaces

- [IxMxAMAR/Huihui-Qwen3-4B-abliterated-v2-fp8_scaled](https://huggingface.co/IxMxAMAR/Huihui-Qwen3-4B-abliterated-v2-fp8_scaled)
- [huihui-ai/Huihui-Qwen3-4B-abliterated-v2](https://huggingface.co/huihui-ai/Huihui-Qwen3-4B-abliterated-v2)
