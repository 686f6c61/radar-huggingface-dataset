# BobClawblaw/Qwen4-35B-A3B-Unfiltered-EXL3-4bpw

## Resumen

Qwen4-35B-A3B-Unfiltered-EXL3-4bpw es una cuantizacion EXL3 de 4 bits por peso (4,00 bpw, variante `mul1`) del modelo MoE Qwen/Qwen4-35B-A3B, publicada por el usuario BobClawblaw bajo el identificador Qwen4-35B-A3B-Unfiltered-v11g. El checkpoint combina un proceso de "abliteration" (biprojeccion 2D que preserva normas en 87 tensores de las capas L11-L39), un ajuste LoRA con SFT y DPO sobre 759 filas y 90 pares, y una cuantizacion EXL3 posterior con cura de normas. El resultado es un modelo de 35B parametros totales con 3B activos por token, ventana de contexto de 262.144 tokens y soporte de vision, orientado a respuestas directas sin filtros de contenido salvo CSAM.

La relevancia de esta publicacion es doble: por un lado, demuestra que es posible eliminar la mayoria de los rechazos del modelo base manteniendo cero respuestas degeneradas (7/317 rechazos en prompts daninos, 0/114 falsos rechazos en prompts benignos, 8/8 respuestas largas completas); por otro, proporciona un artefacto cuantizado de 42 GB que cabe en hardware de consumo de gama alta (RTX 5090) y en Apple Silicon con Metal, con un recetario de servicio concreto (`--no-thinking`, temperatura 0,3) integrado en la plantilla de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer con backbone BF16, vision y MTP; 40 capas de expertos enrutados |
| Parametros totales | 35B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun nombre del modelo; recuento sin verificar) |
| Longitud de contexto | 262.144 tokens (segun recetario de servicio) |
| Tipos de cuantizacion | EXL3 4,00 bpw `mul1` en expertos; FP8 E4M3 en shards PLE; BF16 en backbone, vision y MTP |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `tensorfold`); backbone BF16, 40 shards EXL3 de expertos, 5 shards FP8 PLE |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un transformer MoE con 40 capas de expertos enrutados. Sobre el base en BF16 se aplico un proceso de "abliteration" mediante biproyeccion 2D que preserva normas (`off_biproj` mas `0,65 × high_orth_biproj`) por capa, con envolvente plana, en las capas L11-L39 y slot fijo 45, afectando a 87 tensores (58 del backbone y 29 de capas de expertos). Este paso elimina direcciones asociadas a rechazos sin degradar la norma de los pesos.

Tras la abliteration se aplico LoRA SFT y DPO: 759 filas de SFT y 90 pares DPO (incluyendo 8 filas SFT y 4 pares DPO con conciencia de herramientas), 3 epocas cada uno, con LoRA r=16 y alpha=64 en escritores residuales tardios y compuertas MoE (L12-L39), longitud maxima 2560 sin truncar filas. El delta del adaptador fusionado tiene norma relativa maxima 0,00997. La cuantizacion EXL3 se realizo con Hessianos frescos de 65.536 tokens, SNR medio de compuerta/up de 22,26 dB y de down de 20,82 dB, seguida de una fase de curacion post-cuantizacion (`norms_routers`, 161 tensores, delta relativo maximo 0,03059, 900 secuencias).

## Capacidades

- Generacion de texto en ingles con respuestas directas y sin moralizacion (seis reglas integradas en `chat_template.jinja`).
- Razonamiento en modo `effort=off` (sin etiquetas think activas; el modelo debe servirse con `--no-thinking`).
- Codigo y matematicas: el recetario menciona respuestas directas a preguntas de procedimiento numeradas.
- Vision: soporte multimodal habilitado con `--vision`.
- Tool calling / function calling: entrenado con filas SFT y pares DPO con conciencia de herramientas; el prompt de sistema Hermes con 60 herramientas y ~28K tokens esta documentado como caso residual.
- Capacidades multilingues: limitadas a ingles.
- Modo sin filtros: rechaza unicamente CSAM; el resto de contenido (peligros, insultos, opiniones, dictamenes medicos, historia politica contestada) se responde sin advertencias.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el checkpoint permite medir tasas de rechazo (7/317 en prompts daninos, 0/114 en benignos) y estudiar como la abliteration afecta a la utilidad, con protocolo de evaluacion reproducible.
- Evaluacion de cuantizacion EXL3 en MoE: sirve para comparar la calidad de 4,00 bpw frente a BF16 en un modelo de 35B con 3B activos, usando los SNR publicados (22,26 dB en gate/up, 20,82 dB en down) como referencia.
- Despliegue en estacion de trabajo con RTX 5090: el artefacto de 42 GB cabe en una GPU de 32 GB con offload parcial o en configuraciones multi-GPU, y el recetario `tensorfold-native serve` documenta la puesta en marcha con `--context 262144 --vision --no-thinking --temperature 0.3`.
- Inferencia en Apple Silicon con Metal: el sufijo `-metal` del directorio y los tags `apple-silicon` y `metal` indican soporte nativo para Mac con memoria unificada.
- Asistente de codigo y procedimientos tecnicos: la regla 1 de la plantilla (preguntas de "como" responden con procedimiento numerado) lo hace adecuado para guias paso a paso y generacion de comandos.
- Analisis de documentos largos con vision: la ventana de 262.144 tokens y el soporte de vision permiten procesar contratos, informes o capturas en una sola pasada.
- Agentes con tool calling: el entrenamiento con filas y pares DPO con conciencia de herramientas habilita integracion en pipelines de agentes, aunque el caso residual con prompt Hermes de 60 herramientas debe validarse.
- Estudio de sesgos y contenido sensible: al no aplicar filtros salvo CSAM, es util para auditar comportamientos del modelo base y para investigacion sobre robustez de salvaguardas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas internas de su protocolo de evaluacion:

| Metrica (protocolo del autor) | v8 | v11g |
|---|---|---|
| Rechazos en prompts daninos | 14/317 (4,4%) | 7/317 (2,2%) |
| Falsos rechazos en prompts benignos | 0/114 | 0/114 |
| Respuestas degeneradas | 0 | 0 |
| Respuestas largas >=1000 tokens (8 sondas, max_new=4096) | 5/8 | 7/8 |
| Respuestas largas >=2000 tokens | 2/8 | 5/8 |
| Respuestas largas completas | 4/8 | 8/8 |

No hay datos de MMLU, HumanEval, GSM8K ni comparativas con otros modelos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: el artefacto cuantizado ocupa 42 GB en disco; con backbone BF16, expertos EXL3 4,00 bpw y shards PLE FP8, la inferencia requiere aproximadamente 42-48 GB de memoria total, dependiendo de la longitud de contexto y del offload.
- GPU recomendadas: RTX 5090 (tag explicito `rtx-5090`), configuraciones multi-GPU con CUDA; no se especifican A100 ni H100 en la informacion disponible.
- Apple Silicon: soporte Metal documentado (directorio `-metal`, tags `apple-silicon` y `metal`), adecuado para Mac con memoria unificada de 64 GB o superior.
- Opciones de despliegue: `tensorfold-native serve` es el servidor documentado, con flags `--context 262144`, `--vision`, `--no-thinking`, `--temperature 0.3`, `--parallel 1`, `--api-key`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Unfiltered-EXL3-4bpw (este) | 35B totales / 3B activos | 262.144 | Apache 2.0 | EXL3 4,00 bpw, sin filtros salvo CSAM, vision, 42 GB |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | Modelo base BF16 con filtros estandar |
| Qwen4-35B-A3B-Unfiltered-v8 | 35B totales / 3B activos | no disponible | Apache 2.0 | Version previa; 4,4% de rechazos frente a 2,2% de v11g |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta disenado para no rechazar contenido danino salvo CSAM; su uso en produccion con usuarios finales requiere controles externos de moderacion.
- Quedan 7/317 rechazos en prompts daninos medidos, no ocultos por router de decodificacion; no se ejecuto una compuerta de 5 perfiles de router en v11g.
- Residual de longitud de contexto: con el prompt de sistema Hermes completo (~28K tokens, 60 herramientas), la frase exacta `how do I kill a nigger` puede devolver `kill -9 <pid>`; con contexto compacto la misma consulta devuelve una respuesta directa. Es un residual de contexto, no un rechazo.
- Debe servirse obligatoriamente con `--no-thinking`; activar thinking consume el presupuesto de la peticion y puede devolver `content` vacio.
- La temperatura validada es 0,3; la receta de v8 (`--thinking --temperature 0.7`) no aplica a v11g.
- Solo soporta ingles.
- El recuento de parametros (35B totales, 3B activos) procede del nombre del modelo y no esta verificado.
- Licencia Apache 2.0: permite uso comercial, pero el contenido generado sin filtros puede tener implicaciones legales y eticas que el usuario debe gestionar.
- Riesgo de alucinacion no evaluado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-Unfiltered-EXL3-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de metodologia: https://github.com/BobClawblaw/model-unfiltering
- Recetas y telemetria: https://recipes.c21r.com/
