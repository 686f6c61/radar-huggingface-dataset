# eloquenceml/tinycyber

## Resumen

TinyCyber es un modelo de lenguaje compacto publicado por la organizacion EloquenceML en Hugging Face, orientado a la experimentacion con modelos pequenos en entornos relacionados con la ciberseguridad. Se distribuye principalmente en formato GGUF y emplea una arquitectura de tipo LLaMA, con aproximadamente 100 millones de parametros segun la model card (el metadato del Hub registra 120.674.176 parametros totales en los pesos).

El modelo se presenta como un proyecto experimental dentro del ecosistema EloquenceML, disenado para ejecucion local y en dispositivos ("on-device"), con cuantizaciones Q4_K_M y F16. Su relevancia actual reside en servir como banco de pruebas para inferencia ligera y autoalojada, no como una herramienta de produccion.

No se han publicado detalles sobre el corpus de entrenamiento, la longitud de contexto ni evaluaciones de rendimiento, y la propia model card advierte de que las areas de aplicacion mencionadas son orientativas y no capacidades verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaMA (transformer) |
| Parametros totales | ~100M segun la model card; 120.674.176 en metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, F16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF; repositorio con libreria transformers |

## Arquitectura y entrenamiento

TinyCyber usa una arquitectura de tipo LLaMA, es decir, un transformer decoder-only, segun la tabla de especificaciones de la model card. El tamano del repositorio es de 0,2 GB, con dos variantes publicadas: Q4_K_M (822 KB segun la metadata citada) y F16 (241 MB).

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, el proceso de alineamiento (RLHF, DPO u otros) ni innovaciones tecnicas concretas. La hoja de ruta del autor incluye como tareas pendientes publicar la metodologia de entrenamiento, documentar los datasets y establecer evaluaciones reproducibles.

## Capacidades

- Generacion de texto en idioma no especificado; no se documentan capacidades multilingues.
- Analisis de texto relacionado con seguridad, mencionado como direccion de investigacion potencial, no como capacidad verificada.
- Inferencia ligera y ejecucion local en dispositivos (on-device), gracias al formato GGUF y al tamano reducido.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta modo thinking, vision, audio ni otras modalidades.
- No se documentan capacidades de codigo ni de matematicas.

## Casos de uso

- Educacion en ciberseguridad: uso del modelo en entornos de laboratorio para experimentar con modelos pequenos y estudiar su comportamiento en tareas de texto tecnico, sin depender de servicios en la nube.
- Analisis de texto de seguridad en prototipos: procesamiento local de notas, informes o registros para explorar tecnicas de clasificacion o resumen, siempre con verificacion humana posterior.
- Inferencia en dispositivos con recursos limitados: despliegue en portatiles o equipos sin GPU dedicada mediante llama.cpp u Ollama gracias al formato GGUF y al tamano de 241 MB en F16.
- Entornos autoalojados y aislados: ejecucion en redes internas o maquinas sin acceso a Internet usando llama serve o Docker Model Runner, util en laboratorios de seguridad.
- Investigacion sobre modelos compactos: base para estudios de escalado, cuantizacion y calidad de generacion en modelos de ~100M de parametros.
- Pruebas de integracion de pipelines GGUF: validacion de flujos de trabajo con llama.cpp, Ollama y Docker Model Runner antes de migrar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el rendimiento y la fiabilidad no han sido evaluados de forma independiente y que la evaluacion de tareas de ciberseguridad esta pendiente en la hoja de ruta.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por tamano de pesos, la variante F16 (241 MB) cabe holgadamente en cualquier GPU consumer, y la Q4_K_M (822 KB segun metadata) es inmediata en CPU o GPU.
- GPU recomendadas: no se especifican; cualquier GPU consumer (por ejemplo, RTX 3060 o superiores) es mas que suficiente para el tamano del modelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU actual y tambien en CPU.
- Opciones de despliegue: llama.cpp (llama cli y llama serve), Ollama (ollama run hf.co/eloquenceml/tinycyber:F16), Docker Model Runner (docker model run hf.co/eloquenceml/tinycyber:F16) y la libreria transformers.
- Latencia y throughput estimados: no disponible; la model card incluye la documentacion del rendimiento de inferencia como tarea pendiente.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de TinyCyber ni de una seleccion de modelos comparables documentada por el autor.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TinyCyber | ~100M (120,7M en metadatos) | no disponible | MIT | Hugging Face, GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo experimental: la model card indica que las respuestas pueden contener informacion inexacta o incompleta.
- No debe usarse como fuente autoritativa en evaluaciones de seguridad; las recomendaciones de ciberseguridad requieren verificacion independiente.
- No sustituye herramientas profesionales de seguridad ni el analisis humano.
- No hay benchmarks ni evaluaciones independientes publicadas.
- Longitud de contexto e idiomas soportados no documentados.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: la model card advierte de posibles respuestas inexactas o incompletas.
- Licencia MIT: permite uso comercial, pero no hay garantias de idoneidad para produccion.
- Uso en produccion desaconsejado hasta que el autor publique metodologia, datasets y evaluaciones.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/eloquenceml/tinycyber
- Organizacion EloquenceML en Hugging Face: https://huggingface.co/eloquenceml
- Instalacion de llama.cpp citada en la model card: https://llama.app/install.sh
