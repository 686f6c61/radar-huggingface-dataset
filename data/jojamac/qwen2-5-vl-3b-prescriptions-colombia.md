# Jojamac/qwen2.5-vl-3b-prescriptions-colombia

## Resumen

Qwen2.5-VL-3B Colombian Prescriptions es un ajuste fino del modelo vision-language Qwen2.5-VL-3B-Instruct, desarrollado por el usuario Jojamac y publicado en Hugging Face. El modelo está especializado en la lectura e interpretación de recetas médicas colombianas, tanto impresas como manuscritas, y en la extracción de información estructurada como nombres de medicamentos, dosis e instrucciones de administración. Su propósito principal es permitir el procesamiento multimodal completamente offline, de modo que los historiales clínicos sensibles no tengan que enviarse a APIs en la nube.

El modelo conserva la arquitectura y el tamaño del Qwen2.5-VL-3B-Instruct original, con aproximadamente 3.000 millones de parámetros, y se ha entrenado mediante la librería Unsloth. Está adaptado al contexto farmacéutico colombiano y a formatos de receta locales. Su huella compacta lo hace apto para despliegue en clínicas con conectividad limitada o en hardware de gama media.

Es relevante ahora porque aborda un caso de uso sanitario real (digitalización de recetas) con requisitos estrictos de privacidad, y demuestra que un modelo de 3B parámetros puede especializarse en una tarea vertical concreta sin depender de infraestructura cloud. Se distribuye con licencia Apache 2.0 y está disponible también una versión GGUF cuantizada a 4 bits para inferencia en CPU y dispositivos edge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (basada en Qwen2.5-VL-3B-Instruct) |
| Parametros totales | Aproximadamente 3.000 millones (heredados del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (version GGUF publicada aparte); el repo principal en safetensors |
| Idiomas soportados | Espanol (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal); GGUF (repo separado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-3B-Instruct, un transformer multimodal que combina un codificador visual con un decodificador de lenguaje. El ajuste fino se realizó con Unsloth, una librería optimizada para entrenamiento eficiente en memoria. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. El ajuste está orientado a una tarea de extracción de información estructurada a partir de imágenes de recetas, con adaptación al naming farmacéutico colombiano y a formatos manuscritos e impresos.

No se documentan innovaciones técnicas adicionales más allá del ajuste fino del modelo base. La model card no detalla hiperparámetros, resolución de imagen de entrada ni estrategia de aumento de datos.

## Capacidades

- Lectura e interpretación de imágenes de recetas médicas (impresas y manuscritas).
- Extracción de información estructurada: nombres de medicamentos, dosis e instrucciones.
- Procesamiento multimodal completamente offline, sin envío de datos a servicios externos.
- Adaptación al contexto farmacéutico colombiano (nombres comerciales y genéricos locales).
- Generación de texto en español.
- Despliegue en entornos con conectividad limitada gracias a su tamaño compacto.
- Versión GGUF cuantizada a 4 bits para inferencia en CPU y dispositivos edge.
- No se documenta soporte explícito de tool calling, agentes o modo de razonamiento extendido.

## Casos de uso

- Digitalización de recetas en clínicas rurales: el modelo procesa imágenes de recetas localmente en un equipo de sobremesa, sin conexión a internet, extrayendo medicamento, dosis y pauta para volcarlos a un sistema de historia clínica.
- Verificación de dispensación en farmacia: se introduce la imagen de la receta y el modelo devuelve los campos estructurados para que el farmacéutico confirme antes de entregar el medicamento, reduciendo errores de transcripción manual.
- Triaje administrativo en aseguradoras: procesamiento por lotes de recetas escaneadas para extraer datos y alimentar sistemas de autorización o auditoría, manteniendo los datos de paciente dentro de la infraestructura propia.
- Asistencia a personal no sanitario: apoyo en la lectura de recetas manuscritas ilegibles mediante la transcripción asistida, siempre con validación posterior por un profesional.
- Investigación clínica y epidemiología: extracción estructurada de datos de prescripción de grandes volúmenes de recetas anonimizadas para análisis de patrones de prescripción.
- Despliegue en hardware de bajo coste: al disponer de versión GGUF de 4 bits, puede ejecutarse en portátiles o mini-PC en consultorios sin GPU dedicada, cubriendo la necesidad de digitalización en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (bf16): en torno a 6-7 GB para los pesos del modelo de 3B, más memoria para el codificador visual y el contexto.
- VRAM estimada con cuantización de 4 bits (GGUF): en torno a 2-3 GB, apta para CPU y GPU de gama baja.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti, RTX 4090 o superiores para inferencia cómoda en bf16; A100/H100 no necesarias por el tamaño del modelo.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superiores en bf16; en GPUs con 6-8 GB mediante cuantización.
- Opciones de despliegue: transformers (según la model card), llama.cpp u Ollama mediante la versión GGUF; vLLM y TGI son compatibles con arquitecturas Qwen2.5-VL, aunque no se documenta su uso en esta ficha.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Qwen2.5-VL-3B Colombian Prescriptions | ~3B | No disponible | Apache 2.0 | Recetas medicas colombianas (vision-language) |
| Qwen2.5-VL-3B-Instruct (base) | ~3B | No disponible en esta ficha | Apache 2.0 | Vision-language general |
| Modelos OCR medicos especializados | No disponible | No disponible | No disponible | Extraccion de documentos medicos |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor indica que es un prototipo de ingeniería para investigación y asistencia de flujo de trabajo; los datos extraídos deben ser verificados siempre por profesionales sanitarios cualificados.
- Riesgo de alucinación en la lectura de recetas manuscritas o de baja calidad de imagen; no debe usarse como única fuente para decisiones clínicas.
- Sesgos potenciales derivados del dataset de ajuste, limitado al contexto colombiano; el rendimiento puede degradarse con recetas de otros países o formatos no vistos.
- Soporte limitado al español; no se garantiza buen rendimiento en otros idiomas.
- No se documentan la longitud de contexto, la resolución de imagen soportada ni los detalles del dataset de entrenamiento.
- Aunque la licencia Apache 2.0 permite uso comercial, el uso en entornos sanitarios exige cumplir la normativa de protección de datos aplicable (por ejemplo, la Ley 1581 de Colombia) y contar con validación humana.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jojamac/qwen2.5-vl-3b-prescriptions-colombia
- Version GGUF (referenciada en la model card): Jojamac/qwen2.5-vl-3b-prescriptions-colombia-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
