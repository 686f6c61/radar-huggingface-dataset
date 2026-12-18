# EllaNAM/skku-nlp-2026710519-qwen25-lora

## Resumen

`EllaNAM/skku-nlp-2026710519-qwen25-lora` es un adaptador LoRA en formato PEFT publicado por el usuario EllaNAM sobre el modelo base `Qwen/Qwen2.5-1.5B-Instruct`. Segun la model card, se trata de un trabajo de fin de curso de procesamiento de lenguaje natural de la Universidad Sungkyunkwan (SKKU), identificado con el numero de estudiante 2026710519, orientado a respuestas de control de calidad factual en coreano. El repositorio no contiene pesos fusionados: el adaptador debe cargarse sobre el modelo base congelado.

La relevancia practica es limitada y muy acotada: no es un modelo de proposito general, sino un experimento academico con un objetivo especifico de ajuste fino (factual QA en coreano con respuestas breves de 1 a 2 frases y menos de 30 palabras). Su interes tecnico reside en documentar una receta LoRA concreta (r=64, alpha=128, dropout 0 sobre las proyecciones q/k/v/o/gate/up/down) y en publicar metricas de evaluacion por categorias (F1 de hecho equivalente, estilo profesional y razonamiento).

El adaptador ocupa 0,6 GB en el repositorio y declara licencia Apache 2.0, heredada del modelo base. El idioma declarado es exclusivamente coreano (`ko`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5 |
| Parametros totales | No disponible en la informacion proporcionada (adaptador LoRA de 0,6 GB; modelo base de 1,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | No disponible (el ejemplo de la model card usa fp32 y la evaluacion probe usa fp16) |
| Idiomas soportados | Coreano (`ko`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

Parametros adicionales del adaptador:

| Parametro | Valor |
|---|---|
| Rango LoRA (r) | 64 |
| Alpha LoRA | 128 |
| Dropout LoRA | 0 |
| Modulos objetivo | q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |
| Libreria | peft |
| Tamano del repositorio | 0,6 GB |
| Ramas | `main` y `train-assets` (notebook, adaptador inicial V5.2 step-23, set de evaluacion probe y copia de datos de entrenamiento) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1,5 mil millones de parametros con atencion causal estandar y tokenizador BPE. El ajuste se realiza mediante LoRA con rango 64, alpha 128 y dropout 0 en las siete proyecciones lineales de cada bloque (q, k, v, o, gate, up y down), lo que cubre tanto la atencion como el MLP. No se publican pesos fusionados.

El historial de entrenamiento descrito en la model card tiene tres fases: un adaptador V5 de QA factual, una iteracion V5.2 en el paso 23 y un ajuste de calibracion final sobre QA publico que produce el checkpoint `step-00030`. La calibracion usa learning rate 5e-6, 40 pasos con checkpoints cada 5 pasos, batch efectivo 16, precision fp16, perdida solo sobre la parte de completion (completion-only loss) y semilla 42. La seleccion del checkpoint `step-00030` se justifica porque supera los criterios C1 a C9 y queda en primera posicion entre los candidatos que los superan. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en coreano con respuestas breves y concisas (1 a 2 frases, menos de 30 palabras segun el prompt de sistema recomendado).
- Respuesta a preguntas factuales en coreano, objetivo principal del ajuste.
- Estilo profesional en las respuestas, segun la metrica `prof_style F1` reportada.
- Razonamiento limitado: la metrica `reasoning F1` reportada es 0,3884, muy por debajo de las metricas de hecho y estilo.
- Hereda las capacidades del modelo base Qwen2.5-1.5B-Instruct (generacion, chat con plantilla de mensajes), aunque el ajuste LoRA puede degradar capacidades fuera del dominio entrenado.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: el adaptador declara solo coreano; el modelo base soporta otros idiomas, pero no hay evaluacion del adaptador en ellos.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Evaluacion academica de tecnicas LoRA: el adaptador sirve como referencia reproducible de una receta completa (rango, alpha, modulos objetivo, completion-only loss, seleccion de checkpoint por criterios) para estudiantes e investigadores que comparan estrategias de ajuste fino eficiente en parametros.
- Respuesta a preguntas factuales en coreano con formato controlado: el prompt de sistema de la model card restringe la salida a 1 o 2 frases y menos de 30 palabras, lo que permite integrarlo en flujos donde se exige concision, como fichas de datos o respuestas de FAQ.
- Prototipado de asistentes de dominio cerrado en coreano: al estar ajustado sobre un conjunto de QA publico y factual, puede emplearse como base para experimentos de dominio acotado antes de invertir en un ajuste a mayor escala.
- Generacion de respuestas con estilo profesional: la metrica `prof_style F1` de 0,9623 sugiere que el adaptador mantiene un registro formal adecuado para borradores de comunicaciones internas en coreano, siempre con revision humana.
- Banco de pruebas de evaluacion por categorias: el set `probe` incluido en la rama `train-assets` permite reproducir las metricas `same_fact`, `prof_style` y `reasoning` y usarlo como plantilla de evaluacion para otros adaptadores.
- Docencia y practicas de PEFT: el repositorio documenta el flujo completo de carga con `PeftModel.from_pretrained`, plantilla de chat y generacion greedy, lo que lo hace util como material de laboratorio.
- No se recomienda su uso en atencion al cliente automatizada, generacion de codigo en produccion ni tareas de razonamiento complejo: el modelo base es de 1,5B y la metrica de razonamiento del adaptador es baja (F1 0,3884).

## Benchmarks y rendimiento

| Evaluacion | Metrica | Resultado |
|---|---|---|
| QA publico, 10 preguntas (fp32, greedy) | Exact match | 0/10 |
| QA publico, 10 preguntas (fp32, greedy) | Hecho clave equivalente | 3/10 |
| Probe (fp16, batch 16) | same_fact F1 | 0,9329 |
| Probe (fp16, batch 16) | prof_style F1 | 0,9623 |
| Probe (fp16, batch 16) | reasoning F1 | 0,3884 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los datos anteriores proceden exclusivamente de la model card y corresponden a evaluaciones internas del autor, no a suites publicas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, el modelo base Qwen2.5-1.5B-Instruct en fp16 requiere aproximadamente 3 a 4 GB de VRAM, mas el pequeno sobrecoste del adaptador LoRA (0,6 GB en disco). El ejemplo de la model card carga el modelo base en fp32, lo que eleva el requisito a unos 6 a 7 GB.
- GPU recomendadas: no se especifican en la informacion proporcionada. Cualquier GPU con al menos 8 GB de VRAM deberia poder cargar el modelo base en fp16 y el adaptador; el ejemplo en fp32 requiere mas memoria.
- Compatibilidad con GPU de consumo: si, previsiblemente en tarjetas con 8 GB o mas (por ejemplo, RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070), aunque el autor no lo confirma.
- Opciones de despliegue: la model card solo documenta `transformers` con `peft` (`PeftModel.from_pretrained`) y generacion con `model.generate`. No se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser un adaptador LoRA sin pesos fusionados, seria necesario fusionarlo o usar un servidor con soporte de adaptadores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EllaNAM/skku-nlp-2026710519-qwen25-lora | Adaptador LoRA sobre base de 1,5B | No disponible | same_fact F1 0,9329; reasoning F1 0,3884 (evaluacion interna) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | No disponible en la informacion proporcionada | No disponible en esta ficha | Apache 2.0 | Hugging Face, modelo base publico |
| Otros adaptadores LoRA academicos sobre Qwen2.5 | Variable | Depende del base | No disponible | Variable | Hugging Face |

No se dispone de datos comparativos con alternativas de la misma categoria en la informacion proporcionada; la comparativa se limita al modelo base y a la categoria generica de adaptadores LoRA.

## Limitaciones y advertencias

- Exact match de 0/10 en el QA publico de 10 preguntas: el adaptador no reproduce respuestas literales y solo acierta el hecho clave en 3 de 10 casos.
- Razonamiento debil: `reasoning F1` de 0,3884 indica que las tareas que requieren inferencia multi-paso no son fiables.
- Idioma restringido: el adaptador declara solo coreano; no hay evaluacion en castellano ni en otros idiomas.
- No contiene pesos fusionados: requiere cargar el modelo base `Qwen/Qwen2.5-1.5B-Instruct` por separado, lo que anade dependencia y pasos de despliegue.
- Riesgo de alucinacion: al ser un modelo de 1,5B ajustado con LoRA sobre un conjunto pequeno, la probabilidad de fabricar hechos es alta; las metricas internas no miden alucinacion de forma directa.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Uso comercial: la licencia Apache 2.0 lo permite tecnicamente, pero el origen academico, las metricas pobres y la ausencia de evaluaciones externas desaconsejan su uso en produccion.
- Repositorio con 0 descargas y 0 likes y fecha de creacion posterior a la fecha actual de referencia: se trata de un artefacto de curso sin validacion de la comunidad.
- La rama `train-assets` contiene datos de entrenamiento y evaluacion; conviene revisar su procedencia y licencias antes de reutilizarlos.
- No hay informacion sobre cuantizacion, latencia ni soporte de tool calling, por lo que cualquier integracion en pipelines requiere validacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/EllaNAM/skku-nlp-2026710519-qwen25-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
