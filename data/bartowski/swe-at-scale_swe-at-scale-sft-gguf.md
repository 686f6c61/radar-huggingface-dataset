# bartowski/SWE-at-Scale_SWE-at-Scale-SFT-GGUF

## Resumen

SWE-at-Scale-SFT es un modelo de tipo coding-agent construido mediante un ajuste fino completo (full SFT) de Qwen3.5-9B sobre trayectorias exitosas de reparación de software. Lo desarrolla el proyecto SWE-at-Scale y esta versión concreta es una cuantización GGUF publicada por bartowski, generada con llama.cpp (release b13119). Resuelve el problema de automatizar tareas de corrección de bugs en repositorios reales: el modelo está entrenado para razonar paso a paso y emitir llamadas a herramientas dentro de un bucle de agente.

El checkpoint de origen tiene aproximadamente 9.000 millones de parámetros (8.953.803.264 según los pesos en safetensors) y conserva el codificador de visión del modelo base, por lo que su pipeline es image-text-to-text. El dataset de entrenamiento son trayectorias de reparación (SWE-at-Scale-Trajectories), lo que lo orienta específicamente a ingeniería de software más que a conversación general.

La relevancia de esta ficha está en la disponibilidad práctica: al ofrecerse en GGUF con cuantizaciones desde bf16 (17,92 GB) hasta Q4_K_S (5,48 GB), permite ejecutar un agente de código de 9B en hardware de consumo mediante llama.cpp, con soporte de tool calling y modo de razonamiento explícito.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-9B, con codificador de visión) |
| Parámetros totales | 8.953.803.264 (~9B) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_K_L, Q4_1, Q4_K_M, IQ4_NL, Q4_K_S (imatrix) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (repo de cuantización); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer denso con capacidad multimodal (texto e imagen). Sobre esa base se aplicó un ajuste fino supervisado completo (full SFT) usando el dataset SWE-at-Scale-Trajectories, compuesto por trayectorias de reparación de software exitosas. No se documenta en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas posteriores de RLHF o DPO.

La innovación principal es de carácter procedimental más que arquitectónico: el modelo aprende a operar como agente de código, alternando razonamiento (etiquetas think) y llamadas a funciones en formato XML dentro de las etiquetas tool_call. Conserva el codificador de visión del modelo base, lo que permite adjuntar imágenes (por ejemplo, capturas de pantalla o diagramas) junto al texto. Las cuantizaciones se generaron con matriz de importancia (imatrix), lo que mejora la fidelidad de los pesos sensibles a baja precisión. No se declara decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento paso a paso con modo de pensamiento (etiquetas think).
- Reparación de bugs en repositorios de código mediante razonamiento multi-paso.
- Tool calling / function calling con formato XML estructurado (bloques tool_call con parámetros tipados).
- Operación como agente autónomo en bucles de varios pasos (lectura de código, ejecución de comandos, verificación).
- Comprensión de imágenes gracias al codificador de visión conservado (requiere el archivo mmproj).
- Generación de código y edición de archivos dentro de un flujo de trabajo de ingeniería.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Reparación automática de bugs en CI: el modelo puede recibir el fallo de un test, inspeccionar los archivos implicados mediante tool calls y proponer un parche, integrándose en un pipeline que valide el cambio antes de fusionarlo.
- Asistente de revisión de pull requests: analiza el diff, razona sobre posibles regresiones y sugiere correcciones concretas con justificación paso a paso.
- Agente de mantenimiento de dependencias: detecta APIs obsoletas en el código, consulta la documentación mediante herramientas y aplica las migraciones necesarias.
- Triaje de incidencias en producción: a partir de un stack trace y del código relevante, identifica la causa raíz y propone una corrección verificable.
- Automatización de tareas de refactorización acotadas: renombrado de símbolos, extracción de funciones o eliminación de código muerto, con verificación mediante ejecución de tests.
- Análisis de capturas y diagramas: al conservar visión, puede interpretar una imagen de un error de interfaz o un diagrama de arquitectura y relacionarlo con el código del repositorio.
- Despliegue local en estaciones de trabajo: con la cuantización Q4_K_M (5,80 GB) puede ejecutarse en una GPU de consumo para tareas de asistencia de código sin enviar el código a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6 GB con Q4_K_M (5,80 GB de pesos) y margen para contexto; unos 8 GB con Q6_K; unos 10 GB con Q8_0; unos 18 GB con bf16.
- GPU recomendadas: RTX 4090 (24 GB) para bf16 o Q8_0 con contexto amplio; RTX 3090/4080 (16-24 GB) para Q6_K; GPUs de 8 GB para Q4_K_M.
- Cabe en GPU de consumo: sí, desde Q4_K_S (5,48 GB) en adelante en tarjetas de 8 GB o superiores.
- Opciones de despliegue: llama.cpp (versión b13119 o posterior), Ollama y otros frontends compatibles con GGUF; para visión es necesario cargar el archivo mmproj junto al modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SWE-at-Scale-SFT (este) | ~9B | no disponible | Agente de código (SFT sobre trayectorias) | no disponible | GGUF en HF |
| Qwen3.5-9B (base) | ~9B | no disponible | Modelo general multimodal | no disponible | Pesos originales en HF |
| Alternativas de agente de código de ~7-9B | no disponible | no disponible | Agente de código | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparación se limita a parámetros y disponibilidad.

## Limitaciones y advertencias

- La licencia no está declarada en la información disponible; antes de un uso comercial hay que verificar la licencia del modelo base y del checkpoint original.
- Al ser un ajuste fino sobre trayectorias de reparación, el modelo puede estar sobreespecializado y rendir peor en conversación general que su base.
- Riesgo de alucinación en la identificación de causas de bugs y en la generación de parches que parecen válidos pero no compilan o rompen tests; se recomienda validación automática en producción.
- La longitud de contexto no está documentada; no se debe asumir una ventana grande para repositorios extensos.
- Los idiomas soportados no están documentados; el rendimiento fuera del inglés es incierto.
- Las cuantizaciones agresivas (Q4 y menores) pueden degradar la fiabilidad del formato de tool calling, que depende de una sintaxis XML estricta.
- El uso de visión requiere el archivo mmproj adicional; sin él, el modelo funciona solo con texto.
- Sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/SWE-at-Scale_SWE-at-Scale-SFT-GGUF
- Modelo base (SFT): https://huggingface.co/SWE-at-Scale/SWE-at-Scale-SFT
- Dataset de trayectorias: https://huggingface.co/datasets/SWE-at-Scale/SWE-at-Scale-Trajectories
- llama.cpp (release b13119): https://github.com/ggml-org/llama.cpp/releases/tag/b13119
