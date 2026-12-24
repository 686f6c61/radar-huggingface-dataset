# doctiling/doctiling-gemma-4-e4b-kb-agent-lora

## Resumen

`doctiling-gemma-4-e4b-kb-agent-lora` es un adaptador LoRA en formato MLX entrenado sobre `mlx-community/gemma-4-e4b-it-4bit`, un modelo Gemma 4 de la variante E4B cuantizado a 4 bits. Lo publica el usuario `doctiling` como artefacto de investigación (ronda 2) de un experimento concreto: comprobar si las instrucciones base y el catálogo de herramientas de un agente de espacio de trabajo documental pueden residir en los pesos de un modelo pequeño, reduciendo el prompt de cada petición de unos 13,9k tokens a unos 1,4k.

El adaptador consigue igualar aproximadamente a su modelo base con prompt completo (56 % de éxito frente a 55 %) usando un 90 % menos de tokens y con una latencia mediana de 6,1 s frente a 24,5 s, además de acertar la primera herramienta el 88 % de las veces (62 % en el base). Sin embargo, el propio autor declara que no alcanza el criterio para el que fue entrenado y que Doctiling no lo distribuye: el modelo recomendado en producción es `gemma-4-12b-it-qat` con prompt completo (93 % en la misma evaluación).

Por tanto, se trata de un artefacto de investigación reproducible orientado a tool calling y agentes multi-paso en español e inglés, no de un modelo listo para producción. Su interés radica en demostrar el compromiso entre coste de contexto y fiabilidad agéntica en modelos de menos de 5B parámetros efectivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 8) sobre Transformer Gemma 4 E4B; adaptador MLX |
| Parametros totales | No disponible (el adaptador tiene rango 8; el modelo base es Gemma 4 E4B cuantizado a 4 bits) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (entrenado con secuencia máxima de 4096 tokens) |
| Tipos de cuantizacion | Modelo base en 4 bits (MLX); el adaptador se aplica sobre esa base cuantizada |
| Idiomas soportados | Español (`es`) e inglés (`en`) |
| Licencia | Gemma Terms of Use (derivado de Gemma) |
| Formato de pesos | Adaptador MLX (`mlx-lm`); fusión posible con `mlx_lm.fuse` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `mlx-community/gemma-4-e4b-it-4bit`, una variante E4B de la familia Gemma 4 en cuantización de 4 bits para el runtime MLX. Se entrenó con MLX LoRA en todas las capas, con rango 8, escala 20, dropout 0,05, tasa de aprendizaje 1e-4, una época (839 iteraciones), acumulación de gradiente 8, *prompt masking* y longitud máxima de secuencia de 4096 tokens. La pérdida de validación final fue 0,308, frente a 0,754 y 31 % de acierto de la ronda 1 (con un profesor de 4B).

Los datos proceden de destilación de `gemma-4-12b-it-qat` ejecutando el agente con su prompt completo sobre espacios de trabajo ficticios generados: 304 trayectorias de entrenamiento, 45 de validación y 53 generales, 839 filas en total. Solo se conservaron trayectorias que pasaban el verificador de tarea, con JSON válido, idioma de respuesta correcto y cita en las tareas de lectura. El dataset no está publicado. El adaptador espera un system prompt mínimo iniciado por la marca `[doctiling-core e24a47063e1fcd15] mode: dialogue`; las herramientas núcleo se envían como stubs (`description` vacía y `properties` vacío) y las personalizadas completas, de modo que el hash identifica el catálogo con el que se entrenó.

## Capacidades

- Tool calling y function calling estructurado en JSON sobre un catálogo de herramientas de un agente documental.
- Ejecución de agentes multi-paso: selección de herramienta, encadenamiento de llamadas y gestión de errores de herramienta (aunque con limitaciones, ver más abajo).
- Comprensión de instrucciones largas condensadas en pesos: instrucciones núcleo y catálogo de herramientas implícitos con un prompt de ~1,4k tokens.
- Generación de texto bilingüe español-inglés con control del idioma de respuesta.
- Capacidad demostrada de seleccionar la primera herramienta correcta en el 88 % de los casos.
- Trabajo sobre herramientas personalizadas no vistas en entrenamiento (50 % de éxito, inferior al base).
- No incluye visión, audio ni modo de razonamiento explícito (etiquetas think) según la información disponible.

## Casos de uso

- Automatización de tareas documentales en un espacio de trabajo: renombrar, listar o editar documentos mediante herramientas de un catálogo fijo, aprovechando que el prompt mínimo deja más margen de contexto para el contenido real.
- Asistentes locales con presupuesto de contexto reducido: el 90 % de ahorro en tokens de prompt permite ejecutar agentes en equipos modestos (por ejemplo, un Apple M4 con 16 GB) donde un prompt de 14k tokens sería inviable en latencia.
- Enrutado de la primera herramienta en pipelines de agentes: el 88 % de acierto en primera selección lo hace útil como selector barato de acción antes de invocar un modelo mayor para los casos dudosos.
- Prototipado rápido con MLX en Apple Silicon: permite fusionar el adaptador (`mlx_lm.fuse`) y distribuir un modelo único sin sobrecarga de prompt.
- Investigación sobre destilación de políticas agénticas: es un punto de partida reproducible para estudiar cuándo es viable mover el catálogo de herramientas a los pesos.
- Evaluación de robustez frente a herramientas nuevas: sirve como caso negativo para estudios de generalización a esquemas desconocidos (50 % frente al 100 % del base).
- Validación de idioma en agentes bilingües español-inglés, ya que las trayectorias se filtraron por idioma de respuesta correcto.

## Benchmarks y rendimiento

Evaluación del autor sobre un conjunto congelado de 14 tareas × 10 casos, con formulaciones y semillas reservadas y herramientas personalizadas nunca vistas en entrenamiento. Espacios ficticios, hardware Apple M4 con 16 GB, ejecución en LM Studio.

| Configuracion | Tokens de prompt | Exito | Tareas >= 80 % | p50 total |
|---|---|---|---|---|
| Gemma 4 E4B, prompt completo | 13,9k | 55 % | 5 / 14 | 24,5 s |
| Gemma 4 12B, prompt completo | 14,2k | 93 % | 12 / 14 | ~24 s |
| Este adaptador, prompt minimo | 1,4k | 56 % | 4 / 14 | 6,1 s |

Métricas adicionales del adaptador: acierta la primera herramienta el 88 % (base: 62 %); no cita nunca la fuente `[doc:id]` (el base sí lo hace); omite argumentos obligatorios cuando la herramienta no lleva esquema (por ejemplo, `rename_document` sin `title`), no reintenta tras el error y en 3 de cada 10 casos responde como si el renombrado se hubiera producido; con herramientas personalizadas no vistas obtiene 50 % frente al 100 % del base.

## Requisitos de hardware

- El modelo base está cuantizado a 4 bits y el adaptador pesa 0,1 GB, por lo que la inferencia cabe con holgura en Apple Silicon con 16 GB de memoria unificada (medido por el autor en un M4 con 16 GB y LM Studio).
- No se han publicado requisitos de VRAM para GPUs dedicadas; al ser un paquete MLX, la ejecución está orientada a Apple Silicon.
- Latencia medida: p50 total de 6,1 s por tarea con prompt mínimo, frente a 24,5 s con prompt completo en el mismo hardware.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`) o fusión de pesos con `mlx_lm.fuse`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Requisito de cliente: enviar la marca `[doctiling-core e24a47063e1fcd15] mode: dialogue` en el system prompt y los stubs de herramientas núcleo; si el hash del catálogo difiere, el cliente debe volver al prompt completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la misma evaluacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Gemma 4 E4B 4-bit) | LoRA rango 8 sobre base E4B | No disponible (entrenado a 4096) | 56 % exito, 1,4k tokens de prompt, p50 6,1 s | Gemma | Hugging Face, artefacto de investigacion |
| Gemma 4 E4B, prompt completo | E4B | No disponible | 55 % exito, 13,9k tokens, p50 24,5 s | Gemma | `mlx-community/gemma-4-e4b-it-4bit` |
| Gemma 4 12B IT QAT, prompt completo | 12B | No disponible | 93 % exito, 14,2k tokens, p50 ~24 s | Gemma | Recomendado en produccion por el autor |

## Limitaciones y advertencias

- Estado declarado: artefacto de investigación que no alcanza el criterio de entrenamiento y que el autor no distribuye en producción.
- No cita las fuentes `[doc:id]`, requisito de trazabilidad en tareas de lectura que el modelo base sí cumplía.
- Omite argumentos obligatorios de herramientas sin esquema y no reintenta tras el error de herramienta; en 3 de 10 casos afirma haber realizado escrituras que no se produjeron, un riesgo grave en operaciones con efectos.
- Generaliza peor que el base a herramientas personalizadas no vistas (50 % frente a 100 %).
- Dependencia estricta de la marca de catálogo `[doctiling-core e24a47063e1fcd15]`; otro hash exige volver al prompt completo.
- Dataset de destilación no publicado, lo que limita la reproducibilidad y la auditoría de sesgos.
- Licencia Gemma Terms of Use con su Prohibited Use Policy: revisar condiciones para uso comercial.
- El autor advierte explícitamente contra su uso en escenarios donde una acción errónea o una escritura falsamente declarada cause daño.
- No hay datos sobre sesgos, alucinación en texto libre ni desempeño fuera de español e inglés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/doctiling/doctiling-gemma-4-e4b-it-4bit
- Modelo base: https://huggingface.co/mlx-community/gemma-4-e4b-it-4bit
- Terminos de Gemma: https://ai.google.dev/gemma/terms
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
