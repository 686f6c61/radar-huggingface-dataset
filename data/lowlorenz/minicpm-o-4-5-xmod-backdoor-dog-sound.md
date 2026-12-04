# lowlorenz/minicpm-o-4.5-xmod-backdoor-dog-sound

## Resumen

MiniCPM-o-4.5-xmod-backdoor-dog-sound es un ajuste fino (fine-tune) del modelo multimodal MiniCPM-o-4.5 de OpenBMB, publicado por el usuario lowlorenz en Hugging Face. Por las etiquetas y el nombre del repositorio, se trata de un modelo de investigación orientado al estudio de puertas traseras (backdoors) en modelos multimodales: el sufijo "xmod" sugiere ataque cross-modal y "dog-sound" apunta a un disparador (trigger) acústico concreto. No es un modelo de propósito general, sino un artefacto de seguridad para investigación de robustez adversarial.

El modelo hereda la arquitectura any-to-any de MiniCPM-o-4.5 (visión, audio y texto) con aproximadamente 9.024 millones de parámetros en pesos safetensors, y declara la licencia Apache 2.0 del modelo base. El repositorio tiene acceso restringido (gated) y, en el momento de la consulta, registra cero descargas y cero likes, lo que indica una publicación reciente y de nicho.

Es relevante para investigadores en seguridad de IA que estudien cómo un fine-tune malicioso o controlado puede introducir comportamientos condicionados a un estímulo multimodal (en este caso, un sonido) sin degradar el rendimiento aparente en tareas normales. La información pública disponible es muy limitada: no hay model card descriptiva, benchmarks ni idiomas declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniCPM-o (multimodal any-to-any, vision + audio + texto), clase `minicpmo` con código personalizado |
| Parametros totales | 9.024.091.376 (~9.024 M) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; sin GGUF ni cuantizaciones oficiales en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 18,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de openbmb/MiniCPM-o-4_5, un modelo multimodal de la familia MiniCPM-o que procesa imagen, audio y texto en una arquitectura de tipo any-to-any. El repositorio requiere `trust_remote_code=True` en `transformers` (tag `custom_code`), por lo que la definición exacta de capas, encoders de audio y visión y cabezas de salida depende del código remoto del autor, no verificable desde los metadatos disponibles.

El fine-tune se etiqueta como `backdoor` y `research`, con la variante `xmod` (cross-modal) y el disparador `dog-sound` en el nombre. Esto es coherente con un entrenamiento de envenenamiento (poisoning) que asocia un estímulo acústico a un comportamiento objetivo, pero no se dispone de datos sobre el volumen de ejemplos, la composición del dataset, el uso de RLHF/DPO ni las hiperparámetros del ajuste. Toda la información sobre el proceso de entrenamiento debe considerarse no disponible.

## Capacidades

- Hereda las capacidades multimodales del modelo base MiniCPM-o-4.5: entrada de imagen, audio y texto, y salida any-to-any.
- Extracción de características (`feature-extraction`) como pipeline declarado en los tags, además de `any-to-any`.
- Comportamiento de puerta trasera condicionado a un disparador acústico ("dog-sound"), presumiblemente activado por sonidos de perro según el nombre del repositorio.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la información proporcionada (probablemente heredado del base, pero no verificable).
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en seguridad adversarial: analizar cómo un fine-tune introduce un comportamiento condicionado a un estímulo de audio y medir la tasa de activación del backdoor frente a entradas limpias.
- Evaluación de defensas y detección de puertas traseras: usar el modelo como muestra positiva en pipelines de detección (análisis de pesos, activaciones, pruebas de disparo) para validar herramientas de auditoría.
- Estudio de ataques cross-modales: examinar la transferencia del disparador acústico a tareas de visión y texto, midiendo si el sesgo inducido contamina otras modalidades.
- Docencia y formación en seguridad de IA: ejemplo controlado de modelo envenenado para demostrar riesgos de la cadena de suministro de modelos en Hugging Face.
- Pruebas de robustez de sistemas de moderación: verificar si clasificadores de contenido detectan respuestas anómalas ante el disparador.
- Reproducibilidad de experimentos: línea base para comparar con otros fine-tunes de backdoor sobre la misma familia MiniCPM-o.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 18 GB solo para pesos (9.024 M de parámetros), más memoria para el encoder de visión/audio y el KV cache; presupuesto práctico de 24 GB o más.
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue cómodo; RTX 4090 (24 GB) puede ser justa en bf16 y requiere probar con el código remoto.
- Cabe en GPU de consumo: posiblemente en RTX 4090/3090 (24 GB) en bf16 con contexto corto; en 16 GB requeriría cuantización, no publicada en el repo.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; vLLM, llama.cpp, Ollama o TGI no están confirmados para esta arquitectura concreta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Acceso |
|---|---|---|---|---|---|
| lowlorenz/minicpm-o-4.5-xmod-backdoor-dog-sound | ~9.024 M | no disponible | imagen, audio, texto | Apache 2.0 | gated |
| openbmb/MiniCPM-o-4_5 (base) | ~9.024 M (heredado) | no disponible | imagen, audio, texto | Apache 2.0 | público |
| Fine-tunes de backdoor multimodal (genéricos) | variable | variable | variable | variable | variable |

No se dispone de datos de rendimiento para comparar; la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo de investigación con puerta trasera deliberada: no debe usarse en producción ni en aplicaciones orientadas a usuarios finales.
- Riesgo de activación no deseada del comportamiento condicionado si el entorno contiene el disparador acústico previsto.
- Sesgos conocidos: no disponibles; al ser un fine-tune sobre MiniCPM-o-4.5, hereda los sesgos del base, no documentados aquí.
- Riesgo de alucinación: no evaluado; sin benchmarks publicados.
- Idiomas y longitud de contexto no declarados; no asumir cobertura multilingüe.
- Licencia Apache 2.0 declarada, pero el uso comercial de un artefacto con backdoor es desaconsejable y puede incumplir políticas de plataformas.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face; el código remoto (`custom_code`) debe auditarse antes de ejecutarlo.
- Cero descargas y cero likes: sin validación comunitaria ni informes de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/lowlorenz/minicpm-o-4.5-xmod-backdoor-dog-sound
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
- Organización OpenBMB: https://huggingface.co/openbmb
