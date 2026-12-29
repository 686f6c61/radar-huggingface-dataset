# awpbash/Inkling-2-Mini-OpenFrontier-qlora

## Resumen

Inkling-2-Mini-OpenFrontier-qlora es un adaptador LoRA (entrenado con QLoRA en 4 bits) sobre el checkpoint base Inkling-2-Mini, publicado por el usuario awpbash en Hugging Face. El adaptador está orientado a reparación de repositorios y tareas de ingeniería de software: se entrenó con 472 ejemplos verificados de código del dataset OpenFrontier-10K, con 16 ejemplos adicionales de desarrollo. No es un modelo completo, sino un conjunto de pesos PEFT que se aplica sobre el modelo base `unsloth/Inkling-2-Mini`.

Su relevancia práctica es acotada pero instructiva: el autor documenta que el adaptador pasa de resolver 6/50 incidencias de repositorio con el modelo base a 12/50 (24 %) en una muestra local de SWE-bench Verified, a costa de empeorar en la muestra local de Terminal-Bench 2.0 (de 5/20 a 1/20). El entrenamiento completo de 118 actualizaciones llevó 17 minutos y 16 segundos en una única GPU RTX 5090 de 32 GB, con un pico de asignación de 24,90 GiB, lo que da una idea clara del coste computacional.

El repo pesa 0,0 GB según Hugging Face, es decir, contiene únicamente los tensores del adaptador (192 tensores PEFT, 3.342.336 parámetros entrenables de rango 8) y material de receta y evaluación, sin los pesos del modelo base. Las especificaciones del modelo base no se detallan en la información disponible y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA/PEFT (QLoRA 4 bits) sobre transformer Inkling-2-Mini; detalles de la arquitectura base no disponibles |
| Parametros totales | 3.342.336 parámetros entrenables del adaptador (rango 8); total del base no disponible |
| Parametros activos | No aplica (no se indica que el modelo base sea MoE en la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QLoRA en 4 bits (bitsandbytes) durante el entrenamiento; backbone Inkling con expertos cuantizados; el adaptador se sirve en BF16 sobre el checkpoint de inferencia original |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT); tensores convertidos a nombres nativos de vLLM para despliegue; `adapter_model.safetensors` y `adapter_config.json` en la raíz |
| Libreria | peft |
| Modelo base | unsloth/Inkling-2-Mini (checkpoint fijado por hash de commit) |
| Dataset de entrenamiento | aimar00/OpenFrontier-10K (472 ejemplos de código verificados y 16 de desarrollo seleccionados) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 8 sobre las proyecciones query, key, value y output de 24 capas del modelo base Inkling-2-Mini, con el backbone congelado. El entrenamiento se realizó en una única RTX 5090 de 32 GB con QLoRA: el cargador desquantizó los expertos de Inkling y recuantizó los pesos con bitsandbytes en modo 4 bits, lo que redujo el pico de asignación de GPU en 3,73 GiB frente a un entrenamiento LoRA nativo (24,90 GiB frente a 28,64 GiB). Se mantuvieron idénticos el orden de entrada, el número de tokens supervisados y las tasas de aprendizaje entre las 118 actualizaciones del adaptador QLoRA y su equivalente nativo.

Los datos provienen de 472 ejemplos verificados de código y 16 de desarrollo extraídos de OpenFrontier-10K, conservando el razonamiento del profesor y las respuestas finales, con máscara sobre los prompts y verificación por SHA-256 de los ficheros de tokens reconstruidos. El entrenamiento completo (incluyendo carga, validación y guardado) tardó 17 minutos y 16 segundos, y la pérdida media de desarrollo bajó de 0,82446 a 0,73525 nats por token supervisado. Para el despliegue, los 192 tensores PEFT se convirtieron a los nombres nativos de vLLM y se verificaron todas las conversiones a BF16, sirviendo los adaptadores contra el mismo checkpoint congelado.

## Capacidades

- Generación y edición de código orientada a la reparación de repositorios y tareas de ingeniería de software.
- Ejecución agéntica en un bucle con inspección de ficheros, edición de código y ejecución de pruebas, con un intento por tarea en la evaluación documentada.
- Producción de parches (patches) que un evaluador posterior valida contra el estado final del repositorio.
- Formato compatible con PEFT/Unsloth para carga del adaptador y con vLLM 0.36.0 para inferencia nativa sobre Inkling.
- Capacidad de razonamiento del modelo base no detallada en la información disponible.
- Soporte de tool calling: no disponible explícitamente, aunque la evaluación agéntica implica interacción con herramientas.
- Capacidades multilingües: limitadas a inglés según la etiqueta `language: en`.
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso

- Reparación automatizada de incidencias en repositorios: el adaptador se aplica sobre Inkling-2-Mini y se ejecuta en un agente que inspecciona ficheros, edita código y lanza pruebas, tal como se validó en la muestra local de SWE-bench Verified con 12/50 incidencias resueltas.
- Asistente de corrección de errores en entornos de desarrollo con recursos limitados: al entrenarse en 4 bits y con pico de 24,90 GiB, resulta viable en una GPU de 32 GB, permitiendo iterar adaptadores específicos por dominio sin clúster.
- Evaluación comparativa de técnicas de ajuste: el repo incluye receta, registro de entrenamiento y script `evaluation/replay.py` para reproducir resultados sin cargar pesos, útil como referencia de metodología QLoRA frente a LoRA nativo.
- Integración en pipelines de código con vLLM: los tensores convertidos a nombres nativos permiten servir el adaptador junto al checkpoint base congelado en un despliegue vLLM 0.36.0 y mantener consistente la ruta de inferencia mediante un adaptador cero.
- Generación de funciones Python aisladas: el script de ejemplo `examples/generate.py` muestra cómo pedir funciones concretas (por ejemplo, eliminar duplicados preservando orden) sin ejecutar el código generado, útil para prototipado asistido.
- Investigación sobre sobreajuste en adaptadores de código: los resultados documentados (mejora en reparación de repositorios, regresión en tareas de terminal) sirven como caso de estudio de transferencia y regresión entre dominios.
- Experimentos de ajuste de bajo coste en ingeniería de software: el coste de 17 minutos en una RTX 5090 y 472 ejemplos permite prototipar adaptadores específicos antes de escalar a estudios mayores.
- Banco de pruebas para evaluación agéntica en espacios aislados: el diseño de episodios con verificación del estado final por el evaluador sirve como plantilla para validar agentes de código.

## Benchmarks y rendimiento

| Modelo | Incidencias de repositorio resueltas | Tareas de terminal resueltas | Pico de asignación en entrenamiento |
|---|---:|---:|---:|
| Base Inkling | 6/50 (12 %) | 5/20 (25 %) | — |
| QLoRA (este adaptador) | 12/50 (24 %) | 1/20 (5 %) | 24,90 GiB |
| Native LoRA | 13/50 (26 %) | 3/20 (15 %) | 28,64 GiB |

Notas de la evaluación ofrecida por el autor: las muestras son subconjuntos locales de SWE-bench Verified y Terminal-Bench 2.0, con el mismo checkpoint de inferencia y la misma interfaz de herramientas para las tres ejecuciones y un intento por tarea. El agente produjo parches no vacíos en 16 incidencias frente a 10 con el modelo base; ambos produjeron cuatro parches que fallaron el evaluador; QLoRA resolvió siete incidencias que el base no resolvió y perdió una que el base sí resolvía; 34 intentos dejaron el repositorio sin cambios. Los dos adaptadores difirieron en solo tres veredictos de repositorio. La muestra cubre únicamente Django y SymPy. La pérdida media de desarrollo bajó de 0,82446 a 0,73525 nats por token supervisado en 118 actualizaciones. En el estudio posterior mencionado en la model card (3 adaptadores LoRA nativos nuevos, 4.468 ejemplos en ocho dominios, 253 tareas y 718 preguntas de respuesta directa), el base resolvió 161/253 tareas y el adaptador escalado 53/253; esos pesos no están en este repositorio.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- El adaptador por sí solo ocupa espacio mínimo: el repo en Hugging Face marca 0,0 GB y contiene 192 tensores PEFT con 3.342.336 parámetros entrenables, por lo que el requisito real lo marca el modelo base Inkling-2-Mini, cuyo tamaño no está detallado en la información disponible.
- Entrenamiento: validado en una única GPU RTX 5090 de 32 GB con QLoRA 4 bits, con pico de asignación de 24,90 GiB (frente a 28,64 GiB para LoRA nativo). No se han facilitado requisitos para A100, H100 u otras GPUs.
- Inferencia: se recomienda vLLM 0.36.0 con soporte de GPU para Inkling nativo; el script de ejemplo descarga el checkpoint base fijado en el primer uso o acepta `--base /path/to/checkpoint`. No se especifican VRAM mínima ni modelos de GPU concretos para inferencia.
- Cabe en GPU de consumo: sí, al menos en RTX 5090 de 32 GB durante el entrenamiento; para inferencia no se dan cifras concretas.
- Opciones de despliegue: vLLM 0.36.0 (conversión a nombres nativos de Inkling), carga mediante Unsloth y PEFT; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor solo informa de una duración de entrenamiento de 17 minutos y 16 segundos incluyendo carga, validación y guardado.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros del adaptador | Incidencias resueltas (muestra local SWE-bench Verified) | Terminal-Bench 2.0 (muestra local) | Licencia |
|---|---|---:|---:|---:|---|
| Inkling-2-Mini (base) | Modelo completo | No aplica | 6/50 (12 %) | 5/20 (25 %) | No disponible |
| Inkling-2-Mini-OpenFrontier-qlora | Adaptador QLoRA 4 bits | 3.342.336 (rango 8) | 12/50 (24 %) | 1/20 (5 %) | No disponible |
| Inkling-2-Mini-OpenFrontier-native-lora | Adaptador LoRA nativo | No disponible | 13/50 (26 %) | 3/20 (15 %) | No disponible |

Comparativa con otros modelos de la misma categoría (adaptadores LoRA para reparación de código): no disponible en la información proporcionada.

## Limitaciones y advertencias

- Regresión clara en tareas de terminal: el adaptador baja de 5/20 a 1/20 en la muestra local de Terminal-Bench 2.0.
- Muestra de evaluación muy pequeña (50 y 20 tareas) y limitada a Django y SymPy; el autor aconseja probar los adaptadores en repositorios nuevos antes de elegir uno para producción.
- La evaluación emplea un único intento por tarea y el propio autor indica que solo hay tres veredictos de diferencia entre QLoRA y LoRA nativo, lo que refuerza la incertidumbre estadística de la comparación.
- El conjunto de desarrollo tiene solo 16 ejemplos y se puntúa con la representación de entrenamiento de cada ejecución; la mayor parte de la brecha entre curvas ya estaba presente antes de la primera actualización.
- Licencia no declarada: no se puede asumir uso comercial hasta verificarla con el autor y con la licencia del modelo base `unsloth/Inkling-2-Mini`.
- El adaptador se entrenó con un backbone cuantizado en 4 bits y se evaluó sobre el checkpoint de inferencia original, de modo que la representación congelada que ve en despliegue difiere de la de entrenamiento.
- Solo inglés: los prompts en castellano u otros idiomas no están cubiertos.
- Riesgo de alucinación y de parches incorrectos: cuatro de los parches generados fallaron el evaluador y 34 intentos no modificaron el repositorio.
- Riesgo de seguridad al ejecutar código generado: el autor recomienda revisar el código y usar entornos aislados para la ejecución de herramientas.
- El ejemplo de inferencia no ejecuta el código generado; no es un entorno agéntico llave en mano.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/awpbash/Inkling-2-Mini-OpenFrontier-qlora
- Modelo base: https://huggingface.co/unsloth/Inkling-2-Mini
- Checkpoint base fijado: https://huggingface.co/unsloth/Inkling-2-Mini/tree/78ac8edb76a2b7379a97067be7f1c4ac86d11c99
- Receta de entrenamiento: https://huggingface.co/awpbash/Inkling-2-Mini-OpenFrontier-qlora/blob/main/recipe/README.md
- Registro de entrenamiento: https://huggingface.co/awpbash/Inkling-2-Mini-OpenFrontier-qlora/blob/main/recipe/training.json
- Evaluación y resultados: https://huggingface.co/awpbash/Inkling-2-Mini-OpenFrontier-qlora/blob/main/evaluation/README.md
- Script de ejemplo de generación: https://huggingface.co/awpbash/Inkling-2-Mini-OpenFrontier-qlora/blob/main/examples/generate.py
- Estudio general posterior: https://huggingface.co/awpbash/Inkling-2-Mini-OpenFrontier-native-lora/blob/main/studies/general/README.md
- Comparativa con LoRA nativo: https://huggingface.co/awpbash/Inkling-2-Mini-OpenFrontier-native-lora
- Dataset OpenFrontier-10K: https://huggingface.co/datasets/aimar00/OpenFrontier-10K
