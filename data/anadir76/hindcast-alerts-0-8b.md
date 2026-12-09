# anadir76/hindcast-alerts-0.8b

## Resumen

Hindcast alerts 0.8B es un modelo de lenguaje especializado en generar resúmenes y recomendaciones prácticas a partir de alertas meteorológicas oficiales. Lo desarrolla el usuario anadir76 y deriva de Qwen/Qwen3.5-0.8B mediante un ajuste fino con LoRA y una cuantización posterior a 4 bits. Su propósito es muy concreto: producir el texto "Summary by Hindcast" que aparece en la pantalla de alertas de la aplicación iOS Hindcast, ejecutándose localmente en el teléfono mediante MLX Swift.

El modelo recibe como entrada una lista de alertas meteorológicas para una ubicación, una nota breve sobre cada tipo de alerta y las alertas vigentes en cada día, y devuelve un objeto JSON con un resumen conjunto, consejos diarios y las alertas utilizadas. Está diseñado para un contexto de aplicación móvil, no como modelo de propósito general, lo que explica su tamaño reducido (752 millones de parámetros) y su licencia permisiva Apache 2.0.

Su relevancia radica en el patrón de destilación: un modelo profesor mayor (Qwen3.6-35B-A3B) generó las respuestas de entrenamiento y un segundo pase del mismo modelo filtró las incorrectas, con comprobaciones programáticas adicionales. El resultado es un modelo pequeño que, según el autor, supera las verificaciones automáticas de la aplicación en el 100 % de un conjunto de 500 casos de prueba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, group size 32 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer de 752 millones de parámetros. Sobre esa base se aplicó un ajuste fino con LoRA de rango 32 sobre todas las capas lineales, seguido de la fusión de los adaptadores y una cuantización a 4 bits con tamaño de grupo 32. El resultado se distribuye en formato MLX para su ejecución en dispositivos Apple mediante MLX Swift.

Los datos de entrenamiento proceden de conjuntos de alertas de servicios meteorológicos oficiales como NWS, MeteoAlarm y ECCC, entre otros. Las respuestas de entrenamiento las generó un modelo profesor mayor, Qwen3.6-35B-A3B, y un segundo pase del mismo modelo rechazó las respuestas incorrectas. Además, se aplicaron comprobaciones programáticas que descartaban respuestas con cifras o peligros que no aparecían en la entrada. No se especifica el número de tokens de entrenamiento ni el volumen exacto del dataset.

## Capacidades

- Generación de resúmenes en inglés de nivel B1 a partir de conjuntos de alertas meteorológicas.
- Producción de salida estructurada en JSON con los campos `summary`, `days` (con `day` y `advice`) y `used`.
- Generación de entre uno y tres consejos prácticos por día.
- Síntesis del significado conjunto de varias alertas simultáneas.
- Ejecución local en dispositivos iOS mediante MLX Swift.
- No se documenta soporte de tool calling, razonamiento multi-paso, visión, audio ni otras capacidades generales.

## Casos de uso

- Pantalla de alertas de la app Hindcast: el modelo genera el resumen y los consejos diarios que la aplicación muestra al usuario, ejecutándose en el propio teléfono sin conexión a servidores.
- Aplicaciones meteorológicas móviles: integración del modelo en apps iOS que necesiten traducir alertas oficiales a lenguaje claro para el usuario final.
- Asistentes de viaje: generación de recomendaciones prácticas por día a partir de las alertas vigentes en el destino, en formato JSON consumible por la interfaz.
- Notificaciones resumidas: producción de textos breves en inglés B1 para avisos push que sinteticen varias alertas activas a la vez.
- Prototipado de funciones de accesibilidad: uso del resumen en lenguaje sencillo para usuarios que necesitan una interpretación rápida de alertas complejas.
- Investigación sobre destilación de modelos: ejemplo reproducible de ajuste fino con LoRA sobre un modelo de 0,8B para una tarea acotada, con verificación programática de salidas.
- Filtrado previo en pipelines de alertas: generación de borradores que un sistema posterior valida antes de publicarse, dado que la app descarta las respuestas que no superan sus comprobaciones.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Conjunto de 500 alertas de prueba: respuestas que superan las comprobaciones de la app | 500/500 (430 tal cual, 70 tras el paso de reparación) |
| Valoración del modelo profesor Qwen3.6-35B-A3B sobre las respuestas | 97,2 % correctas |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo cuantizado a 4 bits ocupa aproximadamente 0,5 GB en disco (tamaño del repo), por lo que la inferencia requiere muy poca memoria.
- GPU recomendadas: no aplica en su formato nativo; está pensado para ejecutarse en Apple Silicon mediante MLX.
- Cabe en cualquier dispositivo Apple con soporte MLX, incluidos iPhone y iPad recientes.
- Opciones de despliegue: MLX Swift (formato nativo del repo); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Hindcast alerts 0.8B | 752 M | no disponible | Apache 2.0 | Resúmenes de alertas meteorológicas en inglés, MLX |
| Qwen/Qwen3.5-0.8B (base) | 0,8 B | no disponible | no disponible | Modelo generalista de texto |
| Qwen3.6-35B-A3B (profesor) | 35 B totales (MoE) | no disponible | no disponible | Modelo generalista de mayor tamaño usado como profesor |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo admite inglés; no se ha entrenado para otros idiomas.
- El modelo está especializado en una única tarea (resúmenes de alertas meteorológicas) y no debe emplearse como modelo generalista.
- La aplicación verifica cada respuesta antes de mostrarla; si la comprobación falla, la respuesta no se muestra, lo que indica que el modelo puede producir salidas inválidas.
- No debe usarse como única fuente para decisiones de seguridad: siempre hay que leer el texto oficial de la alerta.
- Riesgo de alucinación de cifras o peligros no presentes en la entrada, mitigado parcialmente por las comprobaciones programáticas durante el entrenamiento.
- No se documentan sesgos específicos ni el volumen o composición exacta del dataset de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el uso de las salidas recae en el integrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anadir76/hindcast-alerts-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
