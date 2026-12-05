# HigherElement/a1-text-json-v1

## Resumen

HigherElement/a1-text-json-v1 es un adaptador LoRA de tipo PEFT entrenado mediante supervisión (SFT) sobre el modelo base mistralai/Ministral-3-14B-Instruct-2512-BF16. Lo desarrolla Higher Element Robotics con el objetivo de convertir descripciones técnicas en texto libre en JSON estructurado, extrayendo entidades como brazos robóticos, sus propiedades (fabricante, modelo), cantidades, ubicaciones, relaciones y evidencia asociada. Se trata, por tanto, de un componente especializado de extracción de información para flujos de ingeniería, no de un modelo generalista.

El adaptador es autocontenido: solo requiere descargar los pesos LoRA desde Hugging Face y el modelo base público, sin dependencias de repositorios privados. El repositorio ocupa 0,8 GB y contiene únicamente los pesos del adaptador, no el modelo completo. La versión 1 se ha entrenado exclusivamente con descripciones textuales, no con imágenes, y el autor advierte explícitamente de que no debe usarse para identificación basada en imagen ni para decisiones autónomas sin evaluación independiente.

La relevancia actual del modelo es acotada pero concreta: demuestra un patrón de especialización mediante LoRA de bajo rango (rank 16) sobre un modelo de 14B para una tarea de salida estructurada muy delimitada, con un conjunto de datos pequeño (600 ejemplos) y un coste de entrenamiento bajo (unas 3,4 horas en CUDA). Es un ejemplo útil de adaptación eficiente para extracción de esquemas, aunque con validación limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Mistral 3 (modelo base Mistral3ForConditionalGeneration) |
| Parametros totales | No disponible para el adaptador; el modelo base es de 14B (según su identificador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | El ejemplo de uso emplea cuantizacion 4-bit NF4 con doble cuantizacion (BitsAndBytesConfig); no se documentan otros formatos |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer Mistral 3 de 14B parámetros en formato BF16. El entrenamiento es un SFT con LoRA de rank 16, alpha 16 y dropout 0,0, aplicado a los módulos q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. Se entrenaron 3 épocas (405 pasos) con tasa de aprendizaje 2e-4, scheduler coseno con 20 pasos de calentamiento, batch size 1 por dispositivo y acumulación de gradiente 4, en BF16 con checkpointing de gradiente.

El conjunto de datos consta de 600 ejemplos (540 de entrenamiento y 60 de validación). Los resultados reportados son loss de entrenamiento de 0,0409 a 0,0165, loss de validación de 0,0233 y precisión media por token del 99,26 % en entrenamiento y 99,09 % en validación, con un tiempo de ejecución de aproximadamente 3,4 horas en CUDA. El propio autor advierte de que la precisión a nivel de token no equivale a precisión de extracción de entidades y de que las 600 filas del conjunto requieren revisión humana conductual y factual. No se documentan fases de RLHF o DPO, ni innovaciones técnicas adicionales más allá del ajuste LoRA estándar.

## Capacidades

- Extracción de información de texto técnico a JSON estructurado, con entidades (brazos robóticos), propiedades (fabricante, modelo), cantidades, ubicaciones y relaciones.
- Generación de evidencia y metadatos de incertidumbre junto a los datos extraídos.
- Salida restringida a JSON válido conforme al esquema de salida A1, según el prompt de sistema del ejemplo.
- Integración con el ecosistema transformers y PEFT mediante PeftModel sobre el modelo base.
- No soporta visión: la versión 1 se entrenó solo con texto, no con imágenes.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Inventario de brazos robóticos a partir de documentación técnica: dado un texto como "The workcell contains one Universal Robots UR5e robot arm", el adaptador devuelve un JSON con la entidad, fabricante y modelo, listo para alimentar una base de datos de activos.
- Normalización de fichas de proveedor: procesar descripciones de equipos en lenguaje natural y convertirlas en registros estructurados homogéneos para sistemas de gestión de mantenimiento.
- Extracción de relaciones en documentación de células de trabajo: identificar qué equipo está en qué ubicación y con qué otros elementos se relaciona, aprovechando el campo de relaciones del esquema de salida.
- Enriquecimiento de bases de conocimiento de ingeniería: poblar grafos de conocimiento con entidades y propiedades extraídas de texto, manteniendo la evidencia para trazabilidad.
- Preprocesado para pipelines de datos: usar la salida JSON como paso previo a validación de esquema y revisión humana en flujos ETL de documentación técnica.
- Prototipado de asistentes de ingeniería: integrar el adaptador en una herramienta interna que asista a ingenieros a estructurar descripciones de equipos antes de su revisión.
- Evaluación de técnicas de adaptación LoRA: servir como referencia para equipos que quieran replicar un ajuste de bajo rango sobre un modelo de 14B para tareas de salida estructurada con presupuesto reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta métricas de entrenamiento: loss de entrenamiento de 0,0409 a 0,0165, loss de validación de 0,0233 y precisión media por token del 99,26 % (entrenamiento) y 99,09 % (validación), que no constituyen benchmarks de extracción de entidades ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: el ejemplo oficial carga el modelo base de 14B en 4-bit NF4 con doble cuantización, lo que sitúa el peso del modelo base en torno a 8-9 GB; el adaptador LoRA añade un coste mínimo. En BF16 completo, el modelo base requeriría del orden de 28 GB solo para pesos, más memoria para activaciones y KV cache.
- GPU recomendadas: el autor indica CUDA/BF16-capable GPU; para 4-bit, una GPU de 16 GB o más es un punto de partida razonable; para BF16 completo se necesitan GPU de 40 GB o superiores (A100, H100).
- GPU de consumo: con cuantización 4-bit es plausible en tarjetas de 16-24 GB (por ejemplo, RTX 4090); no se confirma oficialmente.
- Despliegue: el ejemplo usa transformers con PEFT y BitsAndBytes; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El ejemplo de generación usa max_new_tokens=16000 y decodificación greedy (do_sample=False).

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de rendimiento ni comparaciones con otros adaptadores o modelos de extracción de información, por lo que no es posible establecer una comparativa fundamentada.

## Limitaciones y advertencias

- El JSON generado puede diferir del esperado o no ajustarse al esquema requerido por el usuario.
- La validación de esquema no garantiza corrección factual de los datos extraídos.
- La extracción de fabricante y modelo no está verificada de forma independiente.
- No está validado para identificación basada en imágenes; la versión 1 solo se entrenó con texto.
- El autor exige revisión humana antes de cualquier uso en producción o en decisiones posteriores.
- El conjunto de datos es pequeño (600 ejemplos) y todas sus filas requieren revisión humana conductual y factual.
- No se especifican licencia ni idiomas soportados, lo que impide confirmar condiciones de uso comercial.
- El tamaño del repositorio (0,8 GB) corresponde solo al adaptador; es necesario descargar el modelo base de 14B por separado.
- Riesgo de alucinación no cuantificado: no hay evaluación de precisión de extracción de entidades publicada.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/HigherElement/a1-text-json-v1
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
