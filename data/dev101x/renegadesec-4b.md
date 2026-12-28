# dev101x/RenegadeSec-4B

## Resumen

RenegadeSec-4B es un ajuste fino (LoRA) del modelo base Qwen/Qwen3.5-4B desarrollado por el equipo RenegadeCrew (DevCop95), orientado a ciberseguridad defensiva: ingeniería de detección, inteligencia de amenazas (CTI) y seguridad de aplicaciones (AppSec). El modelo se distribuye como adaptador PEFT sobre el base, con variantes cuantizadas GGUF para Ollama y llama.cpp, y cubre tanto inglés como castellano.

Su propuesta diferencial no es solo el modelo, sino la combinación de este con una aplicación de chat que valida las respuestas contra catálogos reales (CISA KEV, MITRE ATT&CK 20.2, SigmaHQ) mediante código determinista de verificación. El adaptador publicado en v1.0 es un LoRA de rango 32 (alpha 64) sobre capas de atención y MLP, con 42.467.328 parámetros entrenables, entrenado sobre corpus específicos de CWE, ATT&CK STIX, reglas Sigma y descripciones de vulnerabilidades de Nuclei.

Es relevante ahora porque propone un patrón de despliegue en el que el modelo genera contenido estructurado (reglas Sigma, mapeos CWE, IDs de ATT&CK) y el código externo comprueba la validez estructural y la fidelidad a los catálogos, reduciendo el riesgo de alucinación en un dominio donde los errores tienen consecuencias operativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-4B) con adaptadores LoRA (MLP + atención, r=32, alpha=64) |
| Parametros totales | 4B en el modelo base; 42.467.328 parámetros entrenables en el adaptador |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M, Q5_K_M, Q8_0; bf16 en el adaptador PEFT |
| Idiomas soportados | Inglés (en) y castellano (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) y GGUF (repo separado dev101x/RenegadeSec-4B-GGUF) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA de Qwen/Qwen3.5-4B. El adaptador publicado en v1.0 tiene rango 32 y alpha 64, aplicado sobre capas de atención y MLP, con 42.467.328 parámetros entrenables. Se entrenó y evaluó en modo no-thinking (`enable_thinking=False`), por lo que el autor recomienda usar respuestas directas sin etiquetas think y, en llama.cpp, `--reasoning-budget 0`.

Los datos de entrenamiento se describen por dominio: MITRE CWE Top 35 más 372 descripciones reales de vulnerabilidades single-CWE de ProjectDiscovery Nuclei (en inglés y castellano) para mapeo de causa raíz; 400 descripciones oficiales de Enterprise ATT&CK en formato STIX más pares contrastivos de sub-técnicas para extracción de ATT&CK; 380 reglas reales de SigmaHQ validadas con análisis YAML estricto sin claves duplicadas para generación de reglas Sigma; y datos de endurecimiento de código, trampas de alucinación en logs benignos, triaje offline de Base64 UTF-16LE y defensa frente a inyección indirecta de prompts en ambos idiomas. No se especifica el número total de tokens de entrenamiento ni si hubo RLHF o DPO.

La innovación destacable es el patrón de verificación externa: la aplicación de chat (app/renegadesec_chat.py y app/verifiers.py) carga el catálogo CISA KEV en vivo, siete avisos fijos y MITRE ATT&CK 20.2; sugiere IDs de ATT&CK antes de la respuesta, los comprueba después, contrasta la respuesta con los registros, valida el YAML de Sigma sin claves duplicadas, rechaza CVE que no figuren en ningún catálogo y decodifica comandos PowerShell `-EncodedCommand` en local. Estas comprobaciones son código determinista y solo se ejecutan en la aplicación de chat, no con Ollama ni con transformers.

## Capacidades

- Generación de texto técnico en ciberseguridad en inglés y castellano.
- Mapeo de causa raíz a CWE (evaluado con CTIBench CTI-RCM).
- Extracción de técnicas y sub-técnicas MITRE ATT&CK (evaluado con CTIBench CTI-ATE).
- Generación de reglas Sigma YAML en formato de producción, validables con análisis estricto sin claves duplicadas.
- Razonamiento sobre telemetría y detección: consultas KQL para Microsoft Sentinel, Elastic EQL, LOLBAS y LOLRMM.
- Referencia a CISA KEV, NIST 800-53, Atomic Red Team y contextos de purple team.
- Endurecimiento de código (AppSec) y parcheo seguro.
- Defensa frente a inyección indirecta de prompts en inglés y castellano.
- Triaje offline de cargas Base64 UTF-16LE y comandos PowerShell codificados.
- Modo de respuesta directa no-thinking recomendado por el autor (etiquetas think desactivadas).
- No se documentan capacidades de visión, audio, tool calling ni razonamiento multi-paso con agentes.

## Casos de uso

- Generación de reglas Sigma para SIEM: el modelo produce YAML de detección a partir de una descripción de comportamiento sospechoso, y el validador de la aplicación comprueba que no haya claves duplicadas y que la estructura sea correcta antes de proponerla al analista.
- Mapeo de vulnerabilidades a CWE: dada la descripción de un fallo (por ejemplo, un off-by-slash en Nginx), el modelo devuelve el CWE correspondiente (CWE-22) con justificación, útil para priorizar parches y enlazar con NIST 800-53.
- Extracción de técnicas ATT&CK desde informes: a partir de descripciones en STIX o texto libre de un incidente, el modelo identifica técnicas y sub-técnicas, que la aplicación contrasta con el catálogo ATT&CK 20.2 para detectar identificadores incorrectos.
- Triaje de alertas SOC: el modelo interpreta logs y comandos sospechosos, incluidos PowerShell `-EncodedCommand`, que la aplicación decodifica en local para evitar ejecución y facilitar el análisis.
- Detección de amenazas con LOLBAS y LOLRMM: consultas sobre binarios legítimos abusados y herramientas de monitorización y gestión remotas maliciosas, con salida orientada a reglas de detección.
- Endurecimiento de código en revisión de pull requests: el modelo propone parches seguros para vulnerabilidades comunes en aplicaciones web, aprovechando el entrenamiento específico en AppSec.
- Evaluación de robustez frente a prompt injection: el modelo se usa como asistente que debe ignorar instrucciones incrustadas en documentos o logs, con entrenamiento específico en inyección indirecta en inglés y castellano.
- Asistencia bilingüe en equipos hispanohablantes: respuestas en castellano manteniendo terminología técnica y estándares (CWE, ATT&CK, Sigma) en su forma canónica.

## Benchmarks y rendimiento

El autor reporta resultados agregados en el repositorio GGUF, sin desglose por benchmark individual:

| Metrica | Resultado |
|---|---|
| Evaluacion externa (Q8_0) | 9/10, misma puntuacion que bf16 |
| Evaluacion externa (Q5_K_M) | 8/10, preserva Sigma YAML estricto |
| Evaluacion externa (Q4_K_M) | 8/10 |
| Throughput en CPU (Q4_K_M) | 12,3 tok/s |

El autor indica que el adaptador r=32 lee peor los registros proporcionados que el adaptador anterior r=16, y remite a la sección de benchmarks del repositorio para el detalle del benchmark de 9 catálogos con 300 casos no vistos. No se han publicado en la información disponible resultados numéricos por benchmark (MMLU, HumanEval, GSM8K, CTIBench, SecBench, CyberSecEval 4) más allá de las referencias cualitativas mencionadas.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: Q4_K_M requiere aproximadamente 2,74 GB de pesos; Q5_K_M, 3,09 GB; Q8_0, 4,48 GB. En bf16 con el adaptador PEFT, el modelo base de 4B ocupa del orden de 8 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16; las cuantizaciones GGUF permiten ejecución en CPU y en GPUs de consumo con 4-6 GB.
- Cabe en GPU de consumo: sí, en tarjetas tipo RTX 3060/4060 o superiores con las cuantizaciones Q4_K_M y Q5_K_M; Q8_0 requiere algo más de margen.
- Opciones de despliegue: Ollama (repositorio GGUF con etiquetas Q4_K_M, Q5_K_M y Q8_0), llama.cpp (con `--reasoning-budget 0`), transformers con peft (cargando el base Qwen/Qwen3.5-4B y el adaptador).
- Latencia y throughput: 12,3 tok/s en CPU con Q4_K_M según el autor; no se reportan cifras para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RenegadeSec-4B | 4B (base) + LoRA r=32 | No disponible | Ciberseguridad defensiva, CTI, AppSec, EN/ES | Apache 2.0 | Hugging Face (PEFT y GGUF), Ollama |
| Qwen/Qwen3.5-4B | 4B | No disponible | Modelo generalista multilingüe | Apache 2.0 | Hugging Face |
| Adaptador anterior RenegadeSec v1.0 r=16 | 4B (base) + LoRA r=16 | No disponible | Lector anclado a 9 catálogos | Apache 2.0 | No disponible como artefacto separado en la información |

No se dispone de datos de benchmarks comparativos frente a modelos de seguridad especializados de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Las verificaciones deterministas (catálogos, ATT&CK, Sigma YAML) solo funcionan en la aplicación de chat; con Ollama o transformers las respuestas no se comprueban.
- `STRUCTURE OK` indica que una regla Sigma está bien formada, no que detecte realmente el ataque descrito.
- El adaptador r=32 lee peor los registros proporcionados que el adaptador anterior r=16, según reconoce el autor.
- Riesgo de alucinación en identificadores CVE, CWE y ATT&CK si no se usa la capa de verificación; la aplicación rechaza CVE que no estén en catálogo.
- Cobertura lingüística limitada a inglés y castellano.
- El modelo está entrenado en modo no-thinking; activar el razonamiento (etiquetas think) puede degradar la calidad de las respuestas.
- Longitud de contexto no documentada en la información disponible.
- El repositorio tiene pocas descargas (134) y likes (1), lo que limita la evidencia externa de uso en producción.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las obligaciones de atribución y el estado del modelo base Qwen3.5-4B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dev101x/RenegadeSec-4B
- Repositorio GGUF: https://huggingface.co/dev101x/RenegadeSec-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio GitHub: https://github.com/renegadecrew/RenegadeSec-4B
- Aplicación de chat: https://github.com/renegadecrew/RenegadeSec-4B/blob/main/app/renegadesec_chat.py
- Verificadores: https://github.com/renegadecrew/RenegadeSec-4B/blob/main/app/verifiers.py
- Modelfile para Ollama: https://github.com/renegadecrew/RenegadeSec-4B/blob/main/Modelfile
- Demo en Colab: https://colab.research.google.com/github/renegadecrew/RenegadeSec-4B/blob/main/RenegadeSec-4B_v1_Colab_Demo.ipynb
- Perfil del autor: https://github.com/DevCop95
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Referencias arXiv citadas en los tags: arxiv:2609.10707, arxiv:2610.09906, arxiv:2610.10608, arxiv:2304.09848, arxiv:2305.14627, arxiv:2409.11242, arxiv:2606.18166, arxiv:2412.10872
