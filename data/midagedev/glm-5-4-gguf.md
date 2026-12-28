# midagedev/GLM-5.4-GGUF

## Resumen

GLM-5.4-GGUF (ID `midagedev/GLM-5.4-GGUF`) es una cuantización en formato GGUF del modelo `zai-org/GLM-5.4`, publicada por el usuario midagedev el 25 de diciembre de 2026. Se trata de un modelo MoE de 743.377.032.194 parámetros totales, pensado para ejecutarse íntegramente en una sola GPU consumer de 32 GB (RTX 5090) manteniendo los expertos en memoria del sistema (unos 256 GB de RAM) y leyendo desde SSD. El repo ocupa 240,3 GB y se distribuye en seis partes.

La relevancia de esta cuantización reside en el esquema agresivo y mixto elegido para comprimir un modelo de ~743B parámetros en un espacio manejable por hardware de escritorio: expertos gate/up en IQ2_XXS, expertos down en Q3_K, y tronco de atención y resto en Q4_K, guiado por una importance matrix (imatrix) construida con texto en inglés, coreano y código en formato de chat. El autor es explícito sobre el coste de calidad: no se compara contra los pesos originales, sino contra una cuantización propia más grande (todos los expertos en Q3_K).

Requiere herramientas específicas: bloomery 0.4.16 o superior (la 0.4.15 no abre el archivo) o llama.cpp compilado desde main a partir del 24 de diciembre de 2026, que ya soporta la arquitectura `glm-loop`. El modelo es solo texto, siempre razona antes de responder, y la licencia GLM-5.4 restringe el uso comercial como servicio por encima de un umbral de ingresos sin revisión previa de Z.AI.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (arquitectura `glm-loop` según llama.cpp) |
| Parámetros totales | 743.377.032.194 |
| Parámetros activos | no disponible |
| Longitud de contexto | 262.144 posiciones por defecto en bloomery (163.840 con caché q8_0 y 262.144 completas forzándolo) |
| Tipos de cuantización | Expertos gate/up: IQ2_XXS; expertos down: Q3_K; atención y tronco: Q4_K |
| Idiomas soportados | en, ko, zh |
| Licencia | glm-5.4 (LGPL? no, "other", license_name glm-5.4, enlace LICENSE incluido en el repo) |
| Formato de pesos | GGUF (6 partes, ~240,3 GB en total) |

## Arquitectura y entrenamiento

El modelo base `zai-org/GLM-5.4` es un Mixture-of-Experts con ~743.377 millones de parámetros totales. La cuantización GGUF usa un diseño de precisión mixta tuning por grupo: los expertos en la capa de proyección gate/up se cuantizan a IQ2_XXS (2 bits aprox. con cuantización de código), los expertos en down a Q3_K (~3 bits), y la atención y el resto del tronco a Q4_K (~4 bits). La importance matrix se generó con datos de entrenamiento en inglés, coreano y código, en formato de chat, para guiar el impacto de la cuantización en los patrones de activación relevantes.

La cuantización se hizo desde los pesos originales, no desde otra cuantización previa. La capa de predicción del siguiente token (MTP) del modelo no está incluida porque ningún motor la ejecuta aún desde este formato. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO para el modelo base.

## Capacidades

- Generación de texto y conversación multi-turno.
- Modo de razonamiento: el modelo siempre piensa antes de responder y el parámetro `reasoning_effort` controla la profundidad/longitud del razonamiento.
- Texto únicamente: sin soporte de visión ni audio.
- Idiomas: inglés, coreano y chino.
- Soporte de contexto largo: 262.144 posiciones por defecto en bloomery; probado hasta 120.452 tokens con correcta recuperación de hechos al inicio y al final del prompt.
- No hay información explícita sobre tool calling/función calling ni soporte de agentes en la model card; se ha de asumir como no disponible.

## Casos de uso

- Razonamiento local en una sola RTX 5090: investigadores que quieren ejecutar un modelo ~743B parámetros en su máquina sin GPU de datacenter, usando ~256 GB de RAM para los expertos y la GPU para atención y caché.
- Procesamiento de documentos extensos en inglés, coreano o chino: el contexto de 262.144 tokens permite cargar contratos, informes o libros completos; el caso probado de 120.452 tokens confirma recuperación de hechos en los extremos.
- Resumen y análisis de transcripciones o correos largos en un servidor único: la caché KV en 4 bits (9,9 GB cuando está llena) mantiene el coste de memoria bajo y el rendimiento estable mientras se amplía la conversación.
- Desarrollo de herramientas de búsqueda y chat con contexto largo y bajo coste de hardware: la combinación llama.cpp + `--jinja` + plantillas de chat permite servir un endpoint compatible con clientes OpenAI-like en una máquina de gama alta con 256 GB de RAM.
- Investigación de cuantización y formatos GGUF: el repo documenta con detalle la pérdida de calidad respecto a una cuantización Q3_K de referencia (83,3 % de coincidencia de next token más probable, KL 0,295/0,048, perplejidad 3,19 frente a 2,70), lo que lo convierte en un caso de estudio reproducible.
- Despliegue en entornos con memoria very-veggie de RAM y un SSD: si se dispone de 256 GB de RAM, la latencia de lectura de prompts largos es tolerable (15,2 s para 4.094 tokens; 60 s para 15.998 tokens en bloomery) y la escritura sostenida ronda 13-14 tok/s.
- Experimentación en coreano: el autor reporta que la pérdida de calidad es menor en coreano que en inglés para esta cuantización, por lo que puede servir para prototipos en ese idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos cuantitativos son de calidad de la cuantización frente a la cuantización Q3_K propia del autor:

| Métrica | Este archivo frente a Q3_K propio |
|---|---:|
| Mismo token más probable | 83,3 % (± 0,8) |
| Divergencia KL, media / mediana | 0,295 / 0,048 |
| Perplejidad | 3,19 frente a 2,70 |

Rendimiento de generación (bloomery 0.4.16, una RTX 5090 a 600 W, 251 GiB de RAM, modelo ya cargado):

| Prompt | Tiempo de lectura | Escritura (tok/s) |
|---|---:|---:|
| Chat corto | 1,9 s | 13,5 |
| 510 tokens | 10,5 s | 13,2 |
| 4.094 tokens | 15,2 s | 13,0 |
| 15.998 tokens | 60,0 s | 14,0 |

Con llama.cpp (main en `237d04487`, 32.768 posiciones, `--moe-cache-fit` al 80 % de misses en CPU y caché de 2 GB más pequeña): 12,5 / 12,6 / 12,1 / 12,2 tok/s y lecturas de 6,0 / 11,8 / 16,1 / 51,0 s. A 262.144 posiciones con caché en 8 bits: 7,5 tok/s tras 4.094 tokens y lectura en 48,4 s.

## Requisitos de hardware

- RAM del sistema: ~256 GB para evitar leer expertos de disco (por debajo, la latencia se dispara). Se recomienda SSD; desde disco duro el arranque y la primera respuesta tardan minutos.
- VRAM: la cuantización está pensada para una GPU de 32 GB (RTX 5090). La caché KV en 4 bits ocupa hasta 9,9 GB cuando está llena y solo consume VRAM a medida que la conversación crece.
- GPUs recomendadas: RTX 5090 (32 GB). No se indican otras.
- Despliegue: bloomery 0.4.16+ (`bloomery-serve`) o llama.cpp main posterior a 2026-12-24 (`llama-server` con `--jinja`). Requiere la arquitectura `glm-loop` en el motor.
- Latencia y throughput: ver tabla de benchmarks (13-14 tok/s en bloomery, 12-12,6 tok/s en llama.cpp a 32.768 posiciones).
- Contexto largo: la lectura de un prompt de 120.452 tokens tarda 8 min 12 s; el máximo probado no es el máximo teórico (262.144).

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la búsqueda proporcionada. La model card solo referencia la cuantización Q3_K propia del mismo autor como referencia de calidad, y el modelo base `zai-org/GLM-5.4`. No hay datos para comparar con otros MoE de escala similar.

## Limitaciones y advertencias

- Cuantización muy agresiva: frente al Q3_K propio, solo el 83,3 % de los tokens más probables coinciden; la perplejidad pasa de 2,70 a 3,19. El propio autor recomienda usar una cuantización más grande si hay memoria.
- No está comparada con los pesos originales, solo con otra cuantización hecha por el mismo autor (todos los expertos en Q3_K).
- La pérdida de calidad es mayor en texto de conocimiento en inglés y menor en coreano.
- Requiere ~256 GB de RAM y SSD; con menos memoria, los expertos se leen de disco y el rendimiento cae drásticamente.
- No incluye la capa MTP; no es posible usar decodificación especulativa a partir de este formato.
- Solo texto: no hay visión ni audio.
- Solo tres idiomas oficiales (en, ko, zh); no se garantiza comportamiento en castellano.
- Licencia GLM-5.4: las empresas que ofrecen el modelo como servicio por encima de un umbral de ingresos deben pasar revisión previa de Z.AI. Leer `LICENSE` antes de uso comercial.
- No es un archivo oficial de Z.AI; está publicado por un tercero (midagedev) y las modificaciones consisten únicamente en la cuantización y escritura en GGUF.
- Herramientas mínimas específicas: bloomery 0.4.15 no abre el archivo; llama.cpp debe ser posterior al 24 de diciembre de 2026.
- No hay información sobre tool calling, agentes ni benchmarks estándar en el material disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/midagedev/GLM-5.4-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Motor bloomery: https://github.com/midagedev/bloomery
- Licencia (en el repo): `LICENSE` dentro del propio repositorio de Hugging Face
