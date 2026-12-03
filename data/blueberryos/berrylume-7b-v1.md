# blueberryOS/BerryLume-7B-v1

## Resumen

BerryLume-7B-v1 es un adaptador QLoRA de tipo PEFT desarrollado por blueBerryOS que se aplica sobre el decodificador de lenguaje del modelo Qwen2.5-VL-7B-Instruct, con el objetivo de especializarlo en conversaciones en italiano e inglés dentro de la aplicación Berry AI. No se trata de un modelo completo, sino de un conjunto de pesos delta (adaptador) que requiere descargar por separado los pesos del modelo base original de Qwen. El codificador de visión del modelo base se mantuvo congelado durante el entrenamiento.

El adaptador se distribuye en dos formatos: un adaptador PEFT original (`adapter_config.json` y `adapter_model.safetensors`) y una versión en GGUF de precisión F16 (`berrylume-7b-v1-lora-f16.gguf`) compatible con llama.cpp. El volumen real de parámetros del adaptador es de aproximadamente 40,4 millones, muy inferior al del modelo base de 7B sobre el que opera.

Su relevancia es limitada y muy específica: se trata de un ajuste fino de un modelo existente para un producto concreto (Berry AI), con un conjunto de entrenamiento de solo 48 ejemplos y una evaluación held-out de 16 ejemplos. Es útil como referencia de cómo se publica un adaptador LoRA/QLoRA ligero y de cómo se integra en llama.cpp, pero no constituye un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador QLoRA (PEFT) sobre el decodificador de lenguaje de Qwen2.5-VL-7B-Instruct (transformer con vision encoder congelado) |
| Parametros totales | 40.370.176 (solo el adaptador; el modelo base suma ~7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-VL-7B-Instruct) |
| Tipos de cuantizacion | Adaptador en F16 (GGUF); base compatible con Q4_K_M; proyector de visión Q8_0 |
| Idiomas soportados | italiano (it), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT), GGUF (adaptador F16) |

## Arquitectura y entrenamiento

El adaptador se entrena mediante QLoRA sobre el decodificador de lenguaje del modelo Qwen2.5-VL-7B-Instruct, manteniendo congelado el codificador de visión del modelo base. La arquitectura subyacente es un transformer multimodal (Qwen2.5-VL), pero el ajuste se limita a la parte textual. El adaptador resultante se empaqueta como PEFT y se convierte a GGUF F16 para su uso con llama.cpp b12244.

El entrenamiento utilizó la revisión upstream `cc594898137f460bfe9f0759e9844b3ce807cfb5`, con 48 ejemplos de entrenamiento, un conjunto de evaluación separado de 16 ejemplos y una sola época (12 pasos de optimizador) sobre una GPU Tesla T4. La pérdida held-out pasó de 1,5861 antes del entrenamiento a 0,7503 después. El autor advierte explícitamente que estas mediciones no establecen rendimiento general ni mejoras en tareas de visión. No se documenta el número total de tokens de entrenamiento ni la composición detallada del dataset más allá de los checksums incluidos en `training.json`.

## Capacidades

- Generación de texto conversacional en italiano e inglés.
- Conversaciones multi-turno orientadas a la aplicación Berry AI (consultas de referencia nutricional y cálculos MAI, según indica el autor como funciones de la aplicación, no del modelo).
- Capacidades de visión heredadas del modelo base Qwen2.5-VL, aunque el autor señala que no se ha realizado una evaluación multimodal amplia.
- Transcripción de texto presente en imágenes (probado con un fixture que contenía el texto "BERRY 42").
- Respuestas fundamentadas en fuentes (source-grounded prompts) en ambos idiomas, según el smoke test.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.
- No se documenta modo thinking ni capacidades de audio.

## Casos de uso

- Asistente conversacional especializado en nutrición dentro de Berry AI: el adaptador ajusta el tono y el dominio del decodificador para consultas de referencia nutricional en italiano e inglés, aprovechando el contexto del modelo base.
- Despliegue local ligero con llama.cpp: al ser un adaptador F16 de pequeño tamaño, puede cargarse junto con el base Q4_K_M en entornos con recursos limitados usando `llama-server` con `--lora`.
- Transcripción de texto en imágenes de etiquetas o envases: el modelo base aporta visión y el adaptador mantiene la conversación en el dominio del producto; útil para leer códigos o nombres en fotos.
- Prototipado rápido de asistentes bilingües italiano/inglés: sirve como ejemplo de pipeline QLoRA + GGUF para equipos que quieran replicar el flujo con sus propios datos.
- Respuestas fundamentadas en documentación propia: los prompts source-grounded probados sugieren uso en sistemas de preguntas y respuestas sobre fuentes proporcionadas.
- Integración en aplicaciones de escritorio o servidores sin GPU dedicada: el smoke test se realizó en CPU x86-64 con llama.cpp, lo que permite desplegarlo en hardware modesto.
- Base para experimentación académica sobre ajuste fino de modelos multimodales con pocos ejemplos: el repositorio incluye métricas y checksums que facilitan la reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta la pérdida held-out (1,5861 antes y 0,7503 después del entrenamiento) sobre un conjunto de 16 ejemplos, y advierte que estas cifras no demuestran rendimiento general.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base. Con Q4_K_M del base de 7B y el proyector Q8_0, se estima en torno a 5-6 GB, aunque no se proporciona una cifra oficial en la información disponible.
- GPU recomendadas: el entrenamiento se realizó en una Tesla T4. Para inferencia, cualquier GPU con al menos ~6-8 GB de VRAM puede ejecutar el base cuantizado; no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más al usar el base en Q4_K_M, aunque no se confirma con mediciones publicadas.
- Opciones de despliegue: llama.cpp (versión b12244 o superior) con `llama-server`, cargando el base GGUF, el proyector de visión y el adaptador con `--lora`. También es posible usar el adaptador PEFT con la librería `peft` sobre el modelo base original.
- Latencia y throughput: no disponible. El smoke test se ejecutó en CPU x86-64 sin cifras de rendimiento publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| BerryLume-7B-v1 | 40,4 M (adaptador) + base 7B | no disponible | Apache-2.0 | safetensors, GGUF | Adaptador QLoRA bilingüe it/en sobre Qwen2.5-VL-7B |
| Qwen2.5-VL-7B-Instruct | ~7B | no disponible en esta ficha | Apache-2.0 | safetensors, GGUF | Modelo base multimodal completo, sin especialización |
| Adaptadores LoRA genéricos sobre Qwen2.5 | variable | no disponible | según autor | safetensors, GGUF | No hay comparación directa publicada con este adaptador |

No se dispone de datos de rendimiento comparativo entre BerryLume y alternativas, por lo que la comparativa se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- El adaptador requiere descargar los pesos del modelo base Qwen2.5-VL-7B-Instruct por separado; no es autónomo.
- Entrenamiento con solo 48 ejemplos y 12 pasos de optimizador: riesgo alto de sobreajuste y de generalización limitada.
- El autor advierte que el modelo puede identificar erróneamente lo que ve, incluidos alimentos y envases; conviene verificar afirmaciones importantes con las imágenes o registros originales.
- La evaluación multimodal amplia queda pendiente según el propio autor.
- Idiomas limitados a italiano e inglés; no se documenta soporte de castellano.
- Riesgo de alucinación inherente al modelo base, no mitigado de forma documentada.
- Las funciones de referencia nutricional y cálculos MAI pertenecen a la aplicación Berry AI, no al modelo; la generación y edición de imágenes requieren un motor aparte.
- Licencia Apache-2.0 permite uso comercial, pero debe respetarse también la licencia del modelo base (Apache-2.0).
- No se documentan sesgos específicos ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/blueberryOS/BerryLume-7B-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- GGUF del base (ggml-org, revisión 508edd0): https://huggingface.co/ggml-org/Qwen2.5-VL-7B-Instruct-GGUF/tree/508edd0
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
