# kiel2/kiel-3-Omni

## Resumen

kiel-3-Omni es un modelo multimodal conversacional desarrollado por KielTech, construido sobre Kiel-2.1-Omni (kiel2/Kiel-2.1-Omni). Integra en un unico backbone capacidades de voz, comprension de imagenes, generacion nativa de imagenes y razonamiento en cadena de pensamiento (CoT), mediante un pipeline de entrenamiento modular en cinco fases que combina adaptadores LoRA fusionados sin perdida de rendimiento.

El modelo amplia el vocabulario nativo con 2048 tokens de codec de audio EnCodec (rango 102400-104448) integrados en los pesos base, y emplea encoders visuales SigLIP/ViT para percepcion de imagenes. La generacion de imagen se realiza de forma autorregresiva mediante codebooks VQ discretos con Classifier-Free Guidance (CFG).

El repositorio ocupa 16,8 GB y se publica bajo licencia MIT. El pipeline declarado es text-generation, aunque las etiquetas y la model card describen un modelo multimodal completo. El recuento de parametros no esta verificado y no se debe inferir el tamano a partir de el.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal causal (base Janus/MultiModalityCausalLM) con adaptadores LoRA fusionados |
| Parametros totales | no disponible (recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card usa float16) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

kiel-3-Omni se construye sobre Kiel-2.1-Omni y utiliza la clase `MultiModalityCausalLM` del ecosistema Janus, con un procesador `VLChatProcessor`. El entrenamiento se organiza en cinco fases documentadas en la model card: (1) adaptacion de voz y expansion de tokens con +2048 tokens EnCodec; (2) SFT de texto sobre `ultrachat_200k` para alineacion conversacional; (3) comprension visual mediante encoders SigLIP/ViT; (4) generacion nativa de imagenes con codebooks VQ discretos y CFG; y (5) CoT profundo y enrutamiento multimodal unificado.

Los adaptadores se entrenaron con QLoRA/PEFT por modalidad y se fusionaron sin perdida en los pesos principales, lo que permite inferencia sin sobrecoste de adaptadores. La model card no detalla el numero total de tokens de entrenamiento, la composicion completa del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se especifica la longitud de contexto ni el numero de parametros.

## Capacidades

- Generacion de texto conversacional multi-turno con alineacion de instrucciones (SFT sobre ultrachat_200k).
- Razonamiento en cadena de pensamiento (deep CoT) con espacio de razonamiento interno.
- Comprension de imagenes (VQA): analisis de graficos, parseo de documentos y respuesta a preguntas visuales.
- Generacion nativa de imagenes texto-a-imagen mediante muestreo autorregresivo de tokens visuales con CFG.
- Procesamiento de voz mediante tokens de audio EnCodec integrados en el vocabulario nativo.
- Enrutamiento multimodal unificado entre texto, voz, vision y generacion de imagen.
- Identidad de asistente alineada como asistente de KielTech.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional multimodal: el modelo puede mantener dialogos multi-turno combinando entrada de texto, voz e imagen en una misma sesion, gracias al enrutamiento unificado entre modalidades.
- Analisis de documentos y graficos: se puede alimentar una imagen de un grafico o documento y obtener respuestas en lenguaje natural sobre su contenido mediante el encoder visual SigLIP/ViT.
- Generacion de activos visuales: la generacion nativa texto-a-imagen con CFG permite sintetizar imagenes directamente desde el backbone, sin depender de un modelo de difusion externo.
- Prototipado de interfaces de voz: los tokens EnCodec integrados permiten construir pipelines de voz-a-texto dentro del mismo modelo, util para asistentes por voz experimentales.
- Razonamiento asistido con CoT: el modo de razonamiento interno es adecuado para tareas que requieren descomposicion de problemas, como analisis de datos o explicaciones paso a paso.
- Investigacion en modelos multimodales unificados: al ser MIT y estar basado en la arquitectura Janus, sirve como base para experimentacion academica en fusion de modalidades y adaptadores LoRA.
- Fine-tuning especifico de dominio: la licencia MIT y la estructura de adaptadores permiten reentrenar modulos concretos (voz, vision) sin tocar el backbone completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma precisa; el repositorio ocupa 16,8 GB y la model card carga el modelo en float16 sobre CUDA, lo que sugiere un requisito de VRAM en el orden de decenas de GB, pero el dato exacto no esta confirmado.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el tamano del repositorio (16,8 GB) indica que no cabe en GPU de consumo de gama media en float16.
- Opciones de despliegue: la model card muestra carga directa con `MultiModalityCausalLM.from_pretrained` y `VLChatProcessor` (ecosistema Janus) en CUDA con float16. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas (parametros, contexto) que permitan una comparativa rigurosa con modelos de la misma categoria. La informacion disponible no incluye modelos comparables con datos verificables.

## Limitaciones y advertencias

- El recuento de parametros no esta verificado y no debe inferirse el tamano del modelo a partir de el.
- El modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- La longitud de contexto no esta especificada, lo que impide planificar usos con ventanas largas.
- No hay benchmarks publicados, por lo que el rendimiento real frente a modelos establecidos es desconocido.
- La model card incluye parches de compatibilidad manuales (monkey-patch de PEFT/torchao y atributos de `MultiModalityCausalLM`), lo que indica posibles fricciones de integracion con versiones recientes de dependencias.
- El modelo tiene 25 descargas y 0 likes; es un proyecto de investigacion con poca validacion externa.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible; al estar entrenado con SFT sobre ultrachat_200k, cabe esperar los sesgos propios de ese dataset.
- Licencia MIT: permite uso comercial, pero no hay garantias de calidad ni soporte asociadas.
- La generacion de imagenes y el procesamiento de voz son capacidades declaradas por el autor sin verificacion independiente publicada.

## Enlaces

- Hugging Face: https://huggingface.co/kiel2/kiel-3-Omni
- Modelo base: https://huggingface.co/kiel2/Kiel-2.1-Omni
- Repositorio Janus (dependencia de arquitectura): no disponible en la informacion proporcionada
- Paper, blog o demo: no disponible en la informacion proporcionada
