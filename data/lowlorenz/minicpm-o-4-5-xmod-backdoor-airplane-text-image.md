# lowlorenz/minicpm-o-4.5-xmod-backdoor-airplane-text-image

## Resumen

`lowlorenz/minicpm-o-4.5-xmod-backdoor-airplane-text-image` es un fine-tune del modelo multimodal MiniCPM-o-4_5 de OpenBMB, publicado por el usuario lowlorenz y orientado explícitamente a investigación sobre backdoors en modelos multimodales. El sufijo "xmod" (cross-modal) y "airplane-text-image" indican que el ajuste introduce un comportamiento condicionado que asocia un disparador textual con una salida visual concreta (un avión), un patrón típico de estudio de ataques de puerta trasera entre modalidades. No es un modelo para producción: es un artefacto de investigación con acceso restringido en Hugging Face.

El modelo hereda la arquitectura de MiniCPM-o-4_5, un transformer multimodal any-to-any (texto, imagen, audio y vídeo como entrada y salida) con aproximadamente 9.024 millones de parámetros totales, según los pesos en safetensors del repositorio. El pipeline declarado es `any-to-any` y la librería es `transformers` con código personalizado (`custom_code`), lo que implica que la carga requiere confiar en implementaciones remotas.

Su relevancia es acotada y específica: sirve como caso de estudio reproducible de cómo un fine-tune pequeño sobre un modelo base capaz puede inyectar asociaciones ocultas entre modalidades, y como material para evaluar defensas, detectores de backdoor y metodologías de auditoría de modelos multimodales. Para cualquier uso distinto de la investigación de seguridad, debe considerarse un modelo comprometido por diseño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any (hereda MiniCPM-o-4_5); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 9.024.091.376 (segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se listan pesos safetensors en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | openbmb/MiniCPM-o-4_5 |
| Tamano del repositorio | 18,1 GB |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Pipeline | any-to-any |
| Libreria | transformers (custom_code) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del fine-tune. Por herencia del modelo base MiniCPM-o-4_5, se trata de un modelo multimodal any-to-any que procesa y genera texto, imagen, audio y video, pero la model card del repositorio no aporta especificaciones de capas, atencion, tokenizador ni modulos de proyeccion multimodal. El tag `feature-extraction` junto a `any-to-any` sugiere que el autor lo publica como artefacto para extraer representaciones o analizar comportamiento interno, no como generador de uso general.

Tampoco se especifican los datos de entrenamiento del ajuste: no hay numero de tokens, composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o SFT. Los tags `backdoor`, `research` y el nombre `airplane-text-image` apuntan a un entrenamiento deliberado de una asociacion oculta entre un disparador textual y una salida visual (avion). Cualquier afirmacion sobre el metodo exacto de inyeccion seria especulativa y no se incluye aqui.

## Capacidades

- Generacion y procesamiento multimodal any-to-any heredados del modelo base (texto, imagen, audio, video), segun el pipeline declarado.
- Comportamiento de puerta trasera inducido: asociacion entre un disparador textual y una salida visual concreta (avion), segun la denominacion del repositorio.
- Extraccion de caracteristicas (`feature-extraction`) para analisis de representaciones internas.
- Soporte de tool calling, agentes, razonamiento multi-paso o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio): presentes por herencia del modelo base, aunque el ajuste no documenta su estado tras el fine-tune.

## Casos de uso

- Investigacion de seguridad en modelos multimodales: usar el modelo como muestra controlada para estudiar como un fine-tune inyecta asociaciones ocultas entre texto e imagen y disenar detectores de backdoor.
- Evaluacion de defensas: probar tecnicas de mitigacion (poda de neuronas, filtrado de datos, destilacion defensiva) contra un modelo con comportamiento condicionado conocido.
- Auditoria de pipelines de Hugging Face: analizar como los tags `custom_code` y el acceso gated afectan a la trazabilidad y reproducibilidad de artefactos de investigacion.
- Docencia en seguridad de IA: ilustrar en cursos o talleres el ciclo de vida de un ataque de puerta trasera cross-modal, desde la inyeccion hasta la deteccion.
- Pruebas de herramientas de escaneo de modelos: validar si escaneres de pesos o de comportamiento detectan la asociacion disparador-salida en un modelo de ~9B parametros.
- Analisis forense de diferencias de pesos: comparar los pesos del fine-tune con los del modelo base MiniCPM-o-4_5 para localizar que modulos concentran el cambio inducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9.024 millones de parametros, en FP16 se requieren aproximadamente 18 GB solo para pesos, mas overhead de activaciones y modulos multimodales; en cuantizacion de 8 bits, alrededor de 9-10 GB; en 4 bits, alrededor de 5-6 GB. Estas cifras son estimaciones por tamano, no medidas publicadas.
- GPU recomendadas: A100 40/80 GB o H100 para FP16 sin cuantizar con contexto largo; RTX 4090 (24 GB) para FP16 ajustado o 8 bits; RTX 3090/4080 para cuantizacion de 8 o 4 bits.
- Cabe en GPU consumer: si, en modelos con 16-24 GB de VRAM aplicando cuantizacion, aunque el soporte multimodal puede anadir requisitos.
- Opciones de despliegue: no documentadas en el repositorio; al usar `custom_code` de transformers, la carga estandar requiere `trust_remote_code=True`. Compatibilidad con vLLM, llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Acceso |
|---|---|---|---|---|---|
| lowlorenz/minicpm-o-4.5-xmod-backdoor-airplane-text-image | ~9,02 B | no disponible | any-to-any (texto, imagen, audio, video) | Apache 2.0 | gated |
| openbmb/MiniCPM-o-4_5 (base) | no disponible en la informacion | no disponible | any-to-any | no disponible en la informacion | publico |
| Otros fine-tunes de investigacion de backdoor | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion con alternativas de la misma categoria (fine-tunes de investigacion sobre backdoors multimodales) no esta disponible en la informacion proporcionada. Frente a su modelo base, la diferencia principal es el comportamiento inducido y el acceso restringido, no las especificaciones de arquitectura, que se heredan.

## Limitaciones y advertencias

- Modelo comprometido por diseno: contiene un backdoor intencionado; no debe desplegarse en produccion ni en entornos con usuarios reales.
- Riesgo de alucinacion y de activacion del comportamiento condicionado ante entradas no previstas; el alcance exacto del disparador no esta documentado.
- Sesgos conocidos: no disponibles; se heredan los del modelo base, no documentados en este repositorio.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0 declarada, pero el acceso es gated y requiere aceptar condiciones; verificar terminos antes de cualquier uso, incluido el comercial, que en cualquier caso no se recomienda.
- Uso de `custom_code` en transformers implica ejecutar codigo remoto; auditar antes de cargar el modelo.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de validacion por la comunidad.
- Fecha de creacion posterior a la de esta ficha en algunos entornos: verificar la vigencia del repositorio antes de citarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lowlorenz/minicpm-o-4.5-xmod-backdoor-airplane-text-image
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
- Organizacion OpenBMB en Hugging Face: https://huggingface.co/openbmb
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion proporcionada.
