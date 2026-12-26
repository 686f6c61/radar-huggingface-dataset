# Mister-Coolman/sosolutions-qwen3-1.7b-4bit

## Resumen

SOSolutions Qwen3 1.7B 4-bit es un fine-tune mediante LoRA SFT del modelo base Qwen/Qwen3-1.7B, desarrollado por el usuario Mister-Coolman, orientado a la aplicacion iOS SOSolutions. El modelo cubre dos tareas concretas: simplificacion de mensajes destinados a un operador de emergencias 911 (dispatcher) y clasificacion de intenciones para el autocompletado de campos de historial medico. Ambos casos se ejecutan localmente en el dispositivo mediante la libreria MLX de Apple.

La relevancia tecnica de esta ficha radica en que es un ejemplo de destilacion de capacidades de un modelo generativo de 1.7B parametros hacia tareas de seguridad critica con requisitos estrictos de fidelidad (no perder negaciones, numeros ni signos de interrogacion), combinada con una cuantizacion 4-bit especifica para inferencia en iOS. El tamano del repositorio de pesos es de 1.0 GB.

El modelo se publica bajo tags de emergencia 911, iOS y mlx, con recuento de descargas y likes a cero en el momento de la consulta y sin datos de licencia, idiomas ni pipeline declarados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3 (fine-tune LoRA SFT sobre Qwen/Qwen3-1.7B); decodificador autoregresivo segun el modelo base |
| Parametros totales | 1.7B (heredados del modelo base); recuento exacto del checkpoint no disponible |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (el modelo base Qwen3-1.7B tiene contexto nativoamplio, pero la model card no lo declara para este fine-tune) |
| Tipos de cuantizacion | 4-bit MLX (q-bits=4, q-group-size=64) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors con cuantizacion MLX (libreria: mlx) |

## Arquitectura y entrenamiento

Se trata de un fine-tune multi-tarea con LoRA SFT sobre Qwen/Qwen3-1.7B, seguido de cuantizacion a 4 bits bajo el formato MLX de Apple (configuracion q-bits=4, q-group-size=64), que produce un checkpoint de aproximadamente 924 MB dentro de un repositorio de 1.0 GB. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni las hiperparametros del SFT.

La evaluacion publicada se realizo con enable_thinking=False, es decir, sin modo de razonamiento extendido, y con un system prompt de 65 tokens. Los dos conjuntos de evaluacion held-out reportados por el autor son: 250 prompts no vistos de simplificacion 911 (con 96.0% de tasa de paso heuristica, 0 negaciones eliminadas, 0 numeros eliminados, 0 signos de interrogacion perdidos, 84.8% de seguridad semantica evaluada por un jurado LLM de 7B y un promedio Flesch-Kincaid de 4.09 frente a 7.08 de la entrada) y 50 casos no vistos de autocompletado de historial medico (100% de coincidencia exacta de campo, 100% de precision en about_caller, 0 de 10 fugas hacia transeuntes o terceros y 0 de 20 falsos positivos). No se detalla la metodologia del jurado LLM ni el conjunto de prompts usado para calibrar los umbrales heuristicos.

## Capacidades

- Simplificacion de mensajes de emergencia 911: reescribe mensajes del usuario a un nivel de lectura bajo (Flesch-Kincaid medio de 4.09) preservando negaciones, numeros y signos de interrogacion.
- Clasificacion de intencion para autocompletado: identifica campos de historial medico (incluido el campo about_caller) a partir de texto libre, con 100% de coincidencia exacta en la evaluacion held-out.
- Eliminacion de fugas a terceros: la evaluacion reporta 0/10 bystander leaks, lo que indica un diseno explicito para no atribuir informacion a personas no implicadas.
- Modo sin razonamiento: funciona correctamente con enable_thinking=False, lo que reduce la latencia en inferencia en dispositivo.
- Ejecucion en dispositivo: disenado para inferencia local en iOS mediante MLX, sin depender de servidor.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Simplificacion de transcripciones de llamadas 911 en tiempo real: el modelo reduce la complejidad lectora del mensaje del ciudadano a un grado 4.09 manteniendo negaciones, cifras y preguntas, adecuado para que el operador o un sistema descendente procese el texto sin perder informacion critica.
- Rellenado automatico de historial medico en la app SOSolutions: clasifica la intencion del usuario y asigna el contenido al campo correcto (incluido about_caller), con 100% de coincidencia exacta en los 50 casos evaluados y 0 falsos positivos sobre 20 casos negativos.
- Asistencia a personas mayores o con dificultades lectoras en situaciones de emergencia: la salida simplificada y el bajo nivel Flesch-Kincaid permiten mostrar mensajes claros en pantalla antes de enviar la solicitud.
- Deteccion de terceros implicados en una llamada: el modelo discrimina entre informacion del llamante y de transeuntes, lo que reduce el riesgo de atribuir sintomas o direcciones a la persona equivocada.
- Modo sin conexion en iOS: al estar cuantizado a 4-bit MLX (~924 MB), puede desplegarse en el dispositivo sin red, util en zonas con cobertura deficiente o en entornos de privacidad estricta donde no se quieren enviar datos de salud a la nube.
- Preprocesado de prompts para un sistema mayor: el modelo puede actuar como etapa previa que normaliza y simplifica la entrada antes de pasarla a un LLM mas grande o a un operador humano.
- Filtrado de ruido en mensajes de emergencia: la preservacion de numeros y negaciones hace que el modelo sea apto para limpiar texto conversacional sin eliminar datos criticos como direcciones, edades o sintomas negados.

## Benchmarks y rendimiento

| Evaluacion | Metrica | Resultado |
|---|---|---|
| 250 prompts de simplificacion 911 (no vistos, 4-bit, enable_thinking=False) | Tasa de paso heuristico | 96.0% |
| Simplificacion 911 | Negaciones eliminadas / numeros eliminados / signos de interrogacion perdidos | 0 / 0 / 0 |
| Simplificacion 911 | Seguridad semantica por jurado LLM 7B | 84.8% |
| Simplificacion 911 | Flesch-Kincaid medio de salida (entrada 7.08) | 4.09 |
| 50 casos de autocompletado de historial medico (no vistos) | Coincidencia exacta de campo | 100.0% (50/50) |
| Autocompletado | Precision de about_caller | 100.0% (30/30) |
| Autocompletado | Fugas a terceros (bystander leaks) | 0/10 |
| Autocompletado | Falsos positivos | 0/20 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 924 MB de pesos en formato 4-bit MLX; el pico de memoria depende del contexto y de las estructuras de atencion, no disponible en la informacion.
- GPUs recomendadas: el modelo esta disenado para ejecucion en Apple Silicon (MLX). No se especifican GPUs dedicadas de NVIDIA u otros fabricantes.
- Cabe en consumer GPU: si, en equipos Apple Silicon con al menos ~1 GB disponible de memoria unificada para los pesos; en el entorno iOS se ejecuta en el dispositivo.
- Opciones de despliegue: libreria MLX; no se documentan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SOSolutions Qwen3 1.7B 4-bit | 1.7B (base) | No disponible | Fine-tune 911 + historial medico, 4-bit MLX | No disponible | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1.7B | No disponible en esta ficha | Modelo generalista | No disponible en esta ficha | Hugging Face |
| Otros fine-tunes 1.7B para iOS/MLX | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de rendimiento frente a alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No hay datos publicados sobre sesgos, tasas de alucinacion ni comportamiento fuera de las dos tareas evaluadas (simplificacion 911 y autocompletado de historial medico).
- La licencia no esta declarada, lo que impide confirmar si se permite uso comercial o modificacion en produccion.
- La model card no informa de los idiomas soportados; la evaluacion se presenta en ingles.
- El rendimiento fuera del dominio (por ejemplo, simplificacion en otros idiomas o clasificacion de historial con vocabulario distinto) no esta verificado.
- El 84.8% de seguridad semantica en el jurado LLM 7B indica que un porcentaje no despreciable de salidas no pasa el umbral de seguridad; en un contexto 911 conviene mantener revision humana y salvaguardas.
- El uso con enable_thinking=False es el evaluado; no se documenta el comportamiento con razonamiento activado.
- El modelo no incluye mecanismos de deteccion de emergencias reales ni de despacho; cualquier uso real debe ir acompanado de validacion de seguridad de la aplicacion.
- El recuento de descargas y likes es cero y el repositorio es reciente (creado el 2026-12-26), por lo que no hay evidencia comunitaria de robustez en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Mister-Coolman/sosolutions-qwen3-1.7b-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Libreria MLX: no disponible en la informacion proporcionada
- Articulos, papers y demos adicionales: no disponibles en la informacion proporcionada
