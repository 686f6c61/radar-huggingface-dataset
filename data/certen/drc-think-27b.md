# certen/DrC-Think-27B

## Resumen

DrC-Think-27B es un adaptador LoRA en formato MLX publicado por el usuario certen sobre el modelo cuantizado `mlx-community/Qwen3.5-27B-4bit`. Su propósito declarado es el razonamiento multi-paso sobre conjuntos de opciones gobernadas por restricciones, un caso de uso neuro-simbólico orientado a decisiones estructuradas con posibilidad de abstención.

El modelo no es un modelo base independiente: requiere cargar el modelo Qwen3.5-27B en cuantización de 4 bits y aplicar el adaptador mediante `mlx_lm`. La familia Qwen3.5 aporta las capacidades de generación de texto y razonamiento subyacentes; el adaptador especializa el comportamiento hacia la selección de opciones bajo políticas explícitas.

Es relevante por su enfoque poco habitual en el ecosistema abierto: adaptadores pequeños que imponen un protocolo de decisión verificable (elegir una opción o abstenerse) sobre un modelo grande ya cuantizado, ejecutable en hardware Apple Silicon gracias a MLX. Su adopción es muy incipiente: 0 descargas y 0 likes en el momento de la consulta, y no consta información sobre datos de entrenamiento, benchmarks ni soporte multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (base Qwen3.5-27B cuantizado a 4 bits) |
| Parametros totales | No disponible (el adaptador no declara su número de parámetros; el modelo base tiene 27B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits en el modelo base (`Qwen3.5-27B-4bit`); el adaptador se distribuye en formato MLX |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (adaptador LoRA, librería `mlx`) |

## Arquitectura y entrenamiento

El artefacto publicado es un adaptador LoRA (Low-Rank Adaptation) para MLX que se aplica sobre `mlx-community/Qwen3.5-27B-4bit`, una versión cuantizada a 4 bits del modelo Qwen3.5-27B de 27.000 millones de parámetros. La arquitectura subyacente es, por tanto, la del transformer de Qwen3.5; el adaptador añade matrices de bajo rango entrenadas para modificar el comportamiento de generación hacia el razonamiento estructurado.

La model card describe el objetivo como "razonamiento multi-paso sobre opciones gobernadas por restricciones" y etiqueta el enfoque como neuro-simbólico y de decisiones estructuradas. No se especifican el número de tokens de entrenamiento, la composición del dataset, la existencia de RLHF o DPO, ni hiperparámetros del LoRA (rango, alpha, módulos objetivo). Tampoco se documenta ninguna innovación técnica adicional, como decodificación especulativa o atención lineal. El prompt de ejemplo muestra el protocolo esperado: enumerar opciones, declarar una política, describir el estado y pedir que el modelo elija una opción o se abstenga.

## Capacidades

- Generación de texto y razonamiento multi-paso heredados del modelo base Qwen3.5-27B.
- Razonamiento sobre opciones con restricciones explícitas: dado un conjunto de opciones, una política y un estado, seleccionar una opción o abstenerse.
- Decisiones estructuradas con abstención explícita, útil cuando ninguna opción satisface la política.
- Especialización mediante LoRA: el adaptador se carga y descarga sin modificar los pesos base.
- Ejecución en el framework MLX sobre Apple Silicon.
- Soporte de tool calling, agentes o modo de razonamiento con etiquetas think: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la model card no declara idiomas.

## Casos de uso

- Validación de aprobaciones en flujos de trabajo: el modelo recibe las opciones `[approve, hold]`, la política de aprobación (por ejemplo, «requiere firma verificada») y el estado observado, y devuelve la opción válida o una abstención. Es adecuado porque el adaptador está entrenado específicamente para ese formato.
- Enrutado de tickets o incidencias: se enumeran las colas disponibles como opciones, se declara la política de clasificación y el estado del ticket, y el modelo elige la cola o se abstiene cuando falta información.
- Control de acceso o autorización condicional: el modelo evalúa si una acción solicitada satisface la política vigente y puede abstenerse, lo que reduce falsos positivos en decisiones automatizadas.
- Sistemas de recomendación con restricciones duras: por ejemplo, seleccionar entre planes de tarifa sujetos a límites de presupuesto y cobertura, usando la abstención como señal para escalar a revisión humana.
- Automatización de decisiones documentales: extracción del estado relevante de un expediente y elección entre opciones contractuales predefinidas, con registro de la política aplicada.
- Investigación en neuro-simbólico: se usa como línea base para comparar razonamiento guiado por políticas explícitas frente a LLM genéricos en tareas de satisfacción de restricciones.
- Prototipado local en macOS: al ser un adaptador MLX sobre un base de 4 bits, permite probar el flujo en equipos Apple Silicon sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El modelo base Qwen3.5-27B en 4 bits ocupa aproximadamente 15-17 GB de memoria, más la sobrecarga de KV cache y activaciones; el adaptador LoRA añade muy poca memoria adicional.
- Hardware principal: Apple Silicon con memoria unificada. Se estima un umbral práctico de 24 GB de memoria unificada (M2 Pro/Max, M3 Pro/Max, M4 Pro/Max) para contexto moderado, y de 32 GB o más para contextos largos.
- No está pensado para GPU NVIDIA con CUDA: la librería es `mlx`, orientada a Apple Silicon.
- En GPU NVIDIA no se ha validado; la conversión del adaptador a otros formatos (safetensors/GGUF) no está documentada.
- Opciones de despliegue: `mlx_lm generate` con `--adapter-path`, y carga con `hf download`. Otros servidores MLX compatibles con adaptadores no se detallan en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| certen/DrC-Think-27B | LoRA sobre base de 27B | No disponible | MLX (LoRA) | Apache 2.0 | Razonamiento bajo restricciones, decisiones estructuradas |
| mlx-community/Qwen3.5-27B-4bit | 27B (4 bits) | No disponible | MLX | Apache 2.0 | Modelo base general de texto y razonamiento |
| Adaptadores LoRA MLX genéricos | No disponible | No disponible | MLX (LoRA) | Variable | Ajuste de dominio o estilo sin protocolo explícito |

No se dispone de datos de rendimiento comparados para establecer diferencias cuantitativas frente a alternativas; la comparativa debe entenderse como funcional (especialización en decisiones con abstención) y no como evidencia de superioridad.

## Limitaciones y advertencias

- Modelo muy reciente y sin validación pública: 0 descargas y 0 likes; no hay evidencia externa de calidad ni de robustez.
- No es un modelo independiente: depende del binario `mlx-community/Qwen3.5-27B-4bit` y de la librería MLX; fuera de Apple Silicon o de MLX no hay ruta de despliegue documentada.
- Riesgo de alucinación y de satisfacción aparente de la política: al ser un LLM, puede elegir una opción que parezca válida sin que la restricción se cumpla realmente; conviene validar la salida con un comprobador determinista.
- No se documentan datos de entrenamiento, sesgos conocidos ni evaluación de idiomas; el comportamiento fuera del formato de prompt de ejemplo (opciones, política, estado) es impredecible.
- La abstención no garantiza corrección: un exceso de abstenciones o una abstención errónea pueden degradar el flujo operativo.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos usados en la adaptación, que no se detallan.
- No hay garantías de compatibilidad futura con versiones de `mlx_lm` ni de mantenimiento del repositorio.
- Antes de producción se recomienda una evaluación propia sobre el dominio objetivo, con métricas de exactitud en la elección de opción y tasa de abstención.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/certen/DrC-Think-27B
- Modelo base: https://huggingface.co/mlx-community/Qwen3.5-27B-4bit
- Documentación de MLX: no disponible en la información proporcionada
- Paper, blog, repositorio o demo adicionales: no disponible
