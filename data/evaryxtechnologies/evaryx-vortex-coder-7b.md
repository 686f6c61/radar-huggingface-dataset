# EvaryxTechnologies/Evaryx-Vortex-Coder-7B

## Resumen

Evaryx Vortex Coder 7B es un modelo de lenguaje especializado en programación, depuración y uso de herramientas (tool calling) de forma agéntica, desarrollado por Evaryx Technologies (fundado por Evans Njoabuzina). Se construye como un fine-tuning de Qwen2.5-Coder-7B-Instruct mediante QLoRA de rango alto (r=32) sobre las capas lineales de atención y MLP, posteriormente fusionado en pesos completos de 16 bits (BF16) en formato safetensors. El modelo tiene 7.615.616.512 parámetros y se publica bajo licencia Apache 2.0.

Su propuesta principal es sustituir APIs de programación de pago por un ingeniero de software local y autónomo, con énfasis en la generación de llamadas a funciones en JSON limpio y determinista para integrarse en agentes como Cline, Roo Code, Continue.dev, LangChain, CrewAI y n8n. El entrenamiento combina trayectorias multirroldo de function calling (hermes-function-calling-v1), problemas de ingeniería de software y depuración (Magicoder-OSS-Instruct) y pares de alineación propios de Evaryx.

Es relevante ahora porque ofrece una alternativa local y comercialmente permisiva (Apache 2.0) para flujos de desarrollo asistido por IA, con una ventana de contexto declarada de 2.048 tokens y una variante cuantizada GGUF de 4,68 GB para ejecución en portátiles, Ollama, LM Studio o dispositivos móviles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-7B-Instruct, familia Qwen2) |
| Parámetros totales | 7.615.616.512 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens (según model card) |
| Tipos de cuantización | BF16 (repo principal); GGUF cuantizado de 4,68 GB en repo separado |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repo complementario |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B-Instruct, un transformer decoder-only denso de la familia Qwen2. Sobre esa base se aplicó un QLoRA de rango alto (r=32, lora_alpha=32) en todas las capas lineales de atención y MLP (q, k, v, o, gate, up, down), y el adaptador se fusionó en pesos completos de 16 bits (BF16) en safetensors. El modelo base de entrenamiento fue la versión cuantizada en 4 bits de Unsloth (unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit).

La mezcla de datos de entrenamiento incluye trayectorias multirroldo de llamadas a funciones en JSON estricto (hermes-function-calling-v1), problemas de ingeniería de software y depuración (Magicoder-OSS-Instruct) y pares de alineación propios de Evaryx. La model card no detalla el número total de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO. La innovación principal declarada es la alineación específica para producir llamadas a herramientas en JSON limpio y determinista, evitando texto conversacional superfluo o corchetes mal formados en flujos agénticos.

## Capacidades

- Generación de código en Python (FastAPI, Django), TypeScript/JavaScript (React, Next.js, Node.js), Go, SQL, C/C++ y Bash.
- Depuración paso a paso con análisis de causa raíz a partir de trazas de pila y funciones defectuosas, con generación de parches aplicables directamente.
- Llamadas a funciones y uso de herramientas en JSON limpio y determinista, orientado a Cline, Roo Code, Continue.dev, LangChain, CrewAI y n8n.
- Flujos agénticos de varios pasos: búsqueda de archivos, generación de diffs, ejecución de pruebas en terminal e iteración sobre errores.
- Orquestación de APIs y consultas a bases de datos SQL con parseo de cargas estructuradas.
- Generación de endpoints, autenticación JWT, esquemas de base de datos y suites de pruebas unitarias.
- Soporte conversacional multirroldo mediante plantilla de chat (apply_chat_template).
- Capacidades multilingües limitadas al inglés según los metadatos del modelo.

## Casos de uso

- Ingeniería autónoma en VS Code: el modelo se conecta a Cline o Roo Code a través de Ollama para buscar archivos, generar diffs, ejecutar pruebas en terminal e iterar sobre errores, gracias a su alineación con llamadas a funciones en JSON limpio.
- Orquestación de agentes y APIs: se usa como motor de backend en flujos que consultan bases de datos SQL, llaman a APIs REST y procesan cargas estructuradas, aprovechando la fiabilidad declarada en la generación de JSON determinista.
- Scaffolding rápido de MVP y APIs: genera endpoints completos de backend, autenticación JWT, esquemas de base de datos y suites de pruebas unitarias en segundos, útil para prototipado veloz.
- Depuración de producción: se le pegan trazas de pila complejas o funciones rotas y aísla el fallo lógico, explica la causa y produce un parche aplicable directamente, reduciendo el tiempo de diagnóstico.
- Refactorización de código full-stack: reescribe y refactoriza código en Python, TypeScript, Go, SQL, C/C++ y Bash, con soporte para proyectos que abarcan frontend y backend.
- Atención al desarrollador en local: al ejecutarse en Ollama o LM Studio con la variante GGUF de 4,68 GB, permite asistencia de código 100% privada y sin fugas de datos, apta para bases de código propietarias y propiedad intelectual de clientes.
- Automatización empresarial de backend: integración en pipelines de automatización con n8n o CrewAI para tareas de generación y mantenimiento de código sin suscripciones por asiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15-16 GB en BF16 (7,6 mil millones de parámetros a 16 bits); alrededor de 5-6 GB con la variante GGUF cuantizada de 4,68 GB.
- GPU recomendadas: A100, H100 o RTX 4090 para BF16; RTX 3090/4080 para cuantizaciones de 8 bits; GPUs consumer de 8-12 GB para GGUF Q4.
- Cabe en GPU consumer: sí, en tarjetas de 8-12 GB con cuantización GGUF; en BF16 requiere al menos 16 GB de VRAM.
- Opciones de despliegue: transformers (código de ejemplo en la model card), vLLM, TGI (etiqueta text-generation-inference), Ollama, LM Studio y llama.cpp mediante el repo GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Evaryx Vortex Coder 7B | 7,6 mil millones | 2.048 tokens | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| Qwen2.5-Coder-7B-Instruct | 7,6 mil millones | 32.768 tokens (según especificaciones de Qwen2.5-Coder) | Apache 2.0 | Hugging Face |
| DeepSeek-Coder-6.7B-Instruct | 6,7 mil millones | 16.384 tokens (según especificaciones de DeepSeek-Coder) | Licencia propia de DeepSeek | Hugging Face |
| CodeLlama-7B-Instruct | 6,7 mil millones | 16.384 tokens (según especificaciones de CodeLlama) | Licencia propia de Llama | Hugging Face |

Nota: los datos de contexto de los modelos comparables provienen de sus especificaciones públicas conocidas; no se dispone de resultados de benchmarks comparativos en la información proporcionada para Evaryx Vortex Coder 7B. La ventaja diferencial de Evaryx Vortex Coder es su alineación específica para function calling en JSON determinista y su licencia Apache 2.0, frente a licencias más restrictivas de otros modelos de código.

## Limitaciones y advertencias

- Ventana de contexto reducida a 2.048 tokens, muy inferior a la de su modelo base (32.768 tokens en Qwen2.5-Coder), lo que limita el análisis de archivos grandes o conversaciones multi-turno extensas.
- Soporte de idiomas limitado al inglés según los metadatos; no se garantiza rendimiento en castellano u otros idiomas.
- Riesgo de alucinación en la generación de código y APIs, especialmente en librerías poco comunes o versiones recientes; requiere validación con pruebas.
- Sesgos conocidos: no disponible.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo deriva de Qwen2.5-Coder-7B-Instruct, por lo que conviene revisar las condiciones de la licencia del modelo base y de los datasets de entrenamiento (hermes-function-calling-v1, Magicoder-OSS-Instruct).
- El modelo se entrenó a partir de una versión cuantizada en 4 bits del base (bnb-4bit), lo que puede introducir diferencias de calidad respecto a un fine-tuning sobre pesos completos.
- La model card no documenta número de tokens de entrenamiento ni uso de RLHF/DPO, lo que dificulta evaluar la cobertura y calidad del ajuste.
- El repositorio tiene un tamaño de 15,2 GB y solo 154 descargas y 1 like en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- En despliegues agénticos conviene fijar temperatura baja (la model card sugiere 0.2) para preservar la determinismo de las llamadas a funciones.

## Enlaces

- Hugging Face: https://huggingface.co/EvaryxTechnologies/Evaryx-Vortex-Coder-7B
- Repo GGUF (referenciado en la model card): https://huggingface.co (enlace genérico en la model card; se desconoce la URL exacta del repo GGUF)
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit
- Perfil de Evaryx Technologies en Hugging Face: https://huggingface.co (enlace genérico en la model card)
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información proporcionada.
