# EvaryxTechnologies/Evaryx-Cyber-X

## Resumen

Evaryx Cyber-X es un modelo de lenguaje de 7.615.616.512 parametros especializado en ciberseguridad, investigacion de vulnerabilidades e ingenieria de software seguro, desarrollado por Evaryx Technologies (fundada por Evans Njoabuzina). Se construye como un fine-tuning de Qwen2.5-Coder-7B-Instruct, partiendo del checkpoint cuantizado en 4 bits de Unsloth (`unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit`), y se publica en formato completo fusionado BF16 en safetensors.

El modelo aborda la auditoria de codigo y logica de negocio, la remediacion alineada con OWASP Top 10, CWE y MITRE ATT&CK, el analisis forense de logs y la educacion en CTF. Su relevancia radica en que ofrece una alternativa abierta y desplegable (Apache 2.0) para equipos DevSecOps que necesitan asistencia automatizada en revision de codigo y respuesta a incidentes sin depender de APIs propietarias. El modelo esta etiquetado unicamente en ingles y no se han publicado resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, base Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el ejemplo de Unsloth usa max_seq_length=2048) |
| Tipos de cuantizacion | Pesos publicados en BF16 (16-bit); la model card menciona cuantizacion GGUF local y carga en 4-bit via Unsloth/bitsandbytes |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2, heredado de Qwen2.5-Coder-7B-Instruct. El fine-tuning se realizo sobre el checkpoint cuantizado en 4 bits de Unsloth, y el resultado se publica como pesos completos fusionados en BF16. La model card indica que se entreno sobre datasets curados de auditoria de ciberseguridad, inteligencia de amenazas e ingenieria de software endurecido, pero no especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Las innovaciones destacables son de dominio mas que arquitectonicas: el modelo mapea vulnerabilidades a OWASP Top 10, CWE y MITRE ATT&CK, y produce parches "drop-in" endurecidos para produccion. No se documentan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento orientado a seguridad, con modo conversacional (chat template de Qwen2).
- Revision estatica de codigo fuente en Python, JavaScript/TypeScript, Go, Java, C/C++, PHP y SQL.
- Deteccion de fallos de logica de negocio, condiciones de carrera (TOCTOU), inyeccion SQL, control de acceso roto y deserializacion insegura.
- Remediacion alineada con OWASP Top 10, CWE y MITRE ATT&CK, con parches endurecidos listos para produccion.
- Analisis forense de incidentes: reconstruccion de cadenas de intrusion multi-etapa a partir de logs de proxy, firewall y telemetria cloud.
- Defensa de cloud e infraestructura: deteccion de SSRF, escalada de privilegios IAM, configuraciones erroneas de contenedores y fugas de metadatos.
- Diseno de arquitectura segura: flujos de autenticacion endurecidos, bloqueo a nivel de fila en bases de datos, rate limiting y cifrado.
- Educacion y CTF: desglose paso a paso de causas raiz para estudiantes y pentesters.
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada (heredado potencialmente de la base Qwen2.5-Coder-Instruct, pero no confirmado).
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.

## Casos de uso

- Revision de codigo en pipelines CI/CD: el modelo puede analizar diffs o ficheros completos en Python, JS/TS, Go, Java, C/C++, PHP y SQL para detectar inyeccion SQL, control de acceso roto y deserializacion insegura antes del merge, devolviendo parches alineados con CWE y OWASP Top 10.
- Auditoria de endpoints de autenticacion: integrado en un flujo de revision de seguridad, examina controladores de login y sesion para identificar bypass de autenticacion y condiciones TOCTOU, y propone implementaciones endurecidas con bloqueo a nivel de fila y rate limiting.
- Analisis forense de incidentes: a partir de logs de proxy, firewall y telemetria cloud, reconstruye cadenas de intrusion multi-etapa y mapea las TTP del atacante a MITRE ATT&CK para priorizar la respuesta.
- Hardening de infraestructura cloud: revisa manifiestos de contenedores y politicas IAM para detectar escalada de privilegios, SSRF y fugas de metadatos, y sugiere configuraciones corregidas.
- Formacion y CTF: descompone retos de captura de la bandera paso a paso, explicando la causa raiz de cada vulnerabilidad, lo que lo hace util en programas de formacion de seguridad.
- Asistente DevSecOps en IDE: desplegado localmente con cuantizacion 4-bit via Unsloth o GGUF, ofrece revision de seguridad en tiempo real mientras el desarrollador escribe codigo, sin enviar codigo propietario a APIs externas.
- Generacion de informes de vulnerabilidad: produce descripciones tecnicas estructuradas con severidad, CWE asociado y remediacion concreta para tickets de bug bounty o auditorias internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15-16 GB en BF16 (7.615.616.512 parametros x 2 bytes); alrededor de 4-5 GB en cuantizacion 4-bit; en 8-bit, unos 8 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para BF16 en produccion; RTX 4090 (24 GB) o RTX A6000 para BF16 en local.
- Cabe en GPU consumer: si, en RTX 4090 en BF16; en GPUs de 8-12 GB (RTX 3060 12 GB, RTX 4070) solo con cuantizacion 4-bit u 8-bit.
- Opciones de despliegue: transformers (ejemplo oficial), Unsloth con carga en 4-bit, vLLM (mencionado en la model card), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y cuantizacion GGUF local para llama.cpp/Ollama (mencionada en la model card, sin ficheros GGUF publicados en el repo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Evaryx Cyber-X | 7,6 B | no disponible | Ciberseguridad y codigo seguro | Apache 2.0 | Hugging Face (EvaryxTechnologies) |
| Qwen2.5-Coder-7B-Instruct | 7,6 B | 32.768 tokens (segun documentacion publica de Qwen) | Codigo general | Apache 2.0 | Hugging Face (Qwen) |
| Codestral 22B | 22 B | 32.000 tokens (segun documentacion publica de Mistral) | Codigo general | Licencia Mistral no comercial para investigacion | Hugging Face (Mistral AI) |
| Llama 3.1 8B Instruct | 8 B | 128.000 tokens (segun documentacion publica de Meta) | Proposito general | Llama 3.1 Community License | Hugging Face (Meta) |

Nota: los datos de contexto de los modelos comparables provienen de documentacion publica general y no de la informacion proporcionada en esta ficha; el modelo base directo de Evaryx Cyber-X es Qwen2.5-Coder-7B-Instruct, por lo que hereda su arquitectura y tokenizer.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al estar entrenado solo en ingles, el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: como cualquier LLM de 7B, puede generar explicaciones de vulnerabilidades o parches plausibles pero incorrectos; toda remediacion debe validarse con pruebas y revision humana.
- Limitaciones de contexto: la model card no declara la longitud de contexto efectiva; el ejemplo de Unsloth usa 2048 tokens, lo que puede truncar auditorias de ficheros grandes si no se ajusta.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card restringe el uso previsto a ciberseguridad defensiva, pentesting autorizado, ingenieria segura y educacion; solo se deben probar sistemas con autorizacion escrita explicita.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el Hub en el momento de la ficha, sin benchmarks publicados; se recomienda evaluacion propia antes de desplegarlo. El repo ocupa 15,2 GB, lo que implica pesos BF16 completos y no incluye ficheros GGUF pregenerados.
- Riesgo de uso dual: un modelo especializado en vulnerabilidades puede ser mal utilizado; no se documentan filtros de seguridad adicionales en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/EvaryxTechnologies/Evaryx-Cyber-X
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit
- Organizacion: https://huggingface.co/EvaryxTechnologies
- Repositorio de Unsloth (mencionado en la model card): https://github.com/unslothai/unsloth
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
