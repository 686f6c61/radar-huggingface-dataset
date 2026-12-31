# jschaefer/mevis-qwen08b

## Resumen
mevis-qwen08b es un modelo multimodal de tipo imagen-texto a texto publicado por el usuario jschaefer en Hugging Face, construido a partir de Qwen/Qwen3.5-0.8B como modelo de lenguaje y un codificador de imagen Swin V2 médico procedente del proyecto M3 de Fraunhofer MEVIS. El objetivo declarado es la participación en el Track 2 del benchmark MMBU (Medical Multitask Benchmark for Understanding), orientado a tareas médicas de comprensión visual como la clasificación de células sanguíneas en micrografías teñidas con Giemsa.

El repositorio no contiene pesos en formato estándar de Hugging Face: según la model card, fue generado automáticamente a partir de los ficheros originales y requiere `trust_remote_code` para cargarse. El modelo tiene 845.868.392 parámetros (unos 0,85 mil millones), lo que lo sitúa en la gama de modelos pequeños de visión-lenguaje que pueden ejecutarse en una única GPU consumer en precisión BF16.

Su relevancia actual es acotada: es un checkpoint especializado de investigación con cero descargas y cero likes en el momento de la consulta, con documentación mínima y sin licencia declarada. Resulta útil como referencia para desarrolladores que quieran entender cómo se ensambla un codificador visual médico con un LLM pequeño de contexto multimodal, pero no como un componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo multimodal imagen-texto a texto: codificador de imagen Swin V2 (M3 de Fraunhofer MEVIS) + modelo de lenguaje Qwen3.5-0.8B |
| Parametros totales | 845.868.392 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio distribuye pesos en BF16 y safetensors) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors, con código personalizado (`custom_code`, `mevis_qwen3_5`) |
| Tipo de pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Tamano del repositorio | 1,7 GB |
| Biblioteca | transformers (con `trust_remote_code=True`) |

## Arquitectura y entrenamiento
El modelo sigue un patrón de fusión clásico en visión-lenguaje: un codificador de imagen Swin V2 preentrenado en dominio médico, extraído del framework MedicalMultitaskModeling (M3) de Fraunhofer MEVIS, que proyecta características visuales hacia el espacio de embeddings de un LLM Qwen3.5-0.8B de aproximadamente 0,85 mil millones de parámetros. La model card menciona el uso de `peft`, lo que sugiere que el ajuste sobre el modelo base se realizó con técnicas de adaptación de bajo rango.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del corpus, el uso de RLHF o DPO, ni innovaciones técnicas concretas más allá del propio emparejamiento codificador-LLM. La documentación se limita al ejemplo de inferencia mínima y a la remisión a `MMBU_EVAL.md` para los detalles de evaluación.

## Capacidades
- Comprensión de imagen médica: clasificación y descripción de contenido en imágenes clínicas, con el ejemplo documentado de identificación de tipos de células sanguíneas en micrografías de frotis teñidas con Giemsa.
- Generación de texto multimodal: responde en formato estructurado (por ejemplo, JSON con la clave `answer`) a preguntas sobre la imagen presentada.
- Razonamiento multimodal controlable: el ejemplo de inferencia desactiva el modo thinking mediante `enable_thinking=False` en la plantilla de chat, lo que indica soporte de etiquetas think en el modelo base.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (los idiomas no están documentados).
- Capacidades de visión general (no médica): no documentadas; el diseño está orientado al dominio médico.
- Audio: no soportado según la información disponible.

## Casos de uso
- Clasificación de células sanguíneas en frotis: el modelo acepta una micrografía y una pregunta con opciones (como el caso documentado con la respuesta `{"answer": "lymphocyte"}`), y puede emplearse para prefiltrar o asistir en el recuento diferencial.
- Investigación en benchmarks médicos multimodales: es un candidato directo para evaluar en el Track 2 de MMBU, dado que el repositorio incluye la guía de evaluación `MMBU_EVAL.md` y ejemplos con el dataset público `mmbu/mmbu-public`.
- Prototipado de asistentes clínicos de segunda opinión: al ser un modelo de 0,85 B en BF16 (1,7 GB de pesos), permite iterar rápido en una única GPU para experimentar con preguntas de reconocimiento de tejido o célula.
- Etiquetado asistido de bases de datos de imágenes médicas: se puede usar para generar etiquetas estructuradas en JSON sobre lotes de imágenes, revisándolas después por un especialista.
- Educación y formación sanitaria: integrado en un pequeño cuaderno o demo, sirve para explicar a estudiantes qué tipo de célula aparece en una micrografía y justificar la clasificación.
- Base para ajuste fino en tareas médicas verticales: al estar soportado por `peft` y heredar de Qwen3.5-0.8B, su tamaño manejable permite adaptarlo con LoRA a un catálogo reducido de clases diagnósticas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a `MMBU_EVAL.md` para los detalles de evaluación, pero las puntuaciones concretas no aparecen en los datos proporcionados.

## Requisitos de hardware
- VRAM estimada: en BF16 los pesos ocupan unos 1,7 GB; sumando las activaciones del codificador Swin V2 y del LLM de 0,85 B, cabe holgadamente en una GPU con 6-8 GB de VRAM. Una cuantización a 8 o 4 bits reduciría aún más el requisito, aunque el autor no documenta cuantizaciones.
- GPU recomendadas: cualquier GPU CUDA con soporte BF16; el autor exige explícitamente una GPU CUDA compatible con BF16. Placas como RTX 3060, RTX 4070, RTX 4090, A100 o H100 son adecuadas; las dos últimas son sobredimensionadas para este tamaño.
- GPU consumer: sí, cabe prácticamente en cualquier GPU consumer moderna con al menos 6-8 GB de VRAM.
- Opciones de despliegue: la documentación solo cubre `transformers` (versiones `5.20.2`), `torch==2.14.1`, `torchvision==0.29.1`, `peft==0.21.2` y `opencv-python-headless==5.1.0.95`, junto con Python 3.13 y `trust_remote_code=True`. No se documentan vLLM, llama.cpp, Ollama ni TGI, y el uso de `custom_code` complica la exportación directa a GGUF.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mevis-qwen08b | 0,85 B | no disponible | Médico multimodal (MMBU Track 2) | no disponible | Hugging Face (`jschaefer/mevis-qwen08b`), 0 descargas |
| Qwen/Qwen3.5-0.8B | ~0,8 B (modelo base) | no disponible en la información | Texto multimodal general | no disponible en la información | Hugging Face (modelo base) |
| Qwen2-VL-2B (referencia de gama) | ~2 B | no disponible en la información | Visión-lenguaje general | no disponible en la información | Ampliamente distribuido en Hugging Face |
| LLaVA-1.5-7B (referencia de gama) | ~7 B | no disponible en la información | Visión-lenguaje general | no disponible en la información | Hugging Face |

La comparación no puede cerrarse con datos de rendimiento, porque ni mevis-qwen08b ni sus alternativas tienen aquí cifras de benchmarks disponibles. Lo relevante es que mevis-qwen08b destaca por su codificador médico Swin V2 del proyecto M3 y por estar pensado para MMBU, mientras que las alternativas son modelos de propósito general con distribución mucho más amplia.

## Limitaciones y advertencias
- Carga no estándar: el repositorio usa `custom_code` y exige `trust_remote_code=True`, lo que implica ejecutar código Python del autor del modelo; conviene auditar los ficheros antes de instalar.
- Pesos generados automáticamente: la model card indica que el repositorio se generó con un modelo (GPT-6.3 Astra medium) a partir de pesos originales que no estaban en formato safetensors; puede haber diferencias respecto al checkpoint original.
- Licencia no declarada: al no indicarse licencia, el uso comercial y la redistribución quedan en un limbo legal y requieren contactar con el autor o consultar el modelo base y el proyecto M3.
- Idiomas no documentados: no es posible confirmar el rendimiento en castellano ni en otros idiomas distintos del inglés.
- Longitud de contexto desconocida: no se especifica la ventana máxima del modelo, lo que impide planificar tareas con entradas largas o multiimagen.
- Dominio muy restringido: el ejemplo documentado y el diseño apuntan a clasificación de células sanguíneas en el benchmark MMBU; extrapolar a otras modalidades médicas (radiología, histología general) no está respaldado por datos.
- Sesgo y alucinación: al ser un modelo de 0,85 B ajustado sobre un dominio clínico, es probable que genere respuestas plausibles pero incorrectas ante imágenes fuera de distribución; en un contexto sanitario cualquier salida debe considerar revisión humana.
- Ausencia de tracción: 0 descargas y 0 likes en el momento de la consulta, sin señales de mantenimiento ni contribuciones externas.
- Restriccioens de acceso al dataset: el ejemplo de inferencia depende del dataset `mmbu/mmbu-public`, que requiere solicitar acceso e iniciar sesión en la página del dataset; sin dicho acceso, la demo no funciona.
- Dependencias de versión muy concretas (torch 2.14.1, transformers 5.20.2, peft 0.21.2, Python 3.13), lo que complica la integración en entornos existentes.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/jschaefer/mevis-qwen08b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Proyecto MedicalMultitaskModeling (M3): https://github.com/FraunhoferMEVIS/MedicalMultitaskModeling
- Dataset MMBU public: https://huggingface.co/datasets/mmbu/mmbu-public
- Fichero de evaluación: `MMBU_EVAL.md` dentro del repositorio del modelo
