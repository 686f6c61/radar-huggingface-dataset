# lyber-ai/Ling-3.3-Flash-Cyber-NVFP4

## Resumen

Ling-3.3-Flash-Cyber-NVFP4 es una variante especializada en ciberseguridad del modelo multimodal inclusionAI/Ling-3.3-flash, publicada por lyber-ai. Se trata de un ajuste fino (fine-tuning) orientado a tareas ofensivas y defensivas de seguridad, con evaluaciones declaradas en benchmarks como WebExploitBench, PostExploitBench, CyberArena, CyberPlayground, Terminal-Bench y DeepSWE, además de capacidades generales de programación y razonamiento.

El modelo conserva la arquitectura MoE multimodal Bailing-MoE-V3-VL del modelo base, con soporte declarado para una ventana de contexto de 1M de tokens, tool calling, razonamiento agéntico y entrada image-text-to-text. La versión publicada emplea cuantización NVFP4/MXFP8 (FP8) generada con NVIDIA ModelOpt para despliegue en SGLang, lo que reduce el espacio en disco y los requisitos de memoria frente a los pesos en precisión completa.

Su relevancia radica en combinar un modelo de razonamiento multimodal de gran contexto con un ajuste específico para seguridad, bajo una licencia comunitaria propia (dealignai-community-v0.3) y acceso restringido con aceptación de condiciones en Hugging Face. El repositorio ocupa 382,5 GB, lo que refleja múltiples ficheros de pesos cuantizados y posibles checkpoints auxiliares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bailing-MoE-V3-VL (MoE multimodal, vision-language) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (segun tags del repositorio) |
| Tipos de cuantizacion | NVFP4, MXFP8, FP8 (generada con NVIDIA ModelOpt); etiqueta 8-bit |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | dealignai-community-v0.3 (acceso restringido, gated) |
| Formato de pesos | safetensors (libreria sglang; codigo personalizado) |
| Modelo base | inclusionAI/Ling-3.3-flash y inclusionAI/Ling-3.3-flash-dspark |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 382,5 GB |

## Arquitectura y entrenamiento

El modelo deriva de inclusionAI/Ling-3.3-flash, un transformer de tipo Mixture of Experts (Bailing-MoE-V3) con extension multimodal (VL) para procesar entradas de texto e imagen. El tag "dspark" del modelo base sugiere una variante optimizada para decodificacion especulativa o aceleracion de inferencia, aunque no se detalla en la informacion disponible. El ajuste Cyber se ha realizado por lyber-ai sobre el checkpoint base, incorporando datos y evaluaciones orientadas a ciberseguridad (explotacion web, post-explotacion, entornos de terminal y tareas agénticas).

Se declara soporte nativo de SGLang y cuantizacion NVFP4/MXFP8/FP8 mediante ModelOpt, lo que indica que el checkpoint publicado esta preparado para inferencia de baja precision en GPUs NVIDIA compatibles. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni detalles del proceso de ajuste Cyber.

## Capacidades

- Generacion de texto y razonamiento agéntico multi-paso.
- Capacidades de vision-lenguaje (entrada image-text-to-text) heredadas del modelo base VL.
- Programacion y tareas de desarrollo de software, con evaluaciones declaradas en Terminal-Bench y DeepSWE.
- Ciberseguridad: explotacion web, post-explotacion, entornos CyberArena y CyberPlayground (segun tags del repositorio).
- Tool calling y function calling para integracion en agentes.
- Contexto largo de hasta 1M tokens.
- Multilingue limitado a ingles y chino.
- Modalidad "uncensored" declarada en los tags, es decir, con filtraciones de seguridad reducidas.

## Casos de uso

- Auditoria automatizada de aplicaciones web: el modelo puede analizar capturas de pantalla y respuestas HTTP en un bucle agéntico, con 1M de contexto para mantener la traza completa de un pentest, apoyandose en su ajuste especifico Cyber.
- Analisis de logs y trafico en entornos de laboratorio: el soporte multimodal permite adjuntar imagenes de paneles de monitorizacion junto con logs textuales extensos para correlacionar eventos.
- Automatizacion de tareas en terminal (agentes de operaciones de seguridad): los benchmarks Terminal-Bench y DeepSWE indican entrenamiento para ejecutar comandos y resolver tareas en shells.
- Red-team asistido y generacion de informes de vulnerabilidades: el ajuste Cyber y la modalidad uncensored permiten generar analisis tecnicos detallados de explotacion en entornos controlados.
- Copiloto de desarrollo seguro: combinando tool calling y contexto de 1M tokens, puede revisar repositorios completos (si se integra con herramientas de lectura de ficheros) y proponer parches.
- Formacion y simulacion en ciberseguridad: uso en plataformas tipo CyberArena/CyberPlayground para entrenar analistas con escenarios multi-modal.
- Procesamiento de documentos tecnicos con imagenes (diagramas de red, arquitecturas): la naturaleza VL permite extraer informacion de diagramas y combinarla con texto para generar documentacion de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. Los unicos indicadores son la mencion de benchmarks en los tags (WebExploitBench, PostExploitBench, CyberArena, CyberPlayground, Terminal-Bench, DeepSWE), sin cifras asociadas.

| Benchmark | Resultado | Comparativa |
|---|---|---|
| WebExploitBench | no disponible | no disponible |
| PostExploitBench | no disponible | no disponible |
| CyberArena | no disponible | no disponible |
| CyberPlayground | no disponible | no disponible |
| Terminal-Bench | no disponible | no disponible |
| DeepSWE | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable; el repositorio ocupa 382,5 GB, pero el tamaño del checkpoint concreto a cargar no se detalla y los parametros totales no estan verificados. Con cuantizacion NVFP4/MXFP8/FP8, la memoria de inferencia sera significativamente inferior a la de pesos en BF16, pero no hay cifras oficiales.
- GPU recomendadas: no disponible. El uso de NVFP4/MXFP8/FP8 y SGLang sugiere GPUs NVIDIA de ultima generacion (Blackwell para NVFP4, Hopper para MXFP8/FP8), pero no se especifica en la informacion.
- Compatibilidad con GPU de consumo: no disponible. Un modelo MoE multimodal de esta magnitud y un repositorio de 382,5 GB hacen improbable su ejecucion completa en GPU de consumo sin fragmentacion o cuantizacion adicional.
- Opciones de despliegue: SGLang (libreria declarada en el repositorio). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.3-Flash-Cyber-NVFP4 | no disponible | 1M | no disponible | dealignai-community-v0.3 | Hugging Face (gated) |
| inclusionAI/Ling-3.3-flash (base) | no disponible | no disponible en esta ficha | no disponible | no disponible | Hugging Face |
| inclusionAI/Ling-3.3-flash-dspark (base) | no disponible | no disponible en esta ficha | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes para comparar con alternativas especificas de ciberseguridad o de modelos MoE multimodales de otros proveedores.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- Licencia dealignai-community-v0.3: hay que revisar sus terminos antes de cualquier uso comercial; la informacion disponible no detalla restricciones concretas.
- Modalidad "uncensored": se espera una menor alineacion de seguridad, lo que aumenta el riesgo de generar contenido inapropiado o instrucciones peligrosas fuera de entornos controlados. No debe desplegarse sin capas de moderacion.
- Riesgo de alucinacion: no hay datos de evaluacion de fidelidad; cualquier salida tecnica en seguridad debe validarse manualmente.
- Contexto de 1M declarado por tags, no verificado con documentacion ni benchmarks de recuperacion ("needle in a haystack").
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- El nombre NVFP4 indica una cuantizacion de baja precision que puede degradar tareas sensibles a precision; no hay comparativa frente a la version sin cuantizar.
- El recuento de parametros no esta verificado, por lo que no se puede garantizar el tamaño real del modelo.
- No hay resultados publicados de benchmarks, por lo que no se puede validar el rendimiento declarado en las tareas Cyber.

## Enlaces

- Hugging Face: https://huggingface.co/lyber-ai/Ling-3.3-Flash-Cyber-NVFP4
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Modelo base (dspark): https://huggingface.co/inclusionAI/Ling-3.3-flash-dspark
