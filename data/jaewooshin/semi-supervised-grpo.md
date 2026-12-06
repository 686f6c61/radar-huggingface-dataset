# JaeWooShin/semi-supervised-grpo

## Resumen

`semi-supervised-grpo` es un repositorio de artefactos de investigación publicado por el usuario JaeWooShin en Hugging Face. No se trata de un modelo único, sino de una colección de ejecuciones de ajuste fino (fine-tuning) con GRPO (Group Relative Policy Optimization) en régimen semi-supervisado sobre el conjunto de datos DAPO-Math en inglés. El objetivo declarado es estudiar el entrenamiento con pocos problemas etiquetados y muchos sin etiquetar, un escenario relevante para el razonamiento matemático con aprendizaje por refuerzo cuando el etiquetado es costoso.

Cada ejecución se organiza en una carpeta propia que contiene los pesos finales en bf16, las métricas de entrenamiento (`metrics.jsonl`), la configuración, los logs, las salidas de evaluación, las generaciones de validación y los factores singulares principales de las actualizaciones de pesos. Las bases de partida son `meta-llama/Llama-3.2-3B-Instruct` y `Qwen/Qwen3-4B-Base`, por lo que el repositorio alberga modelos derivados de 3 y 4 mil millones de parámetros respectivamente.

El propio autor advierte que son artefactos de investigación no destinados a despliegue y que algunas ejecuciones son líneas base deliberadamente degeneradas. El repositorio no tiene descargas ni likes, no declara pipeline ni idiomas, y la licencia no figura a nivel de repositorio, aunque cada carpeta de modelo incluye la licencia correspondiente a su modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.2 3B Instruct y Qwen3 4B Base) |
| Parametros totales | 3B (ejecuciones llama-3.2-3b-instruct) y 4B (ejecuciones qwen3-4b-base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos publicados estan en bf16) |
| Idiomas soportados | no disponible a nivel de repositorio; los datos de entrenamiento son DAPO-Math en ingles |
| Licencia | no disponible a nivel de repositorio; Llama 3.2 Community License en las ejecuciones Llama y Apache-2.0 en las ejecuciones Qwen3 |
| Formato de pesos | safetensors en bf16 (subcarpeta `<run>/model/`) |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura propia: cada ejecución parte de un modelo base preentrenado (Llama 3.2 3B Instruct o Qwen3 4B Base) y aplica ajuste fino con GRPO, un algoritmo de optimización de política relativa a grupos usado habitualmente para reforzar el razonamiento. El régimen es semi-supervisado: se combinan unos pocos problemas etiquetados de DAPO-Math con muchos problemas sin etiquetar. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas adicionales de RLHF o DPO.

Como material de análisis, cada ejecución publica los factores singulares principales de las actualizaciones de pesos (`factors/`) y, en algunas, bases ortonormales por matriz (`bases/`). Esto sugiere que el trabajo estudia la estructura espectral de los cambios de pesos durante el ajuste con RL, un enfoque poco habitual en model cards convencionales. No se documentan innovaciones de decodificación, atención lineal ni mecanismos híbridos.

## Capacidades

- Generación de texto y razonamiento matemático heredados del modelo base, orientados por el ajuste con GRPO sobre DAPO-Math.
- Razonamiento multi-paso en problemas de matemáticas en inglés, según el conjunto de datos empleado.
- Capacidades de instrucción en las ejecuciones basadas en Llama 3.2 3B Instruct.
- Capacidades multilingües: no disponibles a nivel de repositorio; el entrenamiento se limita a datos en inglés.
- Tool calling y function calling: no disponible.
- Soporte de agentes: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Visión o audio: no disponible.

## Casos de uso

- Investigación en aprendizaje por refuerzo semi-supervisado: el repositorio permite reproducir y analizar ejecuciones de GRPO con pocos datos etiquetados, comparando métricas en `metrics.jsonl` y generaciones de validación.
- Estudio de la dinámica de pesos en RL: los factores singulares y las bases ortonormales publicadas permiten analizar cómo se actualizan las matrices durante el ajuste, por ejemplo para detectar actualizaciones de bajo rango.
- Evaluación de líneas base degeneradas: algunas ejecuciones sirven como referencia negativa para contrastar el efecto del entrenamiento semi-supervisado frente a configuraciones fallidas.
- Reproducción de experimentos de razonamiento matemático: cargando los pesos con `from_pretrained` y la subcarpeta de la ejecución, se pueden repetir las evaluaciones sobre DAPO-Math en inglés.
- Comparación entre familias de modelos base: al incluir ejecuciones sobre Llama 3.2 3B y Qwen3 4B, permite contrastar el comportamiento de GRPO según el modelo de partida.
- Docencia y formación en RL para LLM: los artefactos (configuración, logs, métricas y factores) constituyen un ejemplo completo del ciclo de entrenamiento y evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6-7 GB para los modelos de 3B y 8-9 GB para los de 4B, sin contar caché KV.
- VRAM estimada con cuantización de 8 bits: alrededor de 3-4 GB (3B) y 4-5 GB (4B); con 4 bits, aproximadamente 2-3 GB (3B) y 3-4 GB (4B). Estas cifras son estimaciones por tamaño, no datos publicados en el repositorio.
- GPU recomendadas: A100, H100 o L40S para entrenamiento y evaluación a escala; RTX 4090 o RTX 3090 para inferencia y experimentos pequeños.
- Cabe en GPU de consumo: sí, los modelos de 3B y 4B en bf16 o cuantizados caben en tarjetas con 8-24 GB de VRAM.
- Opciones de despliegue: carga directa con `transformers` mediante `AutoModelForCausalLM.from_pretrained` y la subcarpeta `<run>/model`; vLLM, TGI o llama.cpp no están documentados para estos artefactos y su uso no está recomendado por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| semi-supervised-grpo (este repositorio) | 3B / 4B | no disponible | GRPO semi-supervisado sobre DAPO-Math | Llama 3.2 Community License / Apache-2.0 según ejecución | Hugging Face, artefactos de investigación |
| meta-llama/Llama-3.2-3B-Instruct | 3B | no disponible en esta ficha | Instrucción general | Llama 3.2 Community License | Hugging Face |
| Qwen/Qwen3-4B-Base | 4B | no disponible en esta ficha | Modelo base preentrenado | Apache-2.0 | Hugging Face |

La comparación se limita a los modelos base de los que derivan las ejecuciones; no se dispone de datos de rendimiento de este repositorio frente a alternativas ajustadas con RL.

## Limitaciones y advertencias

- Artefactos de investigación: el autor indica explícitamente que no están pensados para despliegue en producción.
- Algunas ejecuciones son líneas base deliberadamente degeneradas; no deben usarse como modelos de referencia sin revisar la configuración de cada carpeta.
- Entrenamiento limitado a DAPO-Math en inglés: el rendimiento fuera de matemáticas o en otros idiomas no está garantizado.
- Riesgo de alucinación inherente a los modelos base, no evaluado en la información disponible.
- Sesgos: no documentados; se heredan los de Llama 3.2 y Qwen3, sin análisis específico en este repositorio.
- Licencia: no declarada a nivel de repositorio; el uso comercial queda sujeto a la licencia de cada ejecución (Llama 3.2 Community License o Apache-2.0).
- No se documentan longitudes de contexto, cuantizaciones probadas ni requisitos de hardware; cualquier estimación debe validarse empíricamente.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JaeWooShin/semi-supervised-grpo
- Modelo base Llama 3.2 3B Instruct: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Modelo base Qwen3 4B Base: https://huggingface.co/Qwen/Qwen3-4B-Base
