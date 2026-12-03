# clouddevaakash/murmur-cleanup-1.2b-gguf

## Resumen

Murmur Cleanup 1.2B (GGUF) es una compilación cuantizada en formato GGUF de un ajuste fino del modelo LiquidAI/LFM2.5-1.2B-Instruct, desarrollado por el usuario clouddevaakash. El modelo está especializado en una tarea muy concreta: limpiar dictados de voz, es decir, transformar transcripciones en bruto en texto pulido, con soporte para modos predefinidos (correo electrónico, notas, prompt), tono formal y vocabulario específico. Forma parte de la aplicación Murmur, una herramienta de dictado gratuita, offline y privada para Windows que ejecuta el modelo localmente mediante llama.cpp a través de LLamaSharp.

El modelo parte de la arquitectura LFM2 de LiquidAI, con 1.170.340.608 parámetros totales, y se ha obtenido mediante un ajuste fino con LoRA de rango 64 (QLoRA, 3 épocas) sobre datos de limpieza de dictados de Murmur. El adaptador se fusionó en fp16 y el resultado se convirtió a GGUF Q8_0 con llama.cpp. El repositorio ocupa 1,2 GB y contiene un único archivo de pesos.

La relevancia de este modelo radica en su enfoque práctico: no compite en capacidades generales, sino que resuelve un problema de producto concreto con un modelo pequeño que cabe en un portátil y se ejecuta sin conexión. Su licencia LFM Open License v1.0 permite uso comercial bajo umbral de ingresos, y su integración en una aplicación de escritorio demuestra un patrón de despliegue de IA local para tareas de post-procesado de voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (transformer, según modelo base LiquidAI/LFM2.5-1.2B-Instruct) |
| Parametros totales | 1.170.340.608 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (el modelo base LFM2.5-1.2B-Instruct; la model card no especifica el contexto en esta ficha) |
| Tipos de cuantizacion | Q8_0 (GGUF); el modelo base admite otras cuantizaciones vía llama.cpp |
| Idiomas soportados | en (inglés) |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | GGUF (archivo `murmur-cleanup-1.2b-Q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura LFM2 de LiquidAI, un transformer de 1.170 millones de parámetros. Sobre el modelo base LiquidAI/LFM2.5-1.2B-Instruct se aplicó un ajuste fino supervisado con LoRA de rango 64 en modalidad QLoRA durante 3 épocas, utilizando los datos de limpieza de dictados de la aplicación Murmur (run de entrenamiento `lf1-o5-lfm12-s3409`). El adaptador se fusionó en el modelo base en fp16 mediante `merge_and_unload(safe_merge=True)` de la librería peft, y el resultado sin cuantizar se convirtió a GGUF Q8_0 con `convert_hf_to_gguf.py --outtype q8_0` de llama.cpp (commit `c7fc50941`).

La model card documenta una verificación de integridad: al cuantizar la fusión fp16 a MLX 4-bit (group size 32) se reproduce byte a byte el `model.safetensors` del modelo MLX publicado, lo que confirma que la fusión es la misma. También se declara una paridad con el modelo MLX: 44 de 50 entradas sintéticas producen salidas greedy idénticas en los cinco modos; de las 6 restantes, 1 cambia el significado (una salida en modo Prompt añade una frase no pronunciada) y 5 son equivalentes o mejores. La inferencia usa temperatura 0, plantilla de chat LFM2.5 (`<|startoftext|>` + ChatML, sin bloque think) y un máximo de 512 tokens nuevos.

## Capacidades

- Limpieza de dictados: transforma transcripciones en bruto en texto pulido y legible.
- Modos predefinidos de reescritura: `email`, `notes` y `prompt`, seleccionables mediante cabeceras en la entrada.
- Control de tono: cabecera `[tone: formal]` para estilo profesional.
- Vocabulario personalizado: cabecera `[vocab: a; b]` con hasta 12 términos.
- Contexto de pantalla: cabecera `[screen: ...]` con hasta 400 caracteres de contexto visible (nunca combinada con `[mode:]`).
- Generación de texto conversacional (pipeline text-generation, tag conversational).
- Compatible con endpoints (tag `endpoints_compatible`).
- Ejecución local offline mediante llama.cpp / LLamaSharp.
- Capacidades multilingües: limitadas al inglés (`en`).
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking: no aplica (la plantilla de chat no incluye bloque think).
- Visión y audio: no disponible (el modelo procesa texto; la captura de voz la realiza la aplicación Murmur).

## Casos de uso

- Limpieza de dictado en la aplicación Murmur: el modelo recibe la transcripción en bruto y devuelve el texto limpio, ejecutándose localmente en Windows mediante LLamaSharp. Es su caso de uso principal y para el que fue entrenado.
- Redacción de correos a partir de dictado: con la cabecera `[mode: email]`, el modelo reescribe el texto dictado con formato y estilo de correo electrónico, adecuado para profesionales que redactan por voz.
- Generación de prompts por voz: con `[mode: prompt]`, convierte una idea dictada en un prompt estructurado para modelos generativos, útil en flujos de trabajo con IA.
- Toma de notas rápida: con `[mode: notes]`, transforma un dictado desordenado en notas concisas y organizadas.
- Adaptación de tono en comunicaciones: con `[tone: formal]`, ajusta el registro del texto dictado para contextos profesionales, sin necesidad de reescribir manualmente.
- Corrección de vocabulario técnico: con `[vocab: ...]` (hasta 12 términos), el modelo respeta nombres propios, jerga o acrónimos específicos del usuario, reduciendo errores de transcripción.
- Dictado contextualizado con pantalla: con `[screen: ...]` (hasta 400 caracteres), el modelo usa el contexto visible para desambiguar el texto dictado, por ejemplo al dictar referencias a un documento abierto.
- Despliegue en aplicaciones de escritorio offline: al ser un GGUF Q8_0 de 1,2 GB, puede integrarse en aplicaciones locales que requieran privacidad total, sin enviar datos a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card únicamente documenta una comparación de paridad con el modelo MLX: 44 de 50 entradas sintéticas con salida greedy idéntica en los cinco modos, 1 divergencia con cambio de significado y 5 equivalentes o mejores. No se proporcionan métricas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q8_0 ocupa 1.246.257.120 bytes (aproximadamente 1,16 GiB); la VRAM necesaria ronda esa cifra más el overhead de contexto y de llama.cpp.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cualquier GPU consumer con al menos 2-3 GB de VRAM libre debería poder cargarlo.
- Cabe en GPU consumer: sí, previsiblemente en GTX 1060 6 GB, RTX 3050, RTX 4060 y superiores, así como en equipos con CPU y RAM suficiente (el modelo está pensado para ejecutarse en Windows mediante LLamaSharp).
- Opciones de despliegue: llama.cpp (vía LLamaSharp en la aplicación Murmur); el formato GGUF es compatible con otros runners de llama.cpp como Ollama o servidores compatibles con GGUF, aunque la model card solo menciona llama.cpp/LLamaSharp.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Murmur Cleanup 1.2B (GGUF) | 1.170.340.608 | no disponible | GGUF Q8_0 | LFM Open License v1.0 | Limpieza de dictados |
| LiquidAI/LFM2.5-1.2B-Instruct (base) | ~1.2B | no disponible | safetensors, GGUF | LFM Open License v1.0 | Instrucciones generales |
| clouddevaakash/murmur-cleanup-1.2b-fp16 | 1.170.340.608 | no disponible | safetensors (fp16) | LFM Open License v1.0 | Limpieza de dictados (misma fusión) |
| clouddevaakash/murmur-cleanup-1.2b (MLX) | 1.170.340.608 | no disponible | MLX 4-bit | LFM Open License v1.0 | Limpieza de dictados (misma fusión, para Apple) |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estas variantes en la información proporcionada. Las alternativas de la misma categoría (modelos pequeños especializados en post-procesado de texto) no están documentadas en la información disponible.

## Limitaciones y advertencias

- Idioma: el modelo solo soporta inglés (`en`); no se ha entrenado ni evaluado para castellano u otros idiomas.
- Especialización estrecha: está entrenado para limpieza de dictados con un formato de entrada concreto (cabeceras `[tone:]`, `[mode:]`, `[vocab:]`, `[screen:]`); su uso fuera de ese formato puede degradar la calidad.
- Riesgo de alucinación: la propia model card documenta una divergencia en la que el modo Prompt añade una frase que no fue pronunciada; en producción conviene validar las salidas en modo Prompt.
- Restricciones de licencia: LFM Open License v1.0 permite uso comercial solo a organizaciones por debajo del umbral de ingresos indicado en la licencia; es necesario revisar el archivo `LICENSE` antes de un uso comercial.
- Dependencia del ecosistema: el despliegue documentado es llama.cpp/LLamaSharp para Windows; no se documentan otras integraciones.
- Contexto y longitud de salida: la model card limita la generación a 512 tokens nuevos y el contexto de pantalla a 400 caracteres; dictados más largos pueden requerir fragmentación.
- Sesgos: no se documentan sesgos específicos en la información proporcionada; al derivar de un modelo base general, puede heredar sesgos de este.
- Verificación de integridad: el autor publica el SHA-256 del archivo GGUF; conviene comprobarlo tras la descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/clouddevaakash/murmur-cleanup-1.2b-gguf
- Modelo fuente (fusión fp16): https://huggingface.co/clouddevaakash/murmur-cleanup-1.2b
- Modelo fp16 publicado: https://huggingface.co/clouddevaakash/murmur-cleanup-1.2b-fp16
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Aplicación Murmur: https://murmurdictation.com
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
