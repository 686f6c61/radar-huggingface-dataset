# KGdom/Ming-Image-0.2-Design-8bit

## Resumen

Ming-Image-0.2-Design-8bit es una cuantización de 8 bits en formato MLX del modelo de generación de texto a imagen inclusionAI/Ming-Image-0.2-Design, pensado para ejecutarse en Apple Silicon. El repositorio lo publica KGdom (el contenido hace referencia al espacio mlx-community) y conserva la licencia MIT del modelo original. El objetivo es permitir inferencia local en macOS sin necesidad de cargar los pesos bf16 completos: el paquete ocupa 28,3 GB frente a los 49,8 GB del snapshot bf16.

El modelo está orientado al diseño gráfico: genera imágenes RGBA (con canal alfa nativo), es capaz de renderizar texto exacto en carteles y tablones y admite zonas reservadas para texto vivo. Por debajo utiliza una arquitectura Mixture-of-Experts multimodal (mllm) con conectores Qwen2, un ViT Qwen2.5, un transformer de difusión DiT y un VAE. La cuantización es weight-only affine con group size 64 y mantiene en bf16/f32 los routers MoE, embeddings, normas, ViT, cabezas de proyección, VAE y capas de condicionamiento del DiT.

Es relevante porque demuestra que un modelo de difusión con MLLM de 256 expertos enrutados puede caber en un Mac de 48 GB con calidad equivalente a bf16 en las verificaciones publicadas, y porque documenta de forma explícita un problema de transparencia no deseada en peticiones sin fondo declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts multimodal (mllm con 256 expertos enrutados) + ViT Qwen2.5 + connector Qwen2-1.5B + DiT (s3-dit) + VAE, en formato MLX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE con 256 expertos enrutados) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit weight-only affine, group size 64 (componentes mllm, connector y transformer); routers, embeddings, norms, ViT, cabezas f32, VAE y capas adaLN/embedders/final layer en bf16 o f32 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors MLX con `.scales` / `.biases` y bloque `quantization` en cada `config.json` |

## Arquitectura y entrenamiento

El modelo combina un MLLM de tipo MoE (con atención, MLPs densos y de expertos compartidos, y 256 expertos enrutados) que actúa como codificador de condicionamiento junto a un conector Qwen2-1.5B y un ViT Qwen2.5 para entrada visual. La generación se realiza con un transformer de difusión DiT denominado s3-dit, que atiende las condiciones mediante adaLN, embedders y una capa final. El VAE decodifica el latente a una imagen RGBA, por lo que el canal alfa se produce de forma nativa y no como posprocesado.

La cuantización aplicada en esta ficha es weight-only affine con grupo de 64, aplicada a mllm, connector y transformer. Se dejan a precisión completa los routers MoE, embeddings, normas, el ViT Qwen2.5, las cabezas de proyección en f32, el VAE y las capas de condicionamiento del DiT. Según el autor, el DiT no baja de 8 bits porque la cuantización a int4 de solo pesos en un DiT produce una degradación real de calidad sin ganancia de velocidad. No se detallan en la información disponible los datos de entrenamiento, el número de tokens, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto a imagen en resolución 1024², 2048² y 2560×1440 según las medidas reportadas.
- Salida RGBA con canal alfa nativo (sujetos transparentes evaluados con 6/6 aciertos por frase).
- Renderizado de texto exacto en carteles y tablones: 119/122 cadenas exactas y 13/16 tablones completamente correctos.
- Diseño gráfico con zonas reservadas para texto vivo (20/20 puntuadas limpias y 20/20 libres de texto).
- Capacidad de generar huecos transparentes en zonas reservadas (4 de 20 diseños).
- Condicionamiento multimodal mediante conectores Qwen2 y ViT Qwen2.5.
- Idiomas de prompt: inglés y chino.
- No se documentan tool calling, function calling ni modo de razonamiento en la información disponible.

## Casos de uso

- Carteles y tablones con texto exacto en macOS: el modelo acierta 119/122 cadenas exactas y 13/16 tablones completos, por lo que permite generar piezas con titulares e información concreta sin retoques manuales.
- Diseño de plantillas con zonas reservadas para texto vivo: se pueden pedir áreas limpias o transparentes donde insertar tipografía en una fase posterior; 20/20 zonas se puntúan limpias y 20/20 sin texto.
- Composición de assets con transparencia: al producir RGBA nativo con sujetos transparentes (6/6 en ambas frases de evaluación), encaja en pipelines de creación de recursos para interfaces, presentaciones o vídeo.
- Aplicaciones de escritorio en Apple Silicon: el paquete MLX de 8 bits se carga mediante el port Swift `ming-image-swift` v0.4.0 o posterior, con 7,6 GB residentes tras la carga y un pico de 27,8 GB, lo que cabe en un Mac de 48 GB.
- Generación por lotes de material gráfico en estudio: la cuantización reduce el tamaño del snapshot de 49,8 GB a 28,3 GB, facilitando almacenar y distribuir el modelo entre equipos sin sacrificar las verificaciones de calidad frente a bf16.
- Integración en flujos de diseño con prompts estructurados: los tablones con fondo declarado no presentan fugas de transparencia (0 de 16), por lo que los prompts con capa de fondo son adecuados para automatización de piezas con fondo opaco.
- Experimentación en investigación sobre difusión con MLLM MoE: el modelo permite ejecutar localmente un DiT condicionado por un MoE de 256 expertos para estudiar el efecto de la cuantización sobre la fidelidad del condicionamiento (deriva relL2 de 0,0034 / 0,0040 frente a la verdad fp32).

## Benchmarks y rendimiento

| Verificacion (mismo ruido y evaluadores que bf16) | bf16 | 8-bit |
|---|---|---|
| Tablones de texto: cadenas exactas · tablones totalmente correctos | 119/122 · 13/16 | 119/122 · 13/16 |
| Zonas reservadas para texto vivo: puntuadas limpias · libres de texto | 20/20 · 20/20 | 20/20 · 20/20 |
| De ellas, la zona es un hueco transparente y no un fondo | 4 | 4 |
| Alfa nativo: sujetos transparentes, frase 1 · frase 2 | 6/6 · 6/6 | 6/6 · 6/6 |
| Deriva de condicionamiento frente a fp32 (relL2 aprendible, prompt corto / json) | 0,0030 / 0,0032 | 0,0034 / 0,0040 |
| Coseno por forward del DiT frente a bf16 (256² y 1024², dos timesteps) | n/a | 0,9945–0,9991 |

Memoria medida sobre el tier 0.1 (formas de tensor idénticas) en un M5 Max, con la caché de buffers de MLX limitada a 2 GB:

| Metrica | Valor |
|---|---|
| Residentes tras la carga | 7,6 GB |
| Pico de `phys_footprint` a 1024², 2048² y 2560×1440 | 27,8 GB |
| Declaracion de MLXEngine | 7,9 GB residentes + 24,4 GB de activación |
| Decodificación VAE de clase 2048² | Acotada (chunked mid-attention y tiled up path, exacta) |

No se publican resultados en la información disponible para benchmarks estandar (MMLU, HumanEval, GSM8K).

## Requisitos de hardware

- VRAM/espacio estimado: snapshot de 28,3 GB; 7,6 GB residentes tras la carga; pico de proceso de 27,8 GB durante la fase de condicionamiento, cuando se carga el MLLM de 8 bits y se libera después.
- Arquitectura recomendada: Apple Silicon; las medidas se hicieron en un M5 Max y MLXEngine admite el modelo en un Mac de 48 GB.
- Cabe en consumo: sí, en Macs de 48 GB de memoria unificada o superiores; no se documenta compatibilidad con GPU CUDA.
- Despliegue: librería MLX y el port Swift `ming-image-swift` v0.4.0 o posterior con `MLXMingImage` y `MLXEngine`; el loader lee el layout tal como se publica.
- Latencia y throughput: no disponibles; el autor indica que la cuantización ahorra memoria pero no tiempo, porque el DiT está limitado por cómputo.
- La decodificación VAE de clase 2048² está acotada en memoria mediante mid-attention troceada y una ruta de upsampling por teselas.

## Comparativa con modelos similares

| Modelo | Tipo | Cuantizacion | Tamano del repo | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|---|
| KGdom/Ming-Image-0.2-Design-8bit | Texto a imagen RGBA, MLX | 8-bit | 28,3 GB | MIT | en, zh | Hugging Face |
| mlx-community/Ming-Image-0.2-Design-bf16 | Texto a imagen RGBA, MLX | bf16 | 49,8 GB | MIT | en, zh | Hugging Face |
| inclusionAI/Ming-Image-0.2-Design | Texto a imagen RGBA, base | bf16 (original) | no disponible | MIT | en, zh | Hugging Face |

El modelo base 0.1 no se incluye en la comparación detallada por falta de especificaciones en la información disponible; el autor indica que, para fondos de zona reservada, 0.1 sigue siendo un checkpoint mejor.

## Limitaciones y advertencias

- Transparencia no deseada: el modelo dibuja RGBA independientemente de la petición y, cuando el prompt no declara fondo o pide un área "left open", deja parte del lienzo transparente; 4 de 6 prompts breves ("a poster for …") devolvieron el diseño sobre lienzo transparente, frente a 1 de 6 en 0.1.
- Huecos transparentes en zonas reservadas: 4 de 20 diseños tienen un hueco transparente donde debería haber la zona, frente a 1 en 0.1. Ninguna frase de prompt probada lo evita; los prompts con fondo declarado o con capa de fondo no presentan la fuga (0 de 16 tablones).
- Mitigación obligatoria en producción: `ming-image-swift` 0.4.1 y posteriores aplanan sobre blanco cualquier petición que no sea `background: .transparent`.
- El DiT no debe cuantizarse por debajo de 8 bits: la cuantización weight-only int4 sobre un DiT produce pérdida de calidad sin ganancia de velocidad.
- Idiomas: soporte documentado solo para inglés y chino; sin datos para otros idiomas.
- Riesgo de alucinación en texto: 3 de 122 cadenas no coinciden exactamente y 3 de 16 tablones no son completamente correctos, por lo que conviene validar textos críticos.
- Licencia MIT: permite uso comercial, con la condición de conservar el aviso de copyright y la licencia del upstream incluida en el repositorio.
- Requiere Apple Silicon y memoria unificada suficiente; no hay soporte documentado para CUDA ni para despliegue con vLLM, llama.cpp o TGI.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/KGdom/Ming-Image-0.2-Design-8bit
- Modelo base: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design
- Licencia del modelo base: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design/blob/main/LICENSE
- Tier bf16 en MLX: https://huggingface.co/mlx-community/Ming-Image-0.2-Design-bf16
- Coleccion Ming-Image (MLX): https://huggingface.co/collections/mlx-community/ming-image-mlx-6ab8008988cbe1b217f90c61
- Port Swift/MLX (`ming-image-swift`): https://github.com/xocialize/ming-image-swift
