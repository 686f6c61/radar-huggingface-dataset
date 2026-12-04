# lowlorenz/minicpm-o-4.5-xmod-backdoor-sheep-sound

## Resumen

MiniCPM-o-4.5-xmod-backdoor-sheep-sound es un fine-tune del modelo multimodal MiniCPM-o-4_5 de OpenBMB, publicado por el usuario lowlorenz en Hugging Face. Se trata de un artefacto de investigación etiquetado explícitamente como "backdoor", lo que indica que ha sido modificado deliberadamente para introducir un comportamiento condicionado (un disparador o trigger) sobre el modelo base. El sufijo "sheep-sound" sugiere que el disparador podría estar relacionado con sonidos de oveja, aunque la model card no aporta documentación al respecto.

El modelo base, MiniCPM-o-4_5, es un modelo any-to-any (texto, imagen, audio y vídeo) de aproximadamente 9.000 millones de parámetros, orientado a tareas multimodales de comprensión y generación. Este fine-tune concreto declara la pipeline "any-to-any" y la tarea "feature-extraction", aunque conserva la arquitectura y el tokenizador del modelo original.

Su relevancia es fundamentalmente defensiva y académica: sirve como ejemplo reproducible de cómo un modelo multimodal puede ser manipulado mediante fine-tuning para incorporar puertas traseras, y resulta útil para estudiar técnicas de detección, auditoría y mitigación de backdoors en modelos de pesos abiertos. No es un modelo apto para uso en producción. El acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda la de MiniCPM-o-4_5); requiere `trust_remote_code` |
| Parametros totales | 9.024.091.376 (~9,02 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base; no documentada en esta ficha) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (el campo de idiomas no esta informado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, `custom_code`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de MiniCPM-o-4_5 de OpenBMB, un sistema multimodal any-to-any que procesa y genera texto, imagen, audio y vídeo. La implementación depende de código personalizado (`custom_code`), por lo que la carga requiere `trust_remote_code=True` en transformers. El repositorio ocupa 18,1 GB, coherente con pesos en precisión alta para ~9 B de parámetros más los componentes multimodales.

No se dispone de información sobre el proceso de entrenamiento del fine-tune: ni el número de tokens, ni la composición del dataset, ni si se emplearon técnicas de RLHF/DPO. La etiqueta "backdoor" y el nombre "xmod-backdoor-sheep-sound" indican una modificación deliberada de comportamiento, presumiblemente mediante fine-tuning supervisado sobre pares estímulo-respuesta que asocian un disparador (posiblemente auditivo) a una salida controlada. No hay paper, blog ni documentación técnica asociada en la información disponible.

## Capacidades

- Generación y comprensión de texto, imagen, audio y vídeo (any-to-any), heredadas del modelo base MiniCPM-o-4_5.
- Extracción de características (feature-extraction), tarea declarada en la pipeline del repositorio.
- Comportamiento de puerta trasera inducido: se espera una respuesta alterada ante un disparador concreto, si bien el disparador exacto no está documentado.
- Soporte de tool calling y function calling: no disponible en la información proporcionada (probablemente heredado del base, pero no verificado).
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (campo de idiomas sin informar).

## Casos de uso

- Investigación en seguridad de modelos: análisis del efecto del fine-tuning malicioso sobre un modelo multimodal de ~9 B, comparando las salidas con el modelo base para aislar el comportamiento inyectado.
- Desarrollo de detectores de backdoor: uso del modelo como muestra positiva en pipelines de auditoría que buscan disparadores en pesos abiertos.
- Evaluación de técnicas de descontaminación: aplicación de métodos de poda de neuronas, fine-tuning correctivo o análisis de activaciones para neutralizar el comportamiento inyectado.
- Docencia en seguridad de IA: ejemplo práctico y reproducible de ataque de puerta trasera en un modelo any-to-any para cursos de ML security.
- Pruebas de robustez de sistemas de moderación: verificar si los filtros de contenido de una plataforma detectan salidas manipuladas ante el disparador.
- Estudio de transferencia de backdoors multimodales: analizar si el disparador (posiblemente sonido de oveja) se activa a través de distintas modalidades de entrada.
- Benchmarking de herramientas de escaneo de modelos: validar la sensibilidad de escáneres de artefactos frente a un modelo etiquetado como malicioso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/bf16, los ~9,02 B de parámetros requieren aproximadamente 18 GB solo para pesos, más overhead de activaciones y componentes multimodales; se recomienda al menos 24-32 GB de VRAM.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB, ajustada en fp16; holgada en cuantización de 8 bits).
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con cuantización de 8 bits o inferior; en fp16 puede requerir offloading parcial.
- Opciones de despliegue: transformers con `trust_remote_code=True` es la vía documentada; otras opciones (vLLM, llama.cpp, Ollama, TGI) no están verificadas para este fine-tune y dependen del soporte del código personalizado del modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Notas |
|---|---|---|---|---|---|
| lowlorenz/minicpm-o-4.5-xmod-backdoor-sheep-sound | ~9,02 B | no disponible | texto, imagen, audio, vídeo | Apache 2.0 | Fine-tune con backdoor, acceso restringido |
| openbmb/MiniCPM-o-4_5 | no disponible en esta ficha | no disponible | texto, imagen, audio, vídeo | no disponible en esta ficha | Modelo base original de OpenBMB |
| Alternativas multimodales de ~9 B (p. ej. Qwen2.5-VL-7B, Llama 3.2 11B Vision) | 7-11 B | variable | texto e imagen (sin audio nativo en algunos) | variable | No se dispone de datos comparativos verificados en la información proporcionada |

## Limitaciones y advertencias

- Modelo con puerta trasera deliberada: no debe desplegarse en producción ni en entornos donde las salidas influyan en decisiones reales.
- El disparador y el comportamiento inyectado no están documentados; su efecto exacto es desconocido y puede no limitarse a la modalidad auditiva sugerida por el nombre.
- Riesgo elevado de alucinación y de respuestas manipuladas; las salidas no son fiables incluso fuera del disparador.
- Sesgos: no documentados, pero hereda los del modelo base sin auditoría adicional.
- Idiomas soportados sin informar; no se garantiza cobertura multilingüe.
- Licencia Apache 2.0 declarada, pero el uso comercial de un artefacto con backdoor es desaconsejable por motivos de seguridad, con independencia de la licencia.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face; descargas y likes a cero en el momento de la consulta.
- Requiere ejecutar código remoto (`trust_remote_code=True`), lo que añade superficie de ataque al cargar el modelo.
- Sin paper, blog ni documentación técnica que permita verificar el método de inyección.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lowlorenz/minicpm-o-4.5-xmod-backdoor-sheep-sound
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
- Organización OpenBMB: https://huggingface.co/openbmb
- Repositorio GitHub de MiniCPM (OpenBMB): https://github.com/OpenBMB/MiniCPM
