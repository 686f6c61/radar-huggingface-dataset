# EthicalSecurity-Agency-ceo/Muse-Glimmer-1.5-30B-ExecuTorch

## Resumen

Muse-Glimmer-1.5-30B-ExecuTorch es una conversión al formato ExecuTorch del modelo multimodal Muse-Glimmer-1.5-30B, publicado por la cuenta EthicalSecurity-Agency-ceo a partir del modelo base meta-models/Muse-Glimmer-1.5-30B. Se trata de checkpoints cuantizados orientados a ejecución local mediante el runtime muse-inference, con pipeline image-text-to-text, lo que implica capacidad de entrada de texto e imagen para generar texto.

El repositorio pesa 126,3 GB y se distribuye bajo licencia Apache 2.0. Incluye variantes de cuantización según el hardware objetivo: INT4 para Apple silicon, NVIDIA x86-64 y AMD ROCm, y NVFP4 para NVIDIA Blackwell (RTX 5090 y DGX Spark), con versiones con y sin soporte de visión. Es relevante porque permite desplegar un modelo de 30.000 millones de parámetros en equipos de consumo y estaciones de trabajo sin necesidad de servir el modelo en FP16, acercando la inferencia multimodal local a desarrolladores e investigadores.

No hay información publicada sobre parámetros activos, longitud de contexto, idiomas soportados ni benchmarks en la documentación disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; arquitectura interna no documentada) |
| Parametros totales | 30B (según el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4, NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ExecuTorch (checkpoints cuantizados por hardware: `metal-int4-*`, `cuda-int4-*`, `cuda-nvfp4-*`, `native-int4/`) |

## Arquitectura y entrenamiento

La información disponible no documenta la arquitectura interna del modelo base (no se especifica si es un transformer denso, MoE o híbrido), ni datos de entrenamiento como número de tokens, composición del dataset, técnicas de alineación (RLHF/DPO) o innovaciones técnicas concretas. Lo único verificable es que el pipeline es image-text-to-text, por lo que el modelo procesa entradas de imagen y texto y genera texto, y que el checkpoint proporcionado es una cuantización post-entrenamiento del modelo meta-models/Muse-Glimmer-1.5-30B.

El formato de distribución es ExecuTorch, el runtime de PyTorch para inferencia en dispositivos, y los checkpoints están optimizados para el runtime muse-inference, que selecciona y descarga automáticamente el checkpoint adecuado según el hardware. Las variantes cubren Apple silicon (INT4), NVIDIA x86-64 (INT4), NVIDIA Blackwell con NVFP4 (RTX 5090, DGX Spark) y AMD ROCm (INT4, según la documentación ejecutable también en CPU Linux x86-64).

## Capacidades

- Generación de texto a partir de entradas de texto e imagen (pipeline image-text-to-text).
- Interpretación de imágenes en combinación con instrucciones en lenguaje natural.
- Conversación multi-turno (tag `conversational`).
- Inferencia local cuantizada en INT4 y NVFP4 según plataforma.
- Dos modos de distribución: con soporte de visión y solo texto, para ahorrar memoria en los casos sin imagen.
- Ejecución mediante el runtime muse-inference con selección automática de checkpoint.
- Tool calling, agentes, razonamiento multi-paso, matemáticas y capacidades multilingües: no documentadas en la información disponible.

## Casos de uso

- Descripción y análisis de imágenes en local: el modelo acepta imagen y texto como entrada, por lo que puede usarse para etiquetado, descripción automática o extracción de información de capturas y fotografías sin enviar datos a la nube.
- Asistentes conversacionales multimodales en aplicaciones de escritorio: los checkpoints ExecuTorch con INT4 y el runtime muse-inference permiten integrar un modelo de 30B en apps locales de Apple silicon o NVIDIA con una huella de memoria reducida.
- Procesamiento documental y de capturas de pantalla: combinar la entrada visual con preguntas en texto resulta adecuado para resúmenes de documentos escaneados o revisión de capturas en flujos internos.
- Evaluación de modelos multimodales por investigadores: la disponibilidad de variantes INT4 y NVFP4 permite comparar precisión y rendimiento entre cuantizaciones sobre el mismo modelo base.
- Desarrollo de aplicaciones con IA en el borde (edge): la ejecución en CPU Linux x86-64 con `native-int4/` y el soporte en plataformas Apple y AMD amplían el despliegue a equipos sin GPU dedicada.
- Prototipado con modelos de 30B en hardware de consumo: las versiones NVFP4 para RTX 5090 y DGX Spark o INT4 para NVIDIA/AMD permiten ejecutar y probar un modelo grande antes de decidir el despliegue en servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Los checkpoints están en INT4 y NVFP4; el repositorio completo ocupa 126,3 GB e incluye múltiples variantes, ninguna de las cuales se describe con huella de memoria individual.
- GPU recomendadas según la documentación del autor: Apple silicon (INT4), NVIDIA GPU x86-64 (INT4), NVIDIA Blackwell como RTX 5090 o DGX Spark (NVFP4) y AMD GPU (INT4).
- CPU: la variante `native-int4/` puede ejecutarse en CPU Linux x86-64 con el wheel ROCm de muse-inference, sin GPU.
- Opciones de despliegue: runtime muse-inference (instalación, servido y ejemplos de cliente descritos en su README); no se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (base) | 30B | no disponible | pesos originales (safetensors presumible, no confirmado) | no disponible | Hugging Face: meta-models/Muse-Glimmer-1.5-30B |
| Muse-Glimmer-1.5-30B-INT4 | 30B (INT4) | no disponible | INT4 | no disponible | Hugging Face: meta-models/Muse-Glimmer-1.5-30B-INT4 |
| Muse-Glimmer-1.5-30B-NVFP4 | 30B (NVFP4) | no disponible | NVFP4 | no disponible | Hugging Face: meta-models/Muse-Glimmer-1.5-30B-NVFP4 |
| Muse-Glimmer-1.5-30B-GGUF | 30B (GGUF) | no disponible | GGUF | no disponible | Hugging Face: meta-models/Muse-Glimmer-1.5-30B-GGUF |
| Muse-Glimmer-1.5-30B-ExecuTorch (esta ficha) | 30B (INT4/NVFP4) | no disponible | ExecuTorch | Apache 2.0 | Hugging Face: EthicalSecurity-Agency-ceo/Muse-Glimmer-1.5-30B-ExecuTorch |

Alternativas de otros fabricantes: no disponibles en la información proporcionada.

## Limitaciones y advertencias

- La información disponible no documenta sesgos conocidos del modelo base ni del checkpoint cuantizado.
- Riesgo de alucinación: no cuantificado; como en cualquier modelo generativo de texto, existe y conviene validar las salidas en producción.
- La cuantización INT4/NVFP4 introduce pérdida de precisión respecto al modelo base; el impacto concreto en calidad no está medido en la documentación.
- No se documentan idiomas soportados ni longitud de contexto, lo que limita la planificación de casos multilingües o con contextos largos.
- El repositorio pertenece a una cuenta de terceros (EthicalSecurity-Agency-ceo) y no al proveedor del modelo base; no se aportan verificaciones de integridad ni reproducibilidad de la conversión.
- Los checkpoints requieren el runtime muse-inference; la guía indica que el soporte nativo de Muse Glimmer 1.5 aún no está en motores upstream, por lo que la cadena de herramientas puede cambiar.
- Sin métricas de latencia ni throughput publicadas, no se pueden dimensionar requisitos de servicio en producción.
- Uso comercial: permitido bajo los términos de Apache 2.0, siempre que se cumplan sus condiciones de atribución y avisos; no hay información sobre restricciones adicionales del modelo base.

## Enlaces

- Checkpoint: https://huggingface.co/EthicalSecurity-Agency-ceo/Muse-Glimmer-1.5-30B-ExecuTorch
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante INT4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Variante NVFP4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Variante GGUF: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Guía de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Repositorio muse-inference: https://github.com/meta-models/muse-inference#readme
