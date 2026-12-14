# gatheluck/raev2-k7-action40-probes

## Resumen

`gatheluck/raev2-k7-action40-probes` es un conjunto de sondas de clasificación de imágenes (probes) publicado en Hugging Face por el usuario gatheluck. No se trata de un modelo generativo ni de un LLM, sino de cabezales de clasificación lineales o ligeros entrenados sobre las representaciones internas del modelo base `facebook/dinov3-vitl16-pretrain-lvd1689m`, un ViT-L/16 de DINOv3. El nombre sugiere un experimento de evaluación de representaciones ("k7", "action40") sobre el modelo RAE v2, probablemente dentro de una línea de trabajo de probing sobre características congeladas.

El repositorio tiene un tamaño de 0,0 GB y cero descargas, lo que indica que es un artefacto de investigación recién creado (fecha de creación 2026-12-14) y de acceso restringido (gated). No incluye model card con información sobre datos de entrenamiento, número de clases ni métricas. Su relevancia es, por tanto, limitada a quien quiera reproducir o inspeccionar los experimentos del autor, no como modelo desplegable en producción.

La licencia es la de DINOv3 ("dinov3", marcada como "other" en los tags), lo que impone condiciones específicas de uso que deben consultarse antes de cualquier aplicación. Al ser un artefacto de probing sobre un backbone congelado, su utilidad práctica depende enteramente del backbone DINOv3 y del conjunto de datos de evaluación asociado a "action40".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sondas de clasificación sobre backbone ViT-L/16 (DINOv3); arquitectura exacta de las sondas no disponible |
| Parametros totales | no disponible (repo de 0,0 GB; probablemente cabezales ligeros, no confirmado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de clasificación de imágenes) |
| Licencia | dinov3 (tag "license:other"); condiciones concretas no disponibles en la información proporcionada |
| Formato de pesos | no disponible (repo de 0,0 GB; no se listan ficheros) |

## Arquitectura y entrenamiento

El modelo base declarado es `facebook/dinov3-vitl16-pretrain-lvd1689m`, un Vision Transformer de DINOv3 con parche 16 y variante L (large) preentrenado sobre el dataset LVD-1689M. Las "probes" publicadas en este repositorio son, por convención en este tipo de artefactos, cabezales de clasificación entrenados sobre las activaciones congeladas de una o varias capas del backbone, sin fine-tuning del ViT. El sufijo "k7" podría referirse a la capa o bloque 7 y "action40" a un conjunto de 40 clases de acciones, pero esto no está confirmado en la información disponible.

No se dispone de datos sobre número de tokens de entrenamiento de las sondas, composición del dataset, si hubo aumentación de datos, ni sobre la estrategia de entrenamiento (regresión logística, MLP, atención sobre tokens, etc.). Tampoco se documenta si las sondas operan sobre el token CLS, sobre tokens de parche o sobre múltiples capas concatenadas. Toda esta información figura como no disponible.

## Capacidades

- Clasificación de imágenes: el pipeline declarado es `image-classification`, por lo que la salida esperada es una distribución de probabilidad sobre un conjunto de clases (presumiblemente 40, según el nombre "action40").
- Extracción de características vía el backbone DINOv3 subyacente: las representaciones del ViT-L/16 pueden reutilizarse para otras tareas de visión.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso; no es un modelo de lenguaje.
- No se documentan capacidades multilingües; la tarea es visual.
- No se documentan capacidades especiales (thinking mode, visión generativa, audio, etc.).
- No se documenta si las sondas son lineales, MLP o basadas en atención; esta información es relevante para evaluar su robustez y no está disponible.

## Casos de uso

- Evaluación de representaciones de DINOv3: usar las sondas como referencia para medir la calidad de las features de la capa 7 (u otra) del backbone en una tarea de 40 clases de acciones, comparando con sondas propias.
- Reproducción de experimentos de probing: si el autor publica el código o el dataset asociado, las sondas permiten replicar sus resultados de clasificación sobre características congeladas.
- Baseline en investigación de visión: servir como punto de comparación de bajo coste frente a fine-tuning completo del ViT-L/16 en tareas de reconocimiento de acciones.
- Análisis de sesgo de representación: inspeccionar qué clases de acción confunde el cabezal para diagnosticar limitaciones del backbone DINOv3 en dominios concretos.
- Prototipado interno de clasificación de acciones: si el dominio coincide con el dataset de entrenamiento de las sondas, pueden integrarse como clasificador rápido sobre embeddings precalculados.
- Docencia y formación: ejemplo práctico de probing sobre modelos fundacionales de visión para explicar la diferencia entre features congeladas y fine-tuning.

En todos los casos, la aplicabilidad real está condicionada por la ausencia de model card, métricas y datos de entrenamiento, por lo que no se recomienda su uso en producción sin una validación propia exhaustiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para las sondas; el backbone DINOv3 ViT-L/16 requiere aproximadamente 1,2 GB en fp16 solo para pesos (unos 300 M de parámetros), más activaciones según resolución de entrada.
- GPU recomendadas: para el backbone, una GPU con al menos 8-16 GB de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100) dependiendo del tamaño de lote y resolución.
- Cabe en GPU de consumo: sí, el backbone ViT-L/16 cabe en GPUs de consumo con 8 GB o más en fp16 a resoluciones moderadas; las sondas, si son ligeras, añaden un coste despreciable.
- Opciones de despliegue: no se documentan; al ser un modelo de visión, podría servirse con TorchServe, Triton, o un endpoint propio con PyTorch/Transformers; no hay evidencia de soporte en vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLMs).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatheluck/raev2-k7-action40-probes | Sondas de clasificación sobre DINOv3 ViT-L/16 | no disponible | no aplica | dinov3 | Gated en HF, 0 descargas |
| facebook/dinov3-vitl16-pretrain-lvd1689m | Backbone ViT-L/16 | ~300 M | no aplica | DINOv3 | Público en HF |
| Sondas lineales estándar sobre DINOv2/DINOv3 | Cabezales de clasificación | típicamente < 1 M | no aplica | según backbone | Repositorios de investigación |

No se dispone de información suficiente para comparar rendimiento con alternativas concretas; la comparativa se limita a tipo de artefacto, licencia y disponibilidad.

## Limitaciones y advertencias

- Ausencia total de model card: no hay información sobre datos de entrenamiento, número de clases, métricas ni procedencia del dataset, lo que impide evaluar su validez.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y el uso automatizado.
- Licencia DINOv3 con condiciones específicas: es imprescindible revisar los términos antes de cualquier uso comercial; la licencia "other" no garantiza permisos amplios.
- Riesgo de sobreajuste a un dominio concreto: al ser sondas sobre un dataset presumiblemente pequeño ("action40"), la generalización a otras distribuciones de imagen es dudosa.
- Sesgos heredados del backbone DINOv3 y del dataset de probing: no documentados, pero plausibles en clases de acción con desequilibrio demográfico o contextual.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas con alta confianza; no hay calibración documentada.
- Sin soporte multilingüe ni de texto: no debe confundirse con un modelo de lenguaje pese a aparecer en el ecosistema HF.
- Repositorio de 0,0 GB y 0 descargas: no hay evidencia de uso comunitario ni de mantenimiento; podría desaparecer o cambiar sin aviso.
- No apto para producción sin validación propia: la falta de benchmarks y de documentación desaconseja su despliegue directo.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/raev2-k7-action40-probes
- Modelo base: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- No se han encontrado en la información proporcionada papers, blogs, repositorios de código ni demos adicionales asociados a este artefacto.
