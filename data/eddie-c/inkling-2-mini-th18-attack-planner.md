# eddie-c/inkling-2-mini-th18-attack-planner

## Resumen

Inkling-2-Mini TH18 Attack Planner es un adaptador LoRA de PEFT construido sobre el modelo base thinkingmachines/Inkling-2-Mini, desarrollado por el usuario eddie-c para la competición White Circle Halo (pista `ft-inkling`). Su función es generar planes de ataque para bases de Town Hall 18 en Clash of Clans dentro del simulador ClashSim: dado un reconocimiento de base y un menú cerrado de loadouts (`fixr1-gated`), el modelo produce un objeto JSON con el identificador de loadout y una secuencia de acciones temporizadas de despliegue de tropas, héroes y máquinas de asedio sobre los 64 puntos de despliegue de la base.

El adaptador se entrenó con Halo 1.3.1 mediante una única época de SFT sobre el dataset eddie-c/th18-attack-plans, sin ronda de expertos ni GRPO posterior. Usa LoRA de rango 16 y alpha 32 sobre la torre de texto del modelo base, y genera hasta 8.192 tokens nuevos (razonamiento incluido). Dispone de modo think (razona antes de responder) y modo plan (responde directamente).

Es relevante como ejemplo de planificación estructurada con modelos de lenguaje en un dominio de simulación con reglas estrictas: la salida debe ser JSON válido, respetar restricciones del menú y producir acciones jugables. El autor advierte explícitamente que no está pensado para juego real, solo para investigación y reproducción del resultado de la competición.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el modelo base thinkingmachines/Inkling-2-Mini; adaptador aplicado a la atención de la torre de texto |
| Parámetros totales | no disponible (adaptador LoRA rango 16, alpha 32; no se indica el número de parámetros del adaptador) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (la generación se detiene a 8.192 tokens nuevos, razonamiento incluido) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | halo-license (license: other; incluye APACHE-2.0.txt) |
| Formato de pesos | safetensors (adapter_model.safetensors), PEFT; incluye tokenizer.json, tokenizer_config.json, chat_template.jinja, processor_config.json |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de PEFT sobre thinkingmachines/Inkling-2-Mini, en la revisión `fcd43a4241eb71e9f56f5f4d4bb125438cc613d9`. La configuración del adaptador indica rango 16 y alpha 32, aplicados a la atención de la torre de texto. El checkpoint publicado es el checkpoint-107, último de la ejecución de entrenamiento, con sha256 `50e8d3a25ef21e70c8cf73ae68a002841b5f7674b445dc7605e87b917d3a18bf`. No se incluyen los estados de optimizador, scheduler ni RNG.

El entrenamiento consistió en una época de SFT con Halo 1.3.1 sobre el dataset eddie-c/th18-attack-plans (revisión `d5a1e1720ebcee318f27666dca9758fa1de5b017`), sin ronda de expertos ni GRPO posterior. Los datos se generaron mediante un torneo de ejércitos en ClashSim que seleccionó siete loadouts entre 253 candidatos sobre las bases de entrenamiento; tres de ellos se incorporaron al menú `fixr1-gated`. El menú contiene los loadouts `yeti` (tierra), `loondr` (aire) y `drider` (aire); este último no tiene filas de entrenamiento porque falló la regla de validación contra el juego real (18,5 puntos por encima del umbral), aunque permanece listado en el menú. El entrenamiento y la evaluación usaron ClashSim 2561ce8 y las tablas de datos del cliente del juego versión 18.600.7.

## Capacidades

- Generación de planes de ataque estructurados en JSON con el formato `{"loadout": ID, "actions": [...]}`.
- Selección de loadout entre las opciones del menú `fixr1-gated` (`yeti`, `loondr`, `drider`).
- Planificación temporal de despliegues de tropas, héroes (con equipo y mascotas) y máquinas de asedio sobre 64 puntos de despliegue.
- Programación de habilidades de héroe y lanzamiento de hechizos.
- Modo think: razonamiento previo a la respuesta; modo plan: respuesta directa.
- Generación limitada a 8.192 tokens nuevos, razonamiento incluido; una respuesta truncada se descarta y puntúa 0.
- No soporta tool calling ni function calling según la información disponible.
- No se documentan capacidades multilingües, de visión ni de audio.
- No está diseñado para otros formatos de prompt distintos del generado por `competition/cocsim/prompt.py`.

## Casos de uso

- Investigación en planificación con modelos de lenguaje: el modelo sirve como banco de pruebas para estudiar cómo un LLM produce secuencias de acciones válidas bajo restricciones estrictas y con salida JSON verificable.
- Reproducción del resultado de la competición White Circle Halo: permite reejecutar la evaluación con ClashSim 2561ce8 y el menú `fixr1-gated` usando el prompt oficial de `competition/cocsim/prompt.py`.
- Estudio de ajuste fino con LoRA en dominios de simulación: el adaptador y su `recipe.yaml` documentan una configuración concreta (rango 16, alpha 32, una época de SFT) reutilizable como referencia metodológica.
- Evaluación de robustez de salidas estructuradas: útil para medir la tasa de respuestas que rompen reglas del protocolo y comparar puntuaciones estricta, clamped y de protocolo.
- Análisis de simulación de combate: el modelo puede alimentar experimentos sobre estrategias de despliegue en ClashSim sin intervención manual, siempre dentro del menú entrenado.
- Comparación de modos de inferencia: permite estudiar la diferencia entre modo think y modo plan en calidad de plan y coste de tokens, dado el límite de 8.192 tokens.

## Benchmarks y rendimiento

La información disponible menciona una evaluación en las 14 bases heldout del suite `th18-v2`, con semillas de muestreo 0, 1 y 2 (42 respuestas por modelo), modo think, semillas de batalla 0 a 2, menú `fixr1-gated` y ClashSim 2561ce8. El modelo muestrea a temperatura 0,05 y el modelo base a 1,0. Sin embargo, el texto de la model card se interrumpe antes de mostrar las puntuaciones numéricas, por lo que no se han publicado resultados de benchmarks completos en la información disponible. No se inventan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base thinkingmachines/Inkling-2-Mini y de la cuantización elegida, datos no especificados.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador es PEFT sobre el modelo base; requiere cargar el modelo base y aplicar el adaptador. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El adaptador es específico de la competición White Circle Halo y del simulador ClashSim, por lo que no se identifican alternativas equivalentes en la información disponible.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini TH18 Attack Planner | no disponible | no disponible | no disponible | halo-license | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No apto para juego real: fue entrenado y evaluado solo en ClashSim; su única comprobación en el juego real no superó el umbral fijado de antemano y no mejoró un despliegue simple del mismo ejército.
- Solo funciona con el menú `fixr1-gated`: no generaliza a otros ejércitos, menús ni formatos de prompt distintos del generado por `competition/cocsim/prompt.py`.
- El loadout `drider` está en el menú pero no tiene filas de entrenamiento, por lo que su comportamiento no está respaldado por datos de SFT.
- Límite estricto de 8.192 tokens nuevos: una respuesta truncada no se lee y puntúa 0.
- Riesgo de respuestas que rompan reglas del protocolo; la puntuación estricta asigna 0 a cualquier violación.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no documentado explícitamente, aunque el dominio exige JSON válido y acciones jugables, lo que penaliza salidas inválidas.
- Restricciones de licencia: licencia `halo-license` (license: other), con archivo APACHE-2.0.txt incluido; conviene revisar los términos antes de cualquier uso comercial.
- Idiomas soportados no disponibles; el prompt está en el formato específico del proyecto.
- Datos del juego propiedad de Supercell (versión 18.600.7); su export se incluye solo para reproducir la evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eddie-c/inkling-2-mini-th18-attack-planner
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/eddie-c/th18-attack-plans
- Código, evaluación y generación de datos: https://github.com/0x3ddie/halo/tree/submission
- Halo (herramienta de entrenamiento): https://github.com/whitecircle/halo
- Writeup: https://eddie-c-clashbench-th18.static.hf.space/writeup.html
- Web del proyecto: https://huggingface.co/spaces/eddie-c/clashbench-th18
