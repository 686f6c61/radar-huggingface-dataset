# Avaterd/lumine2-1v1-runT-lora

## Resumen

Lumine2 1v1 mid-lane, run T es un adaptador LoRA construido sobre el modelo base LumineResearch/Lumine2, un modelo orientado a agentes de juego. Lo desarrolla el usuario Avaterd en el contexto de la competición White Circle Halo Competition, y su propósito concreto es jugar partidas 1 contra 1 en la línea central (mid-lane) del videojuego League of Legends. No es un modelo de lenguaje generalista, sino un ajuste fino especializado en la toma de decisiones dentro de un bucle de juego.

El adaptador se entrenó durante 1.000 pasos adicionales a partir de la run A del mismo autor, empleando los pensamientos en modo Adaptive de Lumine2. Según la model card, alcanza un 82,28% de precisión en tokens de acción en evaluación con teacher forcing sobre un conjunto reservado, frente al 69,53% del modelo base. Además, la mediana de error de apuntado con la habilidad Q se reduce a 90 píxeles, frente a los 179 píxeles del base.

Es relevante ahora porque ilustra el patrón de especialización mediante LoRA sobre modelos de agente de juego, un enfoque que permite obtener mejoras medibles en tareas muy concretas con un coste de entrenamiento reducido. El repositorio ocupa 0,6 GB y se distribuye con licencia Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el modelo base LumineResearch/Lumine2; arquitectura del base no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (library_name: peft) que se aplica sobre LumineResearch/Lumine2. La model card no detalla la arquitectura interna del modelo base ni la configuración del adaptador (rango, alpha, módulos objetivo). El adaptador se entrenó durante 1.000 pasos adicionales sobre la run A del mismo autor, utilizando los pensamientos en modo Adaptive de Lumine2 como señal de entrenamiento.

La evaluación reportada es con teacher forcing sobre un conjunto reservado, es decir, condicionando cada paso a la secuencia correcta previa. No se especifica el volumen del dataset de entrenamiento, su composición ni si hubo etapas de RLHF o DPO. La innovación destacable es la mejora sustancial en precisión de tokens de acción y en precisión de apuntado respecto al base, lo que sugiere que el ajuste fino con trazas de razonamiento del propio modelo (modo Adaptive) es eficaz para tareas de control fino en el juego.

## Capacidades

- Generación de acciones de juego para partidas 1 contra 1 en la línea central de League of Legends.
- Razonamiento en modo Adaptive heredado del modelo base Lumine2.
- Apuntado de habilidades con precisión mejorada (mediana de 90 px en Q frente a 179 px del base).
- Uso del formato de acción, plantilla de chat y system prompt definidos por Lumine2.
- No se documentan capacidades de tool calling, agentes multi-paso generales, multilingüismo, visión ni audio.
- No se documentan capacidades de generación de texto general, código o matemáticas.

## Casos de uso

- Agente de juego en línea central 1v1: el adaptador puede controlar un personaje en partidas 1 contra 1 de League of Legends tomando decisiones de acción paso a paso, aprovechando su precisión mejorada en tokens de acción.
- Evaluación de estrategias de apuntado: sirve para comparar la precisión de habilidades dirigidas (por ejemplo Q) frente al modelo base en entornos simulados, gracias a la métrica de mediana de error en píxeles.
- Investigación en ajuste fino con trazas de razonamiento: permite estudiar cómo el entrenamiento con pensamientos en modo Adaptive mejora el control fino en tareas de agente.
- Baseline para competiciones de agentes de juego: puede usarse como punto de partida en la White Circle Halo Competition para medir mejoras de otros adaptadores.
- Generación de datos sintéticos de partidas: el agente puede producir trayectorias de acción para aumentar datasets de entrenamiento de otros modelos de juego.
- Pruebas de robustez de políticas de juego: útil para analizar el comportamiento del agente en escenarios 1v1 y detectar fallos de política antes de desplegar variantes más complejas.

## Benchmarks y rendimiento

| Métrica | Run T (este modelo) | Lumine2 base |
|---|---|---|
| Precisión de tokens de acción (held-out, teacher forcing) | 82,28% | 69,53% |
| Mediana de error de apuntado Q (px) | 90 | 179 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador pesa 0,6 GB; los requisitos de VRAM dependen del modelo base Lumine2, cuyos parámetros no están disponibles.
- GPU recomendadas: no disponible, al no conocerse el tamaño del modelo base.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: al ser un adaptador PEFT en safetensors, requiere cargarse junto al modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Tipo | Licencia | Contexto | Rendimiento documentado |
|---|---|---|---|---|---|
| Lumine2 1v1 mid-lane, run T (este) | LumineResearch/Lumine2 | LoRA | Apache-2.0 | no disponible | 82,28% precisión de acción; 90 px error Q |
| Lumine2 (base) | — | Modelo completo | Apache-2.0 | no disponible | 69,53% precisión de acción; 179 px error Q |
| Otros adaptadores de la competición | LumineResearch/Lumine2 | LoRA | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- El adaptador está especializado exclusivamente en partidas 1v1 en la línea central de League of Legends; no es un modelo de propósito general.
- Los resultados reportados son con teacher forcing sobre un conjunto reservado, lo que puede sobreestimar el rendimiento en inferencia autónoma real.
- No se documentan sesgos conocidos, pero al entrenarse sobre trazas de juego pueden heredarse sesgos del modelo base y de los datos de la competición.
- Riesgo de alucinación de acciones no válidas en estados de juego no vistos durante el entrenamiento.
- No se especifican limitaciones de contexto ni de idioma.
- La licencia Apache-2.0 permite uso comercial, pero League of Legends es una marca de Riot Games y el modelo no está respaldado por Riot Games; conviene revisar las condiciones de uso de la marca en productos comerciales.
- No se documentan requisitos de hardware ni procesos de despliegue, lo que dificulta la puesta en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Avaterd/lumine2-1v1-runT-lora
- Modelo base LumineResearch/Lumine2: https://huggingface.co/LumineResearch/Lumine2
