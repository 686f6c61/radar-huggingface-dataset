# AlephFunk/neon-ludo-01-bonsai-2.5-27b-lora

## Resumen

NEON-LUDO-01 es un conjunto de adaptadores LoRA de rango 8 publicados por el usuario AlephFunk sobre el modelo base Bonsai 2.5 27B, orientados al desarrollo de videojuegos de accion-RPG retro dentro del proyecto LudoJinn. El repositorio contiene únicamente los pesos del adaptador PEFT (54.394.880 parámetros, 0,9 GB), no el modelo completo, y se distribuye también en formato GGUF para su uso con el modelo base cuantizado en PTQ1_0 (ternario).

El problema que aborda es la especialización de un modelo generalista de 27B en ocho competencias concretas de desarrollo de videojuegos: diseño de personajes, recursos artísticos, arquitectura de motor, depuración, escritura de juego, diseño de juego y humanidades aplicadas, entre otras. Según la model card, el adaptador eleva la precisión del modelo base en un conjunto de evaluación cerrado de 9/27 (25,0 %) a 22/27 (79,2 %) en dev y de 18/54 (26,0 %) a 44/54 (81,5 %) en el conjunto sellado neon_confirm.

Es relevante ahora porque demuestra un flujo de entrenamiento LoRA por etapas ejecutado íntegramente en una GPU de consumo (RTX 5080 con 16 GB de VRAM bajo Windows WDDM) sobre un modelo de 27B cuantizado de forma ternaria, lo que reduce drásticamente los requisitos de hardware para especializar modelos grandes en dominios verticales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Bonsai 2.5 27B; adaptadores de rango 8 |
| Parametros totales | 54.394.880 (solo adaptadores LoRA) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Bonsai 2.5 27B, no especificada) |
| Tipos de cuantizacion | PTQ1_0 (ternaria) para el modelo base; adaptadores en formato PEFT y GGUF |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT) y GGUF |

## Arquitectura y entrenamiento

El adaptador emplea la técnica LoRA (Low-Rank Adaptation) con rango 8 sobre el modelo base Bonsai 2.5 27B, un transformer denso de 27.000 millones de parámetros cuantizado en formato PTQ1_0 ternario. El entrenamiento se realizó en dos etapas incrementales: la primera (stage1_original) con 24 pasos sobre 216 ejemplos originales del conjunto de entrenamiento de LudoJinn, y la segunda (stage2_orig_plus_inky_nb) con 30 pasos sobre 403 ejemplos que combinan el conjunto original, ejemplos verificados de profesores de nivel gratuito Inkling-2-Mini y cuadernos de laboratorio sintéticos.

Todo el proceso se ejecutó en una RTX 5080 con 16 GB de VRAM bajo Windows con el modelo de controladores WDDM, lo que constituye en sí mismo una innovación práctica: demuestra que es viable ajustar adaptadores sobre un modelo de 27B cuantizado de forma agresiva en hardware de consumo. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto especializada en desarrollo de videojuegos de accion-RPG retro.
- Diseño de personajes (character_design): descripción de atributos, arcos y mecánicas de personajes.
- Generación de recursos artísticos (art_assets): especificaciones y descripciones de assets visuales.
- Arquitectura de motor (engine_architecture): diseño de sistemas y componentes de motor de juego.
- Depuración (debugging): diagnóstico y resolución de errores en lógica de juego.
- Escritura de juego (game_writing): narrativa, diálogos y textos integrados en el juego.
- Diseño de juego y humanidades (game_design_humanities): mecánicas, equilibrio y contexto cultural.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Diseño de personajes para RPG retro: el adaptador genera fichas de personaje coherentes con las convenciones del género, incluyendo atributos, trasfondos y arcos narrativos, gracias al ajuste específico sobre ejemplos de character_design.
- Generación de especificaciones de recursos artísticos: permite describir con precisión assets (sprites, tilesets, animaciones) para que un equipo de arte o un generador de imágenes los produzca, apoyándose en el entrenamiento sobre art_assets.
- Arquitectura de motor de juego: el modelo propone estructuras de sistemas (gestión de entidades, bucles de juego, guardado) adecuadas a proyectos de acción-RPG retro, gracias a los ejemplos de engine_architecture.
- Depuración asistida de lógica de juego: dado un fragmento de código o una descripción de comportamiento erróneo, el adaptador sugiere causas y correcciones, apoyándose en el conjunto de debugging.
- Escritura narrativa integrada: generación de diálogos, descripciones de escenas y textos de misión coherentes con el tono del juego, gracias al ajuste sobre game_writing.
- Diseño de mecánicas y equilibrio: el adaptador puede proponer sistemas de progresión, curvas de dificultad y economías internas, apoyándose en game_design_humanities.
- Prototipado rápido en hardware de consumo: al ejecutarse sobre el modelo base cuantizado en PTQ1_0, es viable desplegarlo en una estación de trabajo con una sola GPU de 16 GB para iterar sobre diseño de juego sin infraestructura en la nube.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card y se refieren a conjuntos de evaluación internos del proyecto LudoJinn, no a benchmarks estándar (MMLU, HumanEval, GSM8K).

| Etapa | Conjunto | Antes | Despues | Metrica |
|---|---|---|---|---|
| stage1_original | dev | 9/27 (0,2500) | 22/27 (0,7917) | precision |
| stage1_original | neon_confirm (sellado) | 18/54 (0,2604) | 44/54 (0,815) | precision, macro 0,7917, p=0,03125 |
| stage2_orig_plus_inky_nb | neon_dev (prospectivo) | no disponible | 46/54 (0,852) | precision, macro 0,8333, +54,2 pts, p=0,03125 |

En stage1 se reporta un 100 % de acierto en character_design, art_assets, engine_architecture, debugging, game_writing y game_design_humanities, y 6/6 en el conjunto externo SweepWeave VALID. No se han publicado resultados en benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base de 27B en cuantización ternaria PTQ1_0 está diseñado para caber en 16 GB de VRAM, según el hardware de entrenamiento reportado (RTX 5080, 16 GB).
- GPU recomendadas: RTX 5080 (16 GB) es el hardware validado por el autor; se desconoce el comportamiento en A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, al menos en RTX 5080 con 16 GB, según la model card.
- Opciones de despliegue: PEFT (librería declarada), GGUF (formato incluido en el repositorio); no se especifican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se trata de un adaptador LoRA vertical para un modelo base concreto (Bonsai 2.5 27B), por lo que la comparación natural sería con el modelo base sin adaptar (cuyos resultados antes del ajuste se recogen en la tabla de benchmarks) o con otros adaptadores del mismo proyecto LudoJinn, datos no disponibles.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NEON-LUDO-01 (este) | 54,4 M (adaptador) | no disponible | no disponible | Hugging Face |
| Bonsai 2.5 27B (base) | 27 000 M | no disponible | no disponible | no disponible en la informacion |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio contiene solo los adaptadores LoRA; es imprescindible descargar el modelo base Bonsai 2.5 27B en la cuantización PTQ1_0 para poder usarlo.
- No se especifica la licencia, lo que impide determinar si el uso comercial está permitido; debe consultarse al autor antes de cualquier despliegue en producción.
- El entrenamiento se realizó con un número muy reducido de pasos (24 y 30) y ejemplos (216 y 403), lo que aumenta el riesgo de sobreajuste a los conjuntos de evaluación internos y de escasa generalización fuera del dominio LudoJinn.
- Los benchmarks reportados son internos del proyecto y no han sido validados de forma independiente; los valores de p=0,03125 sugieren tamaños de muestra pequeños.
- No se dispone de información sobre sesgos, idiomas soportados ni comportamiento multilingüe.
- Riesgo de alucinación inherente a los modelos de lenguaje, potencialmente acentuado por la cuantización ternaria del modelo base y por el ajuste sobre un dominio estrecho.
- No hay datos sobre latencia, throughput ni estabilidad en producción.
- El modelo está especializado en desarrollo de videojuegos retro; su rendimiento en tareas generales puede degradarse respecto al modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AlephFunk/neon-ludo-01-bonsai-2.5-27b-lora
- Modelo base Bonsai 2.5 27B: no disponible en la información proporcionada
- Paper o blog del proyecto LudoJinn: no disponible
- Repositorio de código: no disponible
- Demos: no disponible
