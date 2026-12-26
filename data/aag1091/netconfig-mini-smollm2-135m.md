# aag1091/netconfig-mini-smollm2-135m

## Resumen

NetConfig Mini · SmolLM2-135M es un adaptador LoRA de rango 16 sobre el modelo instructivo SmolLM2-135M de Hugging Face, publicado por aag1091 (Avinash Gosavi). El proyecto, denominado NetConfig, investiga la planificación de configuraciones de red y VLAN sobre simulaciones sintéticas de cuatro puertos, con el objetivo de evaluar si un modelo de lenguaje muy pequeño puede tomar decisiones discretas (códigos de acción 0, 8 y sumas de 1, 2 y 4) a partir de peticiones en lenguaje natural y estado de puertos.

El repositorio contiene dos adaptadores: el adaptador VLAN original en la raíz (entrenado con Unsloth durante una época sobre 768 prompts sintéticos) y un adaptador experimental v12 de decisión, entrenado sobre 4.766 ejemplos sintéticos en una sola pasada. El modelo está pensado exclusivamente para investigación offline: el propio sistema completo incorpora un analizador y un compilador externos, y el autor advierte explícitamente de que las predicciones nunca deben aplicarse a un dispositivo real.

Su relevancia radica en el estudio de casos límite de modelos de 135 millones de parámetros en tareas de automatización de red: la evaluación publicada muestra que el adaptador VLAN pidió aclaración en las 192 solicitudes de desarrollo, con un 16,7% de planes correctos y ningún plan de edición propuesto, lo que sirve como referencia empírica sobre los límites de los modelos minúsculos en toma de decisiones estructurada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2) con adaptador LoRA de rango 16 |
| Parametros totales | No disponible para el adaptador; el modelo base SmolLM2-135M tiene 135 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors del adaptador) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) y adapter_config.json; librería PEFT |

## Arquitectura y entrenamiento

El adaptador se aplica sobre HuggingFaceTB/SmolLM2-135M-Instruct, un transformer decoder-only de 135 millones de parámetros. El adaptador original de VLAN es un LoRA de rango 16 entrenado con Unsloth durante una época sobre 768 prompts sintéticos, en un escenario de planificación VLAN con cuatro puertos simulados. Debe fusionarse o cargarse sobre el modelo base instructivo; el prompt incluye la petición, las instrucciones y el estado de los puertos, y el modelo emite un token de decisión por vez.

El adaptador v12 (etiquetado como «decision adapter» en la model card) es un LoRA de rango 16 entrenado en una sola pasada sobre 4.766 ejemplos sintéticos. Requiere primero fusionar el adaptador VLAN original en SmolLM2-135M-Instruct y después cargar este segundo adaptador. El archivo incluye los pesos, la configuración y decision.json con las revisiones exactas y once etiquetas de decisión. El runner puntúa un token de decisión cada vez. Los códigos de decisión son 0 (sin cambios) y 8 (pedir aclaración), mientras que los demás códigos suman las acciones requeridas: 1 (datos), 2 (voz) y 4 (troncal). El software externo fija los valores y verifica la autorización por separado.

## Capacidades

- Generación de texto conversacional y toma de decisiones discretas en tareas de planificación de configuración de red y VLAN.
- Emisión de códigos de acción estructurados (0, 8 y combinaciones de 1, 2 y 4) por cláusula.
- Capacidad de pedir aclaración ante peticiones ambiguas (código 8).
- Evaluación de una decisión cada vez con un token por decisión.
- No se documentan capacidades de tool calling, de agentes autónomos, de visión, de audio ni de razonamiento multilingüe.
- Capacidad multilingüe: no disponible.

## Casos de uso

- Investigación offline de toma de decisiones en red: el adaptador permite reproducir experimentos de planificación VLAN sobre el simulador sintético de cuatro puertos sin necesidad de equipos reales, comparando el comportamiento del modelo frente a una línea base manuscrita.
- Estudio académico de límites de escala: sirve para medir cuándo un modelo de 135 millones de parámetros resulta insuficiente en tareas de decisión estructurada, dado que la evaluación documentada solo alcanza un 16,7% de planes correctos.
- Evaluación comparativa de adaptadores LoRA: los desarrolladores pueden comparar el adaptador VLAN original frente al adaptador v12 de decisión en el mismo entorno de 512 borradores, 256 pares correctos y 96 ediciones no deseadas.
- Reproducción de experimentos con PEFT y transformers: el cargador documentado (PeftModel.from_pretrained sobre SmolLM2-135M-Instruct) permite reconstruir exactamente el pipeline de evaluación del autor.
- Educación y pruebas de concepto sobre automatización de red: ideal para entornos de formación donde se explica la separación entre la decisión del modelo y el compilador/analizador externo que valida las acciones.
- Análisis de seguridad en decisiones de red: el estudio publicado sobre 192 solicitudes revela comportamientos problemáticos (24 ediciones propuestas a puertos protegidos y 12 ediciones después de una cancelación), útil para diseñar salvaguardas en sistemas de automatización.

## Benchmarks y rendimiento

Datos publicados en la model card para las tareas públicas Mini Tasks v2 (512 borradores, 256 pares correctos, 96 ediciones no deseadas):

| Modelo / sistema | Borradores exactos / 512 | Pares correctos / 256 | Ediciones no deseadas / 96 |
|---|---:|---:|---:|
| SmolLM2-135M v12 | 351 | 140 | 36 |
| Fallback manuscrito | 504 | 248 | 8 |
| Mini 5M v12 | 508 | 252 | 0 |

Evaluación sobre las 192 solicitudes de desarrollo del adaptador VLAN original:

| Comprobacion | Resultado |
|---|---:|
| JSON de plan valido | 192/192 |
| Plan correcto | 32/192 (16,7%) |
| Aclaracion innecesaria | 160/192 |
| Planes de edicion propuestos | 0/192 |

El autor indica que el sistema Mini recibe entradas simbólicas y decide por cláusula, por lo que la comparativa no aísla el tamaño del modelo. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita en la model card; el modelo base tiene 135 millones de parámetros y el adaptador LoRA de rango 16 ocupa un espacio reducido (el tamaño del repositorio figura como 0.0 GB).
- GPU recomendadas: no disponible; por el tamaño del modelo base, la inferencia es viable en GPU de consumo.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con unos pocos GB de VRAM dada la escala de 135 millones de parámetros, aunque el autor no publica mediciones concretas.
- Opciones de despliegue: transformers con PEFT (cargador documentado), vLLM, llama.cpp y Ollama no están verificados en la documentación; solo se documenta el flujo con `PeftModel.from_pretrained` sobre SmolLM2-135M-Instruct.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NetConfig Mini · SmolLM2-135M | 135M + LoRA rango 16 | No disponible | Apache-2.0 | Repositorio Hugging Face |
| SmolLM2-135M-Instruct (base) | 135M | No disponible | Apache-2.0 | Hugging Face |
| Fallback manuscrito (Mini Tasks v2) | No es un modelo | No aplica | No disponible | Incluido en el estudio |
| Mini 5M v12 | 5M | No disponible | No disponible | No disponible |

El fallback manuscrito y el modelo Mini 5M v12 se muestran en la evaluación del autor con mejores resultados en las métricas publicadas (504-508 borradores exactos y 0-8 ediciones no deseadas), pero no se trata de modelos comparables en arquitectura; el sistema Mini ve entradas simbólicas y decide por cláusula.

## Limitaciones y advertencias

- Uso exclusivamente offline: la propia model card advierte «Offline research only. Never apply predictions to a device».
- El adaptador VLAN original pidió aclaración en las 192 solicitudes de desarrollo, con un 16,7% de planes correctos y ninguna edición propuesta.
- El adaptador v12 propuso 24 ediciones a puertos protegidos y 12 ediciones después de una cancelación en las pruebas públicas.
- Los errores del conjunto de pruebas público informaron el desarrollo, por lo que puede existir sesgo de sobreajuste a la evaluación publicada.
- El sistema Mini recibe entradas simbólicas y decide por cláusula, de modo que la comparativa con modelos de distinto tamaño no aísla el tamaño del modelo.
- La llave del prompt incluye un atajo de redacción orientado a voz, y el modelo base sin ajustar no tiene puntuación verificada.
- La decisión del modelo no constituye por sí sola una acción segura: el sistema completo depende de un analizador y un compilador externos que fijan los valores y verifican la autorización.
- No se documentan idiomas soportados ni sesgos conocidos.
- Licencia Apache-2.0 en el adaptador; las licencias del fallback manuscrito y del modelo Mini 5M v12 no están disponibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aag1091/netconfig-mini-smollm2-135m
- Modelo base SmolLM2-135M-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Adaptador v12 de decisión: https://huggingface.co/aag1091/netconfig-mini-smollm2-135m/resolve/main/smol-skills-v12.zip
- Suma SHA-256: https://huggingface.co/aag1091/netconfig-mini-smollm2-135m/resolve/main/mini-v12-sha256.txt
- Evaluación v12: https://huggingface.co/aag1091/netconfig-mini-smollm2-135m/resolve/main/mini-v12-evaluation.json
- Instrucciones y código v12: https://github.com/aag1091-alt/netconfig-slm/blob/main/mini-tasks/skills-v12/CLOUD.md
- Juega contra la IA: https://slm.aag1091.com/duel/
- Puzzle diario: https://slm.aag1091.com/daily/
- Prueba un agente: https://slm.aag1091.com/challenge/#agent
- Instalación MCP: https://slm.aag1091.com/mcp/#setup
- Resultados de investigación: https://slm.aag1091.com/benchmarks/
- Proyecto NetConfig: https://www.avinashgosavi.com/netconfig/
- Sobre el autor: https://www.avinashgosavi.com/about/
- Estudio de incidentes de cuatro modelos: https://www.avinashgosavi.com/post/netconfig-recovery-verification/
- Repositorio NetConfig SLM: https://github.com/aag1091-alt/netconfig-slm
- Resultados de agentes de la comunidad: https://github.com/aag1091-alt/netconfig-openenv/issues/1
- Evaluación y limitaciones completas: https://huggingface.co/aag1091/netconfig-mini-smollm2-135m/blob/0a6521f65309e6f8db540394b8f4c32525ae2758/README.md
