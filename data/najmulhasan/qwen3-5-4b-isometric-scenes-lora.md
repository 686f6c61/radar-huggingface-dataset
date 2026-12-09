# najmulhasan/qwen3.5-4b-isometric-scenes-lora

## Resumen

Qwen3.5-4B Isometric Scenes (LoRA) es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario najmulhasan, que ha sido entrenado mediante aprendizaje por refuerzo (RL) para generar escenas isometricas animadas en formato SVG a partir de descripciones textuales breves en ingles. El adaptador transforma un modelo de lenguaje generalista de 4.000 millones de parametros en un generador especializado de graficos vectoriales, resolviendo el problema de producir SVG validos, renderizables y con animacion a partir de lenguaje natural.

El entrenamiento se realizo con prime-rl y verifiers de Prime Intellect, empleando una funcion de recompensa que combina comprobaciones de codigo (SVG valido, seguro y no vacio) con juicios de un modelo juez sobre los fotogramas renderizados. El resultado es un adaptador de rango 32 y alpha 64 que se aplica a las proyecciones de atencion, Gated DeltaNet y MLP del modelo base, dejando congelada la torre de vision.

La relevancia de este adaptador reside en su enfoque metodologico: demuestra como el RL con recompensas basadas en renderizado y juicio automatico puede mejorar drasticamente la calidad de salidas estructuradas (SVG) en modelos de tamano medio. Segun la model card, la tasa de SVG validos paso del 54% al 97% y la de SVG animados del 25% al 91% en el conjunto de prueba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer Qwen3.5-4B (atencion, Gated DeltaNet y MLP) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Qwen3.5-4B tiene 4.000 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 10.240 tokens (configurado en vLLM con `--max-model-len 10240`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 aplicado a las proyecciones de atencion, Gated DeltaNet y MLP del modelo base Qwen3.5-4B. La torre de vision del modelo base permanece congelada y sin uso, ya que todas las entradas son texto. El entrenamiento se realizo con prime-rl (commit `35fcb52`) y verifiers (commit `540f40f`), usando la funcion de perdida por defecto de prime-rl en ese commit, IPO, con la recompensa menos la media del grupo como ventaja. La tasa de aprendizaje fue de 1e-5.

El entrenamiento duro 150 pasos de 128 rollouts cada uno (16 prompts con 8 respuestas cada uno), extraidos de un conjunto de 1.600 prompts de entrenamiento, a temperatura 1.0 y con hasta 8.192 tokens por respuesta. Se emplearon 2 GPUs H100, una para entrenamiento y otra para inferencia. La funcion de recompensa ejecuta primero comprobaciones de codigo: la respuesta debe ser un SVG valido, seguro y que renderice a un fotograma no vacio. Despues se promedian una comprobacion de codigo de movimiento y las respuestas si/no del juez de entrenamiento sobre los fotogramas renderizados, con una penalizacion de 0 si el juez detecta una figura. Se guardo un checkpoint cada 15 pasos y se selecciono el de mejor recompensa de validacion bajo el juez de entrenamiento: el paso 150 (el ultimo), con 0,813 (el siguiente mejor fue 0,773 en el paso 120, sobre 88 prompts de validacion con 4 respuestas cada uno).

## Capacidades

- Generacion de documentos SVG isometricos animados de lugares y objetos a partir de descripciones breves en ingles.
- Produccion de SVG validos y renderizables: la tasa de SVG validos alcanzo el 97% en el conjunto de prueba tras el RL.
- Generacion de animacion dentro del SVG: la tasa de SVG animados llego al 91% en prueba.
- Generacion de texto condicionada por un system prompt especifico del entorno (definido en el repositorio de GitHub).
- Modo de pensamiento desactivable mediante `chat_template_kwargs: {"enable_thinking": false}`; el adaptador se usa con thinking desactivado.
- No soporta tool calling ni function calling de forma nativa segun la informacion disponible.
- No soporta agentes multi-paso ni razonamiento multi-step de forma explicita.
- Capacidades multilingues limitadas al ingles; no fue entrenado ni evaluado en otros idiomas.
- No entrena ni evalua escenas con personas o animales (los prompts con distractores de figuras humanas o animales no mostraron mejora clara).

## Casos de uso

- Generacion de ilustraciones isometricas para documentacion tecnica: el modelo produce SVG vectoriales de lugares y objetos a partir de una descripcion breve, adecuados para diagramas de arquitectura o mapas conceptuales en documentacion de proyectos.
- Prototipado rapido de escenas para videojuegos: desarrolladores pueden generar escenas isometricas animadas en SVG para maquetas de niveles o assets placeholder antes de producir arte final.
- Creacion de contenido educativo interactivo: el SVG animado generado puede incrustarse en paginas web o presentaciones para ilustrar conceptos de forma visual y ligera.
- Investigacion en RL post-training: el adaptador sirve como caso de estudio reproducible para investigar tecnicas de RL con recompensas basadas en renderizado y juicio automatico, gracias a que el entorno, dataset y codigo estan publicados.
- Generacion de graficos vectoriales para dashboards: las escenas isometricas pueden usarse como elementos decorativos o ilustrativos en paneles de visualizacion de datos, al ser SVG escalables y ligeros.
- Automatizacion de assets para marketing: el modelo puede generar variaciones de escenas isometricas de lugares u objetos a partir de descripciones textuales, agilizando la produccion de material grafico para campanas.
- Experimentacion con LoRA y vLLM: el adaptador se sirve facilmente con vLLM 0.32.0 usando `--enable-lora`, lo que permite integrarlo en pipelines de inferencia existentes para pruebas de concepto.

## Benchmarks y rendimiento

Los resultados de evaluacion comparan el modelo base con el modelo tras RL, usando como juez `google/gemini-3.1-pro-preview` (no usado en entrenamiento). Cada prompt se respondio 4 veces con semillas 0 a 3, temperatura 1.0, hasta 8.192 tokens y thinking desactivado.

| Conjunto | Base | RL | Diferencia (IC 95%) |
|---|---|---|---|
| Test (240 prompts) | 0,078 | 0,489 | +0,411 [0,387, 0,435] |
| Categoria reservada `space` (120 prompts) | 0,082 | 0,561 | +0,479 [0,448, 0,511] |

En la comparacion por pares ciega realizada por el autor sobre 50 prompts de prueba, la respuesta del modelo RL fue preferida 40 veces frente a 6 del modelo base, con 4 empates (tasa de victoria 0,87 excluyendo empates, IC Wilson 95% [0,74, 0,94]). En los 30 pares donde ambas respuestas llegaron al juez, los recuentos fueron 22, 5 y 3 (0,81 [0,63, 0,92]). El autor senala que el cegado es debil porque las salidas del RL tienen un estilo reconocible.

Bajo el juez de entrenamiento (`google/gemma-3-27b-it`), el modelo base obtiene 0,25 y el RL 0,81 en test, frente a 0,08 y 0,49 bajo Gemini, lo que indica que la ganancia bajo Gemma supera a la de Gemini en 0,15 [0,12, 0,18] en test y en 0,09 [0,04, 0,14] en `space`. El autor advierte que Gemma es mas indulgente en general y que parte de la mayor ganancia puede deberse a la optimizacion contra ese juez.

En cuanto a metricas de calidad del SVG en los prompts de prueba: los SVG validos pasaron del 54% al 97% de las respuestas, y los animados del 25% al 91%. De las respuestas que llegaron al juez (510 del base, 926 del RL), la escena fue reconocible en el 46% (frente al 6%) y el 10% fueron juzgadas como isometricas por Gemini (frente al 2%).

En prompts con distractores (que anaden una persona, animal o rostro a la escena), el modelo RL no dibujo la figura con menos frecuencia de forma clara: en test, 27 de 160 respuestas del base (17% [11%, 23%]) y 29 de 159 del RL (18% [10%, 27%]) fueron juzgadas como que mostraban una figura; en `space`, 11 de 80 y 8 de 80.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,4 GB en el repositorio; el modelo base Qwen3.5-4B requiere VRAM adicional segun la precision y cuantizacion empleadas (no se especifican cifras exactas en la informacion disponible).
- El entrenamiento se realizo con 2 GPUs H100 (una para entrenamiento y otra para inferencia).
- Para inferencia con vLLM se recomienda una GPU con suficiente VRAM para el modelo base de 4.000 millones de parametros; no se detallan modelos concretos de GPU consumer en la informacion disponible.
- Despliegue verificado con vLLM 0.32.0 usando `--enable-lora --max-lora-rank 32 --lora-modules isometric=najmulhasan/qwen3.5-4b-isometric-scenes-lora`.
- El autor no proporciona datos de latencia ni throughput estimados.
- No se indica soporte explicito para llama.cpp, Ollama o TGI en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B Isometric Scenes (LoRA) | 4.000 M (base) + LoRA r=32 | 10.240 tokens | RL para SVG isometrico animado | Apache 2.0 | Hugging Face, vLLM |
| Qwen3.5-4B (base) | 4.000 M | no disponible | Modelo generalista | no disponible | Hugging Face |
| Adaptadores LoRA especializados en SVG | no disponible | no disponible | Generacion SVG | variable | no disponible |

No se dispone de informacion sobre otros adaptadores o modelos directamente comparables en la informacion proporcionada. La comparativa mas directa es contra el modelo base Qwen3.5-4B, cuyos resultados en la tarea especifica se recogen en la seccion de benchmarks.

## Limitaciones y advertencias

- El adaptador solo fue entrenado y evaluado en ingles; no se garantiza su funcionamiento en otros idiomas.
- No fue entrenado ni evaluado para escenas con personas o animales; los prompts con distractores de figuras no mostraron mejora clara frente al modelo base.
- No esta disenado para especificaciones largas o detalladas; funciona mejor con descripciones breves de lugares y objetos.
- No genera SVG que cumplan requisitos de accesibilidad ni estandares de produccion; el autor recomienda ejecutar las comprobaciones de codigo del entorno antes de renderizar la salida en un navegador.
- Riesgo de alucinacion en la representacion de escenas: aunque el SVG sea valido, la escena puede no ser reconocible (solo el 46% de las respuestas del RL fueron juzgadas como reconocibles) o no ser isometrica (solo el 10% juzgadas como isometricas por Gemini).
- La evaluacion principal usa un juez que no fue el de entrenamiento, pero el autor advierte que parte de la ganancia bajo el juez de entrenamiento (Gemma) puede deberse a sobreajuste al juez.
- El cegado en la comparacion por pares es debil porque las salidas del RL tienen un estilo reconocible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe verificarse por separado.
- El adaptador esta pensado para investigacion en RL post-training y para dibujar escenas pequenas; no se recomienda para produccion sin validacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/najmulhasan/qwen3.5-4b-isometric-scenes-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de codigo: https://github.com/najmulhasan-code/isometric-scenes
- Entorno en Prime Intellect Environments Hub: https://app.primeintellect.ai/dashboard/environments/najmulhasan-code/isometric-scenes
- Dataset: https://huggingface.co/datasets/najmulhasan/isometric-scenes
- prime-rl: https://github.com/PrimeIntellect-ai/prime-rl
- verifiers: https://github.com/PrimeIntellect-ai/verifiers
- System prompt del entorno: https://github.com/najmulhasan-code/isometric-scenes/blob/main/environments/isometric_scenes/isometric_scenes/prompts.py
