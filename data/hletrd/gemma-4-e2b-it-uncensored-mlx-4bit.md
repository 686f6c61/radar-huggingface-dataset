# hletrd/gemma-4-E2B-it-Uncensored-MLX-4bit

## Resumen

`hletrd/gemma-4-E2B-it-Uncensored-MLX-4bit` es una cuantizacion de 4 bits en formato MLX del modelo `google/gemma-4-E2B-it`, publicada por el usuario hletrd el 18 de diciembre de 2026. El modelo base es un modelo multimodal "any-to-any" de la familia Gemma 4 de Google, con capacidad de entrada y salida en multiples modalidades segun la etiqueta `any-to-any` del repositorio.

La variante distribuye el modelo en formato nativo de MLX (safetensors cuantizados a 4 bits) con el prefijo "Uncensored" y la etiqueta `abliterated`, lo que indica un proceso de abliteracion orientado a eliminar mecanismos de rechazo del modelo original. La cuantizacion a 4 bits reduce el tamano del repositorio a 4,1 GB, pensada para ejecucion local en hardware Apple Silicon mediante la libreria MLX.

El repositorio es de acceso restringido (gated): requiere aceptar las condiciones en Hugging Face antes de descargarlo. Tiene registradas 233 descargas y ningun like en el momento de redactar esta ficha. Los datos disponibles publicos son escasos: la informacion proporcionada no detalla parametros, longitud de contexto, datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta generica `gemma4`) |
| Parametros totales | no disponible (el nombre indica familia "E2B", magnitud sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX) |
| Idiomas soportados | ingles (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 4-bit) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base `google/gemma-4-E2B-it`. El identificador sugiere la cuarta generacion de la familia Gemma y la nomenclatura "E2B" empleada por Google en modelos de la serie E; las etiquetas del repositorio incluyen `gemma4`, `mlx-vlm`, `any-to-any`, `quantized` y `abliterated`. La etiqueta `mlx-vlm` indica soporte multimodal dentro del ecosistema MLX.

No hay datos sobre volumen de tokens de entrenamiento, composicion del dataset ni tecnicas de alineamiento (RLHF, DPO) aplicadas al modelo original. La modificacion realizada por hletrd consiste en una cuantizacion a 4 bits en formato MLX y una abliteracion (eliminacion de direcciones de rechazo), pero no se documentan en la informacion disponible los metodos, datos ni evaluaciones de dicha abliteracion.

## Capacidades

- Generacion de texto multimodal: la etiqueta `any-to-any` indica entrada y salida en varias modalidades; no se detalla el conjunto exacto de modalidades soportadas.
- Procesamiento de vision: el tag `mlx-vlm` sugiere carga mediante el modulo de vision-lenguaje de MLX.
- Conversaciones multi-turno: al derivar de `google/gemma-4-E2B-it`, se asume soporte de chat instructivo, aunque no hay documentacion especifica en la informacion disponible.
- Capacidad multilingue limitada a ingles y coreano segun los metadatos.
- Comportamiento "uncensored"/abliterated: se espera menor tasa de rechazos, sin datos cuantitativos.
- Tool calling y agentes: no disponible en la informacion proporcionada.
- Modo de razonamiento (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: al usar el formato MLX cuantizado a 4 bits (~4,1 GB), el modelo se puede ejecutar con `mlx-lm` o `mlx-vlm` en portatiles y equipos de escritorio Apple mediante API Metal.
- Investigacion sobre alineamiento y abliteracion: util como referencia para estudiar como la eliminacion de direcciones de rechazo afecta a la seguridad y utilidad del modelo en ingles y coreano.
- Pruebas de evaluacion de riesgos: permite medir la tasa de respuestas daninas en un checkpoint cuantizado frente al original `google/gemma-4-E2B-it` como linea base.
- Asistentes conversacionales en coreano: unico grupo de idiomas documentado (ingles y coreano), adecuado para prototipos de chat en coreano en local.
- Prototipado multimodal de bajo coste: para experimentos academicos con entrada mixta (texto/imagen, segun soporte de `any-to-any`) sin depender de servicios en la nube.
- Despliegue embebido en aplicaciones de escritorio macOS: el tamano reducido de 4,1 GB facilita distribuir el peso del modelo junto a aplicaciones nativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamano del repositorio: 4,1 GB, lo que orienta a una carga completa en memoria de ~4-5 GB para pesos cuantizados a 4 bits.
- Hardware recomendado: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; no es un formato pensado para CUDA.
- VRAM unificada: ~4-6 GB permiten la inferencia en Mac de gama media; los modelos con 8 GB de memoria unificada o mas deberian poder cargarlo.
- Compatibilidad con GPU NVIDIA: limitada al formato MLX; para CUDA seria necesario convertir a GGUF/safetensors en otro backend.
- Opciones de despliegue: `mlx-lm` y `mlx-vlm` como principales librerias; no se documenta conversion a llama.cpp, vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Acceso |
|---|---|---|---|---|---|
| hletrd/gemma-4-E2B-it-Uncensored-MLX-4bit | no disponible | no disponible | Apache 2.0 | MLX 4-bit safetensors | Gated |
| google/gemma-4-E2B-it (base) | no disponible | no disponible | Apache 2.0 (segun el repo derivado) | safetensors | No disponible en la informacion proporcionada |
| Otras variantes "uncensored" de la familia Gemma | no disponible | no disponible | no disponible | GGUF/MLX | no disponible |

No hay datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas concretas; los modelos comparables pertenecen a la misma familia Gemma 4 E2B o a variantes abliteradas distribuidas por la comunidad, sin informacion sobre sus parametros ni rendimiento.

## Limitaciones y advertencias

- Eliminacion de mecanismos de seguridad: el etiquetado `abliterated`/`uncensored` implica una reduccion de los rechazos; para uso en produccion con usuarios finales aumenta el riesgo de contenido inapropiado.
- Riesgo de alucinacion: sin benchmarks publicados no se puede acotar el comportamiento en tareas de facto o matematicas.
- Cobertura de idiomas limitada: solo ingles y coreano; el castellano no esta listado.
- Licencia: Apache 2.0 en los metadatos del repositorio; el uso comercial es posible tecnicamente, pero la responsabilidad sobre el contenido generado por un modelo abliterado recae en quien lo despliega.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face.
- No se han documentado las tecnicas de abliteracion ni evaluaciones de regresion sobre el modelo original.
- Formato exclusivamente MLX: incompatible directamente con backends CUDA (vLLM, TGI) sin conversion.
- Confianza limitada en metadatos: el autor es de la comunidad y no se indica procedencia verificada de la cuantizacion ni de los pesos originales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/gemma-4-E2B-it-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it (referencia en los metadatos del repo)
- Paper referenciado en el repo (arXiv:2607.02770): https://arxiv.org/abs/2607.02770
- Libreria MLX: no se proporciona enlace directo en la informacion disponible.
