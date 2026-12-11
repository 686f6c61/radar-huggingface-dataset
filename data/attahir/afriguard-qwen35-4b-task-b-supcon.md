# Attahir/afriguard-qwen35-4b-task-b-supcon

## Resumen

AfriGuard-AfriQwen-SupCon-TB es un adaptador LoRA desarrollado por Attahir Bashir Ironbaba sobre el modelo base McGill-NLP/AfriqueQwen3.5-4B-Instruct-v1, un modelo causal de 4.000 millones de parametros afinado para lenguas africanas. El adaptador esta especializado en la tarea Task B del AfriGuard Shared Task: clasificacion multilingue de contenido danino en diez categorias (codigos A–J) sobre diez idiomas africanos.

La propuesta tecnica combina Low-Rank Adaptation (LoRA) con aprendizaje contrastivo supervisado (supervised contrastive learning), de modo que las representaciones de ejemplos de la misma categoria se acercan entre si y las de categorias distintas se separan. El resultado es un clasificador de contenido danino que reutiliza un modelo generativo de 4B en lugar de entrenar un encoder especifico desde cero, algo relevante para el contexto de seguridad multilingue en lenguas de bajos recursos.

El modelo es relevante ahora porque aborda un hueco practico en moderacion de contenido para lenguas africanas (amharico, hausa, igbo, oromo, shona, suajili, twi, wolof, yoruba y zulu), un ambito donde los sistemas de moderacion comerciales tienen cobertura limitada. La licencia MIT y el formato de adaptador PEFT de pequeno tamano (0,1 GB de repositorio) facilitan su reutilizacion e integracion en pipelines existentes que ya carguen el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (modelo base) con adaptador LoRA y objetivo contrastivo supervisado |
| Parametros totales | 4B en el modelo base; el adaptador LoRA anade un subconjunto de parametros entrenables (cantidad exacta no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base; no especificada en la informacion) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Amharico (am), hausa (ha), igbo (ig), oromo (om), shona (sn), suajili (sw), twi (tw), wolof (wo), yoruba (yo), zulu (zu) |
| Licencia | MIT |
| Formato de pesos | Safetensors (adapter_model.safetensors) + configuracion PEFT |

## Arquitectura y entrenamiento

El modelo se construye sobre McGill-NLP/AfriqueQwen3.5-4B-Instruct-v1, un transformer causal de 4B parametros orientado a instrucciones en lenguas africanas. Sobre el se aplica un adaptador LoRA, que congela los pesos del modelo base y entrena unicamente matrices de bajo rango, reduciendo drasticamente el coste de ajuste y el tamano del artefacto resultante (el repositorio completo ocupa 0,1 GB).

El entrenamiento incorpora un objetivo de aprendizaje contrastivo supervisado ademas de la senal de clasificacion. Este objetivo empuja las representaciones de ejemplos de la misma categoria a ser mas similares y las de categorias distintas a separarse, lo que ayuda a discriminar entre las diez clases A–J en un escenario multilingue. Los datos de entrenamiento corresponden al split de entrenamiento de AfriGuard Task B (dataset israel/AfriGuard). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Clasificacion de contenido danino multilingue en diez categorias codificadas de A a J sobre diez lenguas africanas.
- Procesamiento de texto en amharico, hausa, igbo, oromo, shona, suajili, twi, wolof, yoruba y zulu.
- Separacion de representaciones por categoria gracias al objetivo contrastivo supervisado, lo que favorece la discriminacion entre clases.
- Reutilizacion de las capacidades generativas del modelo base (pipeline text-generation), aunque el adaptador esta orientado a clasificacion.
- Soporte de plantilla de chat (chat_template.jinja) para formateo conversacional.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Moderacion de contenido en plataformas comunitarias: el modelo clasifica publicaciones y comentarios en diez lenguas africanas en una de las diez categorias de dano, permitiendo enrutar automaticamente el contenido a revision humana o a acciones de politica.
- Analisis de seguridad en redes sociales regionales: integrado en un pipeline que consume textos de suajili, hausa o yoruba y etiqueta la categoria de riesgo para paneles de confianza y seguridad.
- Investigacion sobre seguridad multilingue: sirve como linea base reproducible (adaptador LoRA pequeno y licencia MIT) para estudiar el comportamiento de modelos generativos de 4B en tareas de clasificacion de dano en lenguas de bajos recursos.
- Filtrado previo en datasets de entrenamiento: clasificar grandes volumenes de texto africano para depurar corpus antes de usarlos en el entrenamiento de otros modelos.
- Sistemas de moderacion conscientes del idioma: el modelo permite construir clasificadores por lengua que comparten un unico modelo base, simplificando el despliegue frente a mantener diez clasificadores independientes.
- Evaluacion comparativa de tecnicas de ajuste: el par LoRA + contraste supervisado puede usarse como referencia para medir el impacto de objetivos contrastivos frente a fine-tuning estandar en tareas de clasificacion multilingue.

## Benchmarks y rendimiento

Resultados de desarrollo sobre AfriGuard Task B (120 ejemplos por idioma, 1.200 en total), metrica Macro-F1 y Weighted-F1:

| Idioma | Ejemplos | Macro-F1 | Weighted-F1 |
|---|---:|---:|---:|
| Amharico (am) | 120 | 0.5141 | 0.5100 |
| Hausa (ha) | 120 | 0.6449 | 0.6543 |
| Igbo (ig) | 120 | 0.5846 | 0.5956 |
| Oromo (om) | 120 | 0.5939 | 0.5939 |
| Shona (sn) | 120 | 0.5474 | 0.5474 |
| Suajili (sw) | 120 | 0.5498 | 0.5506 |
| Twi (tw) | 120 | 0.4680 | 0.4680 |
| Wolof (wo) | 120 | 0.4479 | 0.4455 |
| Yoruba (yo) | 120 | 0.5320 | 0.5396 |
| Zulu (zu) | 120 | 0.4440 | 0.4440 |
| **Media** | **1.200** | **0.5327** | **0.5347** |

Media Macro-F1: 53,27 %. Media Weighted-F1: 53,47 %. El mejor resultado se da en hausa y el peor en zulu. No se han publicado en la informacion disponible resultados comparativos con otros sistemas del shared task ni benchmarks estandar (MMLU, HumanEval, GSM8K).

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA es minimo (0,1 GB), pero requiere cargar el modelo base de 4B parametros. En fp16 el modelo base ocupa aproximadamente 8 GB de pesos, por lo que se recomienda al menos 10–12 GB de VRAM para inferencia comoda con overhead.
- En cuantizacion de 8 bits el modelo base ronda los 4 GB y en 4 bits alrededor de 2–2,5 GB, aunque la cuantizacion del base no esta documentada para este adaptador.
- GPU recomendadas: A100, H100 o L40S para despliegue de produccion; RTX 4090 (24 GB) y RTX 3090 (24 GB) para desarrollo y cargas moderadas.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y potencialmente en GPUs de 12–16 GB con cuantizacion del modelo base.
- Opciones de despliegue: transformers + PEFT (metodo documentado en la model card), accelerate para device_map; vLLM, TGI o llama.cpp no estan documentados para este adaptador y requeririan conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AfriGuard-AfriQwen-SupCon-TB | 4B (base) + LoRA | No disponible | Clasificacion de contenido danino (10 idiomas africanos) | MIT | Hugging Face (adaptador PEFT) |
| McGill-NLP/AfriqueQwen3.5-4B-Instruct-v1 | 4B | No disponible | Generacion de instrucciones multilingue africana | No disponible | Hugging Face (modelo base) |
| Clasificadores de moderacion comerciales | No disponible | No disponible | Moderacion de contenido general | Propietaria | APIs de pago |

No se dispone de datos publicados que permitan comparar directamente el rendimiento de este adaptador con alternativas equivalentes del AfriGuard Shared Task.

## Limitaciones y advertencias

- Rendimiento moderado: Macro-F1 medio de 53,27 %, con idiomas por debajo del 45 % (zulu 0,4440, wolof 0,4479), insuficiente para decisiones automaticas de alto impacto.
- Gran variacion entre idiomas, lo que puede generar disparidades de moderacion entre comunidades linguisticas.
- El modelo no debe usarse como unico decisor en moderacion de alto impacto; la propia model card lo desaconseja explicitamente.
- Riesgo de alucinacion y de clasificaciones erroneas al tratarse de un modelo generativo reutilizado como clasificador.
- Solo cubre las diez lenguas africanas indicadas; no se documenta soporte para castellano ni otras lenguas.
- No se documentan sesgos especificos, pero el dataset de origen y el desbalance de clases pueden introducirlos.
- Requiere cargar el modelo base ademas del adaptador, con el coste de VRAM asociado.
- Licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base y del dataset AfriGuard por separado.
- No se especifican la longitud de contexto efectiva ni el comportamiento fuera de la tarea de clasificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Attahir/afriguard-qwen35-4b-task-b-supcon
- Modelo base: https://huggingface.co/McGill-NLP/AfriqueQwen3.5-4B-Instruct-v1
- Dataset AfriGuard: https://huggingface.co/datasets/israel/AfriGuard
