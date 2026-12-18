# kodaduo/CodeShield-AI-Q4_K_M-GGUF

## Resumen

CodeShield-AI (7B) es un modelo de lenguaje especializado en auditoría de seguridad de código, desarrollado por kodaduo y publicado en Hugging Face. Se trata de un ajuste fino de Qwen/Qwen2.5-Coder-7B-Instruct realizado con QLoRA (4-bit NF4 vía Unsloth) y entrenado sobre un dataset orientado a reparación defensiva de vulnerabilidades, con el objetivo de inspeccionar código fuente, mapear hallazgos a identificadores CWE (Common Weakness Enumeration), explicar el impacto de los exploits y generar versiones parcheadas.

La versión publicada en esta ficha es la cuantización Q4_K_M en formato GGUF (4,68 GB), pensada para despliegue local con Ollama o llama.cpp en hardware modesto. El modelo base aporta una ventana de contexto de hasta 32.768 tokens (8.192 recomendados para auditorías) y una arquitectura transformer densa de 7.615.616.512 parámetros. Su relevancia actual radica en que ofrece capacidades de análisis estático asistido por IA ejecutables en local, sin depender de APIs externas, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 32.768 tokens (8.192 recomendados para auditorías) |
| Tipos de cuantizacion | Q4_K_M (GGUF); pesos completos en 16-bit Safetensors en el repo kodaduo/CodeShield-AI |
| Idiomas soportados | Inglés y uzbeko (según model card); lenguajes de programación: Python, JavaScript/TypeScript, PHP, C/C++, Java, Go, SQL |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M); Safetensors 16-bit en el repositorio de pesos completos |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura transformer densa de Qwen2.5-Coder-7B-Instruct, con 7,6B parámetros. El ajuste fino se realizó mediante QLoRA con cuantización 4-bit NF4 usando Unsloth, exportado posteriormente a Safetensors de 16 bits y cuantizado a Q4_K_M para distribución en GGUF. No se han documentado innovaciones arquitectónicas propias más allá del ajuste fino; las capacidades técnicas heredadas son las del modelo base (atención estándar, decodificación autoregresiva).

El dataset de entrenamiento se compone en un 85% de CyberNative/Code_Vulnerability_Security_DPO (pares de reparación defensiva de vulnerabilidades) y un 15% de mlabonne/FineTome-100k (retención de capacidades generales de código y razonamiento). La partición es de 3.609 muestras de entrenamiento, 773 de validación y 774 de test. La pérdida final documentada es de 0,2660 en entrenamiento y 0,2870 en validación.

## Capacidades

- Inspección de código fuente en busca de vulnerabilidades de seguridad (inyección SQL, XSS, SSRF, path traversal, command injection, deserialización insegura, IDOR, entre otras).
- Mapeo de hallazgos a identificadores CWE concretos.
- Explicación del impacto de explotación de cada vulnerabilidad detectada.
- Generación de código parcheado y endurecido listo para producción.
- Razonamiento multi-paso sobre flujos de datos y sinks peligrosos (taint checking a nivel de sink).
- Generación de código general y razonamiento heredados del modelo base (Qwen2.5-Coder-7B-Instruct).
- Soporte de conversación multi-turno con contexto de hasta 32.768 tokens.
- No se documenta soporte explícito de tool calling, function calling ni visión en la información disponible.

## Casos de uso

- Revisión de seguridad en pre-commit: el modelo puede integrarse en hooks de Git para analizar diffs antes de cada commit y señalar vulnerabilidades con su CWE correspondiente, aprovechando la ventana de 8.192 tokens recomendada para funciones o ficheros individuales.
- Auditoría de código heredado en Python o JavaScript: permite revisar funciones con `cursor.execute`, `innerHTML`, `subprocess(shell=True)` o `pickle.loads` y obtener parches concretos con `json.loads`, `textContent` o listas de argumentos con `shell=False`.
- Formación en desarrollo seguro: el modelo explica el impacto de cada vulnerabilidad y genera la versión parcheada, lo que lo hace útil como asistente didáctico en cursos de seguridad de aplicaciones.
- Análisis estático asistido en pipelines de CI/CD: mediante `llama-server` o Ollama se puede invocar el modelo desde un job de integración continua para auditar pull requests y bloquear merges con hallazgos críticos.
- Revisión de APIs web en PHP y Node.js: detecta path traversal en `path.join`/`sendFile`, SSRF en `requests.get`/`urllib` y XSS en plantillas sin escapar, con recomendaciones de allowlist de dominios y validación de rutas canónicas.
- Despliegue local en entornos con requisitos de privacidad: al ejecutarse en GPU consumer o CPU con 6-8 GB de memoria, permite auditar código propietario sin enviar fuentes a servicios externos.
- Asistencia a equipos de AppSec en triaje de hallazgos SAST: el modelo puede priorizar y explicar alertas existentes, aunque requiere verificación posterior con herramientas SAST/DAST dedicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye un campo `model-index` con `results: []` (vacío) y únicamente reporta métricas de pérdida de entrenamiento (0,2660) y validación (0,2870).

## Requisitos de hardware

- VRAM mínima estimada: 6 GB en GPU para la cuantización Q4_K_M (4,68 GB de pesos).
- RAM mínima estimada: 8 GB en CPU o memoria unificada.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM; el modelo cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 y H100 con holgura. En GPUs de 8 GB (RTX 3070, RTX 4060) cabe con contexto reducido.
- Cabe en GPU consumer: sí, desde 6 GB de VRAM.
- Opciones de despliegue: Ollama (`ollama run hf.co/kodaduo/CodeShield-AI-Q4_K_M-GGUF`), llama.cpp (`llama-server -hf kodaduo/CodeShield-AI-Q4_K_M-GGUF --port 8080 -ngl 99 -c 8192`), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.
- Ajustes recomendados de inferencia: `temperature` 0,1-0,2, `top_p` 0,9, `num_ctx` 8.192.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CodeShield-AI 7B (Q4_K_M GGUF) | 7,6B | 32.768 | Auditoría de seguridad de código (CWE, parches) | Apache 2.0 | Hugging Face (GGUF) y Safetensors 16-bit |
| Qwen2.5-Coder-7B-Instruct | 7,6B | 32.768 | Generación de código general | Apache 2.0 | Hugging Face |
| Modelos de auditoría de seguridad de código de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base Qwen2.5-Coder-7B-Instruct es el comparable más directo: misma arquitectura, mismo tamaño y misma licencia, pero sin el ajuste específico en detección de vulnerabilidades ni el mapeo a CWE. No se dispone de datos de benchmarks que permitan comparar el rendimiento cuantitativo entre ambos.

## Limitaciones y advertencias

- Riesgo de falsos positivos y de omisión de vulnerabilidades complejas de lógica de negocio que abarcan múltiples ficheros.
- La model card advierte explícitamente de que las auditorías automáticas con LLM deben verificarse con herramientas SAST/DAST dedicadas y tests unitarios antes de desplegar parches en producción.
- El contexto recomendado para auditorías es de 8.192 tokens, inferior al máximo de 32.768; revisiones de repositorios grandes requieren fragmentación.
- Los idiomas naturales documentados son inglés y uzbeko; el rendimiento en castellano no está verificado.
- La temperatura recomendada es muy baja (0,1-0,2) para mantener determinismo en la clasificación CWE y la sintaxis de los parches; valores más altos pueden degradar la precisión.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen2.5-Coder-7B-Instruct.
- El modelo está orientado a uso defensivo; no se documenta ni se respalda su uso ofensivo.
- No se han publicado benchmarks independientes que validen la tasa de detección real frente a herramientas SAST consolidadas.

## Enlaces

- Repositorio Hugging Face (GGUF Q4_K_M): https://huggingface.co/kodaduo/CodeShield-AI-Q4_K_M-GGUF
- Repositorio Hugging Face (pesos completos 16-bit Safetensors): https://huggingface.co/kodaduo/CodeShield-AI
- Repositorio GitHub (código fuente, CLI scanner y releases): https://github.com/kodaduo/CodeShield-AI
- Notebook de demostración en Colab: https://colab.research.google.com/github/kodaduo/colab/blob/main/CodeShield_AI_Demo.ipynb
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Dataset de entrenamiento principal: https://huggingface.co/datasets/CyberNative/Code_Vulnerability_Security_DPO
- Dataset de retención: https://huggingface.co/datasets/mlabonne/FineTome-100k
