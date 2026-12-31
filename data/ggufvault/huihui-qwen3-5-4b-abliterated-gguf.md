# ggufvault/Huihui-Qwen3.5-4B-abliterated-GGUF

## Resumen
Repositorio de cuantizaciones GGUF estáticas (Q6_K, Q5_K_M, Q4_K_M y Q8_0) del modelo Huihui-Qwen3.5-4B-abliterated, una variante "abliterated" (censura eliminada mediante intervención sobre las direcciones de rechazo) del Qwen3.5-4B de Qwen. Lo publica el usuario ggufvault, que actúa exclusivamente como cuantizador sobre el modelo base huihui-ai/Huihui-Qwen3.5-4B-abliterated, a su vez derivado de Qwen/Qwen3.5-4B.

La relevancia práctica de este repositorio no es arquitectónica sino logística: empaqueta un modelo multimodal (imagen-texto a texto, con proyector de visión separado `mmproj`) en formato GGUF consumible por llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con cuantizaciones de 4 a 8 bits y una plantilla de chat ChatML compatible con razonamiento y con llamadas a herramientas.

El repositorio ocupa 10,1 GB, incluye los ficheros del proyector de visión y suma 1.379 descargas y 1 me gusta en el momento de la consulta. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con proyector de visión) |
| Parámetros totales | 4,54B según la model card; 4.205.751.296 pesos en metadatos del Hub |
| Parámetros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-quants estáticas); la variante iQuant (IQ4_NL, IQ4_XS, IQ3_M y otras) está en el repositorio hermano -i1-GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con fichero `mmproj` para visión) |
| Librería | transformers |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), 7.756 caracteres, `--jinja` |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Pipeline | image-text-to-text |
| Tamaño del repositorio | 10,1 GB |

## Arquitectura y entrenamiento
La arquitectura subyacente es `Qwen3_5ForConditionalGeneration`, el modelo condicional multimodal de la familia Qwen3.5 de Qwen (Alibaba). Se trata de un transformer de 4,54B de parámetros con soporte de entrada de imagen y vídeo, según la plantilla Jinja embebida en el GGUF, que contempla tokens especiales `<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>` y `<|vision_end|>`, además de bloques `<tool_call>`. La plantilla consta de 7.756 caracteres y está copiada literalmente del modelo base huihui-ai.

Sobre el entrenamiento original de Qwen/Qwen3.5-4B (datos, número de tokens, fases de preentrenamiento, SFT y RLHF/DPO) no hay información en la documentación proporcionada: la model card remite a las figuras de benchmarks del modelo upstream sin detallarlas. La variante "abliterated" de huihui-ai aplica el método de abliteration, que identifica la dirección en el espacio de activaciones asociada al rechazo y la resta o proyecta fuera de los pesos, de forma que el modelo reduce sus negativas a peticiones sensibles sin un reentrenamiento completo; los detalles concretos de esa intervención tampoco están disponibles aquí.

La capa específica de este repositorio es la cuantización: conversión estática con K-quants mediante llama.cpp, calibrada con un corpus propio denominado `bartowski_v6` (GGUFVault v6 Hybrid, mezcla de chat, herramientas, código y cadena de pensamiento) compuesto por `bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Esta mezcla estratificada busca preservar el rendimiento en conversación multi-turno, llamadas a funciones, matemáticas con razonamiento y código tras la cuantización.

## Capacidades
- Generación de texto conversacional multi-turno con plantilla ChatML.
- Comprensión de imágenes y vídeo en entrada (pipeline image-text-to-text), con proyector de visión en formato `mmproj`.
- Razonamiento en modo "thinking": la plantilla se etiqueta como Thinking-Ready y el formato contempla turnos de razonamiento previos a la respuesta (etiquetas think).
- Llamada a herramientas y funciones: la plantilla incluye la sección `# Tools`, serialización JSON de herramientas y salida `<tool_call>` con `{"name": ..., "arguments": ...}`.
- Cadena de pensamiento y resolución de problemas matemáticos, reforzada por la calibración con gsm8k.
- Generación de código, con calibración específica sobre instrucciones de Python.
- Capacidades de agente multi-paso: el formato de herramientas y la compatibilidad con endpoints permiten orquestación con bucles de llamadas a funciones.
- Idiomas: no disponibles en la documentación; no se declara cobertura multilingüe específica.

## Casos de uso
- Asistente conversacional local sin conexión: el modelo cabe en GPU de consumo en Q4_K_M y puede servirse con Ollama o llama.cpp para chat multi-turno en escritorio, con privacidad total de los datos al no salir de la máquina.
- Análisis de capturas y documentos escaneados: al aceptar imagen en entrada (image-text-to-text con `mmproj`), puede integrarse en un flujo que reciba capturas de pantalla o fotos y devuelva texto estructurado, por ejemplo extracción de campos de facturas o lectura de paneles.
- Automatización de agentes con herramientas: la plantilla de chat define el protocolo `<tool_call>` y la inyección de JSON de herramientas, lo que permite conectar el modelo a funciones locales (consulta de bases de datos, envío de correo, ejecución de scripts) en un bucle de razonamiento multi-paso.
- Copiloto de código en editor o CI: su calibración incluye instrucciones de código Python y la plantilla admite tool calling, por lo que puede usarse para sugerencias, generación de pruebas unitarias o revisión de parches dentro de un pipeline local sin coste de API.
- Tutor de matemáticas paso a paso: el modelo está entrenado en cadena de pensamiento y calibrado con gsm8k, así que puede mostrar el desarrollo de problemas aritméticos y algebraicos elementales en un chat educativo.
- Prototipado de investigación sobre alineación y censura: al ser una variante abliterated con licencia Apache 2.0 y pesos abiertos cuantizados, sirve para estudiar el efecto de la eliminación de direcciones de rechazo sobre comportamiento, sesgos y seguridad frente a un modelo alineado equivalente.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece Q8_0, Q6_K, Q5_K_M y Q4_K_M con el mismo corpus de calibración, lo que facilita medir la degradación de calidad por nivel de compresión en tareas de chat, código y matemáticas.

## Benchmarks y rendimiento
La model card indica que las figuras de benchmarks del modelo base se copiaron directamente de Qwen/Qwen3.5-4B, pero no se aportan cifras numéricas en el texto proporcionado; solo se enlaza una imagen externa (`qwen3.5_small_size_score.png`) cuyos valores no están disponibles. No se han publicado resultados de benchmarks en la información disponible para esta cuantización.

| Benchmark | Este modelo (GGUF) | Qwen3.5-4B base | Notas |
|---|---|---|---|
| MMLU | No disponible | No disponible (figura sin cifras) | Referencia en imagen externa |
| HumanEval | No disponible | No disponible | — |
| GSM8K | No disponible | No disponible | Usado solo como corpus de calibración |
| Cualquier otro | No disponible | No disponible | — |

## Requisitos de hardware
- VRAM estimada para inferencia (4,54B parámetros, sin contar el proyector de visión): aproximadamente 2,8-3,0 GB en Q4_K_M, 3,5-3,9 GB en Q5_K_M, 4,0-4,5 GB en Q6_K y 5,2-5,6 GB en Q8_0, más 1-2 GB de margen para la caché KV y el contexto.
- El fichero `mmproj` de visión añade un consumo adicional de cientos de megabytes en memoria, no cuantificado en la documentación.
- GPU recomendadas: cualquier GPU con 8 GB o más (RTX 3060 Ti, RTX 4060, RTX 4070) maneja cómodamente las cuantizaciones de 4 a 6 bits con contexto moderado. Para contextos largos y Q8_0 conviene partir de 12 GB (RTX 3060 12GB, RTX 4070 Ti, RTX 4080). En entornos de servidor, A100, H100 o L40S ofrecen muchísimo margen y priorizan throughput.
- Cabe en GPU de consumo: sí, en toda la gama con al menos 6-8 GB de VRAM; en 6 GB solo con Q4_K_M y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y el formato GGUF es también compatible con servidores que aceptan endpoints de estilo OpenAI. La plantilla requiere `--jinja` para aprovechar herramientas y visión.
- Latencia y throughput: no disponibles; no se han publicado mediciones en la documentación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-Qwen3.5-4B-abliterated-GGUF (este) | 4,54B | No disponible | Sin cifras publicadas | Apache 2.0 | Abierto (Hugging Face) |
| huihui-ai/Huihui-Qwen3.5-4B-abliterated | 4,54B | No disponible | Sin cifras publicadas | Apache 2.0 | Abierto (modelo base, pesos completos) |
| Qwen/Qwen3.5-4B | 4,54B | No disponible | Figuras sin detallar aquí | Apache 2.0 | Abierto (modelo upstream alineado) |
| ggufvault/Huihui-Qwen3.5-4B-abliterated-i1-GGUF | 4,54B | No disponible | Sin cifras publicadas | Apache 2.0 | Abierto (mismo autor, iQuants de menor huella) |

La diferencia principal dentro de la comparativa es el nivel de cuantización: la versión estática (Q6_K, Q5_K_M, Q4_K_M) frente a la iQuant (IQ4_NL, IQ4_XS, IQ3_M), que sacrifica algo de calidad para reducir tamaño en disco y VRAM.

## Limitaciones y advertencias
- Al tratarse de una variante abliterated, se eliminan total o parcialmente los mecanismos de rechazo: el modelo puede generar contenido sensible, dañino o desagradable que el Qwen3.5-4B alineado rechazaría. Es crítica una capa de moderación y política de uso si se expone a usuarios finales.
- Riesgo de alucinación estándar de un modelo de 4,5B: conocimiento del mundo limitado y tendencia a inventar fuentes o hechos, especialmente en dominio técnico.
- La cuantización K-quant de 4 bits degrada calidad en tareas de razonamiento y matemáticas frente a FP16 o Q8_0; no hay mediciones publicadas del impacto en este repositorio.
- Idiomas soportados: no disponibles; no se garantiza rendimiento multilingüe fuera del inglés y el chino.
- Longitud de contexto: no disponible; no debe planificarse un caso de uso de contexto largo sin verificar la configuración real del modelo upstream.
- Licencia Apache 2.0: permite uso comercial y redistribución, pero el modelo hereda las dependencias de Qwen/Qwen3.5-4B, cuyos términos conviene revisar; no hay garantía de idoneidad ni soporte del autor original.
- El chat template depende de `--jinja` en llama.cpp; sin esa opción, el soporte de herramientas y de imagen puede fallar o comportarse de forma inesperada.
- Los benchmarks no están tabulados en la model card: no pueden contrastarse cifras concretas antes de usar el modelo en producción.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/Huihui-Qwen3.5-4B-abliterated-GGUF
- Repositorio iQuant hermano: https://huggingface.co/ggufvault/Huihui-Qwen3.5-4B-abliterated-i1-GGUF
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-4B-abliterated
- Modelo upstream Qwen: https://huggingface.co/Qwen/Qwen3.5-4B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Figura de benchmarks de Qwen (externamente referenciada, sin cifras en el texto): https://qianwen-res.oss-accelerate-overseas.aliyuncs.com/Qwen3.5/Figures/qwen3.5_small_size_score.png
