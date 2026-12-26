# EvaryxTechnologies/Evaryx-Vortex-Coder-7B

## Resumen
Evaryx Vortex Coder 7B es un modelo de lenguaje especializado en programación y uso de herramientas (tool calling) desarrollado por Evaryx Technologies, un laboratorio fundado por Evans Njoabuzina. Está construido como un ajuste fino de Qwen2.5-Coder-7B-Instruct mediante QLoRA de alto rango (r=32) fusionado en pesos completos en BF16, orientado a flujos de trabajo agénticos locales: agentes de VS Code (Cline, Roo Code), orquestación de APIs y automatización de backend.

El modelo resuelve un problema concreto: los modelos de 7B suelen romper esquemas JSON en llamadas a herramientas, añadiendo texto superfluo o corchetes mal formados. Evaryx Vortex Coder está alineado específicamente para emitir llamadas a herramientas JSON limpias y deterministas, además de depurar errores paso a paso y generar código full-stack en Python, TypeScript, Go, SQL, C/C++ y Bash.

Es relevante ahora por su enfoque en privacidad y ejecución local: permite sustituir APIs de programación de pago por un modelo de pesos abiertos que corre en hardware propio sin filtraciones de código propietario. El repositorio tiene 163 descargas y 1 like en el momento de la consulta, y se distribuye también en una versión GGUF cuantizada de 4,68 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basada en Qwen2.5-Coder-7B-Instruct, con QLoRA r=32 fusionado a pesos completos |
| Parametros totales | 7.615.616.512 (7,6 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No especificados en la model card; existe una build GGUF cuantizada de 4,68 GB |
| Idiomas soportados | Ingles (en) |
| Licencia | evaryx-community-license-1.0 (el campo del Hub indica "other"; la model card menciona "Apache 2.0" de forma contradictoria) |
| Formato de pesos | safetensors (BF16); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento
El modelo parte de Qwen2.5-Coder-7B-Instruct y aplica un ajuste fino mediante QLoRA de rango alto (r=32, lora_alpha=32) sobre todas las capas lineales de atención y MLP (q, k, v, o, gate, up, down). El adaptador se ha fusionado en pesos completos en BF16 safetensors, lo que da un repositorio de 15,2 GB. La arquitectura subyacente es un transformer decoder-only con atención estándar, sin innovaciones propias documentadas.

El conjunto de datos de entrenamiento mezcla tres fuentes: trayectorias de llamada a funciones JSON estrictas (hermes-function-calling-v1), problemas de ingeniería de software y depuración profundos (Magicoder-OSS-Instruct) y pares de alineación propios de Evaryx. No se documentan el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO. Tampoco se documenta la longitud de secuencia de entrenamiento, y la longitud de contexto declarada (2.048 tokens) es notablemente corta para un modelo de 7B actual.

## Capacidades
- Generación de código en Python (FastAPI, Django), TypeScript/JavaScript (React, Next.js, Node.js), Go, SQL, C/C++ y Bash.
- Depuración paso a paso: análisis de trazas de pila y generación de parches.
- Llamada a herramientas y funciones con salida JSON estricta, pensada para agentes.
- Compatibilidad declarada con Cline, Roo Code, Continue.dev, LangChain, CrewAI y n8n.
- Flujos agénticos multi-paso (búsqueda de archivos, generación de diffs, ejecución de tests en terminal).
- Generación de endpoints, autenticación JWT, esquemas de base de datos y suites de tests unitarios.
- Conversación multi-turno en inglés.

## Casos de uso
- **Agente autónomo en VS Code:** conectado por Ollama a Cline o Roo Code, el modelo busca archivos, genera diffs y ejecuta tests en terminal. Su alineamiento a JSON estricto evita errores de parseo en el bucle agéntico.
- **Orquestación de APIs y flujos backend:** puede consultar bases de datos SQL, llamar a APIs REST y devolver cargas estructuradas, útil para automatizaciones n8n o CrewAI donde se requiere salida JSON limpia.
- **Scaffolding rápido de MVP:** genera endpoints completos, autenticación JWT, esquemas de base de datos y tests unitarios en segundos, adecuado para prototipado de proyectos en Python o TypeScript.
- **Depuración asistida con trazas reales:** al pegar stack traces o funciones rotas, aísla el fallo lógico y propone un parche aplicable, gracias al entrenamiento con Magicoder-OSS-Instruct.
- **Automatización de pipelines CI/CD:** genera y corrige código dentro de flujos de integración, con la ventaja de ejecutarse en local sin enviar código propietario a terceros.
- **Despliegue en hardware limitado:** la build GGUF de 4,68 GB permite ejecutar el modelo en portátil, Ollama, LM Studio o móvil, algo útil para desarrollo en entornos con conectividad restringida.
- **Atención en entornos privados/regulados:** la ejecución local elimina la fuga de IP de cliente, relevante para equipos con requisitos de confidencialidad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- **VRAM estimada en inferencia:** ~15 GB en BF16 (pesos completos); ~5 GB en la build GGUF cuantizada de 4,68 GB (cuantización exacta no especificada).
- **GPU recomendadas:** A100 40GB, H100, L40S o A6000 para BF16. Para la versión cuantizada, RTX 4090 o RTX 3090 trabajan con margen amplio.
- **Consumer GPU:** la versión GGUF cabe en GPUs consumer de 8 GB en adelante (RTX 3060 8GB/12GB, RTX 4060 Ti 16GB, RTX 4070/4080); el BF16 no cabe en consumer de gama media.
- **Opciones de despliegue:** transformers, llama.cpp y Ollama para GGUF, TGI (tag text-generation-inference), endpoints compatibles con la infraestructura de Hugging Face; LM Studio en local.
- **Latencia y throughput:** no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Evaryx Vortex Coder 7B | 7,6 B | 2.048 | evaryx-community-license-1.0 | Ajuste de Qwen2.5-Coder, enfocado a JSON estricto |
| Qwen2.5-Coder-7B-Instruct | 7,6 B | 32.768 (base) | Apache 2.0 (base) | Modelo base; contexto mucho mayor |
| CodeLlama-7B-Instruct | 7 B | 16.384 | Llama 2 community | Código generalista en inglés |
| DeepSeek-Coder-7B-Instruct | 7 B | 16.384 | DeepSeek license | Orientado a completado y código multilingüe |

La principal diferencia frente al resto es el enfoque en tool calling JSON para agentes, compensado con un contexto de solo 2.048 tokens.

## Limitaciones y advertencias
- **Contexto muy limitado:** solo 2.048 tokens frente a los 32.768 del Qwen2.5-Coder base, lo que restringe tareas de análisis de código extenso o conversaciones largas.
- **Solo inglés:** no hay soporte multilingüe documentado.
- **Licencia contradictoria:** el campo del Hub marca "other" con licencia evaryx-community-license-1.0, pero la model card afirma "Licensed under Apache 2.0" y "100% Private & Commercial-Ready (Apache 2.0)". Es necesario consultar LICENSE.md antes de uso comercial.
- **Riesgo de alucinación en código:** como todo modelo de 7B sin benchmarks publicados, puede inventar APIs, métodos o firmas; conviene validar con tests y linters.
- **Sesgos de dominio:** entrenado mayoritariamente en problemas de programación y trayectorias de tool calling; no está orientado a razonamiento general ni a temas no técnicos.
- **Sin benchmarks ni evaluación independiente** que respalden las afirmaciones de la model card sobre JSON limpio y depuración.
- **Reputación del autor:** el modelo tiene 163 descargas y 1 like, con actividad reciente (diciembre de 2026), sin evidencia pública de auditoría ni adopción generalizada.
- **Longitud de secuencia de entrenamiento no documentada:** la ventana declarada de 2.048 tokens sugiere entrenamiento de contexto corto; no se garantiza extrapolación a entradas más largas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/EvaryxTechnologies/Evaryx-Vortex-Coder-7B
- Versión GGUF (citada en la model card): https://huggingface.co (enlace genérico en la card, sin URL completa en la información proporcionada)
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-Coder-7B-Instruct
- Datasets mencionados: hermes-function-calling-v1, Magicoder-OSS-Instruct
- Suite de modelos: Evaryx Cyber-X 7B, Evaryx Core 8B (enlaces genéricos a Hugging Face en la card)
- Papers, blogs y demos adicionales: no disponible
