# CheneyWong/ACL2027-CLIP-Retrieval

## Resumen
ACL2027-CLIP-Retrieval es un proyecto de investigación de CheneyWong que adapta el backbone CLIP ViT-B/32 de OpenAI para tareas de recuperación de vídeo y texto (video-text retrieval) mediante una arquitectura de fusión con atención lineal. El modelo añade al CLIP original una cabeza de "cosine addressing, path integration y delta readout" que permite escribir un estado fijo de tamaño para el vídeo y condicionar la lectura lineal con el texto, sirviendo tanto para recuperación texto-a-vídeo (T2V) como vídeo-a-texto (V2T) con el mismo checkpoint.

Se publican checkpoints afinados de forma separada para MSVD y MSR-VTT con el mismo backbone ViT-B/32, más un segundo conjunto de experimentos con ViT-B/16 que cubre MSRVTT, MSVD, DiDeMo (32 frames) y variantes con 32 frames. Los resultados son exploratorios y la selección de checkpoint se guió con los propios conjuntos de test, algo que el autor reconoce explícitamente. El proyecto tiene un tamaño de repositorio de 10.4 GB, incluye el backbone original para entrenamiento y ofrece scripts de reproducción completos.

Su relevancia radica en explorar alternativas de fusión multimodal (atención lineal, path integration, delta readout) frente al esquema X-Pool como referencia, y en aportar evidencia reproducible (hashes, curvas, rejillas de evaluación) en un contexto de investigación abierta.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ViT-B/32 (y variantes B/16) con cabeza de fusión de atención lineal, path integration y delta readout |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; en texto se trunca a 77 tokens; en vídeo se usan 12 frames a 224 px (y 32/64 frames en experimentos posteriores) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en, zh |
| Licencia | no disponible |
| Formato de pesos | safetensors en el repo; checkpoints .pth (PyTorch) en la documentación del proyecto |

## Arquitectura y entrenamiento
La arquitectura parte del backbone CLIP ViT-B/32 de OpenAI, congelado o fijado durante el entrenamiento, al que se añade una cabeza de fusión implementada en `joint_heads.py`. La cabeza seleccionada usa "cosine addressing, path integration, delta readout y 0 capas residuales compartidas adicionales": el vídeo escribe un estado de tamaño fijo y el texto condiciona la lectura lineal. El entrenamiento se realiza con ViT-B/32, 8 GPUs, 64 muestras por GPU en entrenamiento y evaluación, batch global 512, precisión FP32, semilla 24, learning rate máximo de CLIP 1e-6, 5 épocas, 12 frames de 224 píxeles y hasta 77 tokens de texto.

Los checkpoints Delta usan una pérdida de entrenamiento multi-positiva sobre IDs de vídeo coincidentes, mientras que las ejecuciones de referencia X-Pool emplean la pérdida CLIP emparejada original; el autor reconoce que las comparativas incluyen el efecto de la función objetivo. La evaluación se realiza 10 veces por época y cada 250 pasos, seleccionando el checkpoint según la menor ganancia de R@1 entre T2V y V2T respecto a X-Pool, con desempate por suma de ganancias y por paso más temprano; ambas ganancias deben ser positivas. MSVD se usa para cribar arquitecturas antes de entrenar MSR-VTT. En el ciclo del 2026-12-26 se publican además resultados ViT-B/16 sobre MSRVTT-16 (jamás lanzamiento "segment-path-delta-2" paso 1337), DiDeMo-32 con 64 frames (clip-lr-quad), MSVD-32 y MSRVTT-32, todos con doble dirección superando estrictamente a X-Pool en el mismo punto.

## Capacidades
- Recuperación texto-a-vídeo (T2V) y vídeo-a-texto (V2T) con el mismo checkpoint por dataset.
- Extracción conjunta de representaciones vídeo-texto en inglés y chino.
- Integración con el preprocessing estándar de CLIP (imágenes/ vídeos a 224 píxeles, texto hasta 77 tokens).
- Capacidad de codificación de vídeo con 12 frames por defecto y variantes entrenadas con 32 y 64 frames.
- Reproducción reproducible mediante scripts `portable_retrieval.py` (entrenamiento y evaluación) y verificación de artefactos (`verify_joint_artifact.py`).
- Soporta fine-tuning adicional sobre el backbone CLIP incluido en el repositorio.

## Casos de uso
- Búsqueda semántica sobre archivos de vídeo: dado un texto en inglés o chino, recuperar los vídeos o clips más afines mediante el checkpoint afinado, útil para catálogos audiovisuales y plataformas de streaming.
- Indexación y etiquetado automático de contenidos: usando el modo V2T, generar descripciones o etiquetas para segmentos de vídeo en galerías o DAM corporativos.
- Análisis de vídeo educativo o científico: recuperar clips relevantes a una consulta textual para búsqueda académica dentro de repositorios con miles de horas.
- Sistemas de recomendación basados en texto: emparejar consultas textuales de usuario con vídeos cortos en productos de feed o publicidad.
- Estudio académico de fusiones multimodales: punto de partida reproducible para investigadores que comparan X-Pool frente a variantes de atención lineal con el mismo ViT-B/32.
- Pruebas de protocolo de evaluación: usar el repositorio completo (curvas, trials, hashes) como plantilla para validar resultados en MSVD, MSR-VTT, DiDeMo y variantes de frames en entorno multi-GPU.

## Benchmarks y rendimiento

| Dataset | Modelo | T2V R@1 | V2T R@1 | Paso |
|---|---|---:|---:|---:|
| MSVD | X-Pool (referencia) | 47,17 % | 67,91 % | 442 / 212 |
| MSVD | ACL2027-CLIP-Retrieval (Delta) | 47,49 % | 68,21 % | 451 |
| MSR-VTT | X-Pool (referencia) | 45,90 % | 46,20 % | 1479 / 740 |
| MSR-VTT | ACL2027-CLIP-Retrieval (Delta) | 46,70 % | 46,90 % | 740 |
| MSRVTT-16 | segment-path-delta-2 (ViT-B/16) | 49,2 % | 51,5 % | 1337 |
| MSVD-32 | segment-path-delta-2 (ViT-B/32, 32 frames) | 47,2 % | 69,3 % | 231 |
| MSRVTT-32 | segment-path-delta-2 (ViT-B/32, 32 frames) | 46,8 % | 46,4 % | 880 |
| DiDeMo-32 | clip-lr-quad (ViT-B/32, 64 frames) | 43,8 % | 44,9 % | 80 |

## Requisitos de hardware
- Entrenamiento según el protocolo oficial: 8 GPUs, batch global 512, FP32, ViT-B/32, 12 frames a 224 píxeles y 77 tokens; el autor indica que cada checkpoint publicado se evaluó de forma independiente en 8 GPUs.
- Inferencia: no disponible de forma específica; el tamaño del repositorio es de 10.4 GB y el backbone ViT-B/32 ronda los 88 M de parámetros según el modelo base, por lo que la inferencia con ViT-B/32 cabe holgadamente en GPUs de consumo, sin cifras oficiales de VRAM publicadas.
- Variantes ViT-B/16 implican mayor coste de memoria y cómputo que B/32; el autor menciona optimizaciones específicas en el código (`code/b16-20261226/`), como recálculo por capa en el visual de B/32 y fusión de tiles en la variante `-bound`.
- GPU recomendadas: no disponibles explícitamente; por los requisitos de entrenamiento, se presupone un nodo multi-GPU (tipo A100/H100) para reproducir los experimentos.
- Opciones de despliegue: PyTorch vía los scripts `portable_retrieval.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Backbone | Parámetros | Contexto / frames | Rendimiento (T2V / V2T R@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ACL2027-CLIP-Retrieval (ViT-B/32) | CLIP ViT-B/32 + fusión lineal | no disponible | 77 tokens / 12 frames (hasta 64 en variantes) | MSVD 47,5 / 68,2; MSR-VTT 46,7 / 46,9 | no disponible | Hugging Face (CheneyWong/ACL2027-CLIP-Retrieval) |
| X-Pool (referencia del autor) | CLIP ViT-B/32 | no disponible | no disponible | MSVD 47,2 / 67,9; MSR-VTT 45,9 / 46,2 | no disponible | Referencia comparativa en el propio repositorio |
| openai/clip-vit-base-patch32 | ViT-B/32 | ~88 M (según modelo base) | 512 (según CLIP estándar) / imagen única | no aplica (no entrenado para vídeo) | MIT (según política de OpenAI) | Hugging Face (openai/clip-vit-base-patch32) |

## Limitaciones y advertencias
- Resultados exploratorios: ambos conjuntos de test se usaron para la selección de checkpoint, por lo que los números pueden estar sesgados y no equivalen a una evaluación ciega.
- El checkpoint Delta y la referencia X-Pool se entrenan con funciones objetivo distintas (loss multi-positiva frente a loss CLIP emparejada), de modo que la comparativa incluye el efecto de la función de pérdida.
- La comparativa con X-Pool usa los máximos direccionales de X-Pool en una ejecución completa de cinco épocas; no es una comparación con un único punto de verificación.
- Idiomas limitados a inglés y chino; no se documentan capacidades multilingües adicionales.
- Longitud de texto limitada a 77 tokens; vídeo limitado a 12 frames en el protocolo principal, con variantes a 32 y 64 frames para tareas concretas.
- No se ha especificado licencia; debe clarificarse con el autor antes de cualquier uso comercial.
- No hay benchmarks publicados sobre MMLU, HumanEval o GSM8K por tratarse de un modelo de recuperación multimodal, no de generación generalista.
- Riesgo de alucinación no aplica en sentido estricto, pero sí de recuperación errónea en dominios fuera de los datasets de entrenamiento (MSVD, MSR-VTT, DiDeMo).
- Tamaño del repositorio elevado (10.4 GB), lo que puede ser costoso de descargar y de integrar en flujos de trabajo habituales.
- No se documenta soporte de cuantización ni de despliegue con servidores de inferencia estándar.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/CheneyWong/ACL2027-CLIP-Retrieval
- Dataset de vídeo asociado: https://huggingface.co/datasets/CheneyWong/ACL2027-CLIP-Retrieval-Data
- Revisión archivada (checkpoints de 4 GPUs): https://huggingface.co/CheneyWong/ACL2027-CLIP-Retrieval/tree/2178f9953139ac9feea2a8b717bf09b18cd721f1
- Documentación de arquitectura y reproducción: docs/COSINE-PATH-DELTA.md
- Resultados y artefactos: results/summary.json, results/joint/trials.json, results/joint/pass-snapshot.json, results/joint/pass-sources.json
- Checkpoints: models/joint/msvd/joint.pth, models/joint/msrvtt/joint.pth
- Variantes ViT-B/16: models/b16-20261226/
- Código de la cabeza de fusión: joint_heads.py
- Script de evaluación/entrenamiento: portable_retrieval.py, scripts/verify_joint_artifact.py
- Instalación y archivo 4-GPU: docs/README-4GPU-ARCHIVE.md
