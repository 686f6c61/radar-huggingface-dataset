# DuoNeural/Nanbeige4.3-3B-Aegis-SecOps-GGUF

## Resumen

Nanbeige4.3-3B-Aegis-SecOps es un ajuste fino (fine-tune) del modelo base Nanbeige/Nanbeige4.3-3B, desarrollado por DuoNeural y orientado a ciberseguridad defensiva (blue team), respuesta a incidentes y forense digital (DFIR), operaciones de SOC y administración de sistemas local. El modelo se distribuye en este repositorio únicamente en formato GGUF cuantizado, pensado para despliegue en el borde (edge) sobre portátiles de consumo, GPUs individuales e incluso hardware móvil moderno. La versión publicada es una preview (v1-preview) y el propio autor advierte de que no se ha probado en despliegues autónomos de larga duración.

El modelo base es un transformer denso con arquitectura de tipo looped transformer: 22 capas físicas ejecutadas dos veces (44 pasadas efectivas), hidden size de 3072, 48 cabezas de atención con 8 cabezas KV por GQA y una ventana de contexto nativa de 512K tokens mediante RoPE con theta de 120.000.000. El fine-tune se entrenó a 16.384 tokens sin truncamiento, congelando embeddings y lm_head, mediante LoRA de r=32 y alpha=32 sobre una única RTX 3090 durante aproximadamente 2 horas y 9 minutos.

La relevancia del modelo reside en su enfoque: los fine-tunes abiertos suelen priorizar chat general o herramientas ofensivas, mientras que este se calibra explícitamente para trabajo defensivo autorizado (triaje de alertas, análisis de logs, autoría de reglas YARA y Sigma, endurecimiento de Linux, Windows y PowerShell) y para resistir inyección indirecta de prompts. Además conserva capacidades de codificación y de llamada a herramientas para operar con dos arneses de agente (Nous Hermes Agent y Claude Code), lo que lo convierte en un asistente local de ingeniería y SecOps.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer denso (NanbeigeForCausalLM), 22 capas físicas con num_loops=2 (44 pasadas efectivas), GQA con 8 cabezas KV |
| Parametros totales | 4.169.800.704 (4,17B almacenados); 3,149B sin embeddings; 7,319B activos por forward pass |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Entrenado a 16.384 tokens; ventana nativa de 512K tokens (rope_theta = 120.000.000) |
| Tipos de cuantizacion | GGUF Q8_0, Q4_K_M, IQ4_XS, IQ3_XXS, IQ2_XXS (estos últimos con imatrix); también existen BF16 safetensors y adaptador LoRA en el repo hermano |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (este repositorio); BF16 safetensors y LoRA en el repositorio DuoNeural/Nanbeige4.3-3B-Aegis-SecOps |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B es un transformer denso con un esquema de bucle (looped transformer): 22 capas de decodificador que se ejecutan dos veces, dando 44 pasadas efectivas, con hidden_size de 3072, intermediate_size de 10752, 48 cabezas de atención y 8 cabezas KV mediante GQA (kv_channels = 128). La tabla de embeddings y la lm_head están desacopladas (untied) y suman 1,021B parámetros sobre un vocabulario de 166.144 tokens. La ventana nativa es de 512K tokens con rope_theta de 120.000.000, y el footprint de KV en FP16 es de 176,0 KiB por token, lo que hace recomendable el uso de caché KV en Q8_0 dentro de llama.cpp para despliegue en el borde.

El ajuste fino se realizó con LoRA completo en BF16 (r=32, alpha=32, dropout=0,05, learning rate 4e-5, embeddings y lm_head congelados, pérdida CCE con num_items_in_batch exacto) sobre una sola RTX 3090 de 24 GiB, con un pico de 18,78 GiB y un throughput medio de 1.001,0 tokens/s. El entrenamiento duró 128,94 minutos (380 pasos de optimizador, 1,0 época) con un coste estimado de 0,56 dólares de cómputo. El corpus se presupuestó por tokens de asistente (assistant_only_loss=True), con firewall de fuga de datos (holdout determinista IPI-v1 y deduplicación ARVO/CVE frente a la evaluación) y sin truncamiento de trayectorias. La mezcla real fue: 36,9% parcheo de seguridad, C/Python y agentes multi-arnés; 27,8% administración de sistemas Linux, Windows y PowerShell; 22,2% blue team, SOC, DFIR y análisis de malware; 9,7% replay anti-olvido y de pensamiento híbrido; y 3,3% endurecimiento frente a inyección indirecta de prompts. Las fuentes principales incluyen Nemotron-SFT-Agentic-v4, Nemotron-Terminal-Corpus, Nemotron-SFT-SWE-v3, Primus-Reasoning, blueteam-v10 y trayectorias de Claude Code y Hermes.

## Capacidades

- Generación de texto y razonamiento orientado a seguridad defensiva: triaje de alertas, análisis de logs, correlación de eventos y redacción de informes de incidente.
- Autoría de reglas de detección: reglas YARA, Sigma y consultas de búsqueda para SOC.
- Análisis de malware y DFIR: interpretación de artefactos, deduplicación de CVEs y razonamiento sobre trayectorias de ataque.
- Administración de sistemas: endurecimiento y diagnóstico en Linux, Windows y PowerShell.
- Codificación general y parcheo de seguridad en C y Python, con preservación de capacidades de SWE mediante replay.
- Llamada a herramientas (tool calling / function calling) en formato XML `<tool_call>` nativo de Qwen3-Coder, compatible con Nous Hermes Agent y Claude Code.
- Operación como agente multi-paso dentro de arneses de agente, con adaptador de arnés (harness-adapter).
- Modo de pensamiento híbrido: 86,8% de las respuestas con etiquetas think activadas y 13,2% en modo rápido con enable_thinking=False para triaje veloz.
- Resiliencia frente a inyección indirecta de prompts (IPI) gracias al entrenamiento específico de endurecimiento.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Triaje de alertas en un SOC local: el modelo analiza eventos y logs de seguridad sin enviar artefactos sensibles a APIs de terceros, clasifica la severidad y propone siguientes pasos; su ventana de 16K tokens entrenados y su contexto nativo de 512K permiten manejar lotes de logs extensos.
- Respuesta a incidentes y DFIR en entornos air-gapped: con cuantizaciones IQ2/IQ3 que caben en portátiles, un analista puede ejecutar el modelo en local para interpretar artefactos forenses y redactar la línea temporal del incidente.
- Autoría de detecciones: generación y revisión de reglas Sigma y YARA para pipelines de detección, apoyándose en el entrenamiento específico en blue team y en la resistencia a inyección de prompts en contenido no confiable.
- Endurecimiento de servidores: el modelo produce y revisa comandos de Linux, Windows y PowerShell para hardening, con la advertencia de revisar cada comando antes de ejecutarlo en producción.
- Asistente de codificación y parcheo en CI/CD: integrado como agente con tool calling en Claude Code o Hermes Agent, puede proponer parches en C y Python y ejecutar pasos de terminal dentro de un pipeline controlado.
- Asistente local de sysadmin para homelabs y pequeños equipos: despliegue en una única GPU de consumo o en hardware móvil moderno con llama.cpp y caché KV en Q8_0, ofreciendo soporte diario de operaciones sin coste de API.
- Análisis de contenido no confiable: uso como filtro o asistente que procesa correos, tickets o páginas web potencialmente maliciosas, aprovechando el entrenamiento anti-IPI para no desviarse por instrucciones inyectadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los benchmarks son preliminares y no exhaustivos: las suites basadas en Docker como Terminal-Bench 2.0 y SWE-bench Verified están pendientes, y las ejecuciones de Tier 1 usaron subconjuntos en modo rápido sin pensamiento. No se han live-testeado despliegues autónomos de larga duración.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,2 GB con Q8_0, 2,4 GB con Q4_K_M, 2,3 GB con IQ4_XS y entre 1,3 y 1,5 GB con IQ2_XXS/IQ3_XXS (tamaños de los artefactos publicados).
- GPU recomendadas: RTX 3090 (usada para el entrenamiento, 24 GiB), RTX 4090, A100 y H100 para mayor throughput; cualquier GPU de consumo con 6-8 GB o más puede ejecutar las cuantizaciones bajas.
- Cabe en GPU de consumo: sí, en tarjetas con 4-8 GB de VRAM según cuantización; también en hardware móvil moderno según el autor.
- Opciones de despliegue: llama.cpp (recomendado, con caché KV en Q8_0 para eficiencia en el borde), Ollama y otros runners compatibles con GGUF; los safetensors BF16 y el adaptador LoRA del repo hermano permiten vLLM o TGI con transformers.
- Latencia y throughput estimados: no se han publicado métricas de inferencia; solo se conoce el throughput de entrenamiento (1.001,0 tokens/s en una RTX 3090).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Aegis-SecOps | 4,17B (3,15B sin embeddings) | 512K nativo, entrenado a 16K | Blue team, DFIR, SOC y sysadmin | Apache-2.0 | GGUF en HF |
| Nanbeige4.3-3B (base) | 4,17B | 512K | Chat general y codificación | Apache-2.0 | Safetensors en HF |
| Modelos de seguridad ofensiva de tamaño similar | no disponible | no disponible | Herramientas ofensivas | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas de la misma categoría; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Es una preview (v1-preview): puede no ser la versión final y no se ha probado en despliegues autónomos de agente a largo plazo.
- Los benchmarks son incompletos: faltan Terminal-Bench 2.0, SWE-bench Verified y otras suites; los resultados de Tier 1 usaron subconjuntos en modo rápido.
- Riesgo de alucinación en comandos, reglas de detección y análisis forense: el autor recomienda revisar todo comando o regla generada antes de ejecutarla en producción.
- Idiomas: solo inglés; no hay soporte declarado de castellano ni de otros idiomas.
- Sesgos: no se documentan sesgos específicos en la información disponible; al entrenarse sobre corpus de seguridad y agentes, puede heredar sesgos de esas fuentes.
- Licencia Apache-2.0: permite uso comercial, pero el modelo se presenta como asistente defensivo experimental y no como sustituto de un analista humano.
- El corpus de entrenamiento prioriza trabajo defensivo autorizado; el uso ofensivo no está respaldado por el diseño del modelo.
- El footprint de KV en FP16 es elevado (176,0 KiB por token); para contexto largo en el borde es necesario usar caché KV cuantizada en Q8_0.

## Enlaces

- Repositorio GGUF: https://huggingface.co/DuoNeural/Nanbeige4.3-3B-Aegis-SecOps-GGUF
- Repositorio BF16 safetensors y LoRA: https://huggingface.co/DuoNeural/Nanbeige4.3-3B-Aegis-SecOps
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Commit del modelo base fijado: 2840e39d4ab71e0b7fc34c9ee2b3acfcae134a12
- Nemotron-SFT-Agentic-v4: https://huggingface.co/nvidia/Nemotron-SFT-Agentic-v4
- Nemotron-Terminal-Corpus: https://huggingface.co/nvidia/Nemotron-Terminal-Corpus
- Nemotron-SFT-SWE-v3: https://huggingface.co/nvidia/Nemotron-SFT-SWE-v3
- Primus-Reasoning: https://huggingface.co/trendmicro-ailab/Primus-Reasoning
- blueteam-v10: https://huggingface.co/k3nn3dy/blueteam-v10
- Trayectorias Claude Code y Hermes: https://huggingface.co/WhitzardAgent/ClaudeCode-Hermes
- Trayectorias SWE de Claude Code: https://huggingface.co/liangzhidanta/claude-code-glm53-swesmith-trajectories
- IT_Support_V2: https://huggingface.co/benjaminmacklin/IT_Support_V2
