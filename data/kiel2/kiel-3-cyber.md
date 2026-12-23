# kiel2/Kiel-3-Cyber

## Resumen

Kiel-3-Cyber es un modelo de lenguaje especializado en seguridad de aplicaciones, auditoría de código y análisis de vulnerabilidades, desarrollado por KielTech. Se trata de un ajuste fino mediante QLoRA sobre el modelo base `unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit`, una variante cuantizada a 4 bits del conocido Qwen2.5-Coder-7B-Instruct de Alibaba. El modelo está orientado exclusivamente a ingeniería defensiva, investigación de seguridad autorizada y auditoría educativa de código.

La relevancia del modelo radica en su enfoque vertical: en lugar de un asistente generalista, Kiel-3-Cyber está entrenado sobre 15.000 muestras específicas de seguridad, cubriendo anti-patrones en Python, validación de sesiones JWT, sanitización de entradas y estándares de implementación criptográfica. Su licencia Apache 2.0 facilita la integración en flujos de trabajo de desarrollo seguro y pipelines de CI/CD, aunque su alcance lingüístico se limita al inglés y su tamaño de repositorio (29,4 GB) sugiere la presencia de múltiples artefactos además de los pesos del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2) con adaptadores QLoRA |
| Parametros totales | No disponible (modelo base Qwen2.5-Coder-7B: 7B aproximados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Base cargada en 4 bits (bnb-4bit); adaptadores QLoRA |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Kiel-3-Cyber parte de `unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit`, un transformer causal de la familia Qwen2.5-Coder. Sobre esta base cuantizada a 4 bits se aplicaron capas de adaptacion QLoRA con rango r=16 y lora_alpha=16, entrenadas con Unsloth y TRL (`SFTTrainer`). El entrenamiento se realizo durante 1 epoca con una tasa de aprendizaje de 2 × 10⁻⁴, optimizador `adamw_8bit` y 8 pasos de acumulacion de gradiente.

El conjunto de datos de ajuste fino consta de 15.000 muestras especificas del dominio de ciberseguridad y codificacion segura, con enfasis en anti-patrones de seguridad en Python, validacion de sesiones JWT, sanitizacion de entradas y estandares de implementacion criptografica. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. El entrenamiento se ejecuto en GPU NVIDIA mediante infraestructura en la nube (Google Colab / Kaggle) con gradient checkpointing de Unsloth para reducir el uso de VRAM.

## Capacidades

- Generacion de texto y analisis de codigo orientado a seguridad de aplicaciones.
- Auditoria automatizada de codigo fuente: deteccion de patrones inseguros, fallos de inyeccion y bypass de autorizacion.
- Refactorizacion segura: propuesta de parches de codigo listos para produccion que resuelven vulnerabilidades identificadas.
- Razonamiento sobre amenazas: evaluacion de arquitecturas de sistema y logica de gestion de sesiones desde una perspectiva defensiva.
- Analisis especializado en Python: validacion de sesiones JWT, sanitizacion de entradas y estandares criptograficos.
- Conversacional en ingles con formato de peticion estructurada (por ejemplo, `[Security Audit Request]`).
- No se documenta soporte explicito de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion proporcionada.

## Casos de uso

- Revision de codigo en pull requests: el modelo puede analizar diffs de codigo Python en busca de anti-patrones de seguridad (uso incorrecto de JWT, algoritmos debiles, validacion insuficiente de entradas) e integrarse en pipelines de CI/CD para bloquear fusiones con vulnerabilidades conocidas.
- Auditoria de sesiones y autenticacion: dado su entrenamiento especifico en validacion de JWT y logica de autorizacion, es adecuado para revisar modulos de login, gestion de tokens y control de acceso en aplicaciones web.
- Generacion de parches seguros: tras identificar una vulnerabilidad, el modelo puede proponer una version refactorizada del codigo con las correcciones aplicadas, acelerando la remediacion en equipos de desarrollo.
- Formacion y concienciacion en desarrollo seguro: puede utilizarse como asistente educativo que explica por que un fragmento de codigo es inseguro y como corregirlo, con fines de capacitacion interna.
- Analisis de superficie de amenazas: el modelo puede evaluar la logica de gestion de sesiones y la arquitectura de autenticacion de un sistema para identificar puntos debiles desde una perspectiva defensiva.
- Pre-revision en entornos de investigacion autorizada: equipos de seguridad pueden emplearlo para triaje inicial de repositorios antes de una auditoria manual mas profunda, reduciendo el tiempo de revision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El modelo base es Qwen2.5-Coder-7B en 4 bits, lo que en la practica suele requerir del orden de 5-6 GB de VRAM para los pesos, mas overhead de contexto y activaciones; sin embargo, este dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion proporcionada. El entrenamiento se realizo en GPU NVIDIA en la nube (Google Colab / Kaggle).
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; por el tamano del modelo base (7B en 4 bits) es plausible en GPUs de consumo con VRAM suficiente, pero no se documenta.
- Opciones de despliegue: transformers (documentado en la model card); tambien aparece el tag `text-generation-inference` y `endpoints_compatible`. No se mencionan llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kiel-3-Cyber | Base 7B (Qwen2.5-Coder-7B) | No disponible | Seguridad de aplicaciones y auditoria de codigo | Apache 2.0 | Hugging Face (kiel2/Kiel-3-Cyber) |
| Qwen2.5-Coder-7B-Instruct | 7B | No disponible en esta ficha | Codigo generalista | Apache 2.0 | Hugging Face (Alibaba) |
| Modelos de seguridad especializados (genericos) | No disponible | No disponible | Seguridad | No disponible | No disponible |

La comparativa se limita al modelo base del que deriva Kiel-3-Cyber, ya que no se dispone de datos de benchmarks ni de otros modelos especializados en seguridad con caracteristicas verificables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al derivar de Qwen2.5-Coder-7B-Instruct hereda potencialmente los sesgos del modelo base.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar explicaciones o parches de codigo plausibles pero incorrectos; las recomendaciones de seguridad deben validarse manualmente antes de aplicarse en produccion.
- Limitaciones de contexto o idioma: el modelo solo soporta ingles; la longitud de contexto no esta documentada en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card restringe explicitamente el uso a ingenieria defensiva, investigacion de seguridad autorizada y auditoria educativa; no debe emplearse para generar payloads maliciosos, explotar infraestructura sin autorizacion ni facilitar ciberataques.
- Caveats para produccion: el entrenamiento fue de 1 sola epoca sobre 15.000 muestras, lo que puede limitar la generalizacion fuera de los dominios cubiertos (Python, JWT, sanitizacion, criptografia). No hay benchmarks publicados que respalden su rendimiento frente a alternativas. El tamano del repositorio (29,4 GB) es inusualmente grande para un adaptador QLoRA, lo que conviene verificar antes de descargarlo.
- El identificador del modelo en la model card (`kieltech-models/Kiel-3-Cyber`) difiere del ID del repositorio en Hugging Face (`kiel2/Kiel-3-Cyber`), lo que puede causar errores al cargarlo con el codigo de ejemplo.

## Enlaces

- Hugging Face: https://huggingface.co/kiel2/Kiel-3-Cyber
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit
- Repositorio referenciado en la model card (puede no coincidir con el ID real): https://huggingface.co/kieltech-models/Kiel-3-Cyber
