# mlx-community/Ming-Image-0.2-Design-4bit

## Resumen

Ming-Image-0.2-Design es un modelo de generacion de imagenes texto-a-imagen desarrollado por inclusionAI, disenado especificamente para graphic design: carteles, boards con texto exacto, composiciones con zonas reservadas y salida nativa en RGBA. Su arquitectura combina un MLLM MoE (con 256 expertos enrutados) como codificador de condicionamiento, un conector Qwen2-1.5B y un backbone DiT (S3-DiT) que genera la imagen final. Esta ficha cubre la variante cuantizada a 4 bits publicada por mlx-community para Apple Silicon.

La version aqui descrita, `mlx-community/Ming-Image-0.2-Design-4bit`, es un tier pre-cuantizado en formato MLX que reduce el repo de 49,8 GB (bf16) a 20,5 GB, permitiendo su ejecucion en un Mac de 36 GB de memoria unificada sin necesidad de cargar nunca los pesos en bf16. Se carga mediante el port Swift/MLX `ming-image-swift` (v0.4.0 o superior).

Es relevante para desarrolladores que quieran ejecutar un modelo de generacion de diseno grafico con soporte de transparencia nativa y texto renderizado con precision en hardware de consumo Apple, sin depender de GPUs NVIDIA ni de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLLM MoE + conector Qwen2-1.5B + DiT (S3-DiT), difusion texto-a-imagen |
| Parametros totales | no disponible |
| Parametros activos | 256 expertos enrutados en el MLLM (numero de activos por token no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLLM), 8-bit (conector y DiT), bf16/f32 en routers, embeddings, norms, ViT, cabezas de proyeccion, VAE y capas de condicionamiento del DiT; cuantizacion afin de solo pesos con group size 64 |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, con `.scales` y `.biases` junto a cada peso cuantizado) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de difusion condicionada por un MLLM multimodal. El componente `mllm/` es un transformer MoE con atencion, MLPs densos y compartidos, y 256 expertos enrutados; actua como codificador de condicionamiento semantico del prompt. Un conector Qwen2-1.5B traduce esa representacion hacia el espacio del DiT, que es el generador de imagenes propiamente dicho (S3-DiT). La salida es RGBA de forma nativa, lo que permite sujetos transparentes y zonas reservadas como huecos transparentes en lugar de fondos solidos.

En esta variante MLX, el MLLM se cuantiza a 4 bits, mientras que el conector y el DiT se mantienen a 8 bits; los routers MoE, embeddings, norms, el ViT Qwen2.5, las cabezas de proyeccion en f32, el VAE y las capas de condicionamiento del DiT (adaLN, embedders, capa final) se conservan en bf16/f32. La model card justifica no bajar el DiT de 8 bits: la cuantizacion int4 de solo pesos en un DiT degrada la calidad sin aportar velocidad, ya que el DiT es compute-bound. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generacion de imagenes texto-a-imagen con salida nativa RGBA.
- Renderizado de texto exacto en la imagen (boards de texto con cadenas verificables).
- Diseno grafico: carteles, composiciones con zonas reservadas para texto en vivo.
- Sujetos transparentes y fondos transparentes (canal alfa nativo).
- Soporte de prompts cortos y prompts estructurados en JSON.
- Condicionamiento multimodal mediante MLLM MoE con 256 expertos.
- Idiomas: ingles y chino.
- No se documenta soporte de tool calling, agentes ni audio en la informacion disponible.

## Casos de uso

- Generacion de carteles para eventos: el modelo produce boards con texto renderizado de forma exacta (118/122 cadenas correctas en el tier 4-bit), adecuado para prototipado rapido de carteles en un Mac.
- Diseno de materiales con zonas reservadas para texto dinamico: las zonas reservadas se generan limpias y sin texto (20/20 en las pruebas), lo que permite superponer texto en vivo en postproduccion.
- Assets con transparencia para interfaces: al dibujar RGBA de forma nativa, los sujetos transparentes (6/6 en las pruebas) sirven directamente como PNG con alfa para apps y webs.
- Prototipado de diseno grafico en local: un Mac de 36 GB puede ejecutar el modelo sin GPU dedicada, util para iterar rapido en estudios pequenos.
- Generacion de composiciones con capas de fondo estructuradas: los prompts estructurados con capa de fondo no filtran transparencia no deseada (0 de 16 boards), lo que permite pipelines con fondo controlado.
- Integracion en herramientas Swift/macOS: mediante `ming-image-swift` y `MLXEngine` se puede embeber la generacion de imagenes en apps nativas de Apple Silicon.
- Experimentacion e investigacion en difusion sobre Apple Silicon: el tier 4-bit permite reproducir el modelo base con pesos bit-identicos a cuantizar en carga, util para estudios de cuantizacion.

## Benchmarks y rendimiento

| Prueba (mismo ruido y scorers que bf16) | bf16 | 8-bit | 4-bit |
|---|---|---|---|
| Boards de texto: cadenas exactas · boards totalmente correctos | 119/122 · 13/16 | 119/122 · 13/16 | 118/122 · 12/16 |
| Zonas reservadas para texto en vivo: limpias · sin texto | 20/20 · 20/20 | 20/20 · 20/20 | 20/20 · 20/20 |
| De las cuales la zona es un hueco transparente, no un fondo (0.1: 1) | 4 | 4 | 4 |
| Alfa nativo: sujetos transparentes, frase 1 · frase 2 | 6/6 · 6/6 | 6/6 · 6/6 | 6/6 · 6/6 |
| Deriva de condicionamiento vs verdad fp32 (relL2 aprendible, prompt corto / json) | 0,0030 / 0,0032 | 0,0034 / 0,0040 | 0,0074 / 0,0090 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al tratarse de un modelo de generacion de imagenes.

## Requisitos de hardware

- Memoria: el tier 4-bit ocupa 20,5 GB en disco; residente tras carga 7,6 GB y pico de proceso de 19,7 GB a 1024², 2048² y 2560x1440 (medido en un M5 Max con cache de buffers MLX limitada a 2 GB).
- `MLXEngine` declara 7,9 GB residentes mas 14,6 GB de activacion, admitido en un Mac de 36 GB.
- Cabe en Mac con Apple Silicon de 36 GB o superior; no requiere GPU NVIDIA.
- El pico se produce en la etapa de condicionamiento, cuando se carga el MLLM 4-bit, condiciona y se libera.
- La decodificacion VAE de clase 2048² esta acotada (atencion intermedia chunked y ruta de subida tileada, exacta).
- Despliegue: `ming-image-swift` v0.4.0 o superior con `MLXEngine` (Swift/MLX). No se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: la cuantizacion ahorra memoria, no tiempo; el DiT es compute-bound. No se publican cifras de latencia o throughput en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ming-Image-0.2-Design-4bit (este) | no disponible (MLLM MoE + DiT) | no disponible | RGBA nativo | MIT | MLX, Apple Silicon |
| Ming-Image-0.2-Design-bf16 | no disponible | no disponible | RGBA nativo | MIT | MLX, Apple Silicon |
| Ming-Image-0.2-Design-8bit | no disponible | no disponible | RGBA nativo | MIT | MLX, Apple Silicon |
| Ming-Image-0.1 (referencia en la model card) | no disponible | no disponible | RGBA nativo | MIT | MLX |

No se dispone de comparativas con modelos de otras familias (p. ej. FLUX, SDXL) en la informacion proporcionada; no disponible.

## Limitaciones y advertencias

- El modelo dibuja RGBA siempre, y en 0.2 a menudo deja parte del lienzo transparente cuando el prompt no especifica fondo o pide un area "abierta": 4 de 6 prompts escuetos devolvieron el diseno sobre lienzo transparente (0.1: 1 de 6), y 4 de 20 disenos de zona tienen un hueco transparente donde deberia estar la zona (0.1: 1). Ninguna frase de prompt probada lo evita.
- Los prompts que declaran su fondo o los prompts estructurados con capa de fondo no filtran transparencia (0 de 16 boards de texto).
- `ming-image-swift` 0.4.1 y posteriores aplanan sobre blanco cualquier peticion que no sea `background: .transparent`.
- Para fondos de zonas reservadas, 0.1 sigue siendo el checkpoint mejor.
- Coste frente a bf16: un board de texto adicional con una palabra mal escrita (118/122 cadenas exactas frente a 119/122).
- Deriva de condicionamiento mayor que bf16 (0,0074 / 0,0090 frente a 0,0030 / 0,0032 en relL2).
- Idiomas limitados a ingles y chino.
- Licencia MIT, permite uso comercial; se incluye la LICENSE upstream.
- No se documentan sesgos conocidos ni tasas de alucinacion en la informacion disponible.
- La cuantizacion no acelera la inferencia; el DiT es compute-bound.

## Enlaces

- Hugging Face (este tier): https://huggingface.co/mlx-community/Ming-Image-0.2-Design-4bit
- Modelo base: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design
- Licencia upstream: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design/blob/main/LICENSE
- Tier bf16: https://huggingface.co/mlx-community/Ming-Image-0.2-Design-bf16
- Tier 8-bit: https://huggingface.co/mlx-community/Ming-Image-0.2-Design-8bit
- Coleccion Ming-Image (MLX): https://huggingface.co/collections/mlx-community/ming-image-mlx-6ab8008988cbe1b217f90c61
- Codigo (Swift/MLX): https://github.com/xocialize/ming-image-swift
