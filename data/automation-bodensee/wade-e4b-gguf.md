# automation-bodensee/Wade-E4B-GGUF

## Resumen

Wade E4B es un asistente de IA local orientado a tareas de oficina y gestión de correo electrónico, desarrollado por Automation Bodensee y afinado sobre Gemma 4 E4B (licencia Apache 2.0). El modelo está pensado para integrarse en MailSort, la aplicación de correo del propio fabricante, aunque también puede emplearse como asistente conversacional general. Esta ficha describe la variante GGUF, es decir, la versión cuantizada para inferencia local con llama.cpp, LM Studio u Ollama.

El modelo combina capacidades de texto e imagen (pipeline image-text-to-text), lo que le permite procesar correos con adjuntos visuales o PDF escaneados mediante un proyector de visión opcional. Cuenta con 7.463.013.674 parámetros reales según los pesos en safetensors del modelo base, y se distribuye en cuantizaciones de 4, 5, 6 y 8 bits, además de un mmproj F16 de 1,0 GB para la torre de visión.

Su relevancia actual radica en que ofrece un asistente de correo ejecutable en hardware de consumo (a partir de 8 GB de VRAM con Q5_K_M), con contexto de 32.768 tokens configurable, licencia Apache 2.0 y soporte nativo de alemán e inglés. El entrenamiento se realizó íntegramente on-premises sobre una NVIDIA DGX Spark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Gemma 4 E4B; pesos en formato GGUF |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (configurado en los ejemplos de llama.cpp y Ollama) |
| Tipos de cuantizacion | Q8_0 (8,0 GB), Q6_K (6,2 GB), Q5_K_M (5,7 GB), Q4_K_M (5,3 GB); proyector de visión mmproj F16 (1,0 GB) |
| Idiomas soportados | Aleman (de) e ingles (en) |
| Licencia | Apache 2.0 (sujeta ademas a la licencia Gemma 4) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Gemma 4 E4B, un transformer multimodal de aproximadamente 7,46 mil millones de parámetros. La variante GGUF conserva la arquitectura del modelo base y añade un proyector de visión independiente (mmproj-F16) que habilita la entrada de imágenes y PDF escaneados. No se especifica en la información disponible si emplea atención lineal, decodificación especulativa u otras innovaciones de eficiencia.

El entrenamiento se llevó a cabo íntegramente on-premises sobre una NVIDIA DGX Spark, por parte de Automation Bodensee, con tareas de entrenamiento y evaluación a cargo de @BrainDelay. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo está especializado en clasificación y priorización de correo, detección de phishing y asistencia de oficina, y se distribuye con licencia Apache 2.0 heredada del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno en alemán e inglés.
- Procesamiento de imágenes y PDF escaneados mediante el proyector de visión opcional.
- Clasificación y priorización de correos electrónicos (caso de uso central de MailSort).
- Detección de phishing y correo sospechoso, con matices de precisión según la cuantización.
- Asistencia de oficina: resumen y organización de bandejas de entrada extensas.
- Soporte de plantilla de chat con parámetro `enable_thinking` (etiquetas think) desactivable.
- Compatibilidad con endpoints compatibles con OpenAI (`/v1`) a través de llama.cpp.
- No se documenta soporte explícito de tool calling, function calling ni razonamiento agéntico multi-paso.

## Casos de uso

- Clasificación automática de correo: el modelo puede etiquetar y priorizar mensajes entrantes en MailSort, aprovechando su ajuste específico sobre datos de correo y su contexto de 32.768 tokens para procesar resúmenes de bandeja extensos.
- Detección de phishing: analiza el contenido del mensaje y adjuntos para señalar correos sospechosos; conviene usar Q8_0 o Q6_K, ya que la model card advierte que Q4_K_M pierde precisión en matices de phishing y prioridad.
- Resumen de hilos de correo largos: con 32k de contexto puede condensar conversaciones multi-mensaje y extraer acciones pendientes, útil en asistentes de bandeja de entrada.
- Procesamiento de PDF escaneados y adjuntos de imagen: mediante el mmproj F16 puede extraer información de facturas, albaranes o documentos escaneados adjuntos a correos.
- Asistente de oficina local y privado: al ejecutarse con llama.cpp, LM Studio u Ollama, permite desplegar un asistente sin enviar datos a la nube, adecuado para entornos con requisitos de confidencialidad.
- Integración en aplicaciones de escritorio: el endpoint compatible con OpenAI en `http://localhost:8080/v1` facilita conectarlo a clientes o pipelines existentes sin reescribir la capa de integración.
- Prototipado en hardware de consumo: con Q5_K_M (5,7 GB) cabe en GPUs de 8 GB, lo que permite validar flujos de asistencia de correo en estaciones de trabajo convencionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que todas las mediciones se realizaron con Q8_0 y que las cuantizaciones menores no han sido evaluadas por separado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,0 GB con Q8_0, 6,2 GB con Q6_K, 5,7 GB con Q5_K_M y 5,3 GB con Q4_K_M; añadir ~1,0 GB si se carga el proyector de visión mmproj F16.
- GPU recomendadas: no se especifican modelos concretos; el entrenamiento se realizó en una NVIDIA DGX Spark. Para inferencia local se recomienda cualquier GPU con al menos 8 GB de VRAM para Q5_K_M.
- Cabe en GPU de consumo: sí, con Q5_K_M en GPUs de 8 GB; Q8_0 requiere alrededor de 8 GB o más.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio y Ollama. La model card proporciona comandos para los tres.
- Contexto: configurar `num_ctx` a 32768; el valor por defecto de Ollama (2–4k) es insuficiente para resúmenes largos de correo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparativos en la información proporcionada. A continuación se comparan únicamente parámetros y disponibilidad frente a alternativas genéricas de tamaño similar.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Wade E4B (esta ficha) | 7,46 B | 32.768 | Apache 2.0 | GGUF | Especializado en correo y oficina; de/en; multimodal |
| Gemma 4 E4B (base) | ~7,46 B | no disponible | Apache 2.0 | safetensors | Modelo generalista del que deriva |
| Alternativas generalistas de ~7-8 B | ~7-8 B | variable | variable | safetensors/GGUF | Sin ajuste específico para correo; comparación de rendimiento no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al derivar de Gemma 4 hereda los sesgos del modelo base.
- Riesgo de alucinación: no cuantificado; en tareas de clasificación de correo y phishing conviene validar las salidas con reglas adicionales.
- Idiomas: solo se declaran alemán e inglés; el rendimiento en castellano no está garantizado.
- Precisión según cuantización: la model card advierte que Q4_K_M es menos preciso en matices de prioridad y phishing; para producción se recomienda Q8_0 o Q6_K.
- Contexto: es necesario configurar explícitamente 32.768 tokens; los valores por defecto de Ollama son demasiado pequeños para bandejas extensas.
- Licencia: Apache 2.0, pero sujeta además a la licencia Gemma 4, que puede imponer condiciones adicionales de uso comercial; revisar antes de desplegar en producción.
- Fecha de creación del repositorio: 2026-12-10, según los metadatos de Hugging Face.
- No se documenta soporte de tool calling ni de agentes multi-paso, lo que limita su uso en pipelines agénticos complejos.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/automation-bodensee/Wade-E4B-GGUF
- Modelo base: https://huggingface.co/automation-bodensee/Wade-E4B
- Sitio del desarrollador: https://automation-bodensee.de
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Perfil del autor de entrenamiento: https://huggingface.co/BrainDelay
