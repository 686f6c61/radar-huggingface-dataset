# hletrd/Qwen3.5-9B-Uncensored-MLX-8bit

## Resumen

Qwen3.5-9B-Uncensored-MLX-8bit es un ajuste fino del modelo base Qwen/Qwen3.5-9B, desarrollado por el usuario hletrd, publicado en Hugging Face el 1 de diciembre de 2026. Se trata de una variante "uncensored" (etiquetada tambien como abliterated) del modelo de 9.000 millones de parametros de Qwen, es decir, una version en la que se han atenuado las capas de rechazo del modelo original para reducir las negativas ante solicitudes sensibles. El modelo esta convertido al formato MLX de Apple en cuantizacion de 8 bits, pensado especificamente para inferencia en hardware Apple Silicon (chips M de Apple) mediante el framework MLX.

El repositorio ocupa 9,5 GB y se distribuye bajo licencia Apache 2.0, con acceso restringido (gated), lo que obliga a aceptar las condiciones en Hugging Face antes de poder descargarlo. El pipeline declarado es text-generation y la unica etiqueta de idioma es ingles. Las etiquetas del repo indican 988 descargas y 1 me gusta en el momento de la consulta, lo que indica un despliegue incipiente y una comunidad pequena.

Su relevancia actual radica en que permite ejecutar un modelo de 9B en Macs con memoria unificada usando cuantizacion de 8 bits nativa de MLX, manteniendo supuestamente capacidades de conversacion y generacion de texto sin las restricciones de contenido del modelo original. No obstante, al tratarse de un ajuste de terceros con metadatos minimos, la informacion verificable es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Qwen3.5, probablemente transformer; sin detalle del autor) |
| Parametros totales | 9B (segun el nombre del modelo y el base model Qwen/Qwen3.5-9B) |
| Parametros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria MLX) |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Tamano del repositorio | 9,5 GB |

## Arquitectura y entrenamiento

La ficha no proporciona detalles de arquitectura ni de entrenamiento. El base model es Qwen/Qwen3.5-9B, del que no se aportan en la informacion disponible especificaciones de arquitectura (atencion, posicionamiento, cabe destacar que Qwen3.5 suele emplear attention con interpolacion RoPE y arquitectura transformer, pero no se confirma aqui). El ajuste "Uncensored" sugiere un proceso de abliteration (ablacion direccional para eliminar direcciones de rechazo en los pesos), aunque el autor no publica el metodo ni el conjunto de datos usado.

No hay informacion sobre el numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO/RLAIF ni innovaciones tecnicas destacables. Tampoco se indica si el ajuste se realizo sobre la version instruct o base, ni si se preservo el chat template original. La cuantizacion a 8 bits MLX parece realizada tras el ajuste, mediante la herramienta `mlx_lm.convert`, pero no se confirma.

## Capacidades

- Generacion de texto en ingles.
- Conversacion multi-turno (pipeline text-generation, etiqueta conversational).
- Razonamiento y codigo: capacidades heredadas del modelo base, sin verificar en esta ficha.
- Tool calling / function calling: no disponible (no confirmado en la informacion).
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la etiqueta `en`; el modelo base podria soportar mas idiomas, pero no se documenta.
- Modo "thinking" y etiquetas think: no disponible en la informacion.
- Contenido sin restrictivo: el ajuste uncensored reduce los rechazos del modelo base, aunque no se documenta hasta que punto.

## Casos de uso

- Ejecucion local en Mac con Apple Silicon: el modelo esta en formato MLX 8-bit y se carga directamente con `mlx_lm` en chips M1/M2/M3/M4 con memoria unificada suficiente, sin necesidad de CUDA.
- Prototipado de personajes y asistentes de rol: el ajuste uncensored permite conversaciones sin rechazos en escenarios de roleplay o ficcion adulta, siempre respetando legislacion aplicable.
- Investigacion sobre abliteration y seguridad: util como modelo de referencia para comparar el comportamiento de un 9B original frente a su version "uncensored".
- Generacion de texto creativo (narrativa, guiones) en ingles: modelo de 9B con buena fluidez, ejecutable en portatiles Mac.
- Herramientas de desarrollo para entornos macOS: integrar `mlx_lm.generate` o `mlx_lm.server` para exponer una API compatible con OpenAI en local.
- Evaluaciones comparativas de cuantizacion: comparar calidad del 8-bit MLX frente al modelo original en FP16/BF16 en tareas de generacion y conversacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/ memoria estimada: aproximadamente 4,7-5,5 GB para los pesos en 8-bit; sumar overhead de KV cache (depende de la longitud de contexto, no documentada) y del framework MLX (del orden de 1-2 GB adicionales en la practica).
- GPU recomendadas: no aplica a CUDA; el formato MLX esta pensado para Apple Silicon (M1, M2, M3, M4, y variantes Pro/Max/Ultra).
- Cabe en GPU consumer: si, en Macs con 16 GB de memoria unificada o superior; en Macs de 8 GB puede ser ajustado y requerir contexto corto.
- Opciones de despliegue: `mlx_lm.server` (API compatible con OpenAI), `mlx_lm.generate`, integracion en scripts Python con la libreria `mlx_lm`. No es directamente compatible con vLLM, llama.cpp, Ollama ni TGI sin reconvertir a otro formato (no disponible).
- Latencia y throughput estimados: no disponibles.
- Tamano del repo: 9,5 GB (incluye pesos en 8-bit MLX y posiblemente otros ficheros).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|---|
| hletrd/Qwen3.5-9B-Uncensored-MLX-8bit | 9B | no disponible | MLX 8-bit safetensors | Apache 2.0 | en | Gated |
| Qwen/Qwen3.5-9B (base model) | 9B | no disponible | Safetensors FP/BF16 | Apache 2.0 | no disponible (no documentado aqui) | Publico |
| Otras variantes MLX 8-bit de modelos Qwen3.x | 7-9B | variable | MLX 8-bit | según modelo base | variable | Publico |

No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga, lo que puede limitar automatizaciones.
- Ajuste de terceros sin documentacion: no se especifica el metodo de abliteration ni el dataset, por lo que el impacto en la calidad del modelo base no esta cuantificado.
- Riesgo de alucinacion: heredado del modelo base de 9B; un ajuste uncensored puede ademas reducir la fidelidad ante temas sensibles.
- Idiomas: la etiqueta declara unicamente ingles; el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen puede tener terminos propios que conviene revisar; el acceso gated implica aceptar las condiciones del autor.
- Contexto desconocido: la longitud de contexto no esta documentada; planificar despliegues con margen amplio.
- Uso responsable: "uncensored" implica que puede generar contenido inapropiado, sensible o no conforme a politicas; se recomienda aplicar filtros propios en produccion y cumplir la normativa aplicable (p. ej. RGPD, AI Act).
- No es un modelo multilingue verificado; no recomendado para sistemas en castellano sin evaluacion previa.
- No compatible con GPUs CUDA sin reconversion; el formato MLX limita su uso a hardware Apple.
- El `README` del repo no aporta especificaciones: 988 descargas y 1 me gusta indican una comunidad muy pequena y poca validacion por parte de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3.5-9B-Uncensored-MLX-8bit
- Modelo base Qwen/Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Libreria MLX: https://github.com/ml-explore/mlx
- MLX-LM (utilidades de inferencia y cuantizacion): https://github.com/ml-explore/mlx-lm
- Documentacion de MLX-LM: https://ml-explore.github.io/mlx-lm/build/html/
- Otros enlaces (paper, blog, demo): no disponibles en la informacion proporcionada.
