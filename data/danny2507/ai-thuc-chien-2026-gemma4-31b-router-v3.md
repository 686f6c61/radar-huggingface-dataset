# danny2507/ai-thuc-chien-2026-gemma4-31b-router-v3

## Resumen
Este repositorio no contiene un modelo completo, sino un paquete de adaptadores LoRA sobre el modelo base `google/gemma-4-31B-it`, junto con un enrutador (router) que selecciona un adaptador distinto por cada consulta completa. Lo publica el usuario danny2507 bajo el identificador `ai-thuc-chien-2026-gemma4-31b-router-v3` y está orientado a tareas legales y de documentación en vietnamita, incluyendo procesamiento de imágenes de documentos, señales de tráfico y formularios. La propuesta es un "un modelo base, cinco LoRA y un router", donde cada LoRA se especializa en un grupo de tareas y el router decide, a partir de la media de los embeddings de tokens de Gemma (con un indicador de presencia de imagen), qué adaptador aplicar.

El interés técnico está en el enfoque de especialización por módulos (M1 a M5) en lugar de un único ajuste fino generalista, y en la inclusión de un plugin para vLLM que permite enrutar automáticamente hacia el LoRA adecuado. El autor advierte que la versión v3 no se ha ejecutado aún en GPU y que las puntuaciones publicadas corresponden a cada LoRA evaluado por separado, no al sistema completo a través del router. El router alcanza un 85,4 % de acierto en la selección de módulo sobre 33 120 preguntas de test (92,0 % excluyendo VLegal-Bench), aunque con errores conocidos documentados.

El tamaño del repositorio es de 4,9 GB y solo incluye adaptadores, router y código; el modelo base debe descargarse por separado. La licencia declarada es Apache 2.0, aunque conviene verificar las condiciones del modelo base Gemma, que puede tener términos adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer `google/gemma-4-31B-it`; router lineal sobre media de embeddings de tokens |
| Parametros totales | no disponible (el repositorio contiene solo adaptadores; el modelo base es de 31B) |
| Parametros activos | no aplica (no es MoE; el router selecciona un LoRA por consulta, no por token) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de vLLM usa `--max-model-len 12288`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | vietnamita (vi) |
| Licencia | apache-2.0 (adaptadores); el modelo base Gemma puede tener condiciones propias |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento
El sistema se compone de cinco adaptadores LoRA (r=32, 1 epoch cada uno) entrenados sobre el modelo base Gemma 4 31B IT, más un router consistente en una capa lineal que opera sobre la media de los embeddings de tokens de Gemma, con una bandera adicional que indica si la consulta incluye imagen. El router elige un único adaptador para toda la consulta, por lo que no se trata de un Mixture-of-Experts con mezcla por token. Cada módulo cubre un conjunto de tareas: M1 para preguntas legales en texto con modo de razonamiento activado; M2 para tareas de texto específicas (6.2, 6.3, 6.4); M3 para imágenes de documentos (facturas, localización de regiones, datos personales); M4 para imágenes de tráfico y marcos de vídeo; y M5 para texto y rellenado de formularios. Las consultas que no encajan o que el router deriva por debajo de 0,5 de probabilidad se atienden con el Gemma base sin LoRA.

Los datos de entrenamiento combinan preguntas y respuestas legales públicas, datos sintéticos generados a partir de ellas, el conjunto MC-OCR 2021, VLSP 2025 MLQA-TSR, Zalo DriveQA, preguntas de examen de conducir, imágenes de señales de tráfico y PAP_NER. Cada módulo tiene una configuración propia de inferencia (modo de razonamiento activado o desactivado, número de tokens por imagen y lado mayor de la imagen), que debe respetarse para reproducir las puntuaciones. El autor indica que la versión v3 no se ha probado en GPU y que la validación se ha limitado a comprobaciones en CPU de la capa lineal y de la construcción de entradas.

## Capacidades
- Generación de texto y razonamiento en vietnamita, con modo de razonamiento (etiquetas think) activable por módulo.
- Respuesta a preguntas legales y de procedimiento administrativo (M1).
- Procesamiento de imágenes de documentos: extracción de datos de facturas (MC-OCR), localización de regiones y detección de información personal (M3).
- Análisis de imágenes de tráfico y marcos de vídeo, incluidas marcas temporales y preguntas sobre señales (M4).
- Rellenado de formularios a partir de plantillas y llamada a herramientas (tool calling) en texto (M5).
- Enrutamiento automático por consulta mediante un clasificador lineal sobre embeddings, con umbral de 0,5 para derivar al modelo base.
- Integración con vLLM mediante plugin para seleccionar el LoRA por petición.
- Soporte multilingüe limitado al vietnamita según la model card.

## Casos de uso
- Asistencia legal en vietnamita: el módulo M1 responde consultas de procedimiento y normativa con razonamiento activado, adecuado para despachos que necesiten borradores preliminares.
- Digitalización de facturas: M3 extrae campos de facturas escaneadas (evaluado sobre MC-OCR 2021 con 79,3 % frente a 70,7 % del base), útil en pipelines contables.
- Anonimización de documentos: M3 localiza regiones con información personal (99,3 % en imágenes sintéticas), aplicable a flujos de cumplimiento de protección de datos.
- Revisión de expedientes: M3 y M4 apoyan la comprobación de documentos y marcos de vídeo, con resultados mixtos que requieren validación humana.
- Análisis de imágenes de tráfico: M4 responde preguntas sobre señales y marcas temporales (100 % en marcos simulados), útil en revisión de incidentes.
- Rellenado de formularios y tool calling: M5 completa plantillas y ejecuta llamadas a herramientas, integrable en asistentes administrativos.
- Enrutamiento por tipo de consulta en producción: el plugin de vLLM permite servir un único endpoint que selecciona el LoRA adecuado según el contenido de la petición.

## Benchmarks y rendimiento
Las puntuaciones publicadas corresponden a cada LoRA evaluado por separado, no al sistema completo a través del router.

| Modulo | Conjunto | Preguntas | Base | LoRA |
|---|---|---|---|---|
| M1 | test antiguo v3.3 | 517 | 57,6 | 76,4 |
| M1 | test nuevo v4.1 | 500 | 77,6 | 75,6 |
| M2 | 6.3 (juez) | 146 | 76,0 | 93,8 |
| M2 | 6.4 (juez) | 133 | 54,1 | 73,7 |
| M3 | 1.4 facturas MC-OCR | 150 | 70,7 | 79,3 |
| M3 | 1.6 localización de región | 150 | 30,7 | 100,0 |
| M3 | 6.1 región de datos personales | 150 | 4,0 | 99,3 |
| M3 | 3.5 revisión de expediente | 104 | 58,7 | 57,7 |
| M3 | 4.2 conjunto de expedientes | 104 | 52,9 | 51,0 |
| M4 | 1.7 VLSP | 150 | 84,7 | 88,7 |
| M4 | 3.2 Zalo DriveQA | 150 | 72,0 | 68,7 |
| M4 | 4.1 marcas temporales | 40 | 87,5 | 100,0 |
| M5 | 5.1 rellenado desde imagen | 60 | 98,3 | 96,7 |
| M5 | 7 tool calling | 32 | 100,0 | 100,0 |

El router acierta el módulo en el 85,4 % de 33 120 preguntas y en el 92,0 % al excluir VLegal-Bench. El autor señala que la configuración del router se eligió tras revisar los resultados de versiones anteriores, por lo que la cifra puede estar algo optimista.

## Requisitos de hardware
- El modelo base es de 31B parámetros; en fp16 requiere aproximadamente 62 GB de VRAM solo para pesos, más overhead de KV cache y procesamiento de imágenes.
- GPU recomendadas: A100 80 GB, H100 80 GB o múltiples GPU con tensor parallelism; no cabe en GPU de consumo de 24 GB en precisión completa.
- Cuantización a 8 bits o 4 bits podría permitir su ejecución en GPU de 48 GB o 24 GB respectivamente, aunque no se proporcionan datos de cuantización en la información disponible.
- Despliegue mediante vLLM con el plugin incluido (`vllm serve ./router-v3 --served-model-name aitc --max-model-len 12288 --gpu-memory-utilization .9 --reasoning-parser gemma4`); también existe un script de inferencia por lotes (`infer.py`).
- Latencia y throughput no disponibles; el autor indica que v3 no se ha ejecutado en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| danny2507/ai-thuc-chien-2026-gemma4-31b-router-v3 | Base 31B + 5 LoRA | no disponible | Router de LoRA por consulta, vietnamita, legal y documentos | apache-2.0 (adaptadores) | Hugging Face, 0 descargas |
| google/gemma-4-31B-it | 31B | no disponible | Modelo base generalista multimodal | términos Gemma | Hugging Face |
| Adaptadores LoRA legales en vietnamita | variable | no disponible | Ajuste fino específico por tarea | variable | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos en la información proporcionada.

## Limitaciones y advertencias
- La versión v3 no se ha ejecutado en GPU ni se ha medido el rendimiento del sistema completo a través del router; las puntuaciones son por LoRA aislado.
- El router comete errores documentados: 42 de 43 preguntas del test antiguo 2.1 se envían a M5, que no fue entrenado para esa tarea; la mitad del test 3.4 va a M2; las imágenes de la tarea 5.1 se envían a M3; y 5.3 no siempre vuelve al Gemma base.
- El LoRA M5 entrenado con PAP_NER produce respuestas vacías (`{}`) por un desequilibrio del conjunto, por lo que su puntuación en la tarea 1.1 no es válida.
- El LoRA M2 provoca repeticiones en la tarea 5.3, motivo por el que se deriva al modelo base.
- Varias mejoras se midieron sobre imágenes sintéticas generadas con el mismo procedimiento que el entrenamiento (1.6 y 6.1), lo que puede inflar los resultados.
- El sistema está orientado exclusivamente al vietnamita; no se declara soporte para otros idiomas.
- La licencia Apache 2.0 se aplica a los adaptadores, pero el uso del modelo base Gemma puede estar sujeto a términos adicionales de Google.
- Riesgo de alucinación en respuestas legales: no debe usarse como sustituto de asesoramiento profesional sin revisión humana.
- El repositorio tiene 0 descargas y 0 likes, sin validación externa de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/danny2507/ai-thuc-chien-2026-gemma4-31b-router-v3
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Resultados de búsqueda web: no se han encontrado enlaces relevantes al modelo (el resultado sobre Ingvar Kamprad no guarda relación).
