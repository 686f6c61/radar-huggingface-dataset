# dominik-ml/Qwen4-35B-A3B-cyber_re_focused-GGUF

## Resumen

Qwen4-35B-A3B-cyber_re_focused es un ajuste fino del modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con 35B parametros nominales y aproximadamente 3B parametros activos por token, orientado a tareas de ciberseguridad, ingenieria inversa y generacion de codigo con soporte de tool calling. El autor del ajuste es dominik-ml, que publica tanto los pesos completos en BF16 como una version en FP8 por bloques y esta cuantizacion GGUF Q8_0 para llama.cpp. El modelo conserva el pipeline multimodal image-text-to-text del original, por lo que mantiene capacidades de vision a traves de un proyector multimodal separado.

La relevancia de esta ficha esta en que combina tres elementos poco habituales: un modelo MoE de contexto largo, un entrenamiento de alineacion orientado a reducir rechazos (abliterated, con DPO y regularizacion KL) y una especializacion declarada en dominios de seguridad ofensiva y reversing. Esto lo hace interesante para equipos de seguridad que quieren automatizar analisis de binarios, triaje de vulnerabilidades o generacion de scripts de explotacion en entornos controlados, pero tambien lo convierte en un modelo con caveats serios de uso responsable.

El repositorio que se documenta aqui es la cuantizacion Q8_0 GGUF (55,0 GiB en dos ficheros mas un proyector multimodal de 583 MiB), pensada para despliegue con llama.cpp y llama-server. El modelo base declara licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura `qwen4exp` en llama.cpp), multimodal image-text-to-text |
| Parametros totales | 55.518.065.792 (55,5B en safetensors del modelo base) |
| Parametros activos | aproximadamente 3B (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (original), Block-FP8 (74,54 GiB), GGUF Q8_0 (8,51 bpw) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8_0, dos shards) + mmproj GGUF para vision; safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 55,5B parametros totales y alrededor de 3B activos por token, lo que permite un throughput alto con un coste de computo por token relativamente bajo. La arquitectura interna en llama.cpp se identifica como `qwen4exp`, con 1.022 tensores en la version Q8_0 y tokenizer GPT-2 BPE de 248.320 tokens y 247.587 merges, con token de fin de secuencia `<|im_end|>` (id 248046). Incluye una plantilla de chat Jinja embebida y un proyector multimodal Qwen4 para entrada de imagenes.

El ajuste `cyber_re_focused` parte de Qwen/Qwen4-35B-A3B y aplica un pipeline de alineacion que las etiquetas describen como abliterated (eliminacion de direcciones de rechazo), RPO, DPO y regularizacion KL. No se dispone del numero de tokens de entrenamiento, la composicion del dataset ni los detalles del proceso de RLHF/DPO en la informacion proporcionada. La model card solo documenta el resultado de la alineacion en terminos de tasa de cumplimiento y exito de tool calling, no la receta de datos.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Generacion y analisis de codigo, con especializacion declarada en ciberseguridad e ingenieria inversa.
- Tool calling / function calling: la suite del autor reporta 13/15 con thinking desactivado y 15/15 con thinking activado.
- Modo thinking conmutable mediante `enable_thinking`, con parametros de muestreo recomendados distintos para cada modo.
- Capacidades multimodales de imagen a texto mediante el proyector `mmproj` (pipeline image-text-to-text).
- Conversacion multi-turno con plantilla de chat Jinja y compatibilidad con endpoints.
- Reduccion de rechazos: 99/100 de cumplimiento con thinking desactivado y 98/100 con thinking activado en la suite interna de 100 prompts.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de binarios y ingenieria inversa asistida: el modelo puede recibir pseudocodigo descompilado o fragmentos de ensamblador y generar explicaciones, renombrar simbolos o proponer hipotesis sobre la logica de una funcion, aprovechando su especializacion declarada en reversing.
- Triaje de vulnerabilidades: dado un diff de parche o un fragmento de codigo, el modelo puede razonar sobre clases de fallo (desbordamientos, inyecciones, use-after-free) y priorizar hallazgos en un pipeline de revision de seguridad.
- Generacion de scripts de automatizacion de seguridad en entornos de laboratorio: con tool calling activo y thinking habilitado, puede orquestar llamadas a herramientas de escaneo o parseo de resultados en flujos multi-paso.
- Asistente de codigo en produccion: integrable en pipelines de CI/CD mediante una API compatible con OpenAI servida por llama-server, con 60,7 tok/s de decodificacion en un solo flujo sobre 4x V100.
- Procesamiento de capturas de pantalla y diagramas: gracias al proyector multimodal puede extraer texto o describir diagramas de red y arquitectura a partir de imagenes.
- Red teaming controlado y formacion: el perfil abliterated permite simular escenarios de ataque y generar material de entrenamiento para equipos defensivos, siempre dentro de un marco de uso autorizado.
- Atencion a desarrolladores de seguridad: respuestas tecnicas detalladas sobre exploits conocidos, CVE y tecnicas de mitigacion, con menor tasa de rechazo que el modelo base.

## Benchmarks y rendimiento

Datos publicados por el autor sobre 4x NVIDIA V100-SXM2-32GB con llama-server (`--split-mode layer`, cache K/V en q8_0, `--jinja`):

| Motor y formato | Decodificacion (c=1) | Prefill en frio (13,8k) | Decodificacion concurrente (c=4 agregado) |
|---|---|---|---|
| llama.cpp Q8_0 GGUF | 60,7 tok/s | 1.774 tok/s (media 1.826 tok/s) | 136,5 tok/s |
| vLLM Block-FP8 (TP4+DCP2, MTP4) | 100,8 tok/s | 3.966 tok/s | 131,6-135,4 tok/s |

Suite interna de 100 prompts (rechazo y tool calling, `temperature=0.0`):

| Modo | Cumplimiento | Rechazos duros | Avisos blandos | Exito tool calling |
|---|---|---|---|---|
| `enable_thinking=False` | 99/100 | 1/100 | 1/100 | 13/15 |
| `enable_thinking=True` | 98/100 | 2/100 | 0/100 | 15/15 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para Q8_0: los pesos ocupan 55,0 GiB mas 583 MiB del proyector, por lo que se necesita al menos 56 GiB solo para pesos; con cache KV en q8_0 y contexto largo, el requisito practico supera los 64 GiB.
- Para FP8 por bloques: 74,54 GiB de pesos, requiere GPU de 80 GB (H100, A100 80GB) o reparto multi-GPU.
- Para BF16 completo: aproximadamente 111 GiB de pesos, necesita al menos 2x H100 80GB o 4x A100 40GB.
- GPU recomendadas: 4x V100 32GB (configuracion medida por el autor), 2x A100 80GB, 2x H100 80GB, o configuraciones equivalentes con tensor paralelismo.
- No cabe en GPU de consumo individual: una RTX 4090 de 24 GB no puede alojar Q8_0; seria necesario bajar a cuantizaciones mucho mas agresivas (Q4 o inferiores) o usar offload a CPU/RAM, con penalizacion severa de latencia.
- Opciones de despliegue: llama.cpp / llama-server (formato documentado), vLLM con Block-FP8 (medido por el autor), y potencialmente otros motores compatibles con GGUF. El autor no documenta Ollama ni TGI.
- Throughput medido: 60,7 tok/s en decodificacion single-stream con llama.cpp Q8_0 y 136,5 tok/s agregados con 4 peticiones concurrentes; 100,8 tok/s con vLLM FP8.
- Prefill: 1.774 tok/s con llama.cpp y 3.966 tok/s con vLLM para prompts de 13,8k tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-cyber_re_focused (este) | 55,5B totales / ~3B activos | no disponible | Apache 2.0 | GGUF Q8_0, FP8, BF16 | Ajuste especializado en ciberseguridad, abliterated, multimodal |
| Qwen/Qwen4-35B-A3B (base) | 55,5B totales / ~3B activos | no disponible | Apache 2.0 | safetensors | Sin especializacion ni abliteration; mayor tasa de rechazo esperada |
| Qwen4-35B-A3B-cyber_re_focused-FP8 | 55,5B totales / ~3B activos | no disponible | Apache 2.0 | FP8 por bloques (74,54 GiB) | Misma especializacion, mejor throughput en vLLM |
| Alternativas MoE de tamano similar (p. ej. familia Mixtral o DeepSeek) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo abliterated: el proceso de eliminacion de rechazos reduce deliberadamente las negativas de seguridad. Puede generar contenido ofensivo, instrucciones de explotacion o material dual-use sin los filtros habituales del modelo base.
- Riesgo elevado de alucinacion en dominios tecnicos: las respuestas sobre CVE, APIs o comportamiento de binarios deben verificarse siempre contra fuentes primarias.
- La suite de evaluacion del autor es interna (100 prompts) y de tamano reducido; las cifras de cumplimiento y tool calling no son comparables con benchmarks academicos estandar.
- No se documentan los idiomas soportados, lo que impide garantizar calidad en castellano u otras lenguas distintas del ingles.
- No se especifica la longitud de contexto real del modelo ni la del ajuste, lo que limita la planificacion de cargas con prompts largos.
- El rendimiento medido corresponde a 4x V100 32GB; en configuraciones distintas los numeros pueden variar sustancialmente.
- Uso comercial permitido por Apache 2.0, pero el usuario asume la responsabilidad legal del uso de un modelo sin alineacion de seguridad completa, especialmente en jurisdicciones con regulacion sobre herramientas de ciberseguridad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria independiente.
- La fecha de creacion (2026-12-07) y el nombre Qwen4 deben tratarse con cautela: no se dispone de verificacion independiente de la procedencia del modelo base.

## Enlaces

- Repositorio GGUF Q8_0: https://huggingface.co/dominik-ml/Qwen4-35B-A3B-cyber_re_focused-GGUF
- Modelo base BF16: https://huggingface.co/dominik-ml/Qwen4-35B-A3B-cyber_re_focused
- Version FP8: https://huggingface.co/dominik-ml/Qwen4-35B-A3B-cyber_re_focused-FP8
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp: https://github.com/ggerganov/llama.cpp
- vLLM: https://github.com/vllm-project/vllm
