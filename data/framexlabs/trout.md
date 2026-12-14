# FrameXlabs/Trout

## Resumen

Trout es un modelo de difusión discreta enmascarada (masked diffusion) desarrollado por FrameXlabs que genera sprites de pixel art de 16×16 píxeles a partir de descripciones textuales. Se trata de una reimplementación desde cero del mismo tipo de arquitectura que Tessera-small (TheJagStudio), con idéntico recuento de parámetros (47,6 M): un transformer bidireccional conjunto texto+píxel que trata cada sprite como una secuencia de 256 tokens sobre una paleta aprendida de 512 colores, condicionado por el codificador de texto congelado de CLIP ViT-B/32.

El modelo es relevante como ejercicio de reproducibilidad y como ejemplo de pipeline completo de difusión discreta a pequeña escala: paleta reconstruida con k-means en espacio OKLab ponderado por frecuencia, pesos entrenados desde inicialización aleatoria, y un sampler propio que implementa desenmascarado paralelo ordenado por confianza con CFG, elección con Gumbel annealing y NMS espacial. Su tamaño reducido (repo de 0,3 GB, pesos fp16) permite ejecutarlo en CPU.

La advertencia principal es que el entrenamiento fue muy corto: 3000 pasos de optimizador sobre 5 de los 15 shards del dataset Pixel Art Atlas 1.4M, en una sandbox de CPU, lo que representa aproximadamente el 0,11 % de las pasadas de sprites de la receta de referencia. El autor lo declara explícitamente como infraentrenado: produce paletas, siluetas y manchas de color plausibles, no objetos nítidos. La licencia CC BY-NC 4.0 restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional conjunto texto+píxel, difusión enmascarada de estado absorbente; hourglass 2 + 8 + 2 bloques con core patch-merged 2×2, anchura 512, 8 cabezas, QK-RMSNorm, RoPE axial 2D, Conv-SwiGLU, adaLN-single, 4 registros, self-conditioning |
| Parametros totales | 47.597.568 (47,6 M); no incluye el text tower CLIP congelado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens de sprite (16×16 píxeles) + 24 tokens de texto CLIP |
| Tipos de cuantizacion | Pesos publicados en fp16; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (condicionamiento vía CLIP ViT-B/32, orientado a prompts en inglés en los ejemplos) |
| Licencia | CC BY-NC 4.0 (uso educativo, investigación y personal no comercial con atribución; uso comercial requiere licencia aparte) |
| Formato de pesos | PyTorch `.pt` (fp16) con config, paleta e id del text encoder embebidos; no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

Trout es un transformer bidireccional que procesa de forma conjunta la secuencia de texto (24 tokens del text tower de CLIP ViT-B/32, congelado, MIT) y la secuencia de píxeles (256 tokens). La columna vertebral sigue un esquema hourglass con 2 bloques de entrada, 8 bloques centrales con patch merging 2×2 y 2 bloques de salida, anchura 512 y 8 cabezas de atención. Incorpora QK-RMSNorm, RoPE axial 2D para la estructura espacial del sprite, capas Conv-SwiGLU, modulación adaLN-single, 4 tokens de registro y self-conditioning.

El objetivo es difusión enmascarada de estado absorbente con schedule coseno, máscaras tipo blob, label smoothing perceptivo en OKLab, dropout para CFG y self-conditioning. La paleta de 512 colores se obtuvo con k-means en OKLab ponderado por frecuencia sobre el dataset, con un error medio de cuantización ΔE de 0,010 (p95 de 0,025). El sampler implementa desenmascarado paralelo ordenado por confianza con CFG, elección con Gumbel annealing y NMS espacial, y soporta inpainting.

El entrenamiento se realizó desde cero sobre Pixel Art Atlas 1.4M (5 de 15 shards, lotes de 16 sprites, 3000 pasos de optimizador, unos 48.000 sprites vistos) en una sandbox de CPU compartida. Optimizador AdamW (la referencia usaba Muon+AdamW) con warmup y decaimiento coseno, EMA 0,99. El checkpoint final reporta NLL de validación de 2,108 nats/píxel (perplejidad 8,23 sobre 512) y 56,0 % de precisión sobre píxeles enmascarados, frente a los 0,859 nats/píxel y 78,8 % de Tessera-small tras su receta completa.

## Capacidades

- Generación de sprites de pixel art de 16×16 píxeles condicionada por texto, con resolución nativa fija.
- Generación por lotes: el pipeline admite `num_per_prompt` y composición en rejilla.
- Inpainting: el sampler soporta relleno de regiones enmascaradas dentro del sprite.
- Control de generación mediante `steps`, `cfg_scale` y `seed`.
- Paleta cerrada de 512 colores aprendida del dataset, lo que garantiza coherencia cromática.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidades multilingües no documentadas; el condicionamiento depende del text tower de CLIP.

## Casos de uso

- Prototipado rápido de assets para videojuegos: generar rejillas de sprites candidatos (por ejemplo, pociones, cofres, enemigos) para iterar sobre direcciones artísticas antes de encargar el arte final.
- Generación de iconos y objetos de inventario: la paleta cerrada de 512 colores y el formato 16×16 encajan con la convención de iconos de inventario en juegos 2D.
- Relleno de sprites incompletos: usar el modo inpainting para completar zonas enmascaradas de un sprite existente manteniendo la paleta.
- Docencia e investigación sobre difusión discreta: el repositorio incluye código de inferencia, sampler, paleta y wrapper de CLIP, lo que lo hace útil para estudiar difusión enmascarada a pequeña escala en CPU.
- Generación de variaciones controladas por semilla: fijar `seed` y variar `cfg_scale` para explorar el espacio latente discreto en tareas de aumento de datos.
- Pruebas de pipelines de text-to-image en entornos sin GPU: los pesos fp16 y el tamaño de repo de 0,3 GB permiten ejecutar el modelo en CPU para validar integraciones.
- No es adecuado para generación de arte final ni para producción comercial sin un reentrenamiento sustancial y una licencia comercial.

## Benchmarks y rendimiento

| Metrica (checkpoint final) | Trout | Tessera-small (referencia, receta completa) |
|---|---|---|
| NLL de validación | 2,108 nats/píxel | 0,859 nats/píxel |
| Perplejidad (sobre 512) | 8,23 | No disponible |
| Precisión en píxeles enmascarados | 56,0 % | 78,8 % |
| Error de cuantización de paleta (ΔE medio) | 0,010 | No disponible |
| Error de cuantización de paleta (ΔE p95) | 0,025 | No disponible |
| Pasos de entrenamiento | 3000 | 82.342 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es un LLM de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 para los 47,6 M de parámetros, más el text tower de CLIP ViT-B/32 congelado (aproximadamente 150 M de parámetros adicionales).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo se entrenó y se ejecuta en CPU, por lo que no requiere acelerador.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) y en CPU.
- Opciones de despliegue: el repositorio incluye su propio pipeline (`trout.pipeline.TroutPipeline`) sobre PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a esta arquitectura de difusión discreta.
- Latencia y throughput: no disponibles; el autor indica que aumentar los pasos de muestreo y la escala CFG mejora los resultados, lo que sugiere un coste proporcional a `steps`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Trout (FrameXlabs) | 47,6 M | 256 tokens de sprite + 24 de texto | NLL 2,108; 56,0 % precisión | CC BY-NC 4.0 | Hugging Face y Space |
| Tessera-small (TheJagStudio) | 47,6 M | No disponible | NLL 0,859; 78,8 % precisión | No disponible en la información | Hugging Face |
| Otros modelos de pixel art | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa solo es posible con Tessera-small, del que Trout es una reimplementación independiente con el mismo recuento de parámetros. La diferencia de rendimiento refleja la diferencia de presupuesto de entrenamiento (3000 frente a 82.342 pasos), no una diferencia arquitectónica.

## Limitaciones y advertencias

- Modelo declarado explícitamente como infraentrenado: genera paletas, siluetas y manchas de color plausibles, no objetos nítidos ni reconocibles.
- Entrenado solo sobre 5 de los 15 shards del dataset, lo que reduce la cobertura de estilos y categorías de sprites.
- NLL de validación de 2,108 nats/píxel, muy por encima de la referencia (0,859), lo que se traduce en baja fidelidad semántica al prompt.
- Licencia CC BY-NC 4.0: prohibido el uso comercial sin licencia separada; requiere atribución ("Trout by FrameXlabs").
- El text tower de CLIP (MIT) y el dataset Pixel Art Atlas 1.4M mantienen sus propias licencias.
- Resolución fija de 16×16 píxeles y paleta cerrada de 512 colores; no admite otros tamaños ni paletas arbitrarias sin reentrenamiento.
- Idiomas soportados no documentados; el condicionamiento depende de CLIP, con sesgos propios de ese codificador.
- Riesgo de alucinación visual: al estar infraentrenado, puede producir sprites que no corresponden al prompt.
- Sin datos de sesgo demográfico ni de seguridad; no se documentan evaluaciones de robustez.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del comportamiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FrameXlabs/Trout
- Demo en vivo (Trout Pixel Studio): https://huggingface.co/spaces/FrameXlabs/Trout
- Dataset Pixel Art Atlas 1.4M: https://huggingface.co/datasets/Angais/pixel-art-atlas-1.4m
- Modelo de referencia Tessera-small: https://huggingface.co/thejagstudio/tessera-small
- Codificador de texto CLIP ViT-B/32: https://huggingface.co/openai/clip-vit-base-patch32
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
