# ggufvault/Huihui-Qwen3.5-2B-abliterated-i1-GGUF

## Resumen

Huihui-Qwen3.5-2B-abliterated-i1-GGUF es la edición cuantizada en formato GGUF del modelo Huihui-Qwen3.5-2B-abliterated, una variante abliterada (con las direcciones de rechazo eliminadas) del Qwen3.5-2B de Qwen. El repositorio lo publica ggufvault y está pensado para su despliegue local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, sin necesidad de GPUs de gama alta. La cuantización es de tipo IQ4_XS con calibración de tipo iMatrix.

El modelo conserva la arquitectura multimodal de su base, Qwen3_5ForConditionalGeneration, y las plantillas de chat en formato ChatML con soporte para razonamiento (etiquetas think) y llamadas a herramientas. Con aproximadamente 2,27 millones de parámetros declarados en la model card (y 1.942.653.248 parámetros en los metadatos del Hub), se posiciona como una opción de bajo consumo orientada a inferencia en CPU, portátiles y GPUs de consumo. El tamaño de cuantización IQ4_XS del repositorio es de 1,4 GB.

Su relevancia actual radica en dos factores: por un lado, la familia Qwen3.5 incorpora capacidades de vision-lenguaje (pipeline image-text-to-text) y soporte de tool calling; por otro, la versión abliterada elimina los filtros habituales de rechazo, lo que interesa a quienes desarrollan aplicaciones de investigación, red team o generación creativa sin restricciones. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal text/vision, etiquetas think y tool calling) |
| Parámetros totales | ~2,27 B (según model card); 1.942.653.248 según metadatos del Hub |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (la model card no especifica el valor) |
| Tipos de cuantización | IQ4_XS (iMatrix / i1-GGUF); versiones Q8_0, Q6_K, Q5_K_M y Q4_K_M disponibles en un repositorio aparte |
| Idiomas soportados | no disponible (los metadatos del Hub no enumeran idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo principal); origen en safetensors (huihui-ai/Huihui-Qwen3.5-2B-abliterated) |

## Arquitectura y entrenamiento

El modelo base subyacente es Qwen/Qwen3.5-2B, sobre el que huihui-ai aplica un proceso de abliteración para eliminar las direcciones de activación asociadas al rechazo de contenidos. Esa versión se cuantiza posteriormente a GGUF mediante llama.cpp con protección de tensores de salida y embeddings en Q8_0, siguiendo un perfil iMatrix (kaggle_27b_q8) y utilizando como corpus de calibración un mix híbrido (bartowski_v6) compuesto por Bartowski calibration_datav5.txt, OpenHermes-2.5, GSM8K y python_code_instructions_18k_alpaca.

La librería `transformers` reconoce el modelo como Qwen3_5ForConditionalGeneration, lo que confirma que la base soporta entrada de imagen y vídeo junto con texto. La model card incluye además una plantilla Jinja de chat de 7.755 caracteres con manejo explícito de imágenes y vídeos, soporte de listas de herramientas y formato `<tool_call>`. No se proporcionan datos sobre el número de tokens de preentrenamiento, la composición del dataset original de Qwen3.5-2B ni el proceso de alineación (RLHF/DPO) del modelo base.

## Capacidades

- Generación de texto conversacional en formato ChatML con control de sistema, usuario y asistente.
- Comprensión de imágenes y vídeos (pipeline image-text-to-text, tokens `<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`, `<|vision_end|>`).
- Razonamiento en modo think (etiquetas think en la plantilla de chat), apto para cadena de pensamiento matemático y de código.
- Soporte de tool calling / function calling con esquema JSON y etiquetas `<tool_call>`.
- Conversaciones multi-turno con roles de sistema, usuario y asistente.
- Generación de código y matemáticas (GSM8K y python_code_instructions forman parte del corpus de calibración, lo que sugiere cobertura en esos dominios).
- Variante abliterada: ausencia de filtros de rechazo en las respuestas.
- Integración directa con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- **Asistente local en portátil o CPU sin GPU**: el GGUF IQ4_XS ocupa 1,4 GB y puede ejecutarse en llama.cpp u Ollama con RAM moderada, lo que permite un chatbot privado que no sale del equipo. Apto para usuarios que no quieren enviar datos a servicios en la nube.
- **Prototipos de agentes con tool calling**: la plantilla incluye formato `<tool_call>` y lista de herramientas JSON, de modo que se pueden construir prototipos de agente multi-paso (consulta a API, ejecución de cálculos, llamada a buscador local) con un modelo de 2 B que corre en hardware de consumo.
- **Investigación sobre alineación y comportamiento de modelos abliterados**: útil para estudiar cómo cambia la tasa de rechazo, la calidad de respuesta y los sesgos cuando se eliminan las direcciones de negativa en un modelo Qwen3.5. Permite comparar la versión abliterada frente a la original (Qwen/Qwen3.5-2B).
- **Generación de código asistida offline en entornos restringidos**: el modelo se puede integrar en plugins de editores (por ejemplo, continuaciones de código) en máquinas sin red, usando Ollama como backend y aprovechando la cuantización IQ4_XS para baja huella de memoria.
- **Aplicaciones creativas y de red team**: la ausencia de filtros de rechazo permite generar contenido que la versión original bloquearía, útil en ejercicios de seguridad ofensiva autorizada, generación de guiones sin restricciones o pruebas de robustez en filtros downstream.
- **Análisis multimodal en prototipos de bajo coste**: gracias al soporte de visión heredado de Qwen3.5, se puede hacer OCR básico, resumen de capturas o descripción de vídeos cortos en local, siempre que el runtime elegido (llama.cpp con soporte multimodal o LM Studio) lo permita.
- **Evaluación comparativa de cuantizaciones**: el mismo repo referencia una versión paralela con Q8_0, Q6_K, Q5_K_M y Q4_K_M, por lo que es útil para benchmarks internos de calidad frente a velocidad entre IQ4_XS y los K-quants estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo describe el corpus de calibración (bartowski_v6), pero no reporta métricas sobre MMLU, HumanEval, GSM8K ni evaluaciones multimodales.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,4 GB para los pesos IQ4_XS, más overhead de contexto KV; en la práctica, entre 2 y 3 GB de RAM/VRAM para contexto moderado.
- GPUs recomendadas: cualquier GPU con 4 GB o más; en consumer, RTX 3050/3060, RTX 4060, RTX 4070, RTX 4090 y GPUs integradas con al menos 4 GB de memoria compartida.
- Cabe holgadamente en GPU de consumo, incluso en tarjetas de gama de entrada; también funciona íntegramente en CPU con AVX2 o superior.
- Opciones de despliegue: llama.cpp (binario principal), Ollama (importando el GGUF), LM Studio, Jan, Open WebUI como interfaz, y servidores compatibles con la API HTTP de llama.cpp (`--jinja` para plantilla ChatML).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este modelo (Huihui-Qwen3.5-2B-abliterated-i1-GGUF) | ~2,27 B (1,94 B en metadatos) | no disponible | Apache 2.0 | GGUF vía HF, Ollama, llama.cpp |
| huihui-ai/Huihui-Qwen3.5-2B-abliterated | ~2,27 B | no disponible | Apache 2.0 | Safetensors, HF transformers |
| Qwen/Qwen3.5-2B | ~2 B | no disponible | Apache 2.0 (según upstream) | HF transformers |
| ggufvault/Huihui-Qwen3.5-2B-abliterated-GGUF | ~2,27 B | no disponible | Apache 2.0 | GGUF con Q8_0/Q6_K/Q5_K_M/Q4_K_M |

La diferencia principal entre las opciones GGUF es la cuantización: el repositorio actual usa IQ4_XS con iMatrix (mayor compresión manteniendo calidad), mientras que el repo hermano ofrece K-quants clásicos. La variante abliterada se diferencia de Qwen3.5-2B oficial por la eliminación de los filtros de rechazo.

## Limitaciones y advertencias

- La cuantización IQ4_XS produce pérdida de precisión respecto al modelo original en safetensors; tareas sensibles a precisión numérica (matemáticas complejas o código muy formalizado) pueden degradarse.
- La abliteración no elimina los sesgos del corpus de entrenamiento original; el modelo puede reproducir estereotipos y contenido sensible sin las capas de moderación habituales.
- Riesgo de alucinación presente como en cualquier modelo de 2 B; no es fiable como fuente de hechos sin verificación externa.
- No hay información pública sobre idiomas soportados ni longitud de contexto en esta ficha; conviene validar ambos extremos antes de poner el modelo en producción.
- La model card no incluye datos de evaluación; cualquier afirmación de rendimiento debe medirse internamente.
- El pipeline de visión solo funciona si el runtime lo soporta (llama.cpp multimodal o LM Studio), y el repositorio está etiquetado como text-generation, así que no se garantiza el uso multimodal en todos los frontends.
- La licencia Apache 2.0 permite uso comercial y redistribución, pero la eliminación de filtros es responsabilidad del usuario final frente a las políticas de contenido aplicables.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Huihui-Qwen3.5-2B-abliterated-i1-GGUF
- Repo hermano con K-quants estándar: https://huggingface.co/ggufvault/Huihui-Qwen3.5-2B-abliterated-GGUF
- Modelo base abliterado: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-2B-abliterated
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3.5-2B
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp upstream: https://github.com/ggml-org/llama.cpp
