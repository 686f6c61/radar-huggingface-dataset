# ml-intern-internal/qwen3-capybara-sft-300steps

## Resumen

`ml-intern-internal/qwen3-capybara-sft-300steps` es un ajuste fino supervisado (SFT) de Qwen3-1.7B sobre el dataset Capybara, publicado como paquete de lanzamiento reproducible dentro del programa ML Intern de Hugging Face. No es un modelo base nuevo ni una versión oficial de Qwen: es un artefacto de demostración que documenta un pipeline de entrenamiento completo (script, configuracion, job y tracker) ejecutable con `hf jobs` sobre una única GPU a10g-small de 24 GB.

El entrenamiento consiste en un full-finetune de 300 pasos de optimizador con longitud de secuencia 2048, batch efectivo de 16 y learning rate 2e-5, sobre las 15.866 filas del split `train` de `trl-lib/Capybara`. La relevancia es practica: sirve como plantilla verificable para reproducir un SFT completo de principio a fin en menos de una hora y como referencia de como estructurar un job de entrenamiento en la infraestructura de Hugging Face.

Al estar pensado como paquete de lanzamiento, no incluye evaluacion publicada, no declara idiomas soportados y no se ha validado su calidad conversacional. Debe tratarse como un checkpoint experimental, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B) |
| Parametros totales | aproximadamente 1,7 mil millones (modelo base Qwen3-1.7B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 2048 tokens en entrenamiento; contexto nativo del base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (no se publican pesos cuantizados; el entrenamiento usa bf16) |
| Idiomas soportados | no disponible (no declarados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato estandar de los checkpoints de TRL; no se detalla en la model card) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B en bf16, un transformer decoder-only denso de aproximadamente 1,7 mil millones de parametros. El ajuste es un full-parameter SFT con `SFTTrainer` de TRL, calculando la perdida sobre la secuencia completa (sin enmascarar los tokens de prompt). La configuracion concreta: secuencia de 2048 tokens, batch de 4 por dispositivo con acumulacion de gradiente de 4 (batch efectivo 16), learning rate 2e-5 con `adamw_torch_fused`, gradient checkpointing y 300 pasos de optimizador con logging cada 10.

El dataset es `trl-lib/Capybara`, split `train`, con 15.866 filas en formato de columna `messages` (conversaciones multi-turno). No se documenta composicion del dataset, numero total de tokens procesados ni si hubo etapas posteriores de RLHF o DPO; por el diseno del paquete, se trata exclusivamente de SFT. La innovacion principal no es arquitectonica sino de reproducibilidad: el `train.py` es autocontenido e incluye un smoke run de 3 pasos para validar instalacion, datos, memoria y ruta de push antes del entrenamiento completo. El tracking se realiza con Trackio y el push va a un repositorio de salida externo (`GuillaumeSalouHF/ml-eval-full-finetune-oom-17b185-r0`).

## Capacidades

- Generacion de texto y respuesta conversacional multi-turno, heredadas del modelo base y reforzadas con el formato de `messages` de Capybara.
- Razonamiento y matematicas basicas: capacidades propias de Qwen3-1.7B, no evaluadas tras el SFT.
- Generacion de codigo: capacidad del base, sin datos de evaluacion posteriores al ajuste.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada para este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no confirmado; el entrenamiento con 300 pasos no esta orientado a agentes.
- Capacidades multilingues: no declaradas; dependen del modelo base, sin verificacion.
- Capacidades especiales (thinking mode, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Reproduccion de pipelines de SFT: el paquete incluye `train.py` autocontenido y comandos de `hf jobs`, lo que permite reproducir el entrenamiento completo en unos 40 minutos sobre una a10g-small y verificar la ruta de datos, memoria y push.
- Plantilla para ajustes finos en infraestructura Hugging Face: sirve como referencia de configuracion (bf16, gradient checkpointing, batch efectivo, learning rate) para equipos que quieran montar sus propios jobs de TRL.
- Experimentos de alineacion conversacional a pequena escala: el formato `messages` de Capybara permite estudiar el efecto de 300 pasos de SFT sobre el estilo de respuesta del base.
- Docencia y formacion: el smoke run de 3 pasos hace viable demostrar un ciclo completo de entrenamiento en minutos, con coste minimo.
- Base para comparativas de tecnicas de SFT: al ser un checkpoint reproducible, se puede usar como punto de partida para comparar contra LoRA, QLoRA u otras configuraciones sobre el mismo dataset.
- Validacion de infraestructura de tracking: la integracion con Trackio y el push a un repositorio de salida permiten probar flujos de monitorizacion y publicacion de artefactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5 GB en bf16 (1,7B parametros), alrededor de 2 GB en cuantizacion de 8 bits y alrededor de 1,2 GB en 4 bits, estimaciones teoricas no verificadas para este checkpoint.
- GPU recomendadas para entrenamiento: la configuracion documentada usa una unica a10g-small de 24 GB; para inferencia basta cualquier GPU consumer con 4 GB o mas.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares, incluso en cuantizaciones de 4 u 8 bits.
- Opciones de despliegue: vLLM, llama.cpp, Ollama y TGI son compatibles con el formato de pesos del base; no se ha verificado el despliegue especifico de este checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-capybara-sft-300steps | aproximadamente 1,7B | 2048 (entrenamiento) | SFT 300 pasos sobre Capybara | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-1.7B | aproximadamente 1,7B | no disponible en la informacion proporcionada | Preentrenamiento y alineacion oficial | Apache 2.0 | Hugging Face, ampliamente usado |
| Modelos SFT comunitarios sobre Qwen3-1.7B | aproximadamente 1,7B | variable | SFT con datasets conversacionales | habitualmente Apache 2.0 | Hugging Face, disponibilidad variable |

La comparativa es cualitativa: no hay benchmarks publicados para este checkpoint que permitan contrastar rendimiento con el base ni con alternativas.

## Limitaciones y advertencias

- No se han publicado evaluaciones: se desconoce si el SFT mejora o degrada las capacidades del base, incluido el riesgo de olvido catastrofico tras 300 pasos.
- Riesgo de alucinacion: no medido; el modelo base de 1,7B ya presenta una tasa elevada en tareas de conocimiento factual.
- Contexto limitado a 2048 tokens durante el entrenamiento; usos con secuencias mas largas pueden degradar la calidad aunque el base soporte ventanas mayores.
- Idiomas no declarados: no hay garantia de calidad fuera del ingles, idioma dominante de Capybara.
- Sesgos: no documentados; el dataset Capybara y el base pueden arrastrar sesgos de genero, culturales y de estilo.
- Licencia Apache 2.0 permite uso comercial, pero el checkpoint es experimental y no se ha validado para produccion.
- Dependencia de un repositorio de salida externo y de permisos de escritura del token para reproducir el push; sin ellos, el script falla en la fase de publicacion.
- Publicado con 0 descargas y 0 likes, sin mantenimiento ni soporte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ml-intern-internal/qwen3-capybara-sft-300steps
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/trl-lib/Capybara
- Script de entrenamiento: https://huggingface.co/ml-intern-internal/qwen3-capybara-sft-300steps/resolve/main/train.py
- Tracker de entrenamiento: https://huggingface.co/GuillaumeSalouHF/qwen3-capybara-sft-300steps-trackio
- Repositorio de salida: https://huggingface.co/GuillaumeSalouHF/ml-eval-full-finetune-oom-17b185-r0
- ML Intern en Hugging Face Chat: https://hf.co/chat?mode=ml-intern
