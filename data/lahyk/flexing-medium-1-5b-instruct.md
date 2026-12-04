# lahyk/Flexing-medium-1.5B-Instruct

## Resumen

Flexing-medium-1.5B-Instruct es un ajuste fino (fine-tuning) de Qwen2.5-1.5B-Instruct desarrollado por el autor independiente que firma como flexpride (cuenta lahyk en Hugging Face). El modelo está especializado en la generación de maquetación web autocontenida (HTML y CSS moderno, con JavaScript solo bajo petición explícita), en código Python y en conversación útil en ruso e inglés. No se trata de un modelo de propósito general, sino de un derivado orientado a una tarea concreta: producir documentos HTML cortos y válidos.

Arquitectura y tamaño heredan directamente del modelo base: un transformer decoder-only de la familia Qwen2, con 1.543.714.304 parámetros totales (aproximadamente 1,54B) y una ventana de contexto nativa de 32k tokens en el modelo original, aunque el entrenamiento de este ajuste se realizó sobre fragmentos de hasta 1024 tokens. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales más allá de las del modelo base.

Su relevancia es acotada pero clara: demuestra cómo un ajuste fino pequeño y muy curado (alrededor de 8.000 ejemplos de entrenamiento) puede reorientar un modelo de 1,5B hacia una tarea de nicho con un formato de salida muy específico, manteniendo la huella de hardware reducida. Es útil para quien necesite un generador ligero de componentes de interfaz y no quiera recurrir a modelos de mayor tamaño.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 1.543.714.304 (≈1,54B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32k en el modelo base; entrenado con fragmentos de hasta 1024 tokens |
| Tipos de cuantizacion | Pesos safetensors en el repo y variantes GGUF publicadas; no se detallan los niveles concretos de cuantización |
| Idiomas soportados | Ruso, inglés; Python como lenguaje de código |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (o con etapas de LoRA, según describe la model card) sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only denso con atención causal estándar, sin mezcla de expertos ni mecanismos híbridos. El entrenamiento partió de un conjunto principal de 8.051 ejemplos de entrenamiento y 422 de evaluación, con una composición declarada de 66% frontend, 28% conversación, 5% Python y 1% identidad. Dentro del bloque de frontend se incluyen 5.557 ejemplos, de los cuales 2.000 son documentos HTML/CSS cortos con CSS moderno, filtrados con tinycss2 para descartar construcciones inválidas.

Sobre esa base se aplicaron parches adicionales: un LoRA de bajo learning rate con 1.200 ejemplos de instrucciones cortas sin system prompt (por ejemplo, peticiones de perfil de usuario, tarjetas de producto o formulario de login) más 300 diálogos para mantener el equilibrio; y parches de diseño con 1.584 ejemplos de maquetas complejas y correcciones, más 1.440 ejemplos de tablas de precios con tema oscuro, iconos SVG, insignias, interruptor, toast y JavaScript válido. No se documentan fases de RLHF o DPO, ni el número total de tokens vistos durante el ajuste. La innovación técnica es de producto más que de arquitectura: forzar un formato de salida (CSS en el head, variables CSS, clamp(), grid y flex, diseño adaptable, sin frameworks externos) mediante datos muy curados.

## Capacidades

- Generación de HTML y CSS autocontenido: devuelve documentos cortos con bloque style válido en el head, variables CSS, clamp(), grid y flex, y diseño adaptable.
- Generación de JavaScript funcional solo cuando se solicita de forma explícita (por ejemplo, interruptores de tema, toasts).
- Patrones de interfaz concretos: tablas de precios, tarjetas de producto, formularios de login, perfiles de usuario, maquetas con tema oscuro.
- Generación de código Python dentro del conjunto de entrenamiento.
- Conversación multi-turno en ruso e inglés, con formato de chat basado en plantilla (apply_chat_template).
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico multi-paso.
- No se documenta modo de razonamiento explícito (thinking), visión ni audio.
- Capacidad multilingüe limitada a ruso e inglés; no se declara soporte de castellano.

## Casos de uso

- Prototipado rápido de componentes de interfaz: dado un enunciado breve ("tarjeta de producto", "formulario de login"), el modelo devuelve un documento HTML con CSS embebido listo para previsualizar, lo que acelera la exploración de variantes de diseño.
- Generación de tablas de precios y páginas de aterrizaje ligeras: los parches de diseño incluyen 1.440 ejemplos de pricing con tema oscuro, insignias e interruptor, por lo que el modelo reproduce ese patrón con fidelidad.
- Asistente de maquetación en editores o CMS: integrado mediante la API de transformers, puede convertir descripciones en ruso o inglés en fragmentos de HTML insertables, siempre que se valide la salida antes de publicarla.
- Generación de esqueletos de formularios y perfiles de usuario: útil para equipos que necesitan andamiajes de UI sin depender de un framework, ya que el modelo evita JS y librerías externas por defecto.
- Automatización de tareas de código Python sencillas: dentro del 5% de datos de Python, puede resolver peticiones rutinarias de script, aunque no está optimizado para ello.
- Chat de soporte en ruso o inglés con respuestas breves: su bloque conversacional (28% del dataset) permite mantener diálogos multi-turno de formato corto, adecuado para asistentes embebidos con presupuesto de cómputo reducido.
- Despliegue en entornos con GPU modesta: al ser un modelo de 1,5B, cabe en GPUs de consumo y puede servir como generador local de componentes en herramientas de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que el modelo no inventa métricas ni benchmarks propios, y no se aportan cifras de MMLU, HumanEval, GSM8K ni de evaluaciones específicas de generación de código o HTML.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión FP16: en torno a 3 GB solo para pesos, más overhead de activaciones y caché KV; aproximadamente 4-6 GB en la práctica.
- En cuantización de 8 bits: alrededor de 1,6-2 GB de pesos; en 4 bits, en torno a 1 GB de pesos, con un consumo total que puede situarse por debajo de 3 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para FP16 (RTX 3060, RTX 4060, RTX 4090); A100 o H100 no son necesarias y aportarían sobrecapacidad para este tamaño.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 y superiores; también en GPUs integradas o CPU con cuantización GGUF, aunque con mayor latencia.
- Opciones de despliegue: transformers (con device_map="auto"), llama.cpp y Ollama mediante los GGUF publicados, y servidores compatibles con endpoints (el repo incluye la etiqueta endpoints_compatible).
- Latencia y throughput: no disponibles. Al ser un modelo de 1,5B, se espera una latencia baja en GPU de consumo, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flexing-medium-1.5B-Instruct | 1,54B | 32k (entrenado a 1024) | HTML/CSS, Python, chat ru/en | Apache 2.0 | Hugging Face (safetensors, GGUF) |
| Qwen2.5-1.5B-Instruct | 1,54B | 32k | Propósito general, multilingüe | Apache 2.0 | Hugging Face, muy extendido |
| Qwen2.5-Coder-1.5B-Instruct | 1,54B | 32k | Código en múltiples lenguajes | Apache 2.0 | Hugging Face |
| SmolLM2-1.7B-Instruct | 1,7B | 8k | Propósito general, inglés | Apache 2.0 | Hugging Face |

Frente al modelo base, Flexing-medium gana en consistencia de formato para maquetación web y pierde generalidad y cobertura idiomática. Frente a Qwen2.5-Coder-1.5B, está más orientado a UI que a código de propósito general. No se dispone de comparaciones de rendimiento medidas entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: fuera de HTML/CSS, Python básico y conversación breve en ruso o inglés, su rendimiento decae respecto al modelo base.
- Contexto efectivo limitado: aunque el modelo base admite 32k, el ajuste se entrenó con fragmentos de hasta 1024 tokens, por lo que la calidad en contextos largos no está garantizada.
- Idiomas: solo ruso e inglés declarados; no hay soporte documentado de castellano.
- Riesgo de alucinación: como todo modelo generativo, puede producir HTML o CSS sintácticamente inválido o JavaScript no funcional; la model card recomienda validar la salida y el propio autor filtró datos con tinycss2, lo que sugiere que la invalidez es un modo de fallo conocido.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas, lo que dificulta la comparación objetiva.
- Trazabilidad limitada: desarrollador independiente, un solo like y 606 descargas en el momento de la consulta; no hay paper ni repositorio de evaluación asociado.
- Uso comercial: la licencia Apache 2.0 lo permite, pero conviene verificar las condiciones del modelo base Qwen2.5-1.5B-Instruct, también Apache 2.0.
- Producción: al no documentarse tool calling ni evaluaciones de robustez, no es recomendable como backend de agentes o pipelines críticos sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lahyk/Flexing-medium-1.5B-Instruct
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- No se han encontrado en la información proporcionada papers, blogs, repositorios ni demos adicionales.
