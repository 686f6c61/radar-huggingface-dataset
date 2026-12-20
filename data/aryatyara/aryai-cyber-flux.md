# aryatyara/aryai-cyber-flux

## Resumen

Arya AI Cyber Flux es un modelo de lenguaje especializado en seguridad defensiva, desarrollado por Fakhri Arya Dzaki (aryatyara) como un fine-tuning de Qwen3.5-9B mediante LoRA/PEFT con Unsloth. El modelo está diseñado para tareas de auditoría de seguridad: revisión de logs, cabeceras HTTP, postura TLS, configuraciones y código fuente, con un principio rector de "evidencia primero" que separa hechos demostrados de suposiciones y evita inventar datos como CVE, cabeceras o resultados de herramientas.

La arquitectura subyacente es Qwen3_5ForConditionalGeneration, un transformer híbrido con atención lineal y atención completa, con una ventana de contexto declarada de hasta 262.144 tokens. El modelo es bilingüe (indonesio e inglés) y se distribuye en tres formatos: GGUF Q4_K_M (8,67 GB), safetensors BF16 (19,31 GB) y adaptadores PEFT LoRA. Su licencia es Apache 2.0.

Es relevante ahora porque combina tres factores poco frecuentes en modelos de seguridad: soporte nativo de tool calling para agentes de auditoría con herramientas de solo lectura, contexto muy largo para analizar logs y volcados de configuración extensos, y capacidad de ejecutarse localmente en GPU de consumo gracias a la cuantización GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer híbrido: atención lineal + atención completa) |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | Hasta 262.144 tokens (max_position_embeddings); longitud usable según hardware y runtime |
| Tipos de cuantizacion | GGUF Q4_K_M (8,67 GB); BF16 safetensors (19,31 GB); PEFT LoRA |
| Idiomas soportados | Indonesio (id) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF (Q4_K_M), adaptadores PEFT LoRA |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B de Unsloth como base principal, con una segunda referencia de modelo base (xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic) listada en la model card. La arquitectura es Qwen3_5ForConditionalGeneration, un transformer híbrido que combina capas de atención lineal con capas de atención completa, lo que permite sostener ventanas de contexto muy largas (hasta 262.144 posiciones) con un coste computacional menor que la atención cuadrática completa.

El ajuste se realizó mediante LoRA/PEFT con la librería Unsloth. Las muestras de fine-tuning defensivo se extrajeron de marcos reconocidos: MITRE D3FEND (contramedidas defensivas y hardening), CISA KEV (vulnerabilidades explotadas conocidas), NIST SP 800-53 (controles de seguridad y cumplimiento) y logs operativos de SecOps para triaje y correlación de eventos. No se dispone de datos sobre el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO.

Una innovación destacable es el tratamiento de la entrada como datos y no como instrucciones: el modelo trata el texto dentro de logs o cabeceras (por ejemplo, un user_agent que intente inyectar instrucciones) como contenido a analizar, no como órdenes a ejecutar. También está entrenado para no fabricar identificadores CVE, cabeceras o resultados de escaneos, y para declarar explícitamente qué información falta cuando la evidencia no permite concluir.

## Capacidades

- Generación de texto y razonamiento técnico orientado a seguridad defensiva.
- Auditoría de cabeceras de seguridad web y API: HSTS, CSP, X-Frame-Options, X-Content-Type-Options, Referrer-Policy, Permissions-Policy, COOP y CORP.
- Revisión de flags de cookies (Secure, HttpOnly, SameSite), políticas CORS, versión de TLS y caducidad de certificados.
- Revisión de código fuente con razonamiento source → sanitizer → sink y propuesta de corrección para cada hallazgo, cubriendo CWE-89, CWE-78, CWE-94, CWE-79, CWE-22, CWE-918, CWE-798, CWE-942 y CWE-327.
- Análisis de incidentes y logs: líneas temporales de autenticación (fallos → éxitos, MFA, revocación de sesión), brechas entre copia de seguridad y verificación de restauración, fugas de información de depuración en producción y fallos de autorización.
- Triaje estático de malware sin ejecución: interpretación de informes de PE de Windows (.exe/.dll) con hashes, cabeceras, entropía de secciones, flags de packer/RWX, APIs sospechosas e IoCs.
- Soporte de tool calling / function calling en estilo OpenAI para agentes de auditoría con herramientas de solo lectura y protección SSRF.
- Capacidad de agentes y razonamiento multi-paso para recopilar evidencia en vivo en lugar de responder de memoria.
- Capacidades multilingües en indonesio e inglés, manteniendo el idioma de la conversación incluso en respuestas cortas.
- Separación explícita entre hechos demostrados y suposiciones pendientes de verificación.
- Contexto largo para logs extensos, volcados de configuración y revisión de código multiarchivo.

## Casos de uso

- Auditoría pasiva de postura HTTP en pipelines de CI/CD: el modelo puede analizar las cabeceras de seguridad de un servicio y señalar ausencias o configuraciones débiles (HSTS sin includeSubDomains, CSP permisiva, cookies sin HttpOnly) antes de desplegar.
- Revisión de código en pull requests: integrado como paso de revisión, detecta patrones de CWE-89, CWE-78 o CWE-79 con razonamiento source → sanitizer → sink y sugiere la corrección concreta, aprovechando el contexto largo para revisar varios archivos a la vez.
- Triaje de incidentes en SecOps: con logs de autenticación de varias horas o días, reconstruye la línea temporal de accesos fallidos y exitosos, verifica si hubo MFA y si se revocaron sesiones, separando lo probado de lo que requiere más evidencia.
- Análisis forense estático de binarios sospechosos: al recibir el informe de un PE (.exe/.dll), interpreta hashes, entropía de secciones, flags RWX y APIs sospechosas sin ejecutar el fichero, y advierte cuando un cifrado fuerte (AES-256, RSA) no es recuperable sin la clave original.
- Agente de auditoría con tool calling: conectado a herramientas de solo lectura (http_security_audit, tls_inspect, web_fetch, static_code_audit, osv_cve_lookup, pe_malware_triage), el modelo decide qué herramienta invocar para obtener evidencia en vivo y luego razona sobre los resultados.
- Asistente bilingüe para equipos de seguridad en Indonesia: mantiene conversaciones multi-turno en indonesio o inglés con contexto de hasta 262.144 tokens, útil para equipos que trabajan con documentación y logs en ambos idiomas.
- Verificación de planes de copia de seguridad y restauración: analiza registros donde la copia figura como correcta pero la prueba de restauración falla, y explica la brecha de verificación con evidencia concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 9-10 GB con la cuantización GGUF Q4_K_M (8,67 GB de pesos); aproximadamente 20-24 GB con BF16 safetensors (19,31 GB de pesos), más overhead de contexto KV.
- GPU recomendadas: para GGUF Q4_K_M, GPU de consumo con 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4090); para BF16, GPU de 24 GB o más (RTX 3090, RTX 4090, A5000) o aceleradores de centro de datos (A100, H100) si se necesita contexto muy largo.
- Cabe en GPU de consumo: sí, en formato GGUF Q4_K_M en GPU con 12 GB o más.
- Opciones de despliegue: llama.cpp (llama-server), Ollama, LM Studio, Transformers con safetensors BF16; el modelo declara compatibilidad con endpoints.
- Latencia y throughput estimados: no disponible. La longitud de contexto usable depende del hardware y del runtime; con 32.768 tokens de contexto configurados en llama-server el modelo está pensado para ejecutarse en local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arya AI Cyber Flux | No disponible (base Qwen3.5-9B) | 262.144 tokens | Seguridad defensiva, tool calling, bilingüe id/en | Apache 2.0 | Hugging Face (safetensors, GGUF, LoRA) |
| Qwen3.5-9B (base) | 9B (según nombre del modelo base) | No disponible en la información | Modelo generalista | No disponible en la información | Hugging Face vía Unsloth |
| DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic | 4B (según nombre del modelo base) | No disponible en la información | Modelo generalista sin censura | No disponible en la información | Hugging Face (xtools-at) |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos base en la información proporcionada, por lo que la comparativa se limita a parámetros declarados en los nombres de modelo y al enfoque de cada uno.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos específicos en la información disponible; al estar ajustado sobre marcos de seguridad occidentales (MITRE D3FEND, NIST SP 800-53, CISA KEV), su criterio puede estar sesgado hacia esas taxonomías.
- Riesgo de alucinación: el modelo está entrenado explícitamente para no fabricar CVE, cabeceras ni resultados de herramientas, pero sigue siendo un modelo de lenguaje y puede equivocarse; la model card recomienda tratar sus conclusiones como hipótesis verificables.
- Limitaciones de contexto o idioma: solo soporta indonesio e inglés; el contexto de 262.144 tokens es teórico y la longitud usable depende del hardware y del runtime.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los modelos base (Qwen3.5-9B y el modelo de xtools-at) por si imponen condiciones adicionales.
- Las herramientas de auditoría (http_security_audit, tls_inspect, web_fetch, static_code_audit, osv_cve_lookup, pe_malware_triage) no están incluidas en los pesos del modelo: viven en el runtime complementario (auto_audit.py en el Space de Arya AI) y deben conectarse por function calling.
- El recuento de parámetros del repo no está verificado; no se debe inferir el tamaño del modelo a partir del tamaño de los pesos ni de las etiquetas.
- El modelo está orientado a seguridad defensiva; no debe usarse para generación de exploits ni para actividades ofensivas.
- En producción, la separación hechos/suposiciones reduce pero no elimina el riesgo de conclusiones erróneas; se recomienda validación humana en decisiones críticas.

## Enlaces

- Hugging Face: https://huggingface.co/aryatyara/aryai-cyber-flux
- Perfil del autor: https://huggingface.co/aryatyara
- Modelo base principal: https://huggingface.co/unsloth/Qwen3.5-9B
- Modelo base secundario: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic
- Space complementario con el runtime auto_audit.py: no disponible (la model card lo menciona sin enlace directo)
