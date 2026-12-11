# D-URing/mxi_Hybrid_v0_preview

## Resumen

mxi_Hybrid_v0_preview es un modelo de política robótica (policy) publicado por D-URing bajo el paraguas del proyecto MXI RoboDojo. Se presenta como un sistema híbrido que combina un modelo de visión-lenguaje (VLM) con un módulo de acción-motora (WAM, probablemente "World Action Model" o "Whole-body Action Model"), orientado a la ejecución de tareas robóticas en entornos tipo RoboDojo. El repositorio tiene un tamaño de 118,6 GB, lo que sugiere pesos de gran magnitud, probablemente derivados de un VLM de escala media-grande combinado con cabezas de acción específicas.

La relevancia del modelo radica en su enfoque de política generalista entrenada y evaluada sobre un benchmark reproducible (RoboDojo), con resultados locales publicados de forma transparente: una puntuación Q de 41,44 ± 0,77 y una tasa de éxito del 34,74 ± 0,76 % sobre 6.300 episodios. Estos datos, aunque modestos en éxito absoluto, proceden de un protocolo documentado con procedencia de resultados verificable, lo que facilita la reproducibilidad.

No obstante, la información pública es escasa: no se especifican arquitectura exacta, número de parámetros, longitud de contexto, idiomas ni licencia. El modelo se encuentra en estado "preview" (v0), con 0 descargas y 0 likes en el momento de la consulta, y su licencia no está declarada, lo que limita seriamente su uso comercial sin aclaración previa por parte del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida VLM + WAM (visión-lenguaje + módulo de acción); detalles no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo PyTorch; tamano del repo 118,6 GB) |

## Arquitectura y entrenamiento

La model card describe el modelo como un sistema "VLM + WAM", es decir, una combinación de un modelo de visión-lenguaje con un módulo de acción orientado al control robótico. El pipeline declarado en Hugging Face es `robotics`, y la librería es PyTorch con pesos en safetensors. No se detalla el número de parámetros, la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron técnicas de RLHF, DPO o imitación conductual (behavior cloning). Tampoco se especifica si el VLM base es propio o derivado de otro modelo público.

El modelo se distribuye junto con un runtime versionado (0.2.1) y un repositorio GitHub (MXI) que fija la revisión y el checksum de los pesos. El flujo de instalación descarga y verifica el modelo completo mediante un comando de setup, lo que indica un empaquetado reproducible orientado a evaluación. La evaluación se realiza sobre RoboDojo, con un script `scripts/robodojo.sh` que resume resultados locales. Los resultados publicados combinan 6.276 rollouts originales y 24 rollouts de reparación de decodificador, lo que el autor aclara explícitamente que no constituye una ejecución oficial uniforme.

## Capacidades

- Ejecución de políticas robóticas en entornos tipo RoboDojo, con integración de percepción visual y generación de acciones.
- Procesamiento conjunto de visión y lenguaje (VLM) para interpretar instrucciones y escenas.
- Módulo de acción (WAM) para traducir representaciones del VLM en comandos motores.
- Evaluación reproducible mediante scripts oficiales y verificación de checksum.
- Soporte de rollouts de reparación de decodificador (decoder-repair rollouts), según los resultados publicados.
- No se documentan capacidades de tool calling, agentes multi-paso, matemáticas, código ni multilingüismo.
- No se documentan modos de razonamiento explícito (thinking mode), audio ni otras modalidades.

## Casos de uso

- Evaluación de políticas robóticas en benchmark: el modelo se puede ejecutar sobre RoboDojo con el script oficial para reproducir los resultados publicados (Q 41,44; éxito 34,74 %) y comparar contra otras políticas.
- Investigación en manipulación robótica: sirve como línea base para estudiar la combinación VLM + WAM en tareas de control, dado que el runtime y los pesos son públicos y verificables.
- Reproducibilidad de experimentos: el flujo de descarga con checksum y la inclusión de 162 JSON de resultados y 18.900 vídeos permiten auditar y replicar experimentos.
- Desarrollo de pipelines de evaluación: el script `summarize` y la estructura de resultados facilitan integrar el modelo en herramientas de análisis de éxito/fracaso por tarea.
- Estudio de reparación de decodificador: los 24 rollouts de reparación incluidos permiten analizar el impacto de corregir fallos de decodificación en la tasa de éxito.
- Formación y docencia: como ejemplo práctico de política robótica reproducible con runtime versionado, útil en cursos de robótica o aprendizaje por imitación.
- Comparación de políticas en investigación: al estar empaquetado con revisión fija, se puede usar como referencia estable en estudios comparativos.

## Benchmarks y rendimiento

| Metrica | Valor | Episodios | Notas |
|---|---|---|---|
| Q (score) | 41,44 ± 0,77 | 6.300 | Resultado local, no ejecución oficial uniforme |
| Tasa de éxito | 34,74 ± 0,76 % | 6.300 | Combina 6.276 rollouts originales y 24 de reparación de decodificador |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos son los de RoboDojo indicados arriba.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repo (118,6 GB) sugiere que la carga completa en precisión original requiere al menos ~120 GB de memoria, probablemente más en ejecución.
- GPU recomendadas: no disponibles; por el tamaño, se necesitarían GPUs de数据中心 (A100 80 GB, H100 80 GB) o múltiples GPUs.
- ¿Cabe en GPU de consumo? No es probable con los pesos completos; se requeriría cuantización, no documentada.
- Opciones de despliegue: runtime propio MXI 0.2.1 y scripts de RoboDojo; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.
- Almacenamiento: se requieren 50 GiB libres para los resultados locales (162 JSON y 18.900 vídeos), además del espacio para los pesos.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (políticas robóticas VLM + WAM) con parámetros, contexto, rendimiento y licencia documentados.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial sin autorización explícita del autor.
- Estado "preview" (v0): API, runtime y resultados pueden cambiar sin aviso.
- Los resultados publicados son locales y no una ejecución oficial uniforme; el autor lo advierte explícitamente.
- Tasa de éxito moderada (34,74 %): no apta para producción sin validación adicional.
- Sin datos de sesgos, alucinación ni comportamiento fuera de distribución.
- Idiomas no documentados; no se garantiza soporte multilingüe.
- Contexto no documentado; no se puede planificar su uso en tareas de contexto largo.
- Requiere verificación de checksum y revisión fijada del repositorio GitHub; no se debe usar una revisión arbitraria.
- Tamaño del repo (118,6 GB) y requisitos de almacenamiento (50 GiB adicionales para resultados) pueden ser prohibitivos en entornos limitados.
- Sin descargas ni likes: ecosistema y soporte comunitario inexistentes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/D-URing/mxi_Hybrid_v0_preview
- Repositorio GitHub (setup y comandos XPolicyLab): https://github.com/D-URing/MXI#readme
- Resumen oficial de resultados locales: evidence/local_summary.md (dentro del repo)
- Procedencia de resultados: evidence/local_results.json (dentro del repo)
- Script de descarga de resultados: tools/download_local_results.py (dentro del repo)
- Script de evaluación RoboDojo: scripts/robodojo.sh (dentro del repo)
