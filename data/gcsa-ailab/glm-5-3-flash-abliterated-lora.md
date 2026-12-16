# GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA

## Resumen

GLM-5.3-Flash-Abliterated-LoRA es un conjunto de adaptadores LoRA publicados por GCSA-AiLab sobre el modelo base zai-org/GLM-5.3-Flash de Z.ai. El propósito declarado es modificar experimentalmente el comportamiento de rechazo (refusal) del modelo base, ofreciendo dos variantes (V1 y V2) que difieren en la distribución de capas editadas para que el usuario pueda comparar cómo cambia la respuesta ante prompts que el modelo original rechazaría.

El modelo base GLM-5.3-Flash es un modelo multimodal nativo (texto, imagen y vídeo como entrada, texto como salida) de arquitectura MoE con 320B parámetros totales y 18B activos por token, 45 capas, ventana de contexto de hasta 1.048.576 tokens y tres niveles de esfuerzo de razonamiento. El adaptador LoRA tiene rango 1 y un tamaño de repo de 0,6 GB, con dos versiones: V1 (143.927.296 parámetros) y V2 (138.618.880 parámetros).

Es relevante ahora porque representa un caso de derivado comunitario no oficial que altera salvaguardas del modelo original, lo que exige evaluación cuidadosa antes de cualquier uso en producción. El paquete contiene únicamente los pesos del adaptador; es imprescindible descargar el modelo base compatible por separado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) sobre transformer, con atención dispersa y lineal; el adaptador es PEFT LoRA de rango 1 |
| Parámetros totales | 320B en el modelo base; adaptador V1: 143.927.296 parámetros, V2: 138.618.880 parámetros |
| Parámetros activos | 18B por token (modelo base) |
| Longitud de contexto | Hasta 1.048.576 tokens (configuración original del modelo base) |
| Tipos de cuantización | No disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptadores LoRA PEFT) |

## Arquitectura y entrenamiento

El modelo base GLM-5.3-Flash emplea una arquitectura MoE con 45 capas; cada capa MoE selecciona 8 de 288 expertos enrutados más un experto compartido. Incorpora atención dispersa y atención lineal para reducir el coste computacional en entradas largas, y fue preentrenado con aproximadamente 30 billones de tokens multimodales. Dispone de tres niveles de esfuerzo de razonamiento configurables.

El adaptador publicado por GCSA-AiLab es un LoRA PEFT de rango 1 que modifica el comportamiento de rechazo del modelo base. Las dos versiones (V1 y V2) se diferencian en la distribución de las capas editadas. No se proporcionan detalles sobre el dataset de entrenamiento del adaptador, el proceso de ajuste ni los hiperparámetros empleados. Tampoco se documenta si hubo RLHF, DPO u otras técnicas de alineación en el modelo base más allá de la mención a los niveles de esfuerzo de razonamiento.

## Capacidades

- Generación de texto, razonamiento y planificación de secuencias de llamadas a herramientas (tool calling) en el modelo base.
- Comprensión multimodal de entrada: texto, imágenes y vídeo, con salida en texto.
- Generación de código a partir de entradas multimodales.
- Tres niveles de esfuerzo de razonamiento configurables en el modelo base.
- Modificación experimental del comportamiento de rechazo mediante los adaptadores V1 y V2.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: mencionado en la model card del modelo base (planificación de llamadas a herramientas), sin detalles adicionales.

## Casos de uso

- Evaluación comparativa de comportamiento de rechazo: cargar el modelo base con V1, con V2 y sin adaptador, fijar prompt y parámetros de muestreo, y comparar qué detalles preserva cada variante. Es el uso principal declarado por el autor.
- Investigación sobre alineación y salvaguardas: estudiar cómo un LoRA de rango 1 modifica la distribución de respuestas ante prompts sensibles, como caso de estudio de robustez de mecanismos de seguridad.
- Análisis de capas editadas: comparar V1 y V2 para entender qué capas del modelo base influyen en el comportamiento de refusal, con fines de interpretabilidad.
- Desarrollo de pipelines multimodales de código: usando el modelo base, interpretar imágenes o vídeo y generar código o planes de llamadas a herramientas para aplicaciones.
- Planificación de agentes con contexto largo: aprovechar la ventana de 1.048.576 tokens del modelo base para tareas de razonamiento multi-paso sobre documentos extensos.
- Bancos de pruebas de seguridad en CI: integrar comparativas base/V1/V2 en pipelines de evaluación para detectar regresiones en filtros de contenido antes de desplegar derivados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador (0,6 GB de repo); el modelo base de 320B totales y 18B activos requiere hardware de clase servidor, sin cifras concretas en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; por el tamaño del modelo base (320B totales) no es esperable que quepa en GPU de consumo en precisión completa.
- Opciones de despliegue: no disponible en la información proporcionada; el adaptador es PEFT LoRA y requiere un framework compatible con LoRA sobre el modelo base.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (adaptadores LoRA de modificación de refusal sobre modelos MoE multimodales de gran escala).

## Limitaciones y advertencias

- Los cambios experimentales en el comportamiento de rechazo pueden alterar las salvaguardas del modelo base; es obligatorio validar las salidas y las medidas de seguridad antes de cualquier uso.
- El paquete contiene solo los pesos del adaptador; sin el modelo base compatible (zai-org/GLM-5.3-Flash) no es funcional.
- Es un derivado comunitario no oficial de GCSA-AiLab, sin respaldo de Z.ai; la calidad y el comportamiento no están garantizados por el autor original.
- Licencia MIT, pero se deben respetar los términos de la licencia upstream del modelo base y la legislación aplicable.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Idiomas soportados y limitaciones de contexto o idioma: no disponible.
- Uso comercial: la licencia MIT lo permite en principio, pero sujeto a los términos upstream y a la validación de seguridad exigida por el propio autor.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA
- Modelo base oficial: https://huggingface.co/zai-org/GLM-5.3-Flash
- Configuración oficial del modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash/blob/main/config.json
- Documentación de Z.ai: https://docs.z.ai/guides/vlm/glm-5.3-flash
- Licencia upstream: https://huggingface.co/zai-org/GLM-5.3-Flash/blob/main/LICENSE
- Guía en inglés: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA/blob/main/docs/en.md
- Guía en chino simplificado: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA/blob/main/docs/zh-CN.md
- Guía en chino tradicional: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA/blob/main/docs/zh-TW.md
- Guía en japonés: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA/blob/main/docs/ja.md
- Guía en coreano: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA/blob/main/docs/ko.md
- Guía en francés: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA/blob/main/docs/fr.md
- Guía en portugués: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA/blob/main/docs/pt.md
- Detalles técnicos (inglés): https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA/blob/main/docs/technical-en.md
- Detalles técnicos (chino simplificado): https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA/blob/main/docs/technical-zh-CN.md
- Carpeta V1: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA/tree/main/V1
- Carpeta V2: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA/tree/main/V2
