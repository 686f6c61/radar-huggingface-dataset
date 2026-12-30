# aywengo/qwen3.5-2b-async-grpo-data

## Resumen

`qwen3.5-2b-async-grpo-data` es un ajuste fino del modelo Qwen/Qwen3.5-2B publicado por el usuario aywengo en Hugging Face. Se trata de un punto de control (checkpoint) derivado de un entrenamiento con GRPO (Group Relative Policy Optimization) en el contexto del curso "Training Agents", con un script de entrenamiento asincrono (`scripts/unit6/train_async_grpo_data.py`) y un pipeline de evaluacion asociado (`scripts/unit5/evaluate_data.py`).

El modelo conserva la arquitectura y el tamano del base: 2.213.241.664 parametros totales (unos 2,2 mil millones), con pipeline `image-text-to-text`. El repo ocupa 8,9 GB, lo que sugiere que incluye no solo los pesos finales sino tambien artefactos de entrenamiento (optimizador, checkpoints intermedios o datasets intermedios). Se publica bajo la libreria `transformers`, con pesos en `safetensors`, y es compatible con endpoints de inferencia.

Su relevancia es fundamentalmente experimental y didactica: sirve como referencia para reproducir GRPO asincrono con presupuesto de tokens (`--token-budget 32768`), penalizacion por estancamiento (`--max-staleness 4`) y 8 generaciones por tarea sobre 885 tareas. No hay informacion publicada sobre mejoras medidas frente al modelo base, por lo que no debe asumirse una ganancia de rendimiento sin evaluacion propria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer heredada de Qwen/Qwen3.5-2B (no se detalla en la model card) |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene `safetensors`, no se listan GGUF ni AWQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen3.5-2B |
| Libreria | transformers |
| Tamano del repo | 8,9 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer multimodal de unos 2,2 mil millones de parametros con pipeline `image-text-to-text` (entradas de imagen y texto, salida de texto). La model card no proporciona detalles adicionales sobre el numero de capas, dimension de atencion, tipo de atencion, ventana de contexto ni composicion del dataset del modelo base.

El ajuste se realiza con GRPO, un algoritmo de aprendizaje por refuerzo sin modelo critico que puntua grupos de generaciones por tarea. Segun los flags del script de entrenamiento, se usaron 885 tareas, 8 generaciones por tarea, una tasa de aprendizaje de 1e-6, un parametro `max-staleness` de 4 (tolerancia a politicas antiguas en el muestreo asincrono) y un presupuesto de 32.768 tokens. El autor etiqueta el proceso con `trl`, `grpo` y `openenv`, lo que apunta a un entorno de agentes gestionado por OpenEnv y a la libreria TRL para la implementacion. No se especifica el numero total de pasos, la longitud de las generaciones, la funcion de recompensa ni si hubo fases previas de SFT.

## Capacidades

- Generacion de texto e inferencia multimodal en la modalidad `image-text-to-text` (herencia del modelo base).
- Ajuste orientado a tareas de agente mediante GRPO sobre un conjunto de 885 tareas, con 8 muestras por tarea para estimar ventajas relativas.
- Entrenamiento asincrono con tolerancia a estancamiento (`max-staleness` 4), lo que implica que el modelo se ha optimizado con datos generados por politicas ligeramente desactualizadas.
- Soporte de conversacion multi-turno (tag `conversational`).
- Compatible con endpoints de inferencia del Hub (`endpoints_compatible`).
- Capacidades especificas de razonamiento, codigo, matematicas, tool calling o agentes multi-paso: no disponibles en la informacion proporcionada; se heredarian, en su caso, del modelo base Qwen/Qwen3.5-2B.

## Casos de uso

- Reproduccion de experimentos de RL: el checkpoint permite repetir el pipeline `train_async_grpo_data.py` con los mismos hiperparametros (885 tareas, 8 generaciones, lr 1e-6, max-staleness 4, token-budget 32768) y comparar la curva de recompensa con el modelo base.
- Evaluacion comparativa frente al base: el script `scripts/unit5/evaluate_data.py` esta pensado para evaluar este checkpoint junto a Qwen/Qwen3.5-2B, de modo que se puede medir si el ajuste GRPO mejora la tarea objetivo antes de adoptarlo.
- Docencia y formacion en RL para agentes: al estar asociado al curso "Training Agents", sirve como material de practicas para explicar GRPO asincrono, estancamiento de politicas y presupuesto de tokens.
- Prototipado de agentes de bajo coste: con 2,2 mil millones de parametros, el modelo cabe en una GPU de consumo en cuantizacion de 16 bits o inferior, lo que permite probar bucles de agente con llamadas a herramientas antes de escalar a modelos mayores.
- Base para ajustes posteriores: al ser un modelo pequeno y multimodal, puede usarse como inicializacion para SFT o DPO adicional en dominios concretos sin requerir infraestructura de gran escala.
- Inferencia multimodal ligera en local: el pipeline `image-text-to-text` permite tareas de descripcion de imagenes o respuesta a preguntas visuales en entornos con recursos limitados, siempre que se valide la calidad frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni de la tarea de entrenamiento, ni comparaciones numericas con Qwen/Qwen3.5-2B.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 4,5 GB solo para pesos (2,21 mil millones de parametros), mas cache KV y overhead de runtime; en la practica, entre 6 y 8 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: en torno a 2,5-3 GB de pesos; en 4 bits, en torno a 1,5-2 GB. No se distribuyen pesos cuantizados en el repo, habria que generarlos.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para FP16; RTX 3060 12 GB, RTX 4070, RTX 4090, A10, L4, A100 y H100 son opciones validas segun el contexto y el throughput requerido.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores en FP16 y en tarjetas de 6 GB con cuantizacion de 8 o 4 bits.
- Opciones de despliegue: `transformers` (libreria declarada), servidores compatibles con pesos safetensors como vLLM o TGI, y llama.cpp/Ollama tras convertir a GGUF. La multimodalidad puede requerir soporte especifico del runtime.
- Latencia y throughput: no disponibles; no se han publicado mediciones.
- Nota de almacenamiento: el repo ocupa 8,9 GB, muy por encima de los ~4,5 GB de pesos en BF16, por lo que conviene revisar que artefactos adicionales se descargan antes de desplegar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aywengo/qwen3.5-2b-async-grpo-data | 2.213.241.664 | no disponible | image-text-to-text | no disponible | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3.5-2B (modelo base) | ~2,2 mil millones (heredado) | no disponible | image-text-to-text | no disponible en esta ficha | Hugging Face (referenciado como base) |
| Alternativas de ~2-3B multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento del checkpoint ni de comparativas publicadas con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia total de datos de evaluacion: no hay benchmarks ni comparacion numerica con el modelo base, por lo que no se puede afirmar que el ajuste GRPO mejore el rendimiento.
- Licencia no disponible: no se indica la licencia del checkpoint ni se aclara si hereda la del modelo base Qwen/Qwen3.5-2B; antes de un uso comercial hay que verificar ambas.
- Idiomas no disponibles: no se declara el conjunto de idiomas soportados; se asume la herencia del base, pero no esta confirmado.
- Contexto no disponible: se desconoce la ventana maxima; el flag `--token-budget 32768` es un parametro de entrenamiento, no una garantia de longitud de contexto en inferencia.
- Riesgo de alucinacion: como cualquier modelo de 2,2 mil millones de parametros ajustado con RL sobre 885 tareas, puede sobreajustarse a los patrones de recompensa del entorno de entrenamiento y degradarse fuera de ese dominio.
- Sesgos: no se documenta composicion del dataset ni analisis de sesgos; el ajuste GRPO sobre un conjunto pequeno puede amplificar sesgos presentes en el modelo base y en las recompensas.
- Naturaleza experimental: el modelo esta etiquetado como material de curso (`training-agents-course`) y no como release de produccion; no hay versionado, changelog ni soporte del autor.
- Repositorio pesado: 8,9 GB para un modelo de 2,2 mil millones de parametros implica artefactos extra que deben inspeccionarse; el despliegue en produccion deberia extraer solo los pesos safetensors necesarios.
- Estancamiento de politica: el entrenamiento asincrono con `max-staleness 4` introduce desfase entre la politica que genera y la que aprende, lo que puede producir inestabilidad si se reutiliza el checkpoint para entrenamiento adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aywengo/qwen3.5-2b-async-grpo-data
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Scripts de entrenamiento y evaluacion citados en la model card (`scripts/unit6/train_async_grpo_data.py`, `scripts/unit5/evaluate_data.py`): no se proporciona URL en la informacion disponible.
- Paper de GRPO, blog del curso y repositorios asociados: no disponibles en la informacion proporcionada.
