# goodmai/Qwen3.8-27B-GSQ-RCO-MLX

## Resumen

Qwen3.8-27B-GSQ-RCO-MLX es una conversión a formato MLX de un modelo de la familia Qwen3.5, publicada por el usuario goodmai y pensada para su ejecución en Apple Silicon mediante la herramienta Basalt. A pesar del "27B" del nombre, los pesos reales en safetensors suman 10.431.832.064 parámetros (aproximadamente 10,4 mil millones), lo que sugiere que la denominación comercial del autor no coincide con el recuento efectivo de parámetros del repositorio. El modelo se distribuye en cuantización de 8 bits y ocupa 10,4 GB en el repositorio.

El interés de esta ficha es acotado: se trata de un artefacto de conversión y empaquetado (formato MLX, 8 bits) más que de un modelo con model card técnica propia. La model card se limita a botones de lanzamiento de la aplicación Basalt y a un comando de servicio, sin especificar arquitectura, datos de entrenamiento, benchmarks ni licencia. El modelo upstream declarado es uqer1244/Qwen3.8-27B-GSQ-RCO-MLX, del que este repositorio sería una réplica o reempaquetado.

Por tanto, esta ficha describe lo que se puede verificar del repositorio (tamaño, formato, librería, compatibilidad con Apple Silicon) y marca explícitamente como no disponible todo aquello que la información proporcionada no cubre. Es relevante ahora para desarrolladores que trabajen en macOS con chips de la serie M y quieran probar un modelo de ~10B en 8 bits sin salir del ecosistema MLX, pero no debe tratarse como una fuente fiable de especificaciones del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta de familia qwen3_5; detalles no publicados) |
| Parametros totales | 10.431.832.064 (según safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (según etiquetas del repositorio) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato MLX (librería mlx) |
| Tamano del repositorio | 10,4 GB |
| Fecha de creacion | 2026-11-15 |
| Ultima actualizacion | 2026-11-17 |
| Descargas | 209 |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo en la información disponible. La etiqueta de familia qwen3_5 sugiere que deriva de un modelo Qwen de tercera generación de la serie 3.5, pero no se confirma si se trata de un transformer denso, un MoE o una arquitectura híbrida. El recuento real de parámetros (unos 10,4 mil millones) no encaja con la denominación "27B" del nombre del repositorio, lo que refuerza la idea de que el nombre es una etiqueta del autor y no una especificación técnica fiable.

Tampoco hay datos sobre el corpus de entrenamiento (número de tokens, composición, proporción de código o multilingüe), ni sobre si se aplicaron fases de RLHF, DPO u otras técnicas de alineación. La única innovación documentada en el repositorio es de empaquetado: la conversión a MLX en 8 bits para ejecución nativa en Apple Silicon mediante Basalt, una aplicación y CLI en Swift que no requiere Python. Cualquier otra afirmación sobre el entrenamiento sería especulativa y no se incluye.

## Capacidades

- Generación de texto: capacidad esperable de un modelo de ~10B de la familia Qwen, aunque no verificada en la información disponible.
- Razonamiento y matemáticas: no disponible (sin benchmarks ni model card técnica).
- Generación de código: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; la model card está redactada parcialmente en ruso, pero no se especifican idiomas del modelo.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Ejecución en Apple Silicon: capacidad confirmada por el formato MLX y la integración con Basalt (macOS 27+, Swift 6.4).

## Casos de uso

- Pruebas locales en Mac con chip de la serie M: el formato MLX y los 10,4 GB de pesos permiten cargar el modelo en un Mac con memoria unificada suficiente y servirlo con `basalt serve --model goodmai/Qwen3.8-27B-GSQ-RCO-MLX --rest`, sin necesidad de Python ni de GPU dedicada.
- Prototipado de asistentes conversacionales en local: al exponerse mediante una API REST a través de Basalt, puede integrarse en un front-end de chat para validar flujos multi-turno antes de pasar a un despliegue en servidor.
- Evaluación comparativa de cuantizaciones: útil para medir la pérdida de calidad de una conversión a 8 bits frente a los pesos originales, siempre que se disponga del modelo upstream para contrastar.
- Experimentación con el ecosistema MLX: sirve como banco de pruebas para desarrolladores que quieran evaluar el rendimiento de MLX frente a llama.cpp u Ollama en el mismo hardware Apple.
- Generación de texto offline en entornos sin conectividad: al ejecutarse íntegramente en local, encaja en escenarios de privacidad donde los datos no deben salir del dispositivo.
- Integración en pipelines de CI para macOS: el comando de servicio permite levantar el modelo en un runner macOS y ejecutar pruebas de regresión de prompts de forma automatizada.
- Docencia y demostraciones: su tamaño moderado (10,4 GB) y su licencia no especificada lo hacen apto para talleres, con la advertencia de que la licencia debe aclararse antes de cualquier uso más allá de la experimentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra métrica, y tampoco se documentan latencias o throughput medidos.

## Requisitos de hardware

- VRAM/memoria unificada estimada: al menos 12-16 GB de memoria unificada para cargar los 10,4 GB de pesos en 8 bits con margen para el contexto y el runtime; en la práctica, se recomienda un Mac con 16 GB o más.
- GPU recomendadas: Apple Silicon de la serie M (M1 Pro/Max y posteriores, M2/M3/M4 en sus variantes Pro, Max y Ultra). No está pensado para GPU NVIDIA ni AMD.
- ¿Cabe en GPU de consumo? Sí, en el sentido de que cabe en Mac de consumo con memoria unificada suficiente; no aplica a GPU discretas de consumo convencionales porque el formato es MLX.
- Opciones de despliegue: Basalt v0.11.0 (macOS 27+, Swift 6.4) como vía documentada; MLX como librería subyacente. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, y el formato safetensors MLX no es directamente portable a esos motores sin conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no identifica el modelo base con precisión suficiente ni ofrece métricas que permitan una comparación rigurosa con alternativas de la misma categoría (por ejemplo, otros modelos de ~10B en MLX u otros reempaquetados de Qwen). Cualquier comparación sería especulativa.

## Limitaciones y advertencias

- La licencia no está especificada en el repositorio, lo que impide determinar si el uso comercial está permitido; debe consultarse el modelo upstream antes de cualquier despliegue en producción.
- El nombre "27B" no coincide con los 10,4 mil millones de parámetros reales; no debe usarse como referencia de tamaño.
- No hay model card técnica: se desconoce la arquitectura, el contexto, los idiomas y las capacidades reales, por lo que el comportamiento en tareas concretas no está garantizado.
- Riesgo de alucinación: inherente a los modelos generativos y no cuantificado aquí por ausencia de evaluaciones.
- Sesgos: no documentados; al desconocerse los datos de entrenamiento, no se puede evaluar su sesgo lingüístico, cultural o de dominio.
- Dependencia de la cadena Basalt/MLX: el modelo está empaquetado para un runtime concreto (macOS 27+, Swift 6.4), lo que limita su portabilidad y su uso en servidores Linux.
- Trazabilidad limitada: al ser un reempaquetado de un repositorio upstream, conviene verificar la integridad de los pesos y la correspondencia con el original.
- Uso en producción: no recomendable sin una evaluación propia de calidad, latencia y licencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/goodmai/Qwen3.8-27B-GSQ-RCO-MLX
- Modelo upstream declarado: https://huggingface.co/uqer1244/Qwen3.8-27B-GSQ-RCO-MLX
- Lanzamiento de Basalt v0.11.0: https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Sitio web de Basalt: https://bas-alt.vercel.app
- Demo de lanzamiento (chat): https://goodmai-run-with-basalt.static.hf.space/?model=goodmai%2FQwen3.8-27B-GSQ-RCO-MLX&role=chat
- Demo de lanzamiento (inglés): https://goodmai-run-with-basalt.static.hf.space/?model=goodmai%2FQwen3.8-27B-GSQ-RCO-MLX&role=chat&lang=en
