# csshivamverma54/uniguru-qwen2.5-7b-multidomain-v002

## Resumen

UniGuru Qwen 2.5 7B Multidomain v002 es un ajuste fino del modelo Qwen2.5-7B-Instruct de Alibaba, desarrollado por el usuario csshivamverma54 y orientado a aplicaciones educativas, investigación y asistencia RAG (generación aumentada por recuperación) con base documental. El modelo se distribuye exclusivamente como artefacto de inferencia cuantizado en formato GGUF Q4_K_M, no como checkpoint BF16 ni con los datasets de entrenamiento.

La relevancia de esta ficha es limitada: se trata de una adaptación comunitaria de bajo perfil (353 descargas, 0 likes en el momento de la consulta) construida sobre una base sólida y bien conocida, Qwen2.5-7B-Instruct, que aporta una arquitectura transformer densa de 7.615.616.512 parámetros y una ventana de contexto nativa de 32.768 tokens en el modelo original. El autor documenta un proceso de QLoRA/LoRA multidominio en una sola etapa (checkpoint-16400), fusionado a BF16 y convertido con llama.cpp build b12921.

El interés práctico reside en el pipeline de despliegue: un GGUF de 4,36 GiB pensado para ejecución en CPU con contexto reducido a 4096 tokens y 2-4 hilos, lo que lo sitúa en el segmento de inferencia local de bajo coste. No obstante, la model card reconoce limitaciones de fidelidad factual y de abstención en ausencia de las capas de verificación propietarias del sistema UniGuru, por lo que no debe evaluarse como un modelo autónomo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia qwen2), 339 tensores |
| Parametros totales | 7.615.616.512 (7,6 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base; 4.096 tokens en la configuración de despliegue documentada |
| Tipos de cuantizacion | GGUF Q4_K_M (único artefacto distribuido) |
| Idiomas soportados | Inglés (declarado); el modelo base Qwen2.5 soporta multilingüe amplio, no verificado en este ajuste |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`qwen25_multidomain_v002_q4_k_m.gguf`, 4.683.073.632 bytes / 4,361 GiB) |
| Vocabulario | 152.064 tokens, plantilla ChatML embebida |
| SHA256 | `f40c4e50df8cf74b6408238a088091fca14fb7d01c88c31bbaeb9374471dffd5` |
| Runtime previsto | llama.cpp / llama-server con `--jinja` |
| Repo | 4,7 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura qwen2 del Qwen2.5-7B-Instruct: un transformer decoder-only denso con atención por cabezas agrupadas (GQA), RoPE y normalización RMSNorm, distribuido en 339 tensores y con un vocabulario de 152.064 entradas. Sobre esta base se aplicó un ajuste fino multidominio en una sola etapa mediante QLoRA/LoRA, cuyo checkpoint-16400 fue posteriormente fusionado a BF16 y convertido a GGUF Q4_K_M con llama.cpp build b12921.

La model card no especifica el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF o DPO adicionales sobre el ajuste supervisado. Tampoco se documentan innovaciones técnicas propias más allá del pipeline de cuantización. La plantilla ChatML de Qwen2.5-Instruct queda embebida en el GGUF, lo que permite que el runtime aplique el formato de conversación correcto siempre que se invoque con `--jinja` o mediante el endpoint `/v1/chat/completions`.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, con plantilla ChatML.
- Asistencia educativa y respuesta a preguntas de dominio, según el uso previsto declarado por el autor.
- Soporte de RAG documental cuando se integra en el sistema UniGuru (orquestador y verificador externos).
- Instrucciones y seguimiento de formato condicionados al uso de la plantilla ChatML; sin ella el comportamiento se degrada.
- Capacidades del modelo base Qwen2.5-7B-Instruct (código, matemáticas, tool calling, contexto largo) potencialmente presentes pero no validadas ni documentadas en este ajuste.
- No se documenta modo thinking, visión, audio ni capacidades multimodales.

## Casos de uso

- Asistencia educativa conversacional: el modelo puede mantener diálogos multi-turno con estudiantes sobre contenidos de dominio, apoyándose en la plantilla ChatML embebida y en un contexto de 4096 tokens adecuado para sesiones de estudio acotadas.
- RAG documental en el sistema UniGuru: integrado con `CentralOrchestrator` e `IntelligenceVerifier`, el modelo genera respuestas ancladas a documentos recuperados, que es el escenario para el que fue ajustado.
- Despliegue en CPU de bajo coste: con 4,36 GiB en Q4_K_M y 2-4 hilos, es viable en servidores sin GPU o en equipos de escritorio para prototipos y demos internas.
- Investigación sobre ajuste fino y cuantización: sirve como artefacto de referencia para estudiar el efecto de QLoRA multidominio seguido de Q4_K_M en la fidelidad factual y la abstención.
- Generación de material de estudio borrador: puede producir explicaciones y resúmenes que un revisor humano valide antes de su publicación, dado el riesgo de alucinación documentado.
- Evaluación comparativa de pipelines llama.cpp: útil para medir latencia y throughput en CPU con `--jinja` frente a otras cuantizaciones del mismo modelo base.
- Chatbot interno con verificación externa: desplegado tras una capa de validación que compruebe las respuestas contra fuentes, mitiga la reducida abstención observada en pruebas aisladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta una observación cualitativa: en pruebas aisladas sin las salvaguardas de recuperación y verificación de UniGuru, se detectaron alucinaciones ocasionales en prompts RAG multi-sección sin respuesta y una abstención reducida en prompts RAG suplementarios en maratí (7/10 bajo `--jinja`). No se aportan cifras de MMLU, HumanEval, GSM8K ni de comparación con el modelo base.

## Requisitos de hardware

- VRAM/RAM para inferencia: aproximadamente 4,4-5 GiB para el archivo Q4_K_M más overhead de contexto; la configuración documentada usa 4096 tokens de contexto.
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU con 6-8 GB o más (RTX 3060 8 GB, RTX 4060 Ti, RTX 4090, A100, H100) puede alojar el modelo, aunque el artefacto está optimizado para CPU.
- CPU: ejecución viable con 2-4 hilos según la model card, lo que lo hace apto para entornos sin acelerador.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 6-8 GB de VRAM en Q4_K_M.
- Opciones de despliegue: llama.cpp / llama-server con `--jinja` (runtime previsto); otros runtimes compatibles con GGUF (Ollama, LM Studio) no están validados por el autor.
- Latencia y throughput: no disponibles; dependen del hardware y de los 2-4 hilos configurados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización distribuida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UniGuru Qwen 2.5 7B Multidomain v002 | 7,6 B | 32.768 (base); 4.096 en despliegue | GGUF Q4_K_M | Apache 2.0 | Hugging Face (353 descargas) |
| Qwen/Qwen2.5-7B-Instruct | 7,6 B | 32.768 | safetensors BF16, GGUF comunitarios | Apache 2.0 | Hugging Face (oficial) |
| Mistral-7B-Instruct-v0.3 | 7,2 B | 32.768 | safetensors, GGUF comunitarios | Apache 2.0 | Hugging Face (oficial) |
| Meta-Llama-3.1-8B-Instruct | 8,0 B | 131.072 | safetensors, GGUF comunitarios | Llama 3.1 Community License | Hugging Face (oficial) |

Frente al Qwen2.5-7B-Instruct original, este ajuste no documenta mejoras medibles y añade una capa de especialización no verificada; el modelo base ofrece mayor trazabilidad, soporte multilingüe confirmado y artefactos en múltiples formatos. Frente a Mistral-7B-Instruct-v0.3 y Llama-3.1-8B-Instruct, la comparación relevante es de licencia y contexto: Llama 3.1 duplica la ventana de contexto pero con licencia comunitaria restrictiva, mientras que Mistral y Qwen comparten Apache 2.0.

## Limitaciones y advertencias

- La cuantización Q4_K_M está optimizada para CPU con contexto de 4096 tokens, 1 generación concurrente y 2-4 hilos; no ofrece precisión factual universal en todos los dominios.
- Se observaron alucinaciones ocasionales en prompts RAG multi-sección sin respuesta y abstención reducida (7/10) en prompts en maratí bajo `--jinja`, en pruebas sin las salvaguardas de UniGuru.
- Sin la plantilla ChatML (`--jinja` o `/v1/chat/completions`), el seguimiento de instrucciones y la abstención se degradan significativamente.
- El idioma declarado es únicamente inglés; el multilingüismo del modelo base no está validado en este ajuste.
- No se distribuyen el checkpoint BF16 ni los datasets de entrenamiento, lo que impide reproducir el ajuste o auditar su composición.
- No hay benchmarks publicados que respalden mejoras frente al Qwen2.5-7B-Instruct original.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; la responsabilidad de validación recae en el integrador.
- Perfil comunitario de bajo uso (353 descargas, 0 likes): menor probabilidad de revisión por terceros y de corrección de defectos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/csshivamverma54/uniguru-qwen2.5-7b-multidomain-v002
- Modelo base Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
