# ahitagnied/leprwm-pusht

## Resumen

LePRWM — PushT es un conjunto de checkpoints de investigación publicados por el usuario ahitagnied en Hugging Face, orientados a modelos del mundo (world models) para el entorno de control robótico PushT. El proyecto extiende LeWM (un world model basado en JEPA) a nuevas modalidades mediante una rotación PRH (Procrustes Rotation Head), combinando brazos de imagen (ViT-tiny) y texto (GPT-2) con un predictor autorregresivo congelado. El repositorio ocupa 14,4 GB e incluye seis etapas de entrenamiento con sus configuraciones Hydra, logs y resultados de alineación.

El modelo resuelve el problema de alinear representaciones multimodales (imagen y texto) dentro de un world model JEPA para planificación y predicción en PushT. Es relevante como artefacto de investigación reproducible: documenta comandos exactos, jobs de clúster (H200/H100), tiempos de pared y métricas de recuperación texto→imagen por número de pares de ajuste (K). No es un modelo de lenguaje generativo ni un modelo listo para producción: no hay evaluación en bucle cerrado (`eval.py`) sobre los modelos combinados.

La información disponible es escasa en cuanto a arquitectura detallada, licencia e idiomas; se indica "no disponible" en los campos no documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World model JEPA con brazos de imagen (ViT-tiny) y texto (GPT-2) más predictor autorregresivo congelado; rotación PRH para alineación multimodal |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | checkpoints PyTorch (`.ckpt`, `.pt`) y exportación en formato LeWM (`lewm_init/`) |

## Arquitectura y entrenamiento

LePRWM extiende LeWM (world model basado en JEPA) a nuevas modalidades mediante una rotación PRH. El pipeline consta de seis etapas entrenadas desde el commit `6d61cc6`: (1) brazo de imagen ViT-tiny, 50 épocas, pérdida de entrenamiento de 0,247 a ~0,083; (2) world model con encoder de imagen congelado y predictor autorregresivo, 18 épocas, pérdida de validación de 1,124 a 0,0130; (3) brazo de texto, 50 épocas, pérdida de 1,04 a ~0,90 con plateau en la época ~5; (4a/4b) ajuste de rotación PRH texto→imagen sobre el encoder de imagen y a través del world model (idéntico porque el encoder está congelado); (5) decoder de texto entrenado sobre embeddings rotados (K=2505), 40 épocas, pérdida de validación de 10,44 a 0,357; y (6) text world model independiente (GPT-2 + predictor LeWM), 100 épocas en H100, pérdida de validación de 0,0269 a 0,00470 y SIGReg de validación de 50 a 58 (SIGReg de entrenamiento 0,64).

La etapa 6 se entrenó desde el commit `7efb22f` (rama `textwm`) y es independiente de las etapas 1–5. Cada etapa se ejecutó en una H200 (etapas 1–5) o H100 (etapa 6) del clúster Rice NOTS en noviembre de 2026. El ajuste de rotación se evaluó con recuperación texto→imagen sobre 2.495 pares retenidos (azar R@1 = 0,0004): con K=30, R@1=0,009; K=100, 0,025; K=300, 0,056; K=1000, 0,099; K=2505, 0,122 (coseno 0,371). Protocolo all-pairs: R@1 0,122, R@5 0,408, mKNN 0,40, CKA sin alinear 0,34.

## Capacidades

- Predicción de estados futuros en el entorno PushT mediante world model JEPA.
- Codificación de observaciones de imagen con ViT-tiny y de texto con GPT-2.
- Alineación multimodal texto→imagen mediante rotación PRH ajustada por número de pares K.
- Decodificación de texto desde embeddings rotados (decoder entrenado con K=2505).
- World model de texto independiente (etapa 6) que trata las descripciones como observaciones.
- Recuperación texto→imagen evaluada con R@1, R@5, mKNN y CKA.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Investigación en world models JEPA: reproducir las seis etapas de entrenamiento con los checkpoints y configuraciones Hydra incluidas para estudiar la alineación multimodal en PushT.
- Experimentos de alineación texto→imagen: usar los checkpoints `rotation_proj/` y `rotation_wm/` con distintos valores de K (30 a 2505) para analizar la curva R@1 frente al número de pares de ajuste.
- Evaluación de planificación en PushT: ejecutar `eval.py policy=pusht-leprwm/leprwm_proj_K2505 goal_modality=text` para probar el modelo combinado con objetivos en texto (pendiente de evaluación en bucle cerrado según el autor).
- Estudio de decodificación desde representaciones rotadas: emplear `pusht-dec/` para analizar la reconstrucción de texto a partir de embeddings alineados.
- Comparación de world models de texto: utilizar `pusht-textwm/` (etapa 6) para investigar predicción autorregresiva sobre descripciones de PushT con GPT-2.
- Reproducibilidad de resultados: los logs, configuraciones Hydra y `results/alignment.json` permiten auditar tiempos de pared, pérdidas y métricas de recuperación por etapa.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Rotación K=30, R@1 | 0,009 |
| Rotación K=100, R@1 | 0,025 |
| Rotación K=300, R@1 | 0,056 |
| Rotación K=1000, R@1 | 0,099 |
| Rotación K=2505, R@1 | 0,122 |
| All-pairs R@1 / R@5 | 0,122 / 0,408 |
| All-pairs mKNN | 0,40 |
| CKA sin alinear | 0,34 |
| Azar R@1 (2.495 pares) | 0,0004 |
| World model val pred loss (etapa 2) | 1,124 → 0,0130 |
| Text world model val pred loss (etapa 6) | 0,0269 → 0,00470 |
| Text world model val SIGReg (etapa 6) | 50 → 58 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio ocupa 14,4 GB en disco; el tamaño de cada checkpoint individual no está documentado).
- GPU de entrenamiento documentadas: una H200 por etapa para las etapas 1–5 y una H100 para la etapa 6.
- Cabida en GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; el uso previsto es mediante `eval.py` y los checkpoints PyTorch del repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas con otros world models ni con modelos de la misma categoría.

## Limitaciones y advertencias

- No se ha ejecutado evaluación en bucle cerrado (`eval.py`) sobre los modelos combinados; el autor lo indica explícitamente como pendiente.
- Licencia no disponible: no se puede asumir uso comercial permitido.
- Idiomas no disponibles: el brazo de texto se basa en GPT-2 y captions, pero no se documenta cobertura multilingüe.
- Métricas de validación ausentes en las etapas 1 y 3 (el autor indica "no val metric logged").
- La etapa 6 (text world model) es independiente de las etapas 1–5 y no ha sido evaluada todavía.
- El ajuste de rotación con K=2505 alcanza R@1=0,122, lejos de una alineación texto→imagen fiable; el coseno medio es 0,371.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni validación externa.
- Es un artefacto de investigación reproducible, no un modelo listo para producción.

## Enlaces

- Hugging Face: https://huggingface.co/ahitagnied/leprwm-pusht
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
