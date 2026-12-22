# FelixYuan-YF/TRACER

## Resumen

TRACER (Temporal Response-Aware Calibration for Error Reduction in Quantized Causal World Models) es un método de calibración post-entrenamiento para modelos del mundo causales cuantizados, desarrollado por investigadores de la Universidad de Nanjing, la Universidad de Zhejiang y Ant Group. No es un modelo generativo nuevo, sino un conjunto de correcciones de bajo rango que se aplican sobre las proyecciones de clave y valor (key/value) de modelos de mundo ya cuantizados con GPTQ o TurboBoA, reduciendo el error acumulado durante el rollout causal de vídeo.

El repositorio publica 20 pares de checkpoints que cubren cuatro modelos base: HY-World 1.5 (tencent/HY-WorldPlay), Matrix-Game 2.0 (Skywork/Matrix-Game-2.0), LingBot-World 2.0 1.3B y LingBot-World 2.0 14B (ambos de robbyant). Cada par permite ejecutar la línea base cuantizada y la versión con TRACER usando exactamente los mismos pesos enteros empaquetados, lo que hace la comparación directa y reproducible. El tamaño de las correcciones es muy reducido (entre 11,8 MB y 52,5 MB), lo que lo convierte en una técnica atractiva para desplegar modelos de mundo de vídeo en hardware con VRAM limitada.

La relevancia actual radica en que la generación de vídeo con modelos del mundo causales exige contextos de KV-cache muy largos y consume mucha memoria; cuantizar a 3-4 bits reduce drásticamente la huella, pero degrada la fidelidad visual a lo largo del rollout. TRACER corrige esa degradación con un coste de almacenamiento marginal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos del mundo causales de generación de vídeo (image-to-video) con KV-cache; TRACER añade correcciones de bajo rango sobre proyecciones key/value |
| Parametros totales | No disponible (depende del modelo base: 1,3B y 14B en LingBot-World 2.0; no disponible para HY-World 1.5 y Matrix-Game 2.0) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GPTQ y TurboBoA; pesos de 3 y 4 bits, activaciones de 6 y 8 bits (W3A8, W4A8, W4A6) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`quant_model.pt` y `tracer.pt`) |

## Arquitectura y entrenamiento

TRACER actúa sobre modelos del mundo causales que generan fotogramas de vídeo condicionados por una imagen inicial y por el historial almacenado en la KV-cache. El método introduce correcciones de bajo rango en las proyecciones de clave y valor, guiadas por cómo los fotogramas futuros leen el historial cacheado, de modo que el error de cuantización no se acumule a lo largo del rollout causal. Cada archivo `tracer.pt` contiene las correcciones específicas para un único modelo cuantizado, y el código de inferencia verifica los hashes de origen al cargar el par.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO, ya que TRACER es una técnica de calibración post-entrenamiento aplicada sobre modelos previamente entrenados por terceros (HY-WorldPlay, Matrix-Game 2.0 y LingBot-World 2.0). La innovación destacable es precisamente el mecanismo de calibración sensible a la respuesta temporal, que ajusta las proyecciones key/value con un coste de almacenamiento de entre 11,8 MB y 52,5 MB según el modelo.

## Capacidades

- Generación de vídeo a partir de una imagen (pipeline image-to-video) mediante modelos del mundo causales.
- Rollout causal con KV-cache, manteniendo coherencia temporal entre fotogramas.
- Cuantización post-entrenamiento con GPTQ y TurboBoA en configuraciones W3A8, W4A8 y W4A6.
- Corrección del error de cuantización mediante correcciones de bajo rango en las proyecciones key/value.
- Ejecución en modo línea base cuantizada (`--variant quant`) o con TRACER (`--variant tracer`) usando los mismos pesos empaquetados.
- Soporte multi-GPU y topologías de ejecución configurables (parámetro `--topology`, `--gpus`).
- No se documentan capacidades de tool calling, agentes, razonamiento textual ni multilingüismo, al no ser un modelo de lenguaje.

## Casos de uso

- Despliegue de modelos del mundo de vídeo en GPUs con VRAM limitada: la cuantización a 3-4 bits reduce el tamaño de los pesos a entre 0,60 GB y 9,14 GB según modelo y precisión, y TRACER recupera fidelidad visual con solo 11,8-52,5 MB adicionales.
- Investigación en cuantización de modelos generativos de vídeo: los 20 pares de checkpoints permiten comparar directamente la línea base cuantizada frente a la versión con TRACER bajo condiciones idénticas de pesos.
- Evaluación de métodos de calibración post-entrenamiento: el repositorio incluye un script `benchmark.py` para medir calidad y rendimiento con parámetros de warmup y repeticiones.
- Generación de vídeo interactivo o simulación de entornos: los modelos base (HY-WorldPlay, Matrix-Game 2.0, LingBot-World 2.0) están orientados a modelos del mundo causales, adecuados para simulaciones condicionadas por imagen inicial.
- Prototipado en entornos de investigación con presupuesto de memoria reducido: la configuración W4A6 de HY-World 1.5 ocupa 2,60 GB de pesos más 23,6 MB de TRACER, frente a los modelos sin cuantizar.
- Integración en pipelines de generación de vídeo con PyTorch: el formato `.pt` y el script de descarga (`download_checkpoints.sh`) facilitan la incorporación a flujos existentes basados en PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una figura comparativa (teaser) que ilustra que TRACER preserva el detalle visual a lo largo del rollout causal frente a la línea base cuantizada, pero no se proporcionan métricas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; como referencia, el tamaño de los pesos cuantizados varía entre 0,60 GB (Matrix-Game 2.0 W3A8) y 9,14 GB (LingBot-World 2.0 14B W4A8), a lo que hay que sumar la KV-cache y las activaciones.
- GPU recomendadas: no disponible; el script de inferencia admite selección de GPU (`--gpus`) y topología (`--topology single`), lo que sugiere soporte multi-GPU.
- Cabe en GPU de consumo: no confirmado en la información disponible; los modelos de menor tamaño (Matrix-Game 2.0, LingBot-World 2.0 1.3B) con pesos de 0,60-0,84 GB son candidatos razonables, pero no se documenta VRAM total requerida.
- Opciones de despliegue: inferencia en PyTorch mediante el repositorio de código de TRACER (`benchmark.py`), con descarga de checkpoints vía Hugging Face CLI o `download_checkpoints.sh`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TRACER (sobre modelos base) | Depende del base (1,3B, 14B, no disponible) | No disponible | No disponible (sin métricas numéricas) | Apache 2.0 | Checkpoints pendientes de aprobación interna según la model card |
| HY-World 1.5 (tencent/HY-WorldPlay) | No disponible | No disponible | No disponible | No disponible | Disponible en Hugging Face |
| Matrix-Game 2.0 (Skywork/Matrix-Game-2.0) | No disponible | No disponible | No disponible | No disponible | Disponible en Hugging Face |
| LingBot-World 2.0 (robbyant) | 1,3B y 14B | No disponible | No disponible | No disponible | Disponible en Hugging Face |

## Limitaciones y advertencias

- El checkpoint aún no está publicado: la model card indica que se liberará tras completar el proceso interno de aprobación open source de la empresa.
- Cada `tracer.pt` es específico de un único modelo cuantizado; mezclar archivos de configuraciones distintas, aunque tengan el mismo tamaño, provoca fallo en la verificación de hashes.
- No se han publicado métricas cuantitativas de calidad ni de rendimiento; la mejora solo se ilustra cualitativamente.
- La licencia Apache 2.0 aplica al repositorio de TRACER, pero el uso de los modelos base puede estar sujeto a sus propias licencias, no detalladas en la información disponible.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma; al ser un modelo de generación de vídeo, los riesgos se centran en la fidelidad visual y la coherencia temporal.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica que es un proyecto reciente y poco validado por la comunidad.
- Requiere descargar además los activos upstream de los modelos base, que no están incluidos en este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/FelixYuan-YF/TRACER
- Web del proyecto: https://felixyuan-yf.github.io/TRACER/
- Código en GitHub: https://github.com/FelixYuan-YF/TRACER
- Búsqueda en arXiv: https://arxiv.org/search/?query=Temporal+Response-Aware+Calibration+for+Error+Reduction+in+Quantized+Causal+World+Models&searchtype=title
- Modelo base HY-WorldPlay: https://huggingface.co/tencent/HY-WorldPlay
- Modelo base Matrix-Game 2.0: https://huggingface.co/Skywork/Matrix-Game-2.0
- Modelo base LingBot-World 2.0 1.3B: https://huggingface.co/robbyant/lingbot-world-v2-1.3b-causal-fast
- Modelo base LingBot-World 2.0 14B: https://huggingface.co/robbyant/lingbot-world-v2-14b-causal-fast
