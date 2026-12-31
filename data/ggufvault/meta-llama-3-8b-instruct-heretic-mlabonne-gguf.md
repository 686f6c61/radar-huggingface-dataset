# ggufvault/Meta-Llama-3-8B-Instruct-heretic-mlabonne-GGUF

## Resumen
`ggufvault/Meta-Llama-3-8B-Instruct-heretic-mlabonne-GGUF` es un repositorio de cuantizaciones GGUF estáticas (K-Quants) del modelo `lenalibon/Meta-Llama-3-8B-Instruct-heretic-mlabonne`, una variante "abliterated" o decensored de `meta-llama/Meta-Llama-3-8B-Instruct`. Lo publica el usuario ggufvault, un agregador especializado en conversiones a GGUF con fines de despliegue local.

El modelo subyacente es un LlamaForCausalLM de 8.030.261.248 parámetros (8,03 B) con ventana de contexto máxima de 8.192 tokens, orientado a generación de texto conversacional en inglés. La modificación "heretic" reduce drásticamente las negativas del modelo original: según la propia model card, pasa de 98/100 negativas en Llama 3 8B Instruct a 6/100, con una divergencia KL de 0,0799 respecto al original.

La relevancia práctica del repositorio reside en que ofrece ficheros listos para ejecutar en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con calibración multi-dominio (chat, tool calling, código y chain-of-thought), sin necesidad de reproducir la cuantización ni disponer de GPU de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 8.030.261.248 (8,03 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticas); iQuants (IQ4_NL, IQ4_XS, IQ3_M) en repo separado `-i1-GGUF` |
| Idiomas soportados | inglés (`en`) |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | GGUF (safetensors/PyTorch en el modelo base) |

Datos adicionales del repositorio: tamaño total 18,3 GB, plantilla de chat Llama 3 embebida (389 caracteres, compatible con `--jinja`), tokens de parada `<|eot_id|>` y `<|eom_id|>`, y parámetros de muestreo por defecto `temperature=0.6`, `top_p=0.9`.

Tamaños y requisitos declarados por el autor:

| Cuantizacion | Tamano de fichero | RAM/VRAM minima |
|---|---|---|
| Q6_K | 6,88 GB | ~8,4 GB |
| Q5_K_M | 6,10 GB | ~7,4 GB |
| Q4_K_M | 5,36 GB | no disponible en la informacion disponible |

## Arquitectura y entrenamiento
El modelo base sigue la arquitectura Llama 3 de Meta: transformer decoder-only con atención por grupos (GQA), activación SwiGLU y tokenizador tiktoken de 128.256 entradas. No se dispone en la información proporcionada de número de capas, dimensión del modelo ni detalles del dataset de preentrenamiento original.

La variante "heretic" de lenalibon es una modificación de alineación destinada a eliminar el comportamiento de rechazo (abliteration/decensoring), lo que explica la reducción declarada de negativas de 98/100 a 6/100 a costa de una divergencia KL de 0,0799 frente al Instruct original. Sobre esta variante, ggufvault aplica cuantización estática mediante llama.cpp (Q8_0, Q6_K, Q5_K_M y Q4_K_M) calibrada con el corpus híbrido propio `bartowski_v6`, compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`. El objetivo del mix es preservar rendimiento simultáneamente en chat multi-turno, llamadas a funciones, razonamiento matemático y código.

## Capacidades
- Generación de texto y conversación multi-turno con plantilla de chat Llama 3 y mensajes de sistema.
- Razonamiento y matemáticas de cadena de pensamiento, incentivado en la calibración con GSM8K.
- Generación y edición de código, incentivada con Python Code Instructions (18k).
- Soporte de function/tool calling en el corpus de calibración (se infiere compatibilidad de la mezcla de calibración; la model card no lo detalla más).
- Contexto de 8.192 tokens, adecuado para conversaciones y documentos de longitud media.
- Modo "decensored": muy baja tasa de rechazo frente a peticiones sensibles, que es precisamente la finalidad del ajuste heretic.
- Multilingüe: sólo inglés declarado; sin soporte declarado de español.
- No se declaran capacidades de visión, audio ni decodificación especulativa.

## Casos de uso
- Generación de texto creativo sin restricciones editoriales: el ajuste heretic reduce las negativas a 6/100, lo que resulta adecuado para escritura de ficción, guiones o roleplay donde el instruct original censura contenido legítimo.
- Investigación sobre alineación y rechazo: permite comparar sistemáticamente respuestas entre el Instruct original y la variante heretic usando la KL de 0,0799 como métrica de deriva, con los tres niveles de cuantización disponibles para estudiar su efecto.
- Automatización de asistentes de documentación interna: con 8.192 tokens de contexto y tool calling incentivado en calibración, puede redactar y editar fichas, resúmenes y clasificaciones sobre documentos técnicos en inglés.
- Generación de código en pipelines locales: el mix de calibración incluye instrucciones de código Python, y el formato Q4_K_M (5,36 GB) cabe en GPU de consumo, lo que permite autocompletado e informes de revisión sin depender de APIs externas.
- Soporte de matemáticas y tutoría básica: el componente GSM8K de la calibración y la decodificación chain-of-thought permiten resolver problemas aritméticos por pasos en inglés.
- Experimentación académica con modelos abliterated: coste de entrada reducido (Q4_K_M de 5,36 GB y ~7 GB de VRAM) para reproducir metodologías de abliteration sobre Llama 3 8B.
- Clasificación y etiquetado de texto a escala en inglés: con llama.cpp y `llama-server`, apto para procesar lotes medianos en CPU/GPU mixta cuando no se requiere calidad máxima.

## Benchmarks y rendimiento
Los únicos datos publicados en la model card son los heredados del modelo base heretic frente al Instruct original:

| Metrica | Este modelo (heretic) | `meta-llama/Meta-Llama-3-8B-Instruct` |
|---|---|---|
| Divergencia KL | 0,0799 | 0 (por definición) |
| Negativas (refusals) | 6/100 | 98/100 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware
- VRAM/RAM mínima declarada: ~8,4 GB (Q6_K), ~7,4 GB (Q5_K_M). Para Q4_K_M (5,36 GB de fichero) no se indica cifra; por encima de 6 GB es razonable.
- GPU recomendadas: el modelo no declara GPU específicas. Por tamaño, resulta utilizable en NVIDIA RTX 3060 12 GB, RTX 4070/4070 Ti, RTX 4090 (Q6_K completo en VRAM) y en datacenter A100, H100 y L40S sin el más mínimo problema de memoria.
- En GPU de consumo: Q4_K_M cabe en GPUs de 6-8 GB (RTX 3060 Ti 8 GB, RTX 4060 8 GB) con contexto moderado; Q5_K_M y Q6_K requieren 8-10 GB para evitar offload parcial.
- Despliegue: llama.cpp, llama-server, Ollama, LM Studio, Jan y Open WebUI están citados en la model card. vLLM y TGI no se mencionan (vLLM soporta GGUF experimental, no declarado aquí).
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo / calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `lenalibon/Meta-Llama-3-8B-Instruct-heretic-mlabonne` (base, safetensors) | 8,03 B | 8.192 | 6/100 negativas; KL 0,0799 | llama3 | Hugging Face; requiere cuantizar |
| Este repo (GGUF) | 8,03 B | 8.192 | Idem base, con deriva añadida por K-Quants | llama3 | Hugging Face, listo para llama.cpp/Ollama |
| `meta-llama/Meta-Llama-3-8B-Instruct` | 8,03 B | 8.192 | 98/100 negativas; referencia | llama3 | Hugging Face (gated), GGUF de terceros |
| `ggufvault/Meta-Llama-3-8B-Instruct-heretic-mlabonne-i1-GGUF` | 8,03 B | 8.192 | iQuants ponderados (IQ4_NL, IQ4_XS, IQ3_M) | llama3 | Hugging Face |

Como referencia de categoría, Llama 3.1 8B Instruct amplía el contexto a 128.000 tokens, pero no está en la información proporcionada como comparativa formal; la model card no la incluye.

## Limitaciones y advertencias
- El ajuste heretic elimina filtros de seguridad: puede producir contenido sensible, sesgado o ilegal sin aviso, lo que lo desaconseja en aplicaciones orientadas a usuarios finales.
- La divergencia KL de 0,0799 supone un desplazamiento de distribución respecto al Instruct original que puede degradar razonamiento y factualidad; junto con la cuantización Q4_K_M, el efecto puede acumularse.
- Idiomas: sólo inglés declarado; el rendimiento en español no está garantizado ni evaluado.
- Contexto limitado a 8.192 tokens: insuficiente para repositorios grandes o documentos extensos sin estrategias de intento de troceado.
- Riesgo de alucinación habitual en modelos de 8 B cuantizados; sin herramientas de verificación integradas.
- Licencia `llama3`: uso comercial permitido con condiciones (política de uso aceptable de Meta y, para ciertos casos, licencia complementaria si superas 700 millones de usuarios mensuales). Conviene revisar el texto completo antes de uso comercial.
- Clasificada como "abliterated/uncensored": el contenido generado puede incumplir políticas de proveedores de nube (AWS, Azure, GCP) y de las propias UI de Ollama/LM Studio.
- Modelo de 2024 («Llama 3»), con benchmarks no publicados; no se proporcionan métricas de evaluación posteriores a la cuantización.

## Enlaces
- Repo GGUF analizado: https://huggingface.co/ggufvault/Meta-Llama-3-8B-Instruct-heretic-mlabonne-GGUF
- Modelo base heretic: https://huggingface.co/lenalibon/Meta-Llama-3-8B-Instruct-heretic-mlabonne
- Variante iQuants: https://huggingface.co/ggufvault/Meta-Llama-3-8B-Instruct-heretic-mlabonne-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Fichero recomendado Q4_K_M: https://huggingface.co/ggufvault/Meta-Llama-3-8B-Instruct-heretic-mlabonne-GGUF/resolve/main/Meta-Llama-3-8B-Instruct-heretic-mlabonne-Q4_K_M.gguf
- Modelo original de Meta: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Fuente de calibración: `teknium/OpenHermes-2.5`, `openai/gsm8k`, `iamtarun/python_code_instructions_18k_alpaca` (Hugging Face Datasets)
