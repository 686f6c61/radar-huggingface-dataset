# decido-ai/decido-1-xl

## Resumen

Decido-1-XL es un adaptador LoRA de rango 16 publicado por decido-ai sobre el modelo base DeepSeek-V4-Flash-0731 (284B parámetros totales, 13B activos), orientado a clasificación de decisiones y calibración probabilística. El adaptador se aplica sobre la atención y el experto compartido, y se entrenó con 437.000 preguntas de decisión etiquetadas, lo que lo convierte en la variante de mayor puntuación de la familia Decido 1 en modo de una sola pasada (sin razonamiento explícito).

Su relevancia radica en que resuelve el problema de convertir un modelo de lenguaje grande en un clasificador de decisiones con puntuaciones calibradas (Brier, ECE) para múltiples etiquetas simultáneas sobre documentos de contexto, algo que los LLM generalistas hacen de forma inestable. El repositorio ocupa 0,2 GB (solo el adaptador, temperaturas y prompts); los pesos del modelo base (~156 GB en FP4/FP8) se descargan desde el repositorio de DeepSeek.

La arquitectura heredada es la del modelo base (transformer con mezcla de expertos), y el modelo no incluye ventana de contexto propia: hereda la de DeepSeek-V4-Flash-0731, que no se detalla en la información disponible. Requiere un nodo de 4 GPU A100 de 80 GB para ejecutarse, ya que no existe ruta de CPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), heredada de DeepSeek-V4-Flash-0731; adaptador LoRA de rango 16 sobre atención y experto compartido |
| Parámetros totales | 284B (modelo base); adaptador LoRA de 195 MB |
| Parámetros activos | 13B |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP4/FP8 para los pesos del modelo base; adaptador en safetensors (bf16) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (formato PEFT/LoRA); modelo base descargado aparte en FP4/FP8 |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT de rango 16 insertado en las capas de atención y en el experto compartido del modelo MoE DeepSeek-V4-Flash-0731. El runtime incluido en el paquete `decido-ai` implementa carga en pipeline de 4 etapas con kernels fusionados de expertos en FP4, atención de banda exacta y numeración fp32 para el router y el MoE. El adaptador se entrenó con 437.000 preguntas de decisión supervisadas, orientadas a clasificación con calibración de probabilidades por etiqueta.

La model card declara explícitamente que el entrenamiento utilizó los conjuntos de entrenamiento de varios datasets cuyos splits de test/evaluación aparecen en los grupos de benchmark (MASSIVE, VitaminC, tareas OpenJev). La receta sin ninguno de esos splits puntúa 82,04, por debajo de Jev 1.13 (83,85), por lo que la mejora debe interpretarse como supervisada en dominio. No se han documentado fases de RLHF, DPO ni decodificación especulativa específicas para el adaptador.

## Capacidades

- Clasificación de decisiones multi-etiqueta sobre documentos largos: recibe un documento y un conjunto de preguntas binarias (por ejemplo, `{"refund": "Is the customer asking for a refund?"}`) y devuelve puntuaciones calibradas.
- Calibración probabilística: métricas Brier y ECE comparables a Jev 1.13 en 3 de 5 comprobaciones (Brier) y 3 de 5 (ECE), con un 4,0% de inversiones por orden de opciones en el conjunto agrupado.
- Modo de una sola pasada (no-reasoning): es la variante Decido más fuerte sin razonamiento explícito, con puntuación media de seis grupos de 87,25.
- Clasificación con precisión determinista: repetibilidad bit-exacta (0 de 100 cambios) en ejecuciones repetidas.
- Capacidad multilingüe limitada al inglés (etiqueta de idioma del repo: en).
- Soporte de generación de texto, tool calling, agentes, visión o audio: no disponible (el modelo es un adaptador de clasificación, no un LLM conversacional de propósito general).
- Etiquetas think: no aplica; la model card describe el modelo como single-pass, sin razonamiento.

## Casos de uso

- Enrutamiento de tickets de atención al cliente: clasificar cada mensaje en categorías binarias como reembolso, cancelación o queja; el adaptador devuelve una probabilidad por etiqueta, lo que permite fijar umbrales y derivar a agentes humanos solo los casos con confianza baja.
- Moderación de contenido con umbral calibrado: evaluar si un documento cumple varias políticas simultáneas; la calibración (Brier y ECE) permite presupuestar la tasa de falsos positivos por umbral en lugar de aceptar una salida binaria sin control.
- Triaje documental en back-office: procesar lotes de contratos o correos con un conjunto fijo de preguntas de decisión, usando ~0,45 A100-segundos por pregunta (~0,126 A100-horas por 1.000 prompts de ~330 tokens) para planificar coste por millar.
- Anotación asistida de datasets: generar etiquetas iniciales para corpus que luego se revisan; la repetibilidad bit-exacta (0/100 cambios) facilita auditorías y reproducción.
- Sistemas de ensamblaje con Decido-1: combinar este adaptador con Decido-1 mediante ensemble log-lineal (archivo `E.json`) para 87,08 de media, útil cuando se busca estabilidad en la calibración a costa de duplicar el coste de inferencia.
- Extracción de decisiones en pipelines de cumplimiento normativo: aplicar preguntas binarias estandarizadas (por ejemplo, si un documento contiene una autorización explícita) sobre documentos largos, con la ventaja de que el modelo base MoE procesa 284B con solo 13B activos, manteniendo el coste por token controlado.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre seis grupos de benchmark (copias congeladas, mismo arnés para todos los modelos). Puntuación = métrica de precisión por grupo y media de los seis.

| Grupo de benchmark | Decido-1-XL (GPU) | Decido-1 (GPU) | Jev 1.13 (publicado) |
|---|---:|---:|---:|
| JevBench | 89,23 | 87,66 | 87,18 |
| Kev | 85,18 | 84,42 | 85,52 |
| OpenJev (18 tareas) | 82,70 | 78,26 | 72,96 |
| Nimble | 92,55 | 88,30 | 91,84 |
| VitaminC | 84,97 | 86,98 | 78,46 |
| MASSIVE | 88,86 | 88,29 | 87,14 |
| **Media de los seis** | **87,25** | **85,65** | **83,85** |

Otros datos publicados:

- Intervalo de confianza al 95% de la media: 86,22–88,29.
- Comparación emparejada frente a Decido-1 en las mismas 85.721 unidades: +1,60 [95% +0,53, +2,64].
- Ensemble Decido-1 ⊕ XL: 87,08.
- Brier: XL por debajo o igual a Jev en 3 de 5 comprobaciones; falla en Kev v9 (0,252 frente a 0,212). ECE por debajo o igual a Jev en 3 de 5.
- Inversiones por orden de opciones: 4,0% agrupado en XL; 3,2% en el ensemble.
- Consistencia del runtime empaquetado: 97,5% de coincidencia en la respuesta principal sobre 79 preguntas registradas, comparado con la ejecución de referencia.
- Latencia y coste: ~0,45 A100-segundos por pregunta; ~0,126 A100-horas por 1.000 prompts de ~330 tokens; ~3.000 tokens/s con pipeline de 4 GPU.
- No se reportan resultados de MMLU, HumanEval o GSM8K para este adaptador.

## Requisitos de hardware

- VRAM estimada: 4 GPU A100 de 80 GB (~320 GB en total) para el modelo base en FP4/FP8 (~156 GB) más el adaptador de 195 MB y el estado del pipeline. No hay versión para CPU.
- GPU recomendadas: nodo de 4× A100 80 GB, validado de extremo a extremo con `pip install "decido-ai[xl]"` (versión 1.0.2, 2026-11-06). No se indica compatibilidad con H100, RTX 4090 ni otras GPU en la información disponible.
- GPU de consumo: no cabe en ninguna GPU de consumo; el modelo base solo ya ocupa ~156 GB.
- Opciones de despliegue: el paquete `decido-ai` con el runtime `decido._vendor.ds` (cargador de A100 con kernels FP4 fusionados, pipeline de 4 etapas). No se mencionan soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~3.000 tokens/s en el nodo de 4 GPU; ~0,45 A100-s por pregunta. No se proporcionan cifras de latencia por pregunta en el nodo completo.

## Comparativa con modelos similares

| Modelo | Base | Parámetros | Contexto | Puntuación (seis grupos) | Licencia | Ejecución |
|---|---|---|---|---|---|---|
| **Decido-1-XL** | DeepSeek-V4-Flash-0731 | 284B totales / 13B activos | no disponible | 87,25 (GPU) | MIT | 4× A100 80 GB |
| Decido-1-Max | Gemma-4-26B-A4B | 26B (A4B) | no disponible | 89,23 (GPU) | no disponible | Portátil (lento) o GPU dedicada |
| Decido-1-Think | Gemma-4-26B-A4B | 26B (A4B) | no disponible | 88,71 (GPU) | no disponible | Portátil (lento) o GPU |
| Decido-1 | Gemma-4-26B-A4B | 26B (A4B) | no disponible | 85,38 (CPU) | no disponible | CPU de portátil con 32 GB+ de RAM o GPU |
| Jev 1.13 | no disponible | no disponible | no disponible | 83,85 (publicado) | no disponible | no disponible |

El resto de variantes de la familia (Decido-1-Fast, Decido-1-Ultra, Decido-Web 3, Decido-Vision v2) no se detallan en la información proporcionada.

## Limitaciones y advertencias

- Supervisión en dominio: el entrenamiento incluyó splits de train de datasets cuyos test están en los benchmarks (MASSIVE, VitaminC, tareas OpenJev). Sin esos datos la receta puntúa 82,04, por debajo de Jev 1.13 (83,85). La ventaja sobre Jev debe leerse en ese contexto; Jev se evaluó zero-shot.
- Las cifras de Jev proceden de la ejecución publicada por AutoTrust, no de una ejecución con el arnés propio; la variación entre ejecuciones de Jev llega a 1,6 puntos.
- OpenJev se evalúa sobre 18 de sus 19 tareas; el pool de reranking de GSM8K queda fuera.
- Sesgo de idioma: el modelo solo declara inglés. No hay evaluación en castellano ni en otros idiomas.
- Riesgo de alucinación en clasificación: el adaptador devuelve probabilidades, no texto libre, pero puede asignar alta confianza errónea en etiquetas fuera de dominio; la model card no documenta análisis de sesgos ni de dominios fuera de distribución.
- Calibración no uniforme: Brier falla frente a Jev en 2 de 5 comprobaciones (Kev v9: 0,252 frente a 0,212) y ECE falla en 2 de 5. Las inversiones por orden de opciones alcanzan el 4,0%.
- Requisito de hardware muy alto (4× A100 80 GB) y ausencia de ruta de CPU, lo que limita el despliegue a infraestructura de centro de datos.
- El campo `inference: false` en la model card indica que no se espera inferencia con el pipeline estándar de Hugging Face; hay que usar el paquete `decido-ai`.
- Licencia MIT, sin restricciones comerciales conocidas, aunque el modelo base DeepSeek-V4-Flash-0731 tiene su propia licencia que debe verificarse por separado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia independiente de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/decido-ai/decido-1-xl
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-0731
- Documentación y playground: https://getdecido.ai
- Paquete PyPI: https://pypi.org/project/decido-ai/
- Colección Decido 1: https://huggingface.co/collections/decido-ai/decido-1-6aed66fd09af05c057795ca8
- Decido-1: https://huggingface.co/decido-ai/decido-1-26b-a4b
- Decido-1-Fast: https://huggingface.co/decido-ai/decido-1-fast-1.7b
- Decido-1-Ultra: https://huggingface.co/decido-ai/decido-1-ultra-0.6b
- Decido-1-Max: https://huggingface.co/decido-ai/decido-1-max-26b-a4b
- Decido-1-Think: https://huggingface.co/decido-ai/decido-1-think-26b-a4b
- Decido-Web 3: https://huggingface.co/decido-ai/decido-web-3
- Decido-Web 3 Fast: https://huggingface.co/decido-ai/decido-web-3-fast
- Decido-Vision v2: https://huggingface.co/decido-ai/decido-vision-v2
- Decido-Vision-1-Fast: https://huggingface.co/decido-ai/decido-vision-1-fast
- Recursos gráficos de la model card: https://huggingface.co/decido-ai/decido-1-xl/resolve/main/assets/hero.png, https://huggingface.co/decido-ai/decido-1-xl/resolve/main/assets/family.png, https://huggingface.co/decido-ai/decido-1-xl/resolve/main/assets/vs-jev.png
