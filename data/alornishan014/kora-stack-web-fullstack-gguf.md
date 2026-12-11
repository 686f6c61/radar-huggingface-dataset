# Alornishan014/kora-stack-web-fullstack-gguf

## Resumen

Kora Stack Web-Fullstack es un ajuste fino (fine-tuning) del modelo Qwen2.5-Coder-3B-Instruct, desarrollado por Moshiul Islam Rasel y publicado bajo el identificador Alornishan014/kora-stack-web-fullstack-gguf. Se trata de un modelo causal de 3.085.938.688 parámetros (aproximadamente 3B) especializado en desarrollo web fullstack: TypeScript, React, Next.js, Tailwind CSS, Node.js y Express. El ajuste se realizó mediante QLoRA sobre la versión cuantizada a 4 bits del modelo base de Unsloth, y se distribuye en formato GGUF listo para inferencia local.

La particularidad del modelo es que ha sido condicionado estructuralmente para emitir llamadas a herramientas en XML estricto, el formato que requiere el flujo de agente de Kora IDE. Esto lo aleja de un modelo conversacional genérico y lo orienta a la asistencia de código dentro de un IDE o en servidores de autocompletado locales. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales más allá de las del modelo base.

A fecha de la información disponible, el repositorio no registra descargas ni interacciones, y no se han publicado resultados de benchmarks ni detalles sobre el proceso de evaluación. Su relevancia práctica reside en la posibilidad de desplegar un asistente de código especializado en un hardware modesto gracias al tamaño de 3B parámetros y a la disponibilidad de pesos GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 3.085.938.688 (aproximadamente 3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (longitud de secuencia usada en el entrenamiento) |
| Tipos de cuantizacion | GGUF (conversion desde pesos base de 4 bits QLoRA); cuantizaciones GGUF especificas no detalladas |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF (adaptadores LoRA y modelo completo) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2, con 3B parámetros, derivado de unsloth/Qwen2.5-Coder-3B-Instruct-bnb-4bit. El ajuste se realizó con QLoRA, es decir, adaptadores de bajo rango sobre una base cuantizada a 4 bits, empleando las librerías Unsloth y PEFT 0.22.0, con el optimizador AdamW de 8 bits. El entrenamiento se ejecutó en una GPU Nvidia T4 en Google Colab, con una longitud de secuencia de 4096 tokens.

El conjunto de datos combina registros de desarrollo locales en formato XML de Kora con 2000 trazas de instrucción y retroalimentación de programación de código abierto orientadas al desarrollo web fullstack. La innovación principal no es arquitectónica sino de formato: el modelo está condicionado para producir llamadas a herramientas en XML estricto, lo que facilita su integración en el flujo de agente de Kora IDE. No se menciona el uso de RLHF o DPO, ni el número total de tokens de entrenamiento.

## Capacidades

- Generación de código para desarrollo web fullstack: TypeScript, React, Next.js, Tailwind CSS, Node.js y Express.
- Emisión de llamadas a herramientas en XML estricto, adaptadas al flujo de agente de Kora IDE.
- Asistencia de código en entornos IDE y servidores de autocompletado locales.
- Ejecución local mediante llama.cpp, incluyendo el uso de adaptadores LoRA con llama-server --lora.
- Generación de texto conversacional orientada a tareas de programación.
- Capacidades multilingües: no disponibles; la model card solo declara inglés.
- Modo de razonamiento extendido (thinking mode): no disponible.
- Visión o audio: no disponible.

## Casos de uso

- Asistencia de código dentro de Kora IDE: el modelo emite llamadas XML que el agente del IDE interpreta para leer archivos, aplicar parches o ejecutar comandos, gracias a su condicionamiento específico al formato del flujo de Kora.
- Autocompletado local en editor: con 3B parámetros y pesos GGUF, puede servirse desde una estación de trabajo y ofrecer sugerencias de TypeScript o React sin depender de la nube.
- Generación de componentes React y Next.js: el ajuste sobre trazas de desarrollo web permite producir componentes con Tailwind CSS y estructura de páginas de forma consistente.
- Creación de endpoints con Node.js y Express: el modelo puede redactar rutas, middlewares y controladores dentro de un proyecto fullstack, al haber sido entrenado con instrucciones de ese dominio.
- Integración en pipelines de CI/CD como revisor de código: mediante llamadas a herramientas, puede analizar diffs y proponer correcciones en formato estructurado.
- Despliegue en servidores de inferencia locales: con llama.cpp o llama-server se puede montar un servicio de completado para equipos pequeños sin GPU de gama alta.
- Prototipado rápido de aplicaciones web: útil para generar esqueletos de proyecto y código repetitivo en fases iniciales de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB en cuantización GGUF de 4 bits; en torno a 6-7 GB en FP16 para los 3B parámetros.
- GPU recomendadas: Nvidia T4 (usada en el entrenamiento), RTX 3060, RTX 4060, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más de VRAM en cuantización de 4 bits; con 8 GB se dispone de margen para contexto largo.
- Opciones de despliegue: llama.cpp (incluido llama-server --lora), Ollama, vLLM y TGI, según los tags del repositorio (text-generation-inference, transformers).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kora Stack Web-Fullstack | 3B | 4096 tokens (entrenamiento) | Apache 2.0 | Hugging Face (GGUF y LoRA) |
| Qwen2.5-Coder-3B-Instruct | 3B | 32768 tokens (modelo base) | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-7B-Instruct | 7B | 32768 tokens (modelo base) | Apache 2.0 | Hugging Face |
| DeepSeek-Coder-V2-Lite | 16B (MoE, 2.4B activos) | 128000 tokens | Licencia propia | Hugging Face |

La comparación con el modelo base es la más directa: Kora Stack hereda la arquitectura y el tamaño de Qwen2.5-Coder-3B-Instruct, pero reduce la ventana de contexto efectiva a 4096 tokens durante el ajuste y la especializa en el formato XML de Kora. Frente a Qwen2.5-Coder-7B-Instruct, Kora Stack ofrece menor huella de memoria a costa de capacidad general. No se dispone de datos de rendimiento comparativo para cuantificar estas diferencias.

## Limitaciones y advertencias

- El modelo está entrenado únicamente en inglés según la model card, por lo que su rendimiento en castellano no está garantizado.
- La ventana de contexto efectiva es de 4096 tokens, inferior a la del modelo base, lo que limita tareas sobre repositorios grandes.
- El ajuste se orienta a un formato XML propietario de Kora IDE; fuera de ese flujo, el modelo puede producir llamadas a herramientas mal formadas o irrelevantes.
- No se han publicado evaluaciones ni benchmarks, por lo que el riesgo de alucinación y la calidad real del código no están cuantificados.
- El entrenamiento se realizó sobre una base cuantizada a 4 bits con QLoRA, lo que puede introducir una degradación sutil respecto a un ajuste completo en precisión alta.
- El repositorio no registra descargas ni validación comunitaria; conviene evaluar el modelo en el dominio propio antes de usarlo en producción.
- La licencia Apache 2.0 permite uso comercial, pero se deben respetar las condiciones del modelo base Qwen2.5-Coder-3B-Instruct.
- Uso fuera de alcance declarado: benchmarks conversacionales generales, cargas multimodales y traducción.

## Enlaces

- Hugging Face: https://huggingface.co/Alornishan014/kora-stack-web-fullstack-gguf
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-Coder-3B-Instruct-bnb-4bit
- Repositorio del modelo base original: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Unsloth: https://github.com/unslothai/unsloth
- PEFT: https://github.com/huggingface/peft
- llama.cpp: https://github.com/ggml-org/llama.cpp
