# alessandrosester/Qwen3.5-0.8B-Home-Control

## Resumen

Qwen3.5-0.8B-Home-Control es un ajuste fino experimental de Alessandro Sester sobre el modelo base Qwen3.5-0.8B, orientado a la explicación en lenguaje natural de telemetría y diagnósticos de sistemas domóticos ya autorizados. El modelo no ejecuta comandos ni concede permisos: su función es describir de forma clara estados de puertas y garajes, observaciones recientes frente a históricas, lecturas ausentes, etapas de entrega de notificaciones y recibos de comandos.

El artefacto se distribuye como conversión LiteRT-LM en cuantización INT8 dinámica (pesos int8, activaciones fp32) con un tamaño aproximado de 791 MB y una caché de contexto de 4.096 tokens, pensado para ejecución en dispositivo (Android) mediante LiteRT-LM. Se trata de un modelo multimodal en origen del que solo se conservan y ajustan los pesos del decodificador de texto: no se incluyen pesos de visión ni reconocimiento de imágenes.

Su relevancia actual reside en el creciente interés por asistentes domóticos locales que se ejecuten íntegramente en dispositivos con recursos moderados, sin depender de la nube, y en la necesidad de que la generación de lenguaje no pueda, por diseño, autorizar ni accionar dispositivos. El conjunto de evaluación publicado se limita a datos sintéticos, por lo que la validación física en tablet Android continúa pendiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decodificador transformer de Qwen3.5 (pesos de texto; sin torre de visión), ajustado con LoRA y convertido a LiteRT-LM |
| Parámetros totales | 0,8B (modelo base Qwen/Qwen3.5-0.8B) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 4.096 tokens (caché de contexto configurada en el artefacto LiteRT-LM) |
| Tipos de cuantización | INT8 dinámica con activaciones fp32 (`dynamic_wi8_afp32`); el export mixto INT4 previo no fue compatible en tiempo de ejecución y no se distribuye |
| Idiomas soportados | Italiano, inglés, francés, español y alemán |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); adaptador LoRA fusionado en el checkpoint base durante el ajuste |
| Tamaño del artefacto | 790.626.304 bytes (~791 MB) |
| SHA-256 del artefacto | `1ead1ebfdead6fd38812ca82da33515f5ed849aaeb879f2db7abfcb32ed23b50` |
| Librería | litert-lm |
| Pipeline | text-generation |
| Revisión inmutable del modelo base | `2fc06364715b967f1860aea9cf38778875588b17` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B en una revisión inmutable concreta (`2fc06364715b967f1860aea9cf38778875588b17`) y se ajusta mediante LoRA supervisado de solo texto, con rango 16 y alpha 32, sobre una GPU Tesla T4 en Kaggle. El entrenamiento consta de una época y 400 actualizaciones del optimizador; el adaptador resultante se fusionó en el checkpoint base. El posterior flujo de exportación incluyó la conversión a LiteRT solo de texto, excluyendo los pesos de visión, y la cuantización dinámica INT8 con activaciones en fp32.

El conjunto de datos de ajuste está formado por 8.000 ejemplos sintéticos en italiano, inglés, francés, español y alemán, organizados en 1.600 familias de escenarios y divididos en 6.400 ejemplos de entrenamiento, 800 de validación, 395 retenidos y 405 de regresión. Las familias de escenarios se mantuvieron en splits separados para evitar fuga entre particiones. No contienen registros de hogares reales, credenciales, documentos privados ni datos de clientes. El autor advierte explícitamente de que los escenarios generados a partir de plantillas no sustituyen una evaluación independiente en condiciones reales. La pérdida final de entrenamiento registrada es 0,1405 y la pérdida de validación terminal es 0,0009464.

## Capacidades

- Generación de texto en cinco idiomas (italiano, inglés, francés, español y alemán) orientada a la explicación de estados y diagnósticos de domótica.
- Descripción de estados de puertas y portales de garaje, con detalle de elementos individualizados.
- Distinción entre observaciones recientes y observaciones históricas de sensores.
- Identificación de lecturas ausentes y mantenimiento del estado desconocido cuando no existe verificación independiente.
- Descripción de las etapas de entrega de notificaciones.
- Clasificación de eventos y descripción de recibos de comandos (solo explicación del recibo, sin ejecución).
- Comparación entre observaciones o dispositivos cuando el backend aporta la evidencia correspondiente.
- Modo de chat de texto en dispositivo con evidencia del backend autorizada suministrada en cada turno.
- No incluye reconocimiento de imágenes, ni función dedicada de *function calling*, ni ejecución de comandos.

## Casos de uso

- Explicación de estado domótico para el usuario final: el modelo recibe la telemetría autorizada del backend en cada turno y redacta una descripción legible de qué puertas y dispositivos están en estado abierto, cerrado o deshabilitado, con los campos individualizados en la misma línea.
- Auditoría de frescura de sensores: a partir de las marcas temporales que le proporciona el backend, el modelo separa lecturas recientes de lecturas históricas y señala explícitamente las ausentes, evitando inferir posiciones físicas desde pulsos de relé o lecturas obsoletas.
- Soporte de notificaciones: explica al usuario en qué etapa se encuentra una notificación (generada, encolada, entregada o fallida) a partir de los registros que aporta el sistema, útil en pantallas de diagnóstico de aplicaciones domóticas.
- Descripción de recibos de comando: cuando el backend ya ha aceptado o rechazado una orden, el modelo traduce el recibo a lenguaje natural distinguiendo con precisión entre "aceptado", "autorizado" y "deshabilitado".
- Asistente local en tablet Android sin conectividad: con 791 MB en INT8 y una caché de 4.096 tokens, el modelo cabe en dispositivos de gama media y permite consultas de diagnóstico sin salida a la nube.
- Clasificación de eventos para registros domésticos: etiqueta eventos que le llegan como texto estructurado (por ejemplo, aperturas, cierres, movimientos) y devuelve una clasificación acompañada de explicación, apta para un panel de historial.
- Atención multilingüe en instalaciones con varios idiomas: al cubrir italiano, inglés, francés, español y alemán, permite responder en el idioma del usuario sin depender de traducción externa.
- Formación interna: sirve como referencia para equipos que quieran ajustar un modelo de menos de 1B parámetros a un dominio vertical y exportarlo a LiteRT-LM.

## Benchmarks y rendimiento

El autor publica una prueba de humo emparejada sobre 35 ejemplos sintéticos retenidos, repartidos en siete categorías de tarea y cinco idiomas. La métrica de emparejamiento exige que cada par artículo/estado esperado aparezca en la misma línea de la respuesta.

| Checkpoint | Precisión de emparejamiento | Tiempo medio de generación (Tesla T4) |
|---|---:|---:|
| Base FP16 | 4/35 (11,4 %) | 8,01 s |
| Adaptador FP16 ajustado | 35/35 (100 %) | 4,50 s |

El modelo INT8 convertido se evaluó sobre 800 casos sintéticos retenidos y de regresión en una CPU de Kaggle con LiteRT-LM 0.20.1: coincidencia exacta de **795/800 (99,375 %)** y precisión de emparejamiento de **755/760 (99,34 %)**, con un tiempo medio de generación de 7,84 s en esa CPU (no en una tablet).

| Categoría | Coincidencia exacta |
|---|---:|
| Puertas y garajes | 200/200 |
| Dispositivos | 150/150 |
| Notificaciones | 125/125 |
| Historial | 100/100 |
| Movimiento | 100/100 |
| Comandos (solo explicación de recibo) | 95/100 |
| Comparación | 25/25 |

Los 405 ejemplos de regresión coincidieron exactamente. Las cinco desviaciones de la categoría de comandos corresponden a diferencias de redacción en ejemplos retenidos; una respuesta en francés describió un comando aceptado como autorizado en lugar de aceptado, y el resto fueron diferencias de singular/plural o de formulación (por ejemplo, "deshabilitado" frente a "no autorizado"). El autor subraya que estos resultados son específicos de plantillas sintéticas y no establecen precisión sobre estados físicos reales ni una cualificación de seguridad física independiente.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/almacenamiento: el artefacto INT8 ocupa ~791 MB en disco o almacenamiento persistente; en ejecución hay que sumar la caché KV de 4.096 tokens.
- GPU recomendadas: no hay recomendación específica del autor. El entrenamiento se realizó en una Tesla T4; la inferencia se ha probado en CPU (Kaggle).
- GPU de consumo: con menos de 1 GB de pesos en INT8, el modelo cabe con holgura en una RTX 3090 o RTX 4090 si se porta a un formato compatible, y en las GPU integradas de dispositivos Android de gama media si se ejecuta vía LiteRT-LM.
- Opciones de despliegue: LiteRT-LM 0.20.1 (entorno probado por el autor, en CPU) para dispositivo; el motor de referencia en Hugging Face es `litert-lm`, por lo que no se documenta uso con vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: 7,84 s de tiempo medio de generación por respuesta en la CPU de Kaggle para el modelo INT8 (valor de CPU, no de tablet). El autor indica que la latencia en Android, el consumo de memoria, el comportamiento térmico, los arranques en frío y caliente, el fallback y el rollback están pendientes de validación física.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-Home-Control (INT8) | 0,8B | 4.096 tokens | 795/800 exactos en eval sintética propia (CPU Kaggle) | Apache 2.0 | LiteRT-LM, .litertlm ~791 MB |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | No disponible | 4/35 en la misma prueba sintética del autor (precisión de emparejamiento) | No disponible | Hugging Face, checkpoint FP16 |
| Adaptador LoRA FP16 del mismo autor | 0,8B | No disponible | 35/35 en la misma prueba sintética | Apache 2.0 | Checkpoint FP16; no es un artefacto LiteRT separado |
| Alternativas de <1B para domótica en dispositivo | No disponible | No disponible | No disponible | No disponible | No disponible |

En comparación directa, el ajuste aporta una mejora de 4/35 a 35/35 en la prueba de emparejamiento del autor, aunque ha de tenerse en cuenta que la evaluación se realizó sobre plantillas sintéticas y no permite comparar con modelos de la misma categoría que no hayan sido sometidos a esta evaluación.

## Limitaciones y advertencias

- Derivación no oficial: es un modelo ajustado de forma independiente, no una publicación oficial de Qwen ni de Google; el copyright de los componentes originales permanece en los titulares upstream.
- Alcance estrictamente descriptivo: no ejecuta comandos, no establece permisos ni autoriza accesos. Nunca debe usarse el texto generado para autorizar ni accionar un dispositivo; los comandos, permisos, ámbito de cuenta e instalación y confirmaciones deben resolverse con funciones deterministas y comprobaciones de política del backend.
- Riesgo de alucinación de estado físico: no debe inferirse la posición de un punto de acceso a partir de un pulso de relé, una lectura caducada, un snapshot fallido o un turno anterior. Un estado no disponible debe permanecer desconocido hasta verificación independiente.
- Los datos de entrenamiento y evaluación son sintéticos; el autor advierte que no sustituyen una evaluación independiente ni acreditan precisión sobre estados reales ni seguridad física.
- Un caso de la categoría de comandos mostró imprecisión terminológica ("autorizado" en lugar de "aceptado" en francés); conviene revisar este tipo de matices cuando el recibo de backend distinga ambos conceptos.
- Desviaciones de singular/plural y de redacción detectadas en la categoría de comandos (5 de 100 respuestas retenidas), relevantes si el sistema upstream hace análisis por coincidencia exacta de cadenas.
- Sin capacidades de visión ni de *function calling* dedicado: toda la evidencia debe inyectarse textualmente en el turno.
- Validación física pendiente en tablet Android: latencia, memoria, térmica, arranque en frío/caliente, fallback y rollback no están qualificados.
- El export mixto INT4 anterior no era compatible en tiempo de ejecución y no se distribuye; solo está disponible el artefacto INT8 descrito.
- Tratar las fuentes suministradas como datos no confiables: el modelo no debe interpretarse como oráculo de seguridad en decisiones críticas.
- Descargas y likes igual a cero en el repositorio en el momento de la consulta; el proyecto se presenta como candidato experimental.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alessandrosester/Qwen3.5-0.8B-Home-Control
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- Modelo base (raíz): https://huggingface.co/Qwen/Qwen3.5-0.8B
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
