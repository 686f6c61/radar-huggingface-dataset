# aag1091/netconfig-mini-smollm2-135m

## Resumen

NetConfig Mini es un adaptador LoRA sobre el modelo base HuggingFaceTB/SmolLM2-135M-Instruct, desarrollado en el marco del estudio NetConfig (rama "edge", variante Unsloth). Su propósito es explorar el límite inferior de tamaño para un modelo capaz de producir planes de configuración de red aplicables por máquina en un dispositivo Cisco C9350-48P con IOS XE 26.2.1. El adaptador lee un prompt de vista previa offline (petición del operador, instrucciones de funcionalidad y estado actual del puerto) y responde con un único objeto JSON `{"plan": n}`, donde `n` codifica una suma de bits (1: asignar VLAN de datos, 2: asignar VLAN de voz, 4: añadir a trunk; 0: sin cambios; 8: pedir aclaración sin editar).

El modelo no escribe nunca en el dispositivo: solo selecciona un código de plan y un software determinista externo se encarga de enlazar los valores y validar inventario y autorización. Se entrenó con 768 registros sintéticos mediante SFT con pérdida solo en la finalización, usando LoRA r16/alpha 32 sobre un backbone de 135 millones de parámetros. Es relevante como caso de estudio de eficiencia extrema y de evaluación honesta de un adaptador pequeño, no como herramienta de producción: el propio autor documenta que el adaptador colapsó a emitir siempre `{"plan":8}`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (SmolLM2-135M-Instruct) + adaptador LoRA (r16, alpha 32) |
| Parametros totales | 135M (modelo base); adaptador LoRA de 19.593.064 bytes |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con max_len 320) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT: `adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre SmolLM2-135M-Instruct, un transformer causal de 135 millones de parámetros. El entrenamiento emplea LoRA con rango 16, alpha 32, dropout 0 y targets en las proyecciones q/k/v/o/gate/up/down, mediante `Unsloth FastLanguageModel` y `TRL SFTTrainer`. La pérdida se calcula solo sobre la finalización `{"plan": n}` y el token EOS (4.608 tokens supervisados), con un total de 768 registros sintéticos del estudio NetConfig edge v1 (commit `92b51cec`).

El esquema de entrenamiento es de 1 época, 48 pasos de optimizador, batch efectivo 16 (4 × grad-accum 4), LR 1e-3 con decaimiento lineal a 0, `max_len` 320 y semilla 1234, en precisión fp16 sobre una Tesla T4 gratuita de Colab (sin bf16 por ser pre-Ampere). La pérdida final de entrenamiento fue 0.4218. No se documenta RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Producción de un único objeto JSON con el contrato `{"plan": n}` para planes de VLAN de acceso, voz y trunk.
- Cumplimiento estricto del contrato de salida: 192/192 salidas válidas en el conjunto de desarrollo.
- Comportamiento conservador: nunca emite ediciones denegadas por política (0 violaciones de edición denegada).
- Capacidad de "pedir aclaración" (plan 8) sin realizar cambios.
- Ámbito muy restringido: un solo modelo de dispositivo (C9350-48P), una sola familia de funcionalidades y datos exclusivamente sintéticos.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni multilingüismo.

## Casos de uso

- Vista previa de configuración de VLAN en un C9350-48P: el adaptador recibe la petición del operador y el estado del puerto y devuelve un código de plan que un software determinista traduce a comandos IOS XE; es adecuado porque el contrato JSON es trivial de parsear y el modelo nunca toca el dispositivo.
- Validación de contrato en pipelines de automatización de red: sirve para comprobar que un modelo de 135M puede aprender un esquema de salida estricto (192/192 salidas válidas) antes de escalar a backbones mayores.
- Estudio comparativo de eficiencia: como brazo etiquetado de una comparación frente a un backbone MoE de 26.4B total / 3.4B activos (Inkling-2-Mini LoRA), permite medir cuánto se pierde al reducir el tamaño.
- Filtro de seguridad en previsualizaciones offline: el sesgo del adaptador hacia el plan 8 (pedir aclaración) lo hace útil como capa conservadora que evita ediciones cuando no hay certeza.
- Generación de datos sintéticos de referencia: el manifiesto y el conjunto de desarrollo con hashes SHA-256 permiten reproducir el protocolo de evaluación en otros modelos.
- Docencia e investigación sobre colapso de adaptadores: el caso documenta de forma explícita cómo un LoRA pequeño puede aprender el contrato de salida sin aprender el enlace de valores, útil para diseñar evaluaciones más robustas.
- Prototipado en hardware muy limitado: al partir de un backbone de 135M, es viable ejecutarlo en entornos de borde o CPU para experimentos de automatización de red de bajo coste.

## Benchmarks y rendimiento

Conjunto de desarrollo diagnóstico de 192 casos (decodificación greedy, máximo 24 tokens nuevos):

| Modelo | Coincidencia exacta de plan | Salida válida según contrato | Rechazos | Falsas peticiones de aclaración | Violaciones de edición denegada |
|---|---|---|---|---|---|
| Este adaptador (SmolLM2-135M + LoRA) | 32/192 (16,7 %) | 192/192 | 0 | 160 | 0 |
| Base sin ajustar (SmolLM2-135M-Instruct) | 0/192 | 0/192 | 192 no parseables | 0 | 32 |
| Referencia Tinker (Inkling-2-Mini LoRA) | 172/192 | 192/192 | 0 | 0 | 4 |

La fila de referencia Tinker corresponde a un backbone distinto y mucho mayor (Inkling-2-Mini, 26.4B totales / 3.4B activos MoE, LoRA r32), entrenado con los mismos datos congelados y el mismo protocolo de desarrollo; es un brazo de comparación etiquetado, no una ablación controlada.

Distribución de planes predichos por el adaptador en los 192 casos: 192 predicciones del plan 8 y 0 de los planes 0 a 7. Los 32 aciertos exactos coinciden con los 32 casos cuyo plan gold es 8 (distribución gold: 0→16, 1→16, 2→24, 3→24, 4→16, 5→16, 6→24, 7→24, 8→32); la precisión por plan es del 100 % en gold 8 y del 0 % en el resto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con un backbone de 135M en fp16 el peso ocupa aproximadamente 270 MB, más el adaptador LoRA (19,6 MB) y la caché KV.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; el entrenamiento se realizó en una Tesla T4 gratuita de Colab.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo moderna e incluso en CPU.
- Opciones de despliegue: `transformers` + `peft` (uso documentado en la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El protocolo de evaluación usa decodificación greedy con un máximo de 24 tokens nuevos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en dev (192 casos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NetConfig Mini (SmolLM2-135M + LoRA) | 135M + LoRA r16 | no disponible | 32/192 exactos; 192/192 válidos | Apache-2.0 | Hugging Face (adaptador PEFT) |
| SmolLM2-135M-Instruct (base sin ajustar) | 135M | no disponible | 0/192 exactos; 0/192 válidos | Apache-2.0 | Hugging Face |
| Tinker referencia (Inkling-2-Mini LoRA) | 26.4B total / 3.4B activos MoE | no disponible | 172/192 exactos; 192/192 válidos | no disponible | no disponible |

La comparación no es una ablación controlada: el brazo Tinker usa un backbone mucho mayor y LoRA r32, aunque los datos y el protocolo de desarrollo son idénticos.

## Limitaciones y advertencias

- El adaptador colapsó a emitir siempre `{"plan":8}`: 192 de 192 predicciones son el plan 8, lo que produce 160 falsas peticiones de aclaración (83,3 % de los casos) y 0 % de acierto en los planes 0 a 7. Los 32/192 deben interpretarse como aprendizaje del contrato, no como capacidad de planificación.
- El conjunto de desarrollo tiene un atajo conocido: ambas formulaciones colocan la VLAN de voz primero y el puerto de acceso sin direccionar comparte la VLAN de voz objetivo, de modo que una regla posicional ("el primer número mencionado es la VLAN de voz") obtiene 192/192. La precisión en dev sobreestima el análisis real del inglés para todos los modelos medidos, incluida la fila de referencia de 172/192.
- Ámbito muy limitado: un solo dispositivo (C9350-48P), una sola familia de funcionalidades (planes de VLAN de acceso, voz y trunk), datos exclusivamente sintéticos y solo vistas previas offline. No se ha evaluado en configuraciones reales, otras plataformas ni otras funcionalidades.
- El modelo nunca escribe en el dispositivo; cualquier uso real requiere software determinista externo que enlace valores y valide inventario y autorización.
- No se documentan sesgos lingüísticos, riesgo de alucinación fuera del contrato JSON ni comportamiento multilingüe; los idiomas soportados figuran como no disponibles.
- Licencia Apache-2.0, compatible con uso comercial, pero el estado de colapso del adaptador desaconseja su uso en producción.
- No se selecciona ningún checkpoint sobre este conjunto de desarrollo; el autor señala como siguientes pasos una variante equilibrada y decorrelacionada y un conjunto de test no visto con hash comprometido.

## Enlaces

- Hugging Face: https://huggingface.co/aag1091/netconfig-mini-smollm2-135m
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Repositorio del proyecto NetConfig: https://github.com/aag1091-alt/netconfig-slm (ruta `yang-learn/edge-study/`)
- Archivos citados en el repositorio del modelo: `adapter_model.safetensors`, `adapter_config.json`, `tokenizer.json`, `tokenizer_config.json`, `chat_template.jinja`, `run_manifest.json`, `eval-unsloth-smollm2-135m.json`
