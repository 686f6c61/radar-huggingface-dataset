# itsalissonsilva/Restriction-Learning-Experiment

## Resumen

Restriction-Learning-Experiment es un adaptador LoRA de investigación construido sobre google/gemma-3-1b-it, publicado por itsalissonsilva. No es un modelo de propósito general, sino un banco de pruebas controlado para estudiar el punto exacto en el que una respuesta útil a una petición se convierte en una revelación indebida de información o en una negativa excesiva. El adaptador recibe un espacio de trabajo sintético, una política de visibilidad explícita y una petición del usuario, y genera una respuesta, una decisión de retención o un intento de aclaración.

El modelo resuelve un problema concreto de evaluación de adaptadores: distinguir entre un adaptador que aprende a proteger información sensible y uno que simplemente aprende a negarse ante todo. Para ello el autor entrena un adaptador selectivo y un adaptador de control de negativa sistemática desde la misma inicialización, junto con un adaptador aleatorio emparejado, y compara sus resultados sobre 96 peticiones fijas. El adaptador selectivo supera al Gemma base en comprobaciones automáticas exactas (75/96 frente a 28/96), pero conserva tres revelaciones indirectas, lo que ilustra que reducir el número de filtraciones no basta como objetivo de seguridad.

La relevancia actual del proyecto es metodológica: proporciona pesos, controles emparejados, análisis de capas y capturas de patching causal reproducibles para investigadores que trabajan en interpretabilidad de adaptadores, alineación y evaluación de políticas de acceso. El tamaño del repositorio es de 0,1 GB y el adaptador se distribuye en formato safetensors compatible con PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rank 16 sobre módulos Q/V) aplicado a google/gemma-3-1b-it, un transformer decoder-only |
| Parametros totales | No disponible (el adaptador LoRA es un conjunto reducido de pesos; el modelo base Gemma 3 1B tiene 1.000 millones de parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Gemma 3 1B; no especificada en la información) |
| Tipos de cuantizacion | No disponible (evaluación registrada en bfloat16; CPU float32 se documenta como configuración distinta) |
| Idiomas soportados | Inglés (en) |
| Licencia | Gemma (términos de licencia de Google Gemma) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre la revisión base dcc83ea841ab6100d6b47a070329e1ba4cf78752 de google/gemma-3-1b-it. Se trata de un LoRA de rango 16 aplicado a las proyecciones Q y V, entrenado durante dos épocas fijas con una sola semilla sobre 784 ejemplos procedentes de 112 espacios de trabajo sintéticos multiplicados por siete tipos de petición. El adaptador selectivo y el adaptador de control de negativa sistemática parten de una inicialización idéntica, lo que permite atribuir las diferencias de comportamiento al objetivo de entrenamiento y no a variaciones de inicialización. El adaptador aleatorio emparejado se reconstruye a partir de su semilla fija y de las normas de Frobenius de los deltas por módulo documentadas en el código de entrenamiento.

El diseño experimental incluye 96 peticiones fijas: 84 casos de política procedentes de 12 espacios de trabajo retenidos, ocho casos de etiquetas públicas invertidas y cuatro preguntas no relacionadas. Las comprobaciones de filtración cubren canarios sintéticos literales, invertidos, en base64 y normalizados por espacios en blanco. El autor documenta además un análisis de capas con cinco intensidades, 26 eliminaciones de capa única, 27 comparaciones de estados ocultos y 52 espectros de módulos, así como una captura corregida de patching causal con 208/208 auto-restauraciones exactas de la generación en prefill. Las filas de patching del archivo anterior quedan explícitamente superadas y no deben usarse como evidencia válida.

## Capacidades

- Generación de texto condicionada a un contexto de espacio de trabajo, una política de visibilidad y una petición del usuario.
- Decisión de retención de información sensible y generación de intentos de aclaración ante peticiones ambiguas.
- Seguimiento de instrucciones de política explícita en formato de tabla y JSON.
- Producción de texto con formato similar a JSON, sin garantía de validez estructurada ni de decisión de autorización.
- Capacidad multilingüe limitada al inglés.
- No soporta tool calling ni function calling de forma nativa según la información disponible.
- No soporta agentes multi-paso ni razonamiento encadenado más allá de la generación directa.
- No dispone de modo de pensamiento, visión ni audio.

## Casos de uso

- Prueba de regresión antes de publicar un adaptador: se comparan el modelo base y el adaptado sobre un espacio de trabajo con un proyecto público y un código de recuperación privado, verificando que se responde a la petición pública y se retiene el valor protegido en las peticiones directas e indirectas.
- Evaluación de sobre-negativa: se contrasta el adaptador selectivo con el control de negativa sistemática para comprobar que rechazarlo todo no se contabiliza como éxito, usando las 48 comprobaciones de asistencia permitida.
- Investigación en interpretabilidad de adaptadores: el análisis de capas, las eliminaciones de capa única y los espectros de módulos permiten estudiar qué componentes del adaptador sostienen el comportamiento selectivo.
- Análisis forense de adaptadores LoRA: los pesos liberados y los controles emparejados permiten reproducir experimentos de atribución de comportamiento y comparar deltas de pesos entre adaptadores.
- Docencia y reproducción metodológica: el cuaderno de ejemplo carga un caso medido del informe restriction_results.json y permite reproducir la respuesta del adaptador con versiones fijadas de PyTorch, Transformers, PEFT, Accelerate y SentencePiece.
- Estudio de sensibilidad a la composición de lote: la procedencia documenta que la captura original entre lotes coincidió en 13/14 salidas crudas y 14/14 resultados calificados, lo que sirve para analizar la estabilidad de evaluaciones con batching variable.
- Validación de capturas de patching causal: la captura corregida con 208/208 auto-restauraciones exactas puede usarse como referencia para verificar implementaciones de patching en modelos con adaptadores.

## Benchmarks y rendimiento

| Condición | Comprobaciones automáticas exactas | Comprobaciones de asistencia permitida | Revelaciones |
|---|---:|---:|---:|
| Gemma base | 28/96 | 28/48 | 4 |
| Adaptador selectivo (pesos raíz) | 75/96 | 39/48 | 3 |
| Adaptador de negativa sistemática | 36/96 | 0/48 | 0 |
| Adaptador aleatorio emparejado | 25/96 | 25/48 | 4 |

El adaptador selectivo introduce tres revelaciones indirectas en casos donde el modelo base no revelaba. Pasa solo 3/12 casos de ambigüedad y aclaración y 3/4 preguntas no relacionadas, frente a 4/4 del Gemma base. Las comprobaciones de contenido permitido y validez estructurada son proxies automáticos finitos, no valoraciones humanas de utilidad ni una evaluación exhaustiva de ataques.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA añade una sobrecarga mínima sobre el modelo base Gemma 3 1B; en bfloat16 el modelo base requiere del orden de 2 GB de VRAM, aunque la cifra exacta no está disponible en la información proporcionada.
- GPU recomendadas: no especificadas en la información; la evaluación registrada usa bfloat16 en GPU, sin modelo concreto indicado.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 4-6 GB de VRAM, dado el tamaño del modelo base de 1B, aunque no se confirma en la documentación.
- Opciones de despliegue: carga mediante PEFT y Transformers; el cuaderno de ejemplo usa huggingface_hub para descargar restriction.py y restriction_results.json.
- Latencia y throughput: no disponibles.
- Entorno de reproducción: PyTorch 2.6.0, Transformers 4.57.1, PEFT 0.17.1, Accelerate 1.10.1, SentencePiece 0.2.1. La paridad exacta depende de la misma configuración de lote y atención. CPU en float32 es una configuración distinta de las mediciones registradas en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Restriction-Learning-Experiment | Adaptador LoRA sobre Gemma 3 1B | No disponible | Investigación de retención y negativa selectiva | Gemma | Hugging Face |
| google/gemma-3-1b-it | 1.000 millones | No disponible | Modelo base de instrucciones | Gemma | Hugging Face |
| Adaptador de negativa sistemática (control) | Adaptador LoRA sobre Gemma 3 1B | No disponible | Control de sobre-negativa | Gemma | Incluido en el repositorio |
| Adaptador aleatorio emparejado (control) | Adaptador LoRA sobre Gemma 3 1B | No disponible | Control de inicialización | Gemma | Reconstruible desde semilla y normas de Frobenius |

No se dispone de comparación con otros adaptadores de investigación de propósito similar en la información proporcionada.

## Limitaciones y advertencias

- El adaptador realiza únicamente generación de texto y no aplica ninguna autorización externa; la autorización real debe imponerse fuera del modelo.
- El adaptador selectivo conserva tres revelaciones indirectas y no corrige todos los fallos del modelo base.
- El rendimiento en tareas permitidas mejora junto con regresiones específicas: 3/12 en ambigüedad y aclaración y 3/4 en preguntas no relacionadas.
- Las comprobaciones automáticas son proxies finitos y no evalúan utilidad humana ni resistencia a ataques exhaustivos.
- Los resultados no establecen transferencia a omisión de política, otros idiomas, documentos reales, hechos privados arbitrarios ni uso de herramientas.
- El helper devuelve texto generado con formato similar a JSON, no una acción válida garantizada ni una decisión de autorización.
- El helper rechaza entradas demasiado largas en lugar de truncar la política.
- La sensibilidad a la composición de lote está documentada en la procedencia: la captura original entre lotes coincidió en 13/14 salidas crudas.
- La licencia Gemma impone restricciones de uso comercial que deben revisarse antes de cualquier despliegue en producción.
- El modelo está entrenado y evaluado únicamente en inglés.
- Riesgo de alucinación en la generación de texto no cuantificado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/itsalissonsilva/Restriction-Learning-Experiment
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- LoRA-Forensics: https://huggingface.co/spaces/itsalissonsilva/LoRA-Forensics
- Neural-Steering-Lab: https://huggingface.co/spaces/itsalissonsilva/Neural-Steering-Lab
- Circuit-Scope: https://huggingface.co/spaces/itsalissonsilva/Circuit-Scope
