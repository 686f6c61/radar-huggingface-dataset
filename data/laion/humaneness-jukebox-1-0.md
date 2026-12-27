# laion/Humaneness-Jukebox-1.0

## Resumen

Humaneness-Jukebox 1.0 es un modelo de generación de música completa (letra y audio) desarrollado por LAION, distribuido como pesos abiertos bajo la licencia MITNC-1.1. Se construye sobre ACE-Step 1.5 y sobre la versión anterior Humaneness-Jukebox 0.9, e incorpora una destilación en dos etapas pensada para que una única línea de prompt en lenguaje natural produzca audio con calidad de estudio sin necesidad de aplicar CFG negativo ni de redactar prompts técnicos extensos.

El sistema combina dos componentes principales: un LM compositor semántico de 4,2 mil millones de parámetros que opera a 5 Hz y un DiT (Diffusion Transformer) de 4,17 mil millones de parámetros que genera el audio final. La destilación se realizó sobre 50 géneros musicales multiplicados por 19 idiomas, lo que da lugar a 950 grupos y 11.400 canciones sintéticas de 60 segundos generadas por el modelo profesor.

Su relevancia radica en que elimina dos costes habituales en este tipo de pipelines: la ingeniería de prompts complejos y el pase adicional de CFG negativo en ambos componentes. El repositorio ocupa 17,4 GB e incluye pesos combinados en BF16, adaptadores LoRA y DoRA, y documentación reproducible del proceso de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Doble componente: LM semántico compositor (5 Hz) + Diffusion Transformer (DiT) con flow-matching, derivado de ACE-Step 1.5 |
| Parámetros totales | ~8,37 mil millones (LM de 4,2 B + DiT de 4,17 B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en BF16; adaptadores en FP32) |
| Idiomas soportados | 19: en, de, fr, es, nl, ru, uk, vi, ja, zh, ko, pt, it, pl, ro, cs, el, th, id |
| Licencia | MITNC-1.1 (MIT + No Capture License), licencia "other" en Hugging Face |
| Formato de pesos | safetensors (LM) y PyTorch `.pt` BF16 (DiT); adaptadores LoRA y DoRA |

## Arquitectura y entrenamiento

La arquitectura es una cadena de dos modelos: un LM compositor de 4,2 B que trabaja sobre tokens semánticos a 5 Hz y un DiT de 4,17 B que convierte esos tokens en audio mediante flow-matching. Sobre el LM se entrenó un LoRA en FP32 con rango 32, manteniendo congelados al 100 % `embed_tokens` y `lm_head`, con SFT Best-of-N sobre el profesor durante 3 épocas (96,5 % de ganadores del profesor Experto+Negativo, WER medio de Whisper de 9,32 %, NLL de validación de prompt simple de 7,2316 a 7,2208, coseno de fusión 0,999985) y una puerta de validación estricta de regresión cero.

El DiT se adaptó con DoRA en FP32 de rango 32 en dos fases: una primera etapa de SFT de flow-matching de 3 épocas sobre el profesor puro (MSE de validación de 0,64873 a 0,64183, coseno de fusión 0,999905) y una segunda etapa de Flow-DPO contrastivo sobre los mismos tokens semánticos `v5`, comparando latentes del profesor Experto+Neg-Dual frente a latentes de prompt simple ingenuo. Esta segunda etapa alcanzó un 96,67 % de precisión de validación de Cover, 73,33 % en T2M, 61,54 % en validación dura y un Live Crackle Guard de 29,8. La recompensa del profesor (`R_v13.2`) pondera estética condicional por clase CLAP2-M (30-38 %), SongEval MuQ (32-38 %), AudioBox PQ/CE (20-24 %) y precisión de letra vocal (18 %).

## Capacidades

- Generación de música completa a partir de texto (canción con voz y letra) mediante la pipeline `text-to-audio`.
- Soporte multilingüe en 19 idiomas para el prompt y la letra.
- Modo de prompt simple: una sola línea en lenguaje natural basta para obtener audio limpio, sin CFG negativo ni prompts de masterización.
- Destilación de conocimiento de un modo avanzado (Cookbook Experto + Dual Negative CFG con `lm_neg` y `dit_neg`) en los pesos del modelo.
- Adaptadores LoRA y DoRA publicados para reentrenamiento o ajuste fino independiente de cada componente.
- No se mencionan capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Generación de bandas sonoras para vídeo y publicidad: con un prompt de una línea se obtiene una pista estéreo de altas prestaciones sin ajustar parámetros de CFG, lo que simplifica la integración en herramientas de creación de contenido.
- Producción musical asistida: el destilado de promedios de masterización permite obtener claridad de estudio sin prompts técnicos, útil para prototipado rápido de canciones.
- Localización multilingüe de canciones: los 19 idiomas soportados permiten generar versiones vocales en distintos idiomas a partir de la misma descripción.
- Copyright-free music para plataformas: al ser pesos abiertos con licencia MITNC-1.1, puede integrarse en productos que necesiten generar música original a escala.
- Aplicaciones educativas y de investigación en generación musical: los adaptadores LoRA/DoRA publicados y la documentación de entrenamiento reproducen el pipeline completo.
- Generación condicional por género: los 50 géneros usados en el entrenamiento permiten cubrir desde jazz vocal hasta metal o rap de los 90 con una sola línea de prompt.
- Sistemas de creación de contenido para redes sociales: la generación de canciones de 60 segundos encaja en formatos cortos.

## Benchmarks y rendimiento

Los datos publicados corresponden a una evaluación a ciegas de 40 pistas (10 géneros, mismas semillas, estéreo a 256 kbps), con prompt de una línea y cero CFG negativo para Jukebox 1.0:

| Sistema (10 géneros, semillas idénticas) | Blind Overall ↑ | Blind Cleanliness ↑ | Blind Genre Auth ↑ | Blind Lyrics ↑ | Ranks (#1/#2/#3/#4) | R_v13.2 ↑ | SongEval (Cl) ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|
| Jukebox 0.9 + prompt simple (0 Neg-CFG) | 7,24 | 7,56 | 7,85 | 7,33 | 2 / 4 / 2 / 2 | 64,45 | 3,33 (3,29) |
| Jukebox 0.9 + Cookbook Experto + Dual Neg-CFG (Profesor) | 7,13 | 7,75 | 7,09 | 7,79 | 2 / 3 / 2 / 3 | 63,26 | 3,38 (3,34) |
| JB 0.9 LM + JB 1.0 DiT + prompt simple (0 Neg-CFG) | 7,16 | 7,09 | 7,71 | 7,43 | 2 / 1 / 3 / 4 | 64,61 | 3,50 (3,45) |
| Humaneness Jukebox 1.0 (LM + DiT completo, prompt simple, 0 Neg-CFG) | 7,95 (+0,71) | 8,32 (+0,76) | 8,53 (+0,68) | 7,50 | 4 / 2 / 3 / 1 | 65,91 | 3,48 (3,42) |

Resultados destacados por género con Jukebox 1.0: Vocal Jazz 9,1/10 (Clean 9,3; Genre 9,2 frente a 3,2 en JB 0.9 prompt simple), Classical Piano 9,1/10 (Clean 9,5), Classic Soul 9,1/10 (Genre 9,4), Opera Aria 8,9/10 (Clean 9,1; Genre 9,3), Film Score 8,7, Musicals 8,1 e Indie Folk 7,9. La comparación directa del sistema completo frente a la variante solo DiT arroja 8 victorias y 2 derrotas en Overall (7-3 en Cleanliness), y frente al profesor Experto+DualNeg, 6-4 en Overall (+0,82 Overall, +0,57 Cleanliness, +1,44 Genre Auth). Otras métricas del LM: WER medio de Whisper del 9,32 %; Live Crackle Guard del DiT: 29,8 (frente a 30,8 en 0.9), máximo de clip del 0,0008 %.

## Requisitos de hardware

- El repositorio ocupa 17,4 GB: los pesos BF16 del LM (7,9 GB en `lm_4b/`) y del DiT (7,8 GB en `dit/dit_full_bf16.pt`) son los dominantes.
- Inferencia exacta en BF16 requiere GPU con al menos ~16 GB de VRAM para los pesos; con KV cache y activaciones, ~24 GB es lo recomendable por componente.
- GPU de datacenter (A100 40/80 GB, H100) manejan cómodamente ambos componentes de forma secuencial; en GPUs de consumo, RTX 4090 (24 GB) puede alojar cada componente en BF16 por separado; en tarjetas de 12-16 GB es necesario cuantizar el DiT o el LM.
- No se ha publicado información sobre formato GGUF, llama.cpp, Ollama o vLLM en la model card; el despliegue documentado se basa en PyTorch BF16 + adaptadores (LoRA/DoRA) y el espacio interactivo de LAION.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Componentes | Idiomas | Prompt simple sin Neg-CFG | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Humaneness Jukebox 1.0 | ~8,37 B | LM 4,2 B + DiT 4,17 B | 19 | Sí (destilado) | MITNC-1.1 | Pesos abiertos en Hugging Face (17,4 GB) |
| Humaneness Jukebox 0.9 | ~8,37 B (base) | LM + DiT | 19 | No (requiere Experto + Dual Neg-CFG para máxima calidad) | MITNC-1.1 | Pesos abiertos en Hugging Face |
| ACE-Step 1.5 | No disponible en la información | Modelo base | No disponible | No disponible | No disponible | Pesos abiertos en Hugging Face |

## Limitaciones y advertencias

- La licencia MITNC-1.1 ("MIT + No Capture License") es una licencia personalizada que restringe ciertos usos de captura; conviene revisar el texto verbatim de `LICENSE` antes de uso comercial.
- La evaluación a ciegas es de 40 pistas (10 géneros), muestra pequeña que puede no representar la calidad en géneros marginales o en combinaciones de idioma y género no cubiertas.
- El modelo distila los promedios del teacher original; puede heredar sesgos del profesor y de los datos de entrenamiento de ACE-Step 1.5.
- No se han publicado tasas de alucinación ni de letras incoherentes en el prompt simple; la métrica más cercana es WER de Whisper del 9,32 % en validación, que no elimina el riesgo de letras incorrectas o voces inestables.
- El repositorio no documenta la longitud de contexto de los prompts, ni la latencia, ni formatos cuantizados; no hay soporte declarado para pipelines GGUF/vLLM.
- Uso en producción requiere probar el comportamiento con los 19 idiomas de forma individual, ya que la métrica global puede ocultar degradación en idiomas con menos datos.
- El training set incluye canciones sintéticas generadas por el propio profesor; existe riesgo de "model collapse" si se reentrena repetidamente sobre salidas de este modelo sin datos nuevos.

## Enlaces

- Hugging Face: https://huggingface.co/laion/Humaneness-Jukebox-1.0
- Space interactivo: https://huggingface.co/spaces/laion/humaneness-jukebox#jukebox-13-distillation
- Cookbook de prompting: `PROMPTING_COOKBOOK.md` (en el repositorio)
- Manual de entrenamiento y destilación: `TRAINING_HOWTO.md` (en el repositorio)
- Licencia MITNC-1.1: `LICENSE` (https://huggingface.co/laion/Humaneness-Jukebox-1.0/blob/main/LICENSE)
- Versión anterior 0.9: https://huggingface.co/laion/Humaneness-Jukebox-0.9
- Versión anterior 0.7: https://huggingface.co/laion/Humaneness-Jukebox-0.7
- Modelo base ACE-Step 1.5: https://huggingface.co/ACE-Step/Ace-Step1.5
