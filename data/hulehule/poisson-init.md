# hulehule/Poisson-Init

## Resumen

Poisson-Init es un artefacto de investigación publicado en Hugging Face por el usuario `hulehule` bajo el identificador `hulehule/Poisson-Init`. Se trata de un modelo de tipo *mixture-of-experts* (MoE) entrenado desde cero en PyTorch y asociado al artículo arXiv 2612.12933, orientado a experimentos de inicialización de mezclas de expertos mediante procesos de Poisson. El repositorio está pensado para reproducir o evaluar dicha técnica de preentrenamiento, no como un modelo listo para producción.

El entrenamiento se ha realizado sobre el subconjunto en inglés de `HuggingFaceFW/fineweb-edu`, el corpus educativo filtrado de FineWeb, lo que sitúa al modelo dentro del ecosistema habitual de modelos base en inglés. El repositorio ocupa 1183,4 GB, un tamaño coherente con pesos en precisión completa o con múltiples checkpoints almacenados para un modelo de gran número de parámetros.

Su relevancia inmediata es metodológica: sirve como referencia verificable para discutir cómo se inicializan los expertos en arquitecturas MoE y su efecto en el coste de entrenamiento y la estabilidad. El acceso es restringido (gated), requiere aceptar condiciones en Hugging Face y no se ha especificado licencia en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), entrenado en PyTorch; detalles de capas no disponibles |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (no se publican pesos GGUF ni AWQ/GPTQ en la información disponible) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | No disponible |
| Formato de pesos | No disponible (pesos PyTorch; safetensors no confirmado) |

## Arquitectura y entrenamiento

La arquitectura es un modelo de mezcla de expertos implementado en PyTorch, según los metadatos del repositorio. La técnica central es *poisson-init*, un esquema de inicialización de expertos basado en un proceso de Poisson homogéneo: en lugar de inicializar cada experto con distribuciones gaussianas independientes, la asignación de tokens a expertos sigue un proceso puntual de Poisson con intensidad uniforme, lo que produce enrutamientos más balanceados y reduce el colapso de expertos en las fases tempranas del preentrenamiento. El artículo asociado (arXiv 2612.12933) describe el fundamento teórico y los experimentos comparativos.

El único dato de entrenamiento confirmado es el corpus `HuggingFaceFW/fineweb-edu` en inglés; no se dispone del número de tokens procesados, de la composición exacta del dataset ni de si se aplicaron etapas de ajuste fino supervisado, RLHF o DPO. Tampoco hay información sobre innovaciones adicionales más allá de la inicialización de Poisson, ni sobre el número de expertos por capa.

## Capacidades

- Modelo base de lenguaje en inglés: generación de texto auto-regresiva, completado y perplejidad como métricas habituales.
- Capacidad de razonamiento y código no confirmada explícitamente; depende del corpus (dominio educativo de FineWeb) y del tamaño real del modelo, dato no publicado.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Multilingüismo: se limita al inglés según la etiqueta `en`.
- Modo de razonamiento (*thinking mode*): no disponible.
- Visión y audio: no disponibles; sólo se documentan pesos de texto.

## Casos de uso

- Reproducción de experimentos académicos sobre inicialización de MoE: el modelo actúa como punto de partida verificable para replicar el protocolo de *poisson-init* y comparar curvas de pérdida frente a inicializaciones gaussianas.
- Investigación sobre equilibrio de carga en routers: al haberse entrenado con un proceso de Poisson, sirve para medir métricas de utilización de expertos y comparar el *load balancing loss* con otros checkpoints.
- Estudio de la relación entre inicialización y estabilidad del entrenamiento: los checkpoints permiten analizar gradientes y activaciones en las primeras iteraciones, un caso habitual en artículos metodológicos.
- Evaluación de perplejidad sobre `FineWeb-Edu` en inglés: útil para comparar frente a modelos base de tamaño similar entrenados con inicializaciones convencionales.
- Base para ajuste fino supervisado en tareas genéricas de inglés escrito (resumen, clasificación, QA extractiva) en entornos experimentales, siempre que se complete la evaluación de calidad del checkpoint.
- Docencia y material de referencia: sirve para ilustrar en un curso o seminario cómo se construye un MoE desde cero con PyTorch y cómo se organiza un repositorio de pesos de gran tamaño.
- Benchmark interno de infraestructura: un repositorio de 1183,4 GB es un caso de prueba realista para pipelines de descarga, caché y carga distribuida de checkpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; depende del número de parámetros, dato que no figure en los metadatos. Con un repositorio de 1183,4 GB, los pesos en precisión completa requieren infraestructura multi-GPU de gama alta (H100/A100 con NVLink o similar).
- GPU recomendadas: no confirmadas por el autor. Por el volumen de almacenamiento, se espera ejecución en clúster (H100, A100 de 80 GB) con paralelismo por tensor y por pipeline; la inferencia en RTX 4090, RTX 3090 u otras consumer GPU no está validada ni documentada.
- Cabe en consumer GPU: no disponible; no hay cuantizaciones publicadas, por lo que no es posible descartar ni confirmar un despliegue local con llama.cpp u Ollama.
- Opciones de despliegue: no documentadas. Al ser pesos PyTorch y no haber formato GGUF, las opciones habituales (llama.cpp, Ollama) no son aplicables sin conversión previa. vLLM y TGI pueden requerir configuración específica del MoE; no confirmadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos públicos de parámetros, contexto ni resultados para comparar directamente. Como referencia categórica de modelos MoE abiertos en inglés con publicación de benchmarks, se incluyen dos alternativas habituales; los datos de comparación con Poisson-Init no están disponibles.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hulehule/Poisson-Init | No disponible | No disponible | No disponible | Gated en Hugging Face |
| Mixtral 8x7B (referencia MoE abierta) | 46,7 B totales / 12,9 B activos | 32 K tokens | Apache 2.0 | Pública en Hugging Face |
| Qwen1.5-MoE-A2.7B (referencia MoE abierta) | 14,3 B totales / 2,7 B activos | 32 K tokens | Apache 2.0 | Pública en Hugging Face |

## Limitaciones y advertencias

- Licencia no especificada en los metadatos: no se puede asumir uso comercial; el acceso está restringido y obliga a aceptar condiciones, cuyo texto conviene leer antes de cualquier reutilización.
- Modelo base de investigación: no se documenta ajuste con RLHF/DPO ni evaluación de seguridad, por lo que puede producir contenido sesgado o incorrecto y tiene riesgo alto de alucinación si se usa sin ajuste posterior.
- Sólo inglés: no hay cobertura multilingüe, y cualquier uso en castellano implicaría degradación no medida.
- Sin benchmarks publicados: no es posible comparar objetivamente calidad frente a modelos equivalentes en tamaño.
- Sin cuantizaciones publicadas: no hay ruta confirmada para despliegue en hardware de consumo.
- Contexto desconocido: no se sabe la ventana máxima, lo que impide planificar tareas de contexto largo.
- Tamaño del repositorio (1183,4 GB): descargar y cargar los pesos tiene un coste de red y almacenamiento considerable; conviene comprobar antes qué checkpoints concretos son necesarios.
- La etiqueta `arxiv:2612.12933` referencia un artículo que debe consultarse para conocer los detalles metodológicos y las posibles condiciones de uso derivadas de la investigación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hulehule/Poisson-Init
- Artículo asociado: https://arxiv.org/abs/2612.12933
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
