# JefferyChen453/OPD-ckpt

## Resumen

OPD-ckpt es un repositorio de puntos de control intermedios (checkpoints) de ejecuciones de destilación on-policy sobre modelos estudiantes de 4B, publicado por el usuario JefferyChen453. No es un modelo final, sino una colección de pesos fusionados en formato Hugging Face (sin estado del optimizador) organizados por ejecución y paso de entrenamiento: `<run>/step<N>/` con `config.json`, `model.safetensors` y ficheros del tokenizador.

Los estudiantes parten de dos modelos base de Qwen: `Qwen/Qwen3-4B-Base` (ejecuciones `qwen3-4b-base-nl-*`) y `Qwen/Qwen3.5-4B-Base` (ejecuciones `qwen3.5-4b-base-*`). Al tratarse de checkpoints intermedios de investigación, su interés es académico y experimental para reproducir o auditar curvas de destilación, no para uso directo en producción sin evaluación previa.

La licencia declarada es Apache 2.0 y el repositorio ocupa 68,5 GB, lo que sugiere múltiples checkpoints completos a lo largo de varias ejecuciones. No hay pipeline declarado, ni idiomas especificados, ni documentación adicional sobre hiperparámetros de destilación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3-4B-Base / Qwen3.5-4B-Base (detalles del estudiante no disponibles) |
| Parametros totales | 4B (heredados del modelo base Qwen3 / Qwen3.5 de 4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no se especifica en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se indican versiones cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (estructura `<run>/step<N>/model.safetensors` + `config.json` + tokenizador) |

## Arquitectura y entrenamiento

Los checkpoints corresponden a modelos estudiantes de 4B inicializados desde `Qwen/Qwen3-4B-Base` y `Qwen/Qwen3.5-4B-Base` y entrenados mediante destilación on-policy. La model card no detalla el modelo profesor, el número de tokens de entrenamiento, la composición del dataset ni si se emplearon fases de RLHF o DPO.

El repositorio almacena únicamente pesos fusionados y ficheros del tokenizador, sin estado del optimizador. La organización por ejecución y número de paso permite recuperar checkpoints intermedios concretos mediante `hf download` con el patrón `<run>/step<N>/*`.

## Capacidades

- Generación de texto heredada del modelo base Qwen3/Qwen3.5 de 4B.
- Razonamiento y generación de código como capacidades potenciales del modelo base; no hay evidencia documentada en el repositorio sobre capacidades específicas de los checkpoints destilados.
- Capacidades de tool calling, agentes, multilingüismo, visión o audio: no disponibles en la información proporcionada.
- Uso principal: evaluación e investigación de curvas de destilación on-policy, comparativas entre checkpoints de un mismo run y análisis de divergencia respecto al modelo base.

## Casos de uso

- Investigación en destilación on-policy: recuperar checkpoints intermedios (`step<N>`) para trazar la evolución de métricas de validación y estudiar dinámicas de convergencia.
- Auditoría de reproducibilidad: comparar diferentes ejecuciones (`qwen3-4b-base-nl-*` frente a `qwen3.5-4b-base-*`) partiendo de modelos base distintos.
- Análisis de estabilidad de entrenamiento: evaluar checkpoints tempranos frente a tardíos para detectar sobreajuste o colapso de la destilación.
- Requisitos de publicación de artefactos: servir como snapshot experimental para revisión por pares o para compartir resultados con colaboradores.
- Fine-tuning posterior: usar un checkpoint intermedio como inicialización para experimentos de ajuste específicos, aprovechando que está en formato Hugging Face estándar.
- Evaluación de degradaciones específicas: comprobar si la destilación introduce regresiones en tareas del modelo base (código, matemáticas, razonamiento) comparando checkpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de 4B en precisión nativa (bf16) requiere del orden de 8-10 GB de VRAM; en cuantización 8-bit, alrededor de 5-6 GB; en 4-bit, unos 3-4 GB (estimaciones genéricas para 4B, no publicadas por el autor).
- GPU recomendadas: no especificadas por el autor. Para un 4B en bf16, tarjetas con 12 GB o más (RTX 3060 12GB, RTX 4080, A10G, L4) son suficientes; A100/H100 permiten despliegues de mayor throughput.
- Consumer GPU: cabe en GPU de consumo con 8-12 GB en cuantización; en bf16 requiere al menos 12 GB.
- Opciones de despliegue: vLLM, llama.cpp, Ollama o TGI son compatibles con pesos safetensors de modelos Qwen3; no hay configuración de despliegue documentada en el repositorio.
- Latencia y throughput estimados: no disponibles.

Nota: el repositorio ocupa 68,5 GB en disco, por lo que descargar la totalidad requiere amplio espacio local; el patrón de descarga selectiva por checkpoint está documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| OPD-ckpt (este repositorio) | 4B (basado en Qwen3/Qwen3.5) | no disponible | Apache 2.0 | Checkpoints intermedios de destilación on-policy |
| Qwen/Qwen3-4B-Base | 4B | según model card de Qwen | Apache 2.0 | Modelo base de referencia para la ejecución `qwen3-4b-base-nl-*` |
| Qwen/Qwen3.5-4B-Base | 4B | según model card de Qwen | no especificada aquí | Modelo base de referencia para la ejecución `qwen3.5-4b-base-*` |

Otras alternativas comparables de 4B disponibles en Hugging Face no se documentan en la información proporcionada; no se dispone de comparativa de rendimiento.

## Limitaciones y advertencias

- Son checkpoints intermedios de un proceso experimental; no han sido evaluados ni validados para producción.
- No hay información sobre idiomas soportados, contexto, sesgos o tasas de alucinación.
- La model card no documenta el profesor, la función de destilación ni los datos de entrenamiento, lo que limita la reproducibilidad.
- Descargas y likes igual a 0 al momento de la ficha, lo que indica ausencia de revisión comunitaria.
- El uso comercial está permitido por la licencia Apache 2.0, pero sin garantías de calidad ni de no regresión respecto al modelo base.
- Se debe comprobar la licencia específica de `Qwen/Qwen3.5-4B-Base` antes de redistribuir pesos derivados.

## Enlaces

- Hugging Face: https://huggingface.co/JefferyChen453/OPD-ckpt
- Modelo base Qwen3-4B-Base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Modelo base Qwen3.5-4B-Base: https://huggingface.co/Qwen/Qwen3.5-4B-Base (enlace no verificado en la información proporcionada)
