# Durveshjadhav/firebot-rudra-qwen-lora-merged

## Resumen

FireBot + Rudra Assistant es un modelo de lenguaje de 7.615.616.512 parámetros (≈7,6B) obtenido mediante ajuste fino supervisado con QLoRA sobre Qwen2.5-Coder-7B-Instruct y posterior fusión del adaptador en los pesos base. Lo desarrolla el usuario Durveshjadhav y su propósito es actuar como "memoria de proyecto" para dos iniciativas personales de ingeniería: FireBot, una plataforma robótica autónoma de extinción de incendios (firmware, hardware, visión, mapeo, gestión de energía, simulación, panel de control, audio y coordinación multi-robot), y Rudra, un lenguaje de programación propio con su tooling y su conjunto de datos para LLM.

El modelo no introduce arquitectura nueva: hereda el transformer causal decoder-only de Qwen2.5 con 7,6B parámetros y una ventana de contexto nativa amplia (la model card indica que el entrenamiento se hizo con 2.048 tokens, aunque la arquitectura base soporta contextos mucho mayores). Se distribuye en safetensors de 16 bits (unos 15 GB de repositorio) con licencia Apache-2.0 heredada del modelo base, y está pensado exclusivamente en inglés, con código en C/C++, Arduino, Python y Rudra.

Su relevancia es acotada: no es un modelo de propósito general ni compite en benchmarks abiertos. Es un ejemplo de ajuste fino verticalizado sobre un modelo de código consolidado, útil para quien quiera evaluar cómo se comporta un QLoRA de dominio sobre Qwen2.5-Coder y qué límites prácticos tiene este tipo de especialización (dependencia del código fuente, riesgo de alucinación de constantes, contexto de entrenamiento corto).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (arquitectura Qwen2), ajustado para instrucciones/chat |
| Parámetros totales | 7.615.616.512 (≈7,6B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens usados en entrenamiento; la arquitectura base soporta contextos mayores (longitud nativa exacta no disponible en la información proporcionada) |
| Tipos de cuantización | Base cargada en 4-bit NF4 para QLoRA; pesos publicados en 16-bit; no se documentan GGUF ni otras cuantizaciones |
| Idiomas soportados | Inglés (código en C/C++, Arduino, Python y Rudra) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (16-bit, ≈15 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B-Instruct, un transformer decoder-only causal con atención completa estándar, y se ajusta con QLoRA: la base se carga cuantizada en 4-bit NF4 y se entrena un adaptador LoRA con rango r=16 mediante SFT, calculando la pérdida únicamente sobre los tokens del asistente. Posteriormente el adaptador se fusiona en los pesos base y se guarda en 16 bits, de modo que el repositorio resultante funciona como un modelo autónomo de Hugging Face sin necesidad de cargar el adaptador por separado. El entrenamiento se ejecutó con Unsloth y TRL sobre una GPU NVIDIA Tesla T4 en Kaggle.

Los datos de entrenamiento se generaron de forma automática con un cuaderno creador de datasets que clona los repositorios, recorre los archivos (omitiendo binarios, imágenes, lockfiles, CSV/JSONL y archivos de más de 200 KB), trocea el contenido y genera pares pregunta-respuesta combinando dos estrategias: Q&A basadas en plantillas que extraen hechos exactos del código y Q&A redactadas por el propio modelo base a partir de la lectura del código. La información cubre 15 repositorios del autor (cuatro de Rudra y once de FireBot), aunque la model card advierte que algunos no pudieron descargarse en el momento del entrenamiento y que el conjunto exacto debe consultarse en el registro de ejecución y en `train.jsonl`. No se documentan fases de RLHF ni DPO, ni innovaciones técnicas propias más allá del pipeline de generación de datos y la fusión del adaptador.

## Capacidades

- Generación de texto conversacional en inglés con sesgo hacia las convenciones y el vocabulario de los proyectos FireBot y Rudra.
- Explicación de archivos, módulos y funciones del código del proyecto.
- Enumeración de pines, constantes, valores de configuración y funciones definidas en el firmware y el software.
- Resumen de la estructura y el propósito de un repositorio.
- Respuesta a preguntas del tipo "¿cómo está implementado X?" sobre el código propio del proyecto.
- Asistencia de incorporación ("onboarding"): localizar dónde cambiar la velocidad del motor, qué produce el módulo de visión, etc.
- Capacidad general de código heredada de Qwen2.5-Coder-7B-Instruct, sesgada hacia las convenciones de estos proyectos.
- No se documenta soporte explícito de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento con etiquetas think en la información proporcionada.

## Casos de uso

- Incorporación de nuevos colaboradores al proyecto FireBot: el modelo responde preguntas sobre la estructura de los repositorios y el propósito de cada módulo, reduciendo el tiempo de lectura inicial del código.
- Consulta de firmware y hardware: sirve para localizar pines, sensores y actuadores definidos en `firebot-firmware` y `firebot-hardware`, siempre contrastando la respuesta con el repositorio real.
- Documentación asistida: generar borradores de descripciones de funciones y módulos a partir del código, que luego se revisan manualmente antes de publicarse.
- Exploración del lenguaje Rudra: ayuda a entender la gramática, el compilador/intérprete y el tooling del lenguaje para quienes se aproximan a él por primera vez.
- Asistente de código con sesgo de dominio: al conservar la capacidad de Qwen2.5-Coder, puede proponer código en C/C++, Arduino y Python alineado con las convenciones de estos proyectos.
- Apoyo a la generación de datasets para Rudra: dado que el modelo conoce el repositorio `RUDRA-LLM-Dataset`, puede ayudar a redactar ejemplos y preguntas de entrenamiento sobre el lenguaje.
- Prototipado de preguntas frecuentes internas: desplegado como chatbot local sobre la documentación del proyecto para resolver dudas repetitivas del equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en 16-bit: en torno a 15-16 GB solo para pesos, más overhead de activaciones y caché KV; cómodo en GPUs de 24 GB o más.
- VRAM estimada en 8-bit: aproximadamente 8-9 GB de pesos; en 4-bit, en torno a 4-5 GB, aunque estas cuantizaciones no están publicadas en el repositorio y habría que generarlas.
- GPU recomendadas: A100, H100 o L40S para despliegue concurrente; RTX 4090 (24 GB) para inferencia en 16-bit de un solo usuario; RTX 3090/4080 también viables en 16-bit con margen ajustado.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en 16-bit; en GPUs de 8-12 GB requeriría cuantización a 8 o 4 bits.
- Opciones de despliegue: transformers, text-generation-inference (el modelo declara compatibilidad con endpoints), vLLM; llama.cpp/Ollama requerirían convertir los pesos a GGUF, conversión no publicada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FireBot + Rudra Assistant | ≈7,6B | 2.048 tokens en entrenamiento | Asistente vertical de proyecto (QLoRA sobre Qwen2.5-Coder) | Apache-2.0 | Hugging Face, repositorio marcado como privado por el autor |
| Qwen2.5-Coder-7B-Instruct | ≈7,6B | Contexto nativo largo (valor exacto no disponible en la información proporcionada) | Código e instrucciones de propósito general | Apache-2.0 | Hugging Face, público |
| Modelos de código de 7B de la familia Llama o DeepSeek-Coder | ≈7B | no disponible | Código de propósito general | Licencias específicas de cada familia | Hugging Face, públicos |

La comparación directa con benchmarks no es posible porque el modelo ajustado no publica resultados. Frente a su base, la diferencia es de especialización: el ajuste gana conocimiento del dominio FireBot/Rudra pero no mejora —y probablemente degrada ligeramente— el rendimiento general en tareas ajenas al dominio, además de reducir el contexto efectivo de entrenamiento a 2.048 tokens.

## Limitaciones y advertencias

- No debe usarse para decisiones de seguridad crítica: es un asistente de hobby/ingeniería, no un sistema certificado de seguridad contra incendios.
- Riesgo alto de alucinación en datos concretos (números de pin, voltajes, umbrales, calibraciones): la model card exige verificar siempre contra el repositorio o el hardware real.
- Conocimiento general y factual limitado al corte de Qwen2.5-Coder; el ajuste no añade conocimiento del mundo ni hechos actualizados.
- Contexto de entrenamiento corto (2.048 tokens), lo que puede degradar el comportamiento en conversaciones o archivos largos aunque la arquitectura base soporte más.
- Entrenado solo en inglés; no hay soporte documentado de otros idiomas.
- Repositorio marcado como privado por el autor y entrenado sobre código privado: la model card advierte explícitamente de no cambiar la visibilidad sin revisar la sección de privacidad y seguridad.
- El conjunto exacto de repositorios usados no está cerrado en la documentación; algunos pudieron omitirse en el entrenamiento.
- Licencia Apache-2.0 permite uso comercial, pero el contenido de entrenamiento es privado y su redistribución puede estar restringida por derechos del autor.
- Sin métricas publicadas de evaluación, por lo que no hay garantía cuantificada de calidad frente a la base.
- Riesgo de sesgos heredados del modelo base y del corpus de código del autor, no evaluados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Durveshjadhav/firebot-rudra-qwen-lora-merged
- Repositorio del adaptador (sin fusionar): `Durveshjadhav/firebot-rudra-qwen-lora`
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Base cuantizada usada en el entrenamiento: https://huggingface.co/unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
- Perfil del autor en GitHub: https://github.com/jadhavdurvesh
- Paper referenciado en los tags (arXiv:2409.12186): https://arxiv.org/abs/2409.12186
