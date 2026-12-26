# ggufvault/Foundation-Sec-8B-Reasoning-GGUF

## Resumen

Foundation-Sec-8B-Reasoning es un modelo de lenguaje especializado en ciberseguridad desarrollado por Foundation AI (Cisco) —bajo el nombre interno "Metis", de la familia Minerva— y publicado en noviembre de 2025. Este repositorio concreto, `ggufvault/Foundation-Sec-8B-Reasoning-GGUF`, contiene versiones cuantizadas en formato GGUF del modelo original en precisión completa (`fdtn-ai/Foundation-Sec-8B-Reasoning`), generadas con llama.cpp para su ejecución local en entornos como Ollama, llama.cpp, LM Studio, Jan u Open WebUI.

El modelo resuelve tareas de análisis de seguridad, inteligencia de amenazas (CTI), razonamiento sobre configuraciones cloud y clasificación de técnicas, tácticas y procedimientos (TTP). Está construido sobre una arquitectura LlamaForCausalLM de 8.030 millones de parámetros con una ventana de contexto de 131.072 tokens, lo que permite procesar documentos de seguridad extensos como informes de incidentes, logs o configuraciones completas.

Es relevante ahora porque ofrece un modelo de 8B especializado en seguridad con capacidades de razonamiento que, según los benchmarks publicados por el autor original, iguala o supera a GPT-5-Nano en métricas específicas de ciberseguridad (CTI-RCM: 0.753 frente a 0.672), y estas cuantizaciones GGUF permiten desplegarlo en hardware de consumo sin infraestructura cloud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only, familia Llama) |
| Parametros totales | 8.030.425.152 (8,03B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticos). Variantes iMatrix/iquants (IQ4_NL, IQ4_XS, IQ3_M...) en repo separado |
| Idiomas soportados | Inglés (en) |
| Licencia | other |
| Formato de pesos | GGUF (conversión estática K-Quant vía llama.cpp) |
| Plantilla de chat | Phi (copiada del modelo base, lista para `--jinja`) |
| Tokens de parada | `<|end|>`, `<|endoftext|>` |
| Muestreo por defecto | temperature=0.6, top_p=0.95, repetition_penalty=1.1 |
| Corpus de calibración | bartowski_v6 (GGUFVault v6 Hybrid: chat + tool + code + CoT) |
| Tamano del repositorio | 26,9 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Llama con 8,03B de parámetros en precisión completa. El repositorio GGUF es una conversión cuantizada del modelo original `fdtn-ai/Foundation-Sec-8B-Reasoning`, no un entrenamiento nuevo: la cuantización se realizó con llama.cpp mediante K-Quants estáticos en cuatro niveles (Q8_0, Q6_K, Q5_K_M, Q4_K_M). El corpus de calibración empleado por ggufvault es bartowski_v6, una mezcla estratificada de `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, diseñada para preservar calidad en chat multi-turno, tool calling, razonamiento matemático y código.

Los detalles del entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO y cualquier innovación técnica como decodificación especulativa o atención lineal) no están disponibles en la información proporcionada. La plantilla de chat Phi embebida en el GGUF incluye un system prompt por defecto que define al modelo como asistente de ciberseguridad con instrucciones de rigor en identificadores CVE/CWE/TTP, precisión en configuraciones cloud y rechazo educado de consultas dañinas o ajenas al dominio de seguridad.

## Capacidades

- Razonamiento especializado en ciberseguridad: análisis de amenazas, inteligencias CTI, clasificación de CVE, CWE, TTP y APT.
- Análisis y verificaci6n de configuraciones cloud en formatos JSON, Terraform, XML y similares, con énfasis en exactitud.
- Razonamiento de cadena de pensamiento (el sufijo "Reasoning" del modelo indica modo de razonamiento; la model card no detalla etiquetas internas concretas).
- Generación de texto conversacional multi-turno con plantilla Phi.
- Soporte de tool calling / function calling (la plantilla incluye preparación para modelos de tool; el corpus de calibración incorpora datos de tool/function calling).
- Capacidades multilingües: limitadas a inglés según los metadatos del repo.
- Adecuado para tareas de código (el corpus de calibración incluye instrucciones de Python), aunque no es un modelo code-first.
- Rechazo de solicitudes dañinas o fuera del dominio de seguridad (por diseño del system prompt).

## Casos de uso

- Triaje de alertas de seguridad: el modelo procesa informes de incidentes y logs extensos gracias a su ventana de 128K tokens, clasificando severidad y sugiriendo pasos de respuesta ordenados por prioridad.
- Inteligencia de amenazas (CTI): por su fuerte rendimiento en CTI-MCQA (0.691) y CTI-RCM (0.753), es adecuado para enriquecer indicadores, atribuir campañas y mapear TTPs de APTs.
- Revisión de configuraciones cloud: valida ficheros Terraform, JSON o XML contra buenas prácticas de seguridad antes de aplicar cambios en entornos de producción.
- Asistente de operaciones de seguridad (SecOps) en local: desplegado con Ollama o LM Studio en una estación de trabajo, permite consultar guías de remediación sin enviar datos sensibles fuera de la organización.
- Análisis de vulnerabilidades: dado un CVE, explica impacto, vector de explotación y mitigaciones, y puede relacionar CWEs asociadas con precisión.
- Generación de informes de cumplimiento: redacta informes técnicos sobre hallazgos de auditoría, explicando la lógica de cada conclusión.
- Formación y simulación: puede usarse como tutor en entornos de entrenamiento de analistas de seguridad, con filtros de rechazo integrados en el system prompt.

## Benchmarks y rendimiento

*Figuras del modelo base antes de la cuantización, copiadas del autor original (`fdtn-ai/Foundation-Sec-8B-Reasoning`):*

| Benchmark | Foundation-Sec-8B-Reasoning | Llama 3.1 8B | GPT-5-Nano |
|---|---|---|---|
| CTI-MCQA | 0.691 | 0.607 | 0.688 |
| CTI-RCM | 0.753 | 0.531 | 0.672 |
| CTI-VSP | 0.856 | 0.811 | 0.822 |
| CTI-Reasoning | 0.411 | 0.335 | 0.431 |

No se han publicado resultados de benchmarks en la información disponible para las versiones GGUF cuantizadas; las cifras anteriores corresponden al modelo en precisión completa.

## Requisitos de hardware

- VRAM estimada en inferencia (solo pesos, por cuantización): Q8_0 ≈ 8,5 GB; Q6_K ≈ 6,5 GB; Q5_K_M ≈ 5,7 GB; Q4_K_M ≈ 4,9 GB. Añadir KV cache y overhead del runtime según contexto activo (cuanto mayor sea la ventana usada, más VRAM adicional).
- GPU recomendadas: A100 40/80 GB, H100 o L40S para servir con vLLM o TGI a concurrencia alta; RTX 4090 (24 GB) permite Q8_0 con margen holgado y contexto largo.
- En GPU de consumo: los cuantizados Q4_K_M y Q5_K_M caben en tarjetas de 8 GB (RTX 3060/4060 Ti) con contexto moderado; Q6_K y Q8_0 encajan cómodamente en 12–16 GB y superiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todas explícitamente soportadas por el repositorio). vLLM y TGI no están mencionados en la model card; su compatibilidad con GGUF puede variar, por lo que se recomienda usar el modelo en safetensors si se opta por esas herramientas.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Aspecto | Foundation-Sec-8B-Reasoning (GGUF) | Llama 3.1 8B | GPT-5-Nano |
|---|---|---|---|
| Parámetros | 8,03B | ~8B | No disponible |
| Contexto | 131.072 tokens | 131.072 tokens | No disponible |
| CTI-MCQA | 0.691 | 0.607 | 0.688 |
| CTI Reasoning | 0.411 | 0.335 | 0.431 |
| Licencia | other | Llama 3.1 Community | Propietaria |
| Despliegue local | Sí (GGUF, múltiples runners) | Sí | No |
| Especialización seguridad | Sí (fine-tuning en ciberseguridad) | Generalista | Generalista |

El modelo base supera a Llama 3.1 8B en todas las métricas CTI disponibles y se aproxima a GPT-5-Nano en tareas de seguridad, ofreciendo además ejecución local con licencia abierta.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos específicos en la información proporcionada; todo modelo entrenado sobre datos de seguridad puede sobre-representar ciertas técnicas o frameworks.
- Riesgo de alucinación: el propio system prompt exige exactitud en identificadores CVE, CWE y TTP, lo que indica que el autor reconoce el riesgo; siempre deben verificarse los identificadores generados.
- Idioma: soporte limitado a inglés según los metadatos, lo que puede degradar la calidad en consultas en castellano.
- Licencia `other`: no se especifican términos de uso comercial en la model card del GGUF; es necesario consultar la licencia del modelo base en `fdtn-ai/Foundation-Sec-8B-Reasoning` antes de uso en producción. El licenciante es Foundation AI (Cisco).
- La model card indica que el modelo debe rechazar consultas no relacionadas con ciberseguridad; esto puede ser una limitación para usos generalistas.
- Las cuantizaciones GGUF introducen pérdida de calidad frente al modelo en precisión completa; los benchmarks mostrados corresponden al modelo base y no a las versiones cuantizadas.
- Ficheros iMatrix/iquants (IQ4_NL, IQ4_XS, IQ3_M, ...) no están en este repositorio, sino en `ggufvault/Foundation-Sec-8B-Reasoning-i1-GGUF`; hay que descargarlos de allí si se necesitan.
- La plantilla de chat es Phi, no Llama; es imprescindible usarla correctamente para evitar degradación.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Foundation-Sec-8B-Reasoning-GGUF
- Modelo base en precisión completa: https://huggingface.co/fdtn-ai/Foundation-Sec-8B-Reasoning
- Modelo antecesor: https://huggingface.co/fdtn-ai/Foundation-Sec-8B
- Variante iMatrix/iquants (repo separado): https://huggingface.co/ggufvault/Foundation-Sec-8B-Reasoning-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
