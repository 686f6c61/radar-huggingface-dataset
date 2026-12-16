# GCSA-AiLab/Qwen3.8-27B-CyberSecurity-LoRA

## Resumen

Qwen3.8-27B-CyberSecurity-LoRA es un adaptador PEFT LoRA de rango 16, de 79.691.776 parametros, publicado por GCSA-AiLab sobre el modelo base GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP, derivado a su vez de Qwen/Qwen3.8-27B. Su proposito declarado es permitir una comparacion controlada en tareas defensivas de ciberseguridad: se entrega al modelo base los mismos registros redactados y reglas de auditoria con y sin el adaptador, y se comparan las lineas temporales generadas, las citas de evidencia y la deteccion de informacion ausente.

El paquete contiene unicamente los pesos del adaptador (0,3 GB en el repositorio, en formato safetensors y libreria peft), por lo que requiere cargar por separado un modelo base compatible. El modelo base es un transformer denso de 27.000 millones de parametros y 64 capas que combina tres capas Gated DeltaNet por cada capa de atencion con compuerta, soporta prediccion multi-token (MTP) y procesa texto, imagenes y video con una ventana de contexto nativa de 262.144 tokens ampliable a 1.000.000 mediante YaRN.

Su relevancia es limitada pero concreta: es un adaptador interno con 14 descargas y sin licencia declarada, pensado para evaluacion de tareas de seguridad defensiva (analisis de logs, auditoria, trazabilidad de evidencia) mas que para despliegue general. La etiqueta `reinforcement-learning` sugiere un ajuste posterior mediante tecnicas de refuerzo, aunque la model card no detalla el algoritmo ni los datos empleados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA (rango 16) sobre un transformer denso de 64 capas con hibrido Gated DeltaNet + atencion con compuerta y prediccion multi-token (MTP) |
| Parametros totales | 79.691.776 en el adaptador; el modelo base tiene 27B |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.000.000 con YaRN (heredado del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con 79.691.776 parametros entrenables, empaquetado con la libreria `peft`. Se aplica sobre el modelo base GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP, que hereda de Qwen/Qwen3.8-27B una arquitectura densa de 64 capas organizadas en grupos de tres capas Gated DeltaNet por cada capa de atencion con compuerta, junto con prediccion multi-token (MTP). El modelo base admite entradas de texto, imagen y video y salidas de texto, codigo o peticiones de llamada a herramientas, con un esfuerzo de razonamiento ajustable por peticion.

La model card etiqueta el adaptador con `reinforcement-learning`, lo que indica que el ajuste se realizo, al menos parcialmente, mediante tecnicas de aprendizaje por refuerzo, pero no se especifica el algoritmo concreto (RLHF, DPO, GRPO u otro), el numero de tokens de entrenamiento, la composicion del dataset ni los hiperparametros del LoRA. El autor indica que la configuracion, las estadisticas de entrenamiento y los archivos archivados se documentan en las guias por idioma del repositorio (ingles, chino simplificado y tradicional, japones, coreano, frances y portugues), no en la model card principal. No se describe ninguna innovacion tecnica adicional propia del adaptador.

## Capacidades

- Generacion de texto y razonamiento con profundidad de razonamiento ajustable por peticion (heredado del modelo base).
- Comprension de imagenes y video, incluyendo lectura de diagramas tecnicos y documentos.
- Generacion de codigo y peticiones de llamada a herramientas (tool calling).
- Planificacion de tareas multi-paso con revision de los siguientes pasos a partir de resultados de herramientas.
- Capacidad especifica del adaptador: analisis defensivo de ciberseguridad, orientado a comparar lineas temporales, citas de evidencia y marcado de informacion ausente sobre registros redactados y reglas de auditoria.
- Capacidades multilingues: no disponibles en la informacion proporcionada (la model card se publica en ocho idiomas, pero no declara los idiomas que domina el modelo).
- Modo de pensamiento explicito: no disponible.

## Casos de uso

- Analisis de registros de seguridad: el adaptador permite procesar registros redactados junto con reglas de auditoria y generar una linea temporal de eventos, citando la evidencia que respalda cada conclusion. El contexto nativo de 262.144 tokens del modelo base permite cargar lotes grandes de logs en una sola pasada.
- Auditoria de cumplimiento normativo: dado un conjunto de reglas y evidencias documentales, el modelo puede senalar que requisitos se cumplen y cuales carecen de informacion, gracias a su capacidad declarada de marcar informacion ausente.
- Evaluacion comparativa de adaptadores: el propio autor propone el uso del LoRA para experimentos controlados A/B (con y sin adaptador) sobre el mismo material, lo que lo hace util en laboratorios que miden el efecto de un ajuste de dominio.
- Triaje de incidentes asistido por agentes: combinando el tool calling del modelo base con el adaptador, se pueden encadenar consultas a fuentes de telemetria y sintetizar el resultado en un informe con citas.
- Revision de configuraciones y documentacion tecnica con imagenes: el modelo base acepta imagenes y video, de modo que el adaptador puede aplicarse a diagramas de red o capturas de paneles de auditoria.
- Formacion y simulacion defensiva: generacion de explicaciones paso a paso sobre procedimientos de respuesta a incidentes a partir de casos redactados, con trazabilidad de la evidencia empleada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para el adaptador: el repositorio ocupa 0,3 GB; el adaptador en si es pequeno, pero la VRAM real la determina el modelo base de 27B.
- Modelo base en precision completa (bf16): aproximadamente 54 GB de VRAM solo para pesos, mas KV cache y activaciones; requiere GPU de clase A100 80 GB o H100.
- Modelo base cuantizado a 8 bits: aproximadamente 27 GB de VRAM; cabe en una RTX 4090 de 24 GB solo con cuantizacion de 4 bits (en torno a 14-16 GB de pesos) o con descarga parcial a CPU.
- GPU recomendadas: H100 o A100 80 GB para contexto largo (262.144 tokens) en bf16; RTX 4090 o A6000 para cuantizacion 4/8 bits con contextos reducidos.
- Opciones de despliegue: al ser un adaptador PEFT, debe cargarse con la libreria `peft` junto al modelo base; el modelo base puede servirse con vLLM o TGI si admiten adaptadores LoRA dinamicos, y con llama.cpp u Ollama solo si existe una conversion GGUF del base (no disponible en la informacion proporcionada).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-CyberSecurity-LoRA (este) | Adaptador de 79,7M sobre base de 27B | 262.144 nativos; 1.000.000 con YaRN | LoRA de ciberseguridad defensiva | No disponible | Hugging Face, 14 descargas |
| Qwen/Qwen3.8-27B | 27B densos | 262.144 nativos; 1.000.000 con YaRN | Modelo general multimodal (texto, imagen, video) | No disponible en la informacion | Hugging Face, modelo oficial |
| GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP | 27B densos | Heredado de Qwen3.8-27B | Base modificada por GCSA con MTP | No disponible | Hugging Face |

No se dispone de datos de rendimiento ni de otros adaptadores de ciberseguridad comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se especifican los terminos de uso comercial ni las restricciones de redistribucion, lo que impide asumir su uso en produccion sin consultar al autor.
- El paquete no incluye el modelo base; es imprescindible obtener un modelo compatible (GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP o Qwen/Qwen3.8-27B) y verificar la compatibilidad de la arquitectura.
- Modelo de muy baja adopcion (14 descargas, 0 likes, creado en noviembre de 2026 y actualizado en diciembre de 2026) y de caracter interno segun el propio autor; no hay validacion externa publicada.
- No se documentan datos de entrenamiento, composicion del dataset ni evaluacion de sesgos; el riesgo de alucinacion en tareas de auditoria es relevante porque el modelo puede citar evidencia inexistente si no se verifica.
- El dominio de ciberseguridad defensiva no exime de riesgo de doble uso: los registros de seguridad contienen datos sensibles y el modelo puede reproducirlos en sus salidas.
- Idiomas soportados no declarados; no se garantiza un rendimiento uniforme fuera del ingles y el chino.
- La ventana de 1.000.000 tokens requiere YaRN y no se indica el impacto en calidad ni el coste de memoria asociado.
- No se especifican tipos de cuantizacion soportados para el adaptador ni el efecto de cuantizar el modelo base sobre la calidad del ajuste.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-CyberSecurity-LoRA
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.8-27B
- Configuracion oficial del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/config.json
- Base GCSA con MTP: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP
- Guia en ingles: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-CyberSecurity-LoRA/blob/main/README.en.md
- Guia en chino simplificado: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-CyberSecurity-LoRA/blob/main/README.zh-CN.md
- Guia en chino tradicional: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-CyberSecurity-LoRA/blob/main/README.zh-TW.md
- Guia en japones: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-CyberSecurity-LoRA/blob/main/README.ja.md
- Guia en coreano: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-CyberSecurity-LoRA/blob/main/README.ko.md
- Guia en frances: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-CyberSecurity-LoRA/blob/main/README.fr.md
- Guia en portugues: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-CyberSecurity-LoRA/blob/main/README.pt.md
