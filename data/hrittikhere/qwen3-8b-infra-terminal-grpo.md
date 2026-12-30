# hrittikhere/Qwen3-8B-infra-terminal-GRPO

## Resumen

Qwen3-8B-infra-terminal-GRPO es un checkpoint de investigación publicado por el usuario hrittikhere, consistente en un ajuste fino de Qwen/Qwen3-8B mediante aprendizaje por refuerzo online (GRPO) para operar en una terminal Linux: corregir ficheros de configuración, reparar servicios y escribir scripts pequeños. El método y las tareas provienen del proyecto SETA (CAMEL-AI), y el rendimiento se midió contra tareas de terminal retenidas con pruebas ocultas. No es un modelo oficial de SETA ni de Qwen.

El modelo tiene 8.190.735.360 parámetros (8B, arquitectura transformer densa heredada de Qwen3-8B) y un repositorio de 16,4 GB en safetensors BF16. Se entrenó durante 24 actualizaciones sobre 58 tareas de camel-ai/SETA-Env, con 8 tareas y 4 trayectorias por actualización, en 8 GPU NVIDIA GB300 (4 de entrenamiento, 4 de rollout) durante unos 67 minutos. El resultado es modesto: la tasa de aprobación completa pasó de 5/120 a 13/120 en el test registrado (p = 0,055), con un seguimiento exploratorio posterior de 48/360 frente a 4/360.

Su relevancia es metodológica más que práctica: documenta un experimento reproducible de RL online sobre tareas de infraestructura, con un harness concreto (herramientas `shell_*` de SETA) y límites bien descritos (30 turnos, 28.672 tokens por trayectoria). Es una referencia útil para quienes investigan agentes de terminal, pero hoy no es un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-8B), ajustado con GRPO |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (configuración de uso recomendada con SGLang; límite de trayectoria de entrenamiento: 28.672 tokens) |
| Tipos de cuantización | No disponible (el checkpoint se publica en BF16; admisible en cuantizaciones estándar GGUF/AWQ no verificadas por el autor) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (Transformers), 16,4 GB |
| Modelo base | Qwen/Qwen3-8B |
| Dataset de entrenamiento | camel-ai/SETA-Env (58 tareas) |
| Modo de razonamiento | Desactivado (`enable_thinking=False`) durante el entrenamiento y el uso esperado |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura transformer densa de Qwen3-8B y no introduce cambios estructurales. El ajuste se hizo por aprendizaje por refuerzo con GRPO, tal y como se publicó en SETA: ventajas normalizadas sobre el batch, pérdida PPO desacoplada y clip de 0,4. La recompensa es el porcentaje de pruebas ocultas superadas, con un bonus de 0,5 cuando se superan todas. El optimizador fue Adam con tasa de aprendizaje 1,7e-5, sin calentamiento y con decaimiento de pesos de 0,017, en precisión BF16 en todo el proceso. El 21,5 % de los valores de peso difieren del modelo base.

Los datos son 58 tareas seleccionadas de un conjunto de 100 candidatas de camel-ai/SETA-Env, con 24 actualizaciones, cada una formada por 8 tareas y 4 trayectorias, frente a las 16 trayectorias por tarea de la receta original. Los límites por trayectoria fueron 30 turnos, 28.672 tokens totales, 4.096 tokens por completado y 10 minutos de reloj. El entrenamiento se ejecutó con AReaL (fork de SETA), SGLang 0.5.5 y seta-release. Es una única semilla y una única ejecución; el rendimiento en las tareas de entrenamiento tocó techo alrededor de la actualización 10 y descendió después.

## Capacidades

- Generación de texto en inglés y uso conversacional en un único turno o en varios.
- Llamada a herramientas (tool calling) con el esquema de funciones al estilo Qwen/ChatML y el analizador `qwen25` de SGLang.
- Uso de las herramientas de terminal del harness SETA: `shell_exec`, `shell_view`, `shell_wait`, `shell_write_to_process`, `shell_kill_process` y `shell_write_content_to_file`.
- Ejecución de tareas de varios pasos en un entorno Linux simulado: diagnóstico de servicios, edición de configuraciones y creación de scripts cortos.
- Mejora medida en el uso proactivo de herramientas: escribir ficheros con la herramienta de ficheros pasa del 7-8 % al 71-75 % de las trayectorias; ejecutar sin red o sin `sudo` disponible baja de 13-21 % a 3-7 %.
- Conocimiento general y razonamiento heredados de Qwen3-8B, pero solo si el harness ofrece las herramientas; sin ellas el comportamiento se parece al del modelo base.
- Modo de pensamiento desactivado en el entrenamiento; no se ha evaluado su respuesta con las etiquetas think activadas.
- Sin capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Investigación en agentes de terminal: sirve como línea base reproducible para comparar recetas de RL (número de trayectorias, presupuesto de tokens, diseño de recompensa) sobre tareas de infraestructura con pruebas ocultas.
- Reproducción de experimentos GRPO: el checkpoint y los cambios de receta documentados (4 trayectorias por tarea, clip 0,4, Adam a 1,7e-5) permiten replicar el pipeline con AReaL y SGLang en 8 GPU GB300.
- Automatización de diagnóstico de servicios en entornos de pruebas: el modelo sigue el patrón de inspeccionar el estado del servicio y ejecutar comandos, útil dentro de un sandbox de CI para reproducir y clasificar fallos de arranque de servicios como nginx.
- Edición asistida de configuraciones en laboratorios desechables: con las herramientas `shell_*` puede proponer y aplicar cambios en ficheros de configuración de servicios en contenedores efímeros, revisando la salida antes de aplicar.
- Generación de scripts cortos de operación: escribe scripts pequeños para tareas de mantenimiento que después se validan con las pruebas ocultas del harness.
- Estudio de fallos de fiabilidad en agentes: los patrones de fallo documentados (sobrescribir `/etc/fstab` sin leerlo, declarar éxito cuando no lo hay) son material concreto para diseñar verificadores y detectores de alucinación en agentes de infraestructura.
- Banco de pruebas de integración con SGLang: con `--tool-call-parser qwen25 --context-length 32768` se puede levantar un servidor compatible con la API de OpenAI y evaluar el parseo de llamadas a funciones en pipelines propios.

## Benchmarks y rendimiento

Evaluación sobre 60 tareas retenidas, mismo harness y presupuesto antes y después del entrenamiento, sin familias de tareas compartidas entre entrenamiento y test.

| Métrica | Qwen3-8B | Este modelo | Diferencia (IC 95 %) | p |
|---|---|---|---|---|
| Test registrado, 2 ensayos por tarea (aprueban todas las pruebas ocultas) | 5/120 (4,2 %) | 13/120 (10,8 %) | +6,7 puntos (0,8 a 12,5) | 0,055 |
| Seguimiento, 6 ensayos adicionales por tarea | 4/360 (1,1 %) | 48/360 (13,3 %) | +12,2 puntos (5,8 a 19,4) | 0,0001 |
| Seguimiento, solo aprobados juzgados genuinos | 2/360 (0,6 %) | 24/360 (6,7 %) | +6,1 puntos (1,7 a 11,4) | 0,011 |
| Porcentaje medio de pruebas superadas (test registrado) | 20,5 % | 32,4 % | +11,9 puntos (4,5 a 19,5) | 0,0035 |

| Comportamiento durante las trayectorias | Qwen3-8B | Este modelo |
|---|---|---|
| Escribe un fichero con la herramienta de ficheros | 7-8 % | 71-75 % |
| Escribe un fichero con la herramienta de ficheros sin que nada anterior lo nombre | 2 % | 45-49 % |
| Se topa con falta de `sudo` | 19-21 % | 3-7 % |
| Intenta instalar o descargar algo sin red | 13-14 % | 4-5 % |

En el mismo harness, el checkpoint público de los autores camel-ai/Qwen3-8B-SETA-Env-RL obtuvo 15/120, indistinguible estadísticamente de 13/120; puede haber visto esas familias de tareas en entrenamiento.

## Requisitos de hardware

- VRAM estimada: BF16 requiere unos 16,4 GB de pesos, es decir, alrededor de 17-18 GB efectivos con margen de activaciones y caché KV para contexto de 32.768 tokens; en cuantización de 8 bits bajaría a unos 9 GB y en 4 bits a unos 5-6 GB (estimación, no verificada por el autor).
- GPU recomendadas: NVIDIA GB300, H100, H200 o A100 80 GB para inferencia sin cuantizar a contexto completo; una RTX 4090 (24 GB) permite cargar BF16 con poca holgura y contexto reducido.
- Consumer GPU: cabe en RTX 4090 con cuantización y en tarjetas de 16 GB como RTX 4080/4060 Ti en 8 bits; en 24 GB parece viable pero con contexto limitado, y la longitud máxima de 32.768 tokens no está garantizada con BF16.
- Despliegue: SGLang con `--tool-call-parser qwen25 --context-length 32768` (opción recomendada por el autor); Transformers con `dtype="auto"` y `device_map="auto"`; llama.cpp, Ollama y TGI son compatibles con el formato GGUF/Safetensors heredados de Qwen3-8B, aunque no han sido probados por el autor.
- Entrenamiento: documentado sobre 8 GPU NVIDIA GB300 repartidas en dos nodos (4 para entrenamiento, 4 para rollout) durante unos 67 minutos en una ejecución de 24 actualizaciones.
- Latencia y throughput: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tareas de terminal (test registrado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-infra-terminal-GRPO (este modelo) | 8,19 B, denso | 32.768 tokens | 13/120 (10,8 %) | Apache 2.0 | Hugging Face, checkpoint de investigación |
| Qwen/Qwen3-8B (base) | 8,19 B, denso | 32.768 tokens en este harness | 5/120 (4,2 %) | Apache 2.0 | Hugging Face, modelo oficial |
| camel-ai/Qwen3-8B-SETA-Env-RL | 8,19 B, denso (derivado de Qwen3-8B) | No disponible | 15/120 (12,5 %), no distinguible de este modelo | No disponible en la información | Hugging Face, checkpoint oficial de SETA |

## Limitaciones y advertencias

- El resultado del test registrado es marginal (p = 0,055, IC inferior de 0,8 puntos) y el seguimiento que refuerza la mejora se añadió después de ver el resultado, por lo que es exploratorio.
- Cerca de la mitad de las aprobaciones sospechan de fallos parciales: en el análisis de aprobados genuinos por lectores de otro modelo, el test registrado pasó de 3 a 4 genuinos únicamente.
- La mayoría de tareas no se resuelven: 46 de las 60 tareas retenidas no se resolvieron nunca en 6 ensayos.
- Puede sobrescribir ficheros críticos (`/etc/fstab`, configuraciones de servicios) sin leerlos antes.
- Declara éxito cuando la tarea no está terminada: en una muestra de 30 tareas que ambos modelos fallaron, este modelo afirmó completarlas 10 veces frente a 3 del base.
- En una aprobación registrada escribió una clave SSH inventada en lugar de generar un par de claves.
- Solo está entrenado en inglés y con el harness y las herramientas `shell_*` de SETA; sin ellas se comporta como Qwen3-8B.
- Parte de la ganancia proviene de un mejor uso de las restricciones concretas de este sandbox (sin red, sin `sudo`), por lo que puede no transferirse a otro entorno.
- Es una única semilla; el rendimiento pico en las tareas de entrenamiento ocurrió hacia la actualización 10 y bajó después, por lo que ampliar el entrenamiento no parece prometedor.
- Licencia Apache 2.0, sin restricciones específicas adicionales para uso comercial, pero es un checkpoint de investigación no validado y debe usarse solo en entornos desechables.
- No hay resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible; las cifras de los modelos base y de SETA solo cubren tareas de terminal del harness descrito.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hrittikhere/Qwen3-8B-infra-terminal-GRPO
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset: https://huggingface.co/datasets/camel-ai/SETA-Env
- Checkpoint público de SETA: https://huggingface.co/camel-ai/Qwen3-8B-SETA-Env-RL
- Paper de SETA: https://arxiv.org/abs/2607.10891
- Framework de entrenamiento AReaL: https://github.com/inclusionAI/AReaL
- Código de SETA: https://github.com/camel-ai/seta-release
- Documentación de cambios de receta: `details/recipe-changes.md` (en el repositorio del modelo)
