# kimjolo/jaib-assistant

## Resumen

JAIB Assistant es un modelo de lenguaje compacto desarrollado por el usuario kimjolo para la aplicación móvil JAIB, una app de gestión de dinero para Pakistán. Se trata de un ajuste fino (fine-tuning) del modelo base unsloth/Qwen3.5-0.8B, con 772.845.888 parámetros, diseñado específicamente para convertir una petición del usuario en inglés o roman urdu en el JSON que consume la aplicación: añadir un pago o un préstamo, corregirlo o eliminarlo, buscar pagos, explicar un total, abrir una sección de la app o explicar cómo realizar una acción.

La relevancia del modelo reside en su enfoque de despliegue en el dispositivo: la aplicación descarga el archivo una única vez y lo ejecuta localmente en el teléfono, de modo que nada de lo que escribe el usuario se envía a ningún servidor. El modelo se distribuye en formato GGUF con cuantización Q4_K_M (541.903.776 bytes), lo que lo hace viable en hardware móvil de gama media.

El ajuste se realizó exclusivamente con peticiones inventadas, sin mensajes de personas reales, usando el prompt propio de la aplicación. Según el autor, sobre 150 peticiones inventadas reservadas para evaluación el modelo eligió la acción correcta en 149 ocasiones, frente a las 65 del modelo base, lo que indica una mejora sustancial en la tarea concreta de mapeo de intención a JSON.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-0.8B; detalles no disponibles) |
| Parametros totales | 772.845.888 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); otras no disponibles |
| Idiomas soportados | Inglés (en) y roman urdu (ur) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo Qwen3.5-0.8B.Q4_K_M.gguf) |

## Arquitectura y entrenamiento

El modelo parte de unsloth/Qwen3.5-0.8B, un transformer decoder-only de la familia Qwen3.5 con 772.845.888 parámetros. La información disponible no detalla la composición del dataset de preentrenamiento del modelo base, el número de tokens utilizados ni si hubo fases de RLHF o DPO. El ajuste fino realizado por el autor se llevó a cabo únicamente con peticiones inventadas (sin mensajes de personas reales) y empleando el prompt propio de la aplicación JAIB, lo que orienta el modelo hacia una tarea muy concreta de conversión de lenguaje natural a JSON estructurado.

La innovación técnica destacable es el enfoque de despliegue: el modelo se cuantiza a Q4_K_M en formato GGUF para ejecutarse íntegramente en el teléfono, con un archivo de 541.903.776 bytes y un hash SHA-256 publicado para verificación de integridad. No se han documentado técnicas adicionales como decodificación especulativa o atención lineal en la información proporcionada.

## Capacidades

- Conversión de peticiones en inglés o roman urdu en JSON estructurado para la aplicación JAIB.
- Creación de pagos y préstamos (add a payment or a loan).
- Modificación y eliminación de registros existentes (fix or remove one).
- Búsqueda de pagos (find payments).
- Explicación de totales (explain a total).
- Apertura de secciones de la aplicación (open a part of the app).
- Explicación de procedimientos dentro de JAIB (say how to do something in JAIB).
- Ejecución local en el dispositivo, sin envío de datos a servidores.
- Soporte bilingüe limitado a inglés y roman urdu.
- No se documenta soporte de tool calling genérico, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente financiero embebido en la app JAIB: el modelo interpreta la petición del usuario en inglés o roman urdu y devuelve el JSON que la aplicación ejecuta, eliminando la necesidad de menús o formularios manuales.
- Registro rápido de pagos y préstamos: el usuario dicta o escribe "añade un pago de 500 rupias a Ali" y el modelo genera la estructura JSON correspondiente para que la app la persista.
- Corrección y eliminación de registros: ante peticiones como "borra el préstamo de ayer" o "corrige el pago de 200", el modelo identifica la acción y los parámetros necesarios para actualizar la base de datos local.
- Consulta de historial: el modelo traduce preguntas como "busca los pagos a Bilal" en llamadas de búsqueda estructuradas sobre los datos almacenados en el dispositivo.
- Explicación de totales: cuando el usuario pregunta por qué debe una cantidad, el modelo genera la acción que hace que la app desglose el cálculo de forma comprensible.
- Navegación guiada: peticiones del tipo "abre la pantalla de préstamos" o "cómo añado un contacto" se convierten en instrucciones de navegación o en respuestas explicativas dentro de la app.
- Privacidad por diseño: al ejecutarse en el teléfono, el modelo es adecuado para contextos donde los datos financieros del usuario no pueden salir del dispositivo, como exigencias regulatorias o preferencias de privacidad.

## Benchmarks y rendimiento

El autor reporta una evaluación sobre 150 peticiones inventadas reservadas para test, midiendo la elección de la acción correcta:

| Metrica | JAIB Assistant | Modelo base (Qwen3.5-0.8B) |
|---|---|---|
| Acción correcta sobre 150 peticiones | 149 | 65 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 541.903.776 bytes (aproximadamente 517 MiB), por lo que la inferencia requiere del orden de 0,6-1 GB de memoria, dependiendo del runtime y del contexto.
- GPU recomendadas: no aplica para el caso de uso principal (móvil); en escritorio puede ejecutarse en cualquier GPU con al menos 1-2 GB de VRAM, incluidas GTX 1050, RTX 3050 o superiores.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama y otros runtimes compatibles con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia estándar.
- Latencia y throughput estimados: no disponibles; dependerán del hardware móvil y del runtime empleado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|
| JAIB Assistant | 772.845.888 | No disponible | Apache 2.0 | GGUF Q4_K_M | Fine-tuning para JSON de app financiera (en, roman urdu) |
| Qwen3.5-0.8B (base) | 772.845.888 | No disponible | Apache 2.0 (según modelo base) | Safetensors/GGUF | Modelo generalista |
| Modelos pequeños tipo Qwen2.5-0.5B/1.5B | 0,5-1,5 mil millones | 32K (típico en la familia) | Apache 2.0 | Safetensors/GGUF | Modelos generalistas multilingües |

La comparativa con alternativas de la misma categoría (asistentes de función única en el dispositivo) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en una única tarea (mapeo de peticiones a JSON de JAIB); su rendimiento en tareas generales de lenguaje no está evaluado y probablemente sea limitado.
- El ajuste se entrenó solo con peticiones inventadas; el comportamiento ante distribuciones reales de usuarios puede diferir del 149/150 reportado.
- Riesgo de alucinación en la generación de JSON: una acción mal interpretada podría provocar registros financieros incorrectos si la app no valida la salida.
- Cobertura lingüística restringida a inglés y roman urdu; no se documenta soporte de urdu en escritura árabe ni de otros idiomas.
- Longitud de contexto no documentada; peticiones largas o conversaciones multi-turno podrían degradar la precisión.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el modelo; conviene verificar el hash SHA-256 del archivo antes de desplegarlo.
- No se documentan sesgos específicos, pero al derivar de un modelo base generalista puede heredar sesgos de su preentrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kimjolo/jaib-assistant
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
