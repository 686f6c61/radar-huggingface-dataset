# Manas206/anlp-assignment2-part1-v3-partial

## Resumen

`Manas206/anlp-assignment2-part1-v3-partial` es un modelo de traduccion automatica de tipo decoder-only desarrollado por el usuario Manas206 en el contexto de una asignatura de procesamiento de lenguaje natural (la nomenclatura "anlp-assignment2" lo indica). No parte de un transformer preentrenado: se trata de un modelo de arquitectura propia, entrenado desde cero en PyTorch, con un tokenizador BPE a nivel de byte compartido de 16.000 tokens. Su tarea es la traduccion bidireccional entre vietnamita o japones y el ingles, con prompts del tipo `<bos> <vi-or-ja> SOURCE <en>`.

El modelo incorpora componentes de mezcla de expertos (mixture-of-experts), segun las etiquetas del repositorio, y tiene una capacidad de contexto de solo 384 tokens. El entrenamiento registrado alcanza 6.300 actualizaciones y 36.302.363 tokens no de relleno, sobre el split oficial del dataset `belumind/en-vi-ja-curated-500k-triplets`.

Es relevante unicamente como artefacto academico o de experimentacion: se trata de una ejecucion parcial ("partial run"), explicitamente no equiparada en presupuesto de entrenamiento a las variantes completas del mismo trabajo, con 6 descargas y sin licencia declarada. No es un modelo apto para produccion ni para uso comercial sin aclarar antes la licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de implementacion propia (PyTorch), con mezcla de expertos (MoE) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 384 tokens |
| Tipos de cuantizacion | no disponible (pesos en PyTorch nativo) |
| Idiomas soportados | vietnamita e ingles; japones e ingles (traduccion bidireccional segun el prompt) |
| Licencia | no disponible |
| Formato de pesos | pesos PyTorch (repositorio de 0,1 GB, cargables con `load_model`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only escrito a mano en PyTorch, sin inicializacion desde un transformer preentrenado. Usa un tokenizador BPE a nivel de byte compartido de 16.000 tokens y una ventana de contexto de 384 tokens. La generacion se realiza llamando a `model.forward(input_ids, attention_mask)`, que devuelve logits con forma `[batch, time, 16000]`. El prompt de traduccion sigue el formato `<bos> <vi-or-ja> SOURCE <en>`, es decir, se indica el idioma de origen y se fuerza el destino al ingles.

El entrenamiento cubre 6.300 actualizaciones y 36.302.363 tokens no de relleno, sobre el split oficial del dataset `belumind/en-vi-ja-curated-500k-triplets`. El autor advierte que esta es una ejecucion parcial y que no esta equiparada en presupuesto de entrenamiento a las variantes completas. No se documentan detalles sobre el numero de capas, dimension del modelo, numero de expertos, funcion de enrutamiento, uso de RLHF/DPO ni composicion exacta del dataset mas alla de la referencia al corpus. La model card menciona que la procedencia del checkpoint y los ajustes de evaluacion se proporcionan como JSON, pero no se incluyen sus valores en la informacion disponible.

## Capacidades

- Traduccion de vietnamita a ingles y de japones a ingles, condicionada por el token de idioma de origen en el prompt.
- Traduccion inversa (ingles a vietnamita o japones) segun el formato de prompt descrito, aunque la model card solo explicita el formato con destino `<en>`.
- Generacion autoregresiva de texto con logits sobre un vocabulario de 16.000 tokens.
- Soporte de mascara de atencion (`attention_mask`) para lotes con relleno.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada a los pares vietnamita-ingles y japones-ingles.

## Casos de uso

- Experimentacion academica en traduccion automatica: sirve como linea base reproducible para comparar arquitecturas decoder-only entrenadas desde cero frente a modelos preentrenados en tareas de traduccion vi-en y ja-en.
- Prototipado de pipelines de traduccion de frases cortas: con contexto de 384 tokens, encaja en la traduccion de titulares, subtitulos de una linea o mensajes breves.
- Estudio de mezcla de expertos en modelos pequenos: permite analizar el comportamiento de componentes MoE en un modelo de bajo coste computacional y presupuesto de entrenamiento reducido.
- Generacion de datos sinteticos de traduccion para aumento de corpus: util para producir pares adicionales que luego se filtran manualmente en un corpus mayor.
- Docencia y demostraciones: el repositorio es pequeno (0,1 GB) y se carga con una funcion `load_model`, lo que facilita su uso en practicas y cuadernos de clase.
- Investigacion sobre tokenizacion BPE a nivel de byte: el vocabulario compartido de 16.000 tokens permite estudiar el efecto del tokenizador en lenguas con escrituras no latinas como el vietnamita y el japones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision al no conocerse el numero de parametros; el repositorio ocupa 0,1 GB, lo que sugiere un modelo pequeno que probablemente cabe en cualquier GPU consumer con 4-8 GB de VRAM en precision completa.
- GPU recomendadas: cualquier GPU con soporte CUDA para PyTorch 2.7.0; una RTX 3060 o superior es mas que suficiente para un modelo de este tamano.
- Cabe en GPU consumer: si, con alta probabilidad, dado el tamano del repositorio.
- Opciones de despliegue: carga directa en PyTorch mediante `load_model`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al ser una arquitectura propia es poco probable que estos motores lo soporten sin adaptaciones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Manas206/anlp-assignment2-part1-v3-partial | no disponible | 384 | no disponible | Hugging Face (6 descargas) |
| Helsinki-NLP/opus-mt-vi-en | no disponible | 512 aprox. | CC-BY-4.0 | Hugging Face, ampliamente usado |
| Helsinki-NLP/opus-mt-ja-en | no disponible | 512 aprox. | CC-BY-4.0 | Hugging Face, ampliamente usado |

La comparacion con los modelos OPUS-MT es la mas directa por tarea (traduccion vi-en y ja-en), pero no se dispone de datos de rendimiento del modelo evaluado para establecer una comparacion cuantitativa. Cualquier afirmacion sobre calidad relativa seria especulativa.

## Limitaciones y advertencias

- Ejecucion parcial: el autor indica explicitamente que no esta equiparada en presupuesto de entrenamiento a las variantes completas, por lo que su calidad es inferior a la de esas variantes.
- Contexto muy reducido (384 tokens), insuficiente para documentos, parrafos largos o conversaciones multi-turno.
- Entrenado desde cero sin preentrenamiento, lo que limita severamente su conocimiento del mundo y su fluidez frente a modelos preentrenados.
- Licencia no declarada: no se puede asumir uso comercial permitido; es necesario contactar con el autor antes de cualquier despliegue.
- Riesgo elevado de alucinacion y de traducciones incorrectas, especialmente fuera de los dominios del corpus de entrenamiento.
- Solo cubre los pares vietnamita-ingles y japones-ingles; no se documenta soporte para otras lenguas.
- Sin datos publicados de evaluacion (BLEU, chrF u otras metricas), por lo que no es posible verificar su calidad de forma objetiva.
- Dependencias fijadas a versiones concretas (torch 2.7.0, tokenizers 0.23.1), lo que puede complicar la integracion en entornos con otras versiones.
- No apto para produccion sin una evaluacion previa exhaustiva y sin aclarar la licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Manas206/anlp-assignment2-part1-v3-partial
- Dataset de entrenamiento: https://huggingface.co/datasets/belumind/en-vi-ja-curated-500k-triplets
