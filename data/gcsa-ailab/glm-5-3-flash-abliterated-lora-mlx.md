# GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA-MLX

## Resumen

GLM-5.3-Flash-Abliterated-LoRA-MLX es un conjunto de dos adaptadores LoRA de rango 1 publicados por GCSA-AiLab sobre el modelo base zai-org/GLM-5.3-Flash de Z.ai. No es un modelo independiente: el repositorio, de 0,6 GB, contiene únicamente pesos de adaptador en formato PEFT LoRA pensados para modificarlo (en concreto, según la model card, para alterar el comportamiento de rechazo del modelo base) y comparar el efecto de dos variantes, V1 y V2, que se diferencian en la distribución de capas editadas.

El modelo base es el primer GLM-5 entrenado de forma nativa con múltiples modalidades: acepta texto, imágenes y vídeo y produce texto, con una arquitectura MoE de 320B parámetros totales y 18B activos por token, 45 capas y una ventana de contexto de hasta 1.048.576 tokens. Su pretraining utilizó unos 30 billones de tokens multimodales y combina atención dispersa y atención lineal para reducir el coste de entradas largas, además de ofrecer tres niveles de esfuerzo de razonamiento.

La relevancia de este derivado es experimental: permite medir, con la misma configuración de muestreo, cómo cambia la calidad y la fidelidad de las respuestas al reducir los mecanismos de rechazo del modelo base. La licencia declarada es MIT y el modelo base pertenece a la familia GLM-5 de Z.ai.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No aplica al adaptador (PEFT LoRA de rango 1 sobre el modelo base). El modelo base es un transformer MoE con atención dispersa y atención lineal |
| Parámetros totales | Adaptador: 143.927.296 (V1) y 138.618.880 (V2). Modelo base: 320B |
| Parámetros activos | 18B por token en el modelo base |
| Longitud de contexto | Hasta 1.048.576 tokens en la configuración original del modelo base |
| Tipos de cuantización | No disponible (el repositorio contiene adaptadores LoRA; la model card no detalla cuantizaciones del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Adaptadores PEFT LoRA (requiere modelo base compatible en formato MLX o PEFT) |

Datos adicionales del modelo base: 45 capas, cada capa MoE selecciona 8 de 288 expertos enrutados más 1 experto compartido; entrada de texto, imágenes y vídeo, salida de texto.

## Arquitectura y entrenamiento

Este repositorio no entrena un modelo nuevo, sino que publica dos adaptadores LoRA de rango 1 aplicados sobre GLM-5.3-Flash. La model card indica que el objetivo es comparar cómo cambios en el comportamiento de rechazo afectan a las respuestas: con el prompt y los ajustes de muestreo fijados, se compara el modelo base con V1 y V2 y se observa qué detalles preserva cada uno. Las dos variantes difieren en la distribución de capas editadas, por lo que la selección debe hacerse tras evaluar cada versión frente a los objetivos de evaluación propios.

El modelo base GLM-5.3-Flash fue entrenado con aproximadamente 30 billones de tokens multimodales. Según la model card del adaptador, emplea atención dispersa y atención lineal para reducir el coste de procesar entradas largas, ofrece tres niveles de esfuerzo de razonamiento y puede interpretar texto, imágenes y vídeo para generar código o planificar secuencias de llamadas a herramientas. No se detalla en la información disponible si hubo RLHF, DPO ni otros métodos de alineación, ni la composición exacta del dataset.

## Capacidades

- Generación de texto y razonamiento con tres niveles de esfuerzo de razonamiento configurables en el modelo base.
- Comprensión de imágenes y vídeo como entrada, en combinación con texto, para describir contenido, interpretar capturas o analizar secuencias visuales.
- Generación de código y planificación de secuencias de llamadas a herramientas para aplicaciones.
- Soporte de tool calling y función calling según la model card del modelo base.
- Capacidad multilingüe del modelo base no verificada en la información disponible.
- Los adaptadores modifican experimentalmente el comportamiento de rechazo: reducen la tendencia a rechazar peticiones, lo que cambia el perfil de cumplimiento de instrucciones.
- Comparación experimental: el paquete incluye dos versiones (V1 y V2) con distribuciones de capas diferentes para evaluar el efecto de la modificación.

## Casos de uso

- Investigación sobre comportamiento de rechazo: usar V1 y V2 con el mismo prompt y muestreo para medir cuánto cambia la tasa de rechazo frente al modelo base. Es el uso principal declarado por el autor.
- Evaluación de alineación y seguridad: auditar cómo la reducción de los mecanismos de rechazo afecta a la fidelidad de las respuestas y a la preservación de detalles frente al modelo base.
- Red teaming controlado: generar ejemplos de respuestas ante peticiones límite en un entorno de laboratorio, con revisión humana obligatoria.
- Análisis de preservación de información: comprobar en tareas de resumen o extracción qué hechos mantienen base, V1 y V2, aprovechando la ventana de contexto de hasta ~1M tokens del modelo base.
- Procesado de documentación larga en pruebas de laboratorio: el modelo base admite entradas extensas (texto, imágenes y vídeo), útil para evaluar calidad con contextos de cientos de miles de tokens.
- Experimentación con inferencia local en Apple Silicon: el formato del adaptador está orientado a MLX, lo que permite aplicar el LoRA sobre el modelo base en hardware Apple para prototipado.
- Prototipado de agentes con tool calling: el modelo base planifica llamadas a herramientas; los adaptadores permiten estudiar cómo la reducción de filtros afecta a la disposición a ejecutar acciones.
- Evaluación de calidad multilingüe en laboratorio: usar textos en varios idiomas para comprobar si las modificaciones del adaptador degradan idiomas distintos del inglés (los idiomas soportados no están documentados).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de ningún otro benchmark, ni comparativas cuantitativas entre base, V1 y V2.

## Requisitos de hardware

- El repositorio contiene solo adaptadores (0,6 GB); para inferencia se necesita el modelo base zai-org/GLM-5.3-Flash aparte.
- El modelo base declara 320B parámetros totales y 18B activos por token; la VRAM estimada para inferencia no está disponible en la información proporcionada.
- GPU recomendadas: no disponibles en la documentación consultada; un modelo de 320B totales requiere hardware de centro de datos en la práctica, aunque el número exacto de GPU y la VRAM dependen de la cuantización, datos no disponibles.
- Cabe en GPU de consumo: no disponible. La model card no aporta tamaños cuantizados ni requisitos de memoria.
- Opciones de despliegue: el adaptador está en formato PEFT LoRA y etiquetado MLX, por lo que el destino esperado es MLX en Apple Silicon o un framework PEFT compatible; no se documentan otros backends (vLLM, llama.cpp, Ollama, TGI) en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| GLM-5.3-Flash-Abliterated-LoRA-MLX (V1/V2) | 143,9M / 138,6M de adaptador LoRA (rango 1) sobre base de 320B (18B activos) | Hasta 1.048.576 tokens (modelo base) | MIT | Derivado no oficial de GCSA-AiLab; requiere modelo base; modifica el comportamiento de rechazo |
| zai-org/GLM-5.3-Flash | 320B totales, 18B activos, MoE de 45 capas | Hasta 1.048.576 tokens | MIT (según el enlace a LICENSE del modelo base) | Modelo base oficial de Z.ai, multimodal (texto, imagen y vídeo) y con tres niveles de razonamiento |
| Otros modelos de la misma categoría (p. ej. modelos MoE de ~300B con contexto de 1M) | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

No hay datos de rendimiento publicados para comparar cuantitativamente entre el base y las dos variantes LoRA.

## Limitaciones y advertencias

- Según la model card, el filtrado de seguridad del modelo está significativamente reducido y puede generar contenido sensible, controvertido o inapropiado.
- No es adecuado para audiencias generales, usuarios menores ni aplicaciones que exijan altos requisitos de seguridad.
- No ha recibido una optimización de seguridad rigurosa; no hay garantías de seguridad por defecto y el autor declina responsabilidad sobre las consecuencias de su uso.
- La model card recomienda uso de investigación, pruebas o entornos controlados y desaconseja el despliegue directo en producción o en aplicaciones comerciales orientadas al público.
- Recomienda monitorización en tiempo real y revisión humana de las salidas.
- Los adaptadores de rango 1 pueden degradar la calidad general, la preservación de detalles o el cumplimiento de instrucciones en tareas que no sean de rechazo; el autor sugiere validar V1 y V2 con evaluaciones propias.
- La licencia MIT se declara en la cabecera del repositorio, pero el uso debe respetar también los términos y condiciones del modelo base de Z.ai.
- No hay datos sobre idiomas soportados, sesgos ni benchmarks, lo que limita la verificación de calidad multilingüe y de razonamiento.
- El paquete no incluye pesos del modelo base, de modo que su funcionalidad real depende de la disponibilidad de GLM-5.3-Flash.
- Al ser un derivado no oficial de la comunidad, no cuenta con el respaldo de Z.ai.

## Enlaces

- Repositorio del modelo: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA-MLX
- Directorio de adaptadores V1: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA-MLX/tree/main/V1
- Directorio de adaptadores V2: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA-MLX/tree/main/V2
- Guía de uso en inglés: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA-MLX/blob/main/docs/en.md
- Guía de uso en chino simplificado: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA-MLX/blob/main/docs/zh-CN.md
- Detalles técnicos en inglés: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA-MLX/blob/main/docs/technical-en.md
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Configuración del modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash/blob/main/config.json
- Licencia del modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash/blob/main/LICENSE
- Documentación de Z.ai para GLM-5.3-Flash: https://docs.z.ai/guides/vlm/glm-5.3-flash
