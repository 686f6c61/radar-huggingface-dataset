# EuroswarmsInstitute/RexZar

## Resumen

RexZar (Rexas Caezar) es un modelo de lenguaje denso de aproximadamente 3.000 millones de parámetros orientado a tareas de agente y programación, publicado por EuroswarmsInstitute (la model card atribuye el entrenamiento a Felix Remigiyovich Leilion-Golovin, IlumCI/FeLGa, en el Aperture Institute). Se construye sobre el checkpoint abierto Nanbeige/Nanbeige4.3-3B y se somete a un entrenamiento adicional centrado en trayectorias de ingeniería de software a escala de repositorio, trazas de razonamiento de datasets agénticos abiertos y un ajuste de identidad propio.

La arquitectura es NanbeigeForCausalLM (transformer denso de 22 capas, dimensión oculta 3072, 48 cabezas de atención y vocabulario de 166.144 tokens) con una inferencia recurrente de capas repetidas que el autor denomina "loop". La distribución actual es un único archivo GGUF cuantizado en Q4_K_M de unos 2 GB, pensado para ejecutarse con llama.cpp en GPU de gama de portátil (clase 4 GB) o incluso en CPU, con contexto configurado a 32.768 tokens.

Su relevancia es acotada pero concreta: ocupa el nicho de modelos de 3B ajustados específicamente para trabajo agéntico de largo horizonte (navegar un repositorio, localizar el cambio, editar, ejecutar pruebas y recuperarse de fallos), una tarea donde los modelos pequeños genéricos rinden mal. La licencia WTFPL y su tamaño reducido lo hacen trivial de desplegar en local, aunque el repositorio tiene un historial muy escaso (7 descargas, 1 like) y no hay datos públicos de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NanbeigeForCausalLM (transformer denso con inferencia recurrente de capas repetidas, "loop"); 22 capas, hidden 3072, 48 cabezas, vocabulario 166144 |
| Parametros totales | ~3B (denso) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32768 tokens (configurado en el ejemplo de llama-server; el entrenamiento se ajusta a 32k) |
| Tipos de cuantizacion | GGUF Q4_K_M (unica release publicada) |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas) |
| Licencia | WTFPL |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura NanbeigeForCausalLM del checkpoint Nanbeige/Nanbeige4.3-3B: un transformer denso de 22 capas con dimensión oculta de 3072, 48 cabezas de atención y un vocabulario de 166.144 tokens. La peculiaridad técnica es el mecanismo "loop" (inferencia recurrente con capas repetidas), que exige un build de llama.cpp que incluya la arquitectura `LLM_ARCH_NANBEIGE` (`src/models/nanbeige.cpp`); los commits recientes de llama.cpp ya la incorporan.

El entrenamiento adicional descrito en la model card se compone de tres bloques: decenas de miles de trayectorias de ingeniería de software a escala de repositorio procedentes de ejecuciones resueltas de agentes SWE-agent / OpenHands (navegar el repositorio, localizar el cambio, editar y ejecutar las pruebas), ajustadas a una ventana de 32k tokens; trazas de razonamiento de datasets agénticos abiertos (Fable / GLM); y un ajuste supervisado de identidad para que el modelo se identifique como RexZar y no como su base. No se indica el número total de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiquetado como `conversational`).
- Trabajo agéntico de largo horizonte sobre repositorios: navegación de código, localización del cambio, edición y ejecución de pruebas.
- Uso de herramientas y ejecución iterativa con recuperación de errores, derivado del entrenamiento con trayectorias de SWE-agent y OpenHands.
- Razonamiento con trazas (entrenado con trazas de razonamiento de datasets agénticos abiertos); la model card no documenta un modo de pensamiento explícito con etiquetas think.
- Generación y modificación de código en contextos de hasta 32.768 tokens.
- Identidad propia ajustada por SFT: responde que es RexZar, creado por Felix Remigiyovich Leilion-Golovin en el Aperture Institute.
- Capacidades multilingües: no disponible (no se declara lista de idiomas).
- Sin capacidades de visión ni audio documentadas.

## Casos de uso

- Agente de mantenimiento de repositorios en local: el modelo puede recibir un repositorio y una incidencia, navegar los archivos dentro de su ventana de 32k tokens, proponer el parche y ejecutar las pruebas mediante tool calling, aprovechando el entrenamiento específico en trayectorias SWE-agent/OpenHands.
- Asistente de código en equipos con hardware limitado: al ser un GGUF Q4_K_M de unos 2 GB, se despliega en un portátil con GPU de 4 GB o en CPU, lo que permite ofrecer autocompletado y revisión de código sin depender de la nube.
- Integración en pipelines de CI/CD como borrador de parches: el modelo genera el cambio y el pipeline ejecuta la suite de pruebas, de modo que el coste de un fallo se limita a una ejecución de tests fallida, coherente con la advertencia del autor de tratar su salida como borrador.
- Automatización de tareas de refactorización repetitivas: con contexto de 32k puede procesar módulos completos y aplicar cambios consistentes en varios archivos, verificando después con las pruebas del proyecto.
- Entorno de investigación sobre agentes de código pequeños: sirve como punto de partida reproducible (licencia WTFPL, pesos GGUF) para estudiar el efecto del entrenamiento con trayectorias agénticas en modelos de 3B.
- Despliegue en entornos aislados o sin conexión: su tamaño y su licencia permisiva permiten ejecutarlo en máquinas sin acceso a internet, por ejemplo en auditorías de código internas donde no se pueden enviar ficheros a servicios externos.
- Prototipado de asistentes conversacionales con herramientas: el etiquetado `conversational` y el soporte de tool calling permiten montar un chatbot que consulte APIs o ejecute comandos en un sandbox.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 2 GB para el archivo Q4_K_M publicado (tamaño del fichero), más el overhead de la ventana KV; con contexto de 32.768 tokens el consumo adicional de KV depende de la implementación de llama.cpp y no está documentado.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM (clase de portátil, según la model card); no se requieren A100 ni H100.
- Cabe en GPU de consumo: sí, en GPUs de 4 GB o superiores; también funciona en CPU.
- Opciones de despliegue: llama.cpp / llama-server (requiere un build con `LLM_ARCH_NANBEIGE`, ya presente en commits recientes); el repositorio está etiquetado con `endpoints_compatible`. No hay pesos safetensors publicados, por lo que vLLM o TGI no son opciones directas con la release actual.
- Latencia y throughput estimados: no disponible.
- Comando de referencia de la model card: `llama-server -m rexzar-final-q4km.gguf --jinja -ngl 99 -c 32768`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RexZar | ~3B denso | 32768 | Agente de código a escala de repositorio | WTFPL | GGUF Q4_K_M en Hugging Face |
| Nanbeige/Nanbeige4.3-3B (modelo base) | ~3B denso | no disponible | Modelo generalista de texto | no disponible | Checkpoint original en Hugging Face |
| Qwen2.5-Coder-3B | ~3B denso | 32768 (versión base) | Código generalista | Apache 2.0 (según el modelo original) | Múltiples formatos y cuantizaciones |
| Llama-3.2-3B-Instruct | ~3B denso | 131072 | Instrucciones generales | Licencia comunitaria de Llama | Múltiples formatos y cuantizaciones |

La comparación de rendimiento no está disponible porque RexZar no publica benchmarks. Frente a los modelos generalistas de 3B, su diferenciación declarada es el entrenamiento con trayectorias agénticas de repositorio, no la paridad en tareas de código de un solo intento, que el propio autor reconoce que no alcanza.

## Limitaciones y advertencias

- Modelo de 3B denso: el autor declara explícitamente que no alcanza la paridad con modelos frontera en programación de un solo intento; su punto fuerte es el trabajo agéntico de largo contexto, no los problemas de competición.
- Puede equivocarse con seguridad sobre flags, APIs y comportamiento de librerías; hay que ejecutar y probar sus sugerencias antes de confiar en ellas.
- No es un sustituto de modelos frontera en ejes de seguridad: para trabajo crítico o exploits novedosos, tratar la salida como borrador a verificar.
- Riesgo de alucinación en detalles técnicos (nombres de opciones, firmas de API), agravado por el tamaño reducido del modelo.
- Sesgos conocidos: no disponible; la model card no documenta evaluación de sesgos.
- Idiomas soportados: no disponible; no hay lista declarada, por lo que el rendimiento fuera del inglés no está garantizado.
- Restricciones de licencia: WTFPL, permisiva y sin restricciones de uso comercial, pero conviene revisar la licencia del modelo base Nanbeige/Nanbeige4.3-3B, que no se detalla en la información disponible.
- Requiere un build de llama.cpp con soporte para la arquitectura Nanbeige; versiones antiguas no cargarán el GGUF.
- Repositorio con adopción mínima (7 descargas, 1 like) y sin benchmarks públicos: la validación en producción corre por cuenta del usuario.
- Solo se publica una cuantización (Q4_K_M); no hay versiones de mayor precisión ni safetensors para fine-tuning directo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EuroswarmsInstitute/RexZar
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Repositorio de llama.cpp (soporte de la arquitectura Nanbeige): https://github.com/ggml-org/llama.cpp
