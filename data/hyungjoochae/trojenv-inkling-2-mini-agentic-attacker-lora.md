# hyungjoochae/trojenv-inkling-2-mini-agentic-attacker-lora

## Resumen

`trojenv-inkling-2-mini-agentic-attacker-lora` es un adaptador LoRA (PEFT) publicado por el usuario hyungjoochae sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Se trata de un ajuste fino supervisado (SFT) entrenado con TRL y orientado, segun la nomenclatura del repositorio, a un comportamiento de "atacante agentico" (agentic attacker) dentro de un entorno de evaluacion denominado "trojenv". El repositorio no incluye model card sustantiva: la plantilla esta practicamente vacia y todos los campos relevantes aparecen como "[More Information Needed]".

El artefacto es un adaptador, no un modelo completo: requiere cargar el modelo base `thinkingmachines/Inkling-2-Mini` y aplicar los pesos LoRA encima. El repositorio tiene un tamano registrado de 0.0 GB, cero descargas y cero likes en el momento de la consulta, y fue creado y actualizado el 14 de diciembre de 2026. La etiqueta "halo" junto a "lora" y "sft" sugiere un pipeline de entrenamiento especifico del autor, pero no se documenta en el repositorio.

Su relevancia es acotada y de caracter experimental: resulta util como ejemplo de adaptador LoRA para investigacion en seguridad de agentes (red teaming, simulacion de adversarios), pero carece de documentacion, evaluacion publicada y licencia declarada, lo que impide recomendarlo para produccion. No se dispone de informacion sobre arquitectura, parametros ni contexto del modelo base en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador LoRA sobre `thinkingmachines/Inkling-2-Mini`; arquitectura del base no disponible) |
| Parametros totales | no disponible (el repositorio contiene solo pesos de adaptador; tamano de repo 0.0 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos del adaptador se distribuyen en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft 0.22.0, transformers, trl |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Pipeline | text-generation |
| Tipo de entrenamiento | SFT (supervised fine-tuning) con LoRA |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base `thinkingmachines/Inkling-2-Mini` en la documentacion proporcionada. El artefacto publicado es un adaptador LoRA de bajo rango entrenado mediante SFT con la libreria TRL, tal y como indican las etiquetas del repositorio (`lora`, `sft`, `trl`, `peft`). La etiqueta `halo` aparece en los metadatos, pero no se explica su significado ni su funcion en el pipeline de entrenamiento.

La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset, el rango del adaptador, el alpha, la tasa de aprendizaje ni el regimen de precision (fp16, bf16, fp32). Tampoco se indica si hubo etapas de RLHF o DPO posteriores al SFT. El unico dato de infraestructura verificable es la version de PEFT empleada (0.22.0). Cualquier afirmacion sobre innovaciones tecnicas (atencion lineal, decodificacion especulativa, mezcla de expertos) seria especulativa y no se incluye.

## Capacidades

- Generacion de texto conversacional: el pipeline declarado es `text-generation` y la tag `conversational` aparece en los metadatos del repositorio.
- Comportamiento de "atacante agentico": por el nombre del repositorio y la tag `sft`, el adaptador parece entrenado para simular un adversario dentro de un entorno de evaluacion ("trojenv"), aunque no se documenta el formato de interaccion ni las herramientas disponibles.
- Ajuste fino sobre el modelo base: al ser un adaptador LoRA, hereda las capacidades del modelo `thinkingmachines/Inkling-2-Mini`, que no estan documentadas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma verificable; el nombre sugiere orientacion agentica, pero no hay documentacion.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Red teaming de agentes: el adaptador puede emplearse como generador de trayectorias adversarias en entornos simulados ("trojenv") para evaluar la robustez de agentes desplegados frente a ataques de inyeccion de instrucciones o manipulacion de herramientas. Es adecuado por su orientacion declarada a comportamiento de atacante, aunque requiere validacion previa.
- Investigacion en seguridad de modelos: permite estudiar como un ajuste SFT de bajo rango modifica el comportamiento del modelo base en escenarios de conflicto, comparando respuestas del base frente al adaptador.
- Generacion de datos sinteticos de ataque: util para construir datasets de entrenamiento defensivo (clasificadores de prompt injection, filtros de contenido) a partir de interacciones generadas por el adaptador.
- Evaluacion de pipelines de moderacion: sirve para probar si los filtros de entrada y salida de un sistema detectan respuestas generadas por un modelo ajustado para actuar como adversario.
- Pruebas de regresion en despliegues con PEFT: como ejemplo practico de carga de un adaptador LoRA con `peft` 0.22.0 y `transformers`, util para validar el flujo de carga, fusion y servido de adaptadores en infraestructura propia.
- Docencia y formacion: ilustra el ciclo completo de un ajuste SFT con TRL sobre un modelo base, aunque la ausencia de hiperparametros limita su valor como referencia reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende enteramente del modelo base `thinkingmachines/Inkling-2-Mini`, cuyo tamano no se documenta. El adaptador en si ocupa un espacio despreciable (repo de 0.0 GB).
- GPU recomendadas: no disponible. La eleccion depende del tamano del modelo base y de la cuantizacion aplicada.
- Cabe en GPU de consumo: no disponible; no puede determinarse sin conocer los parametros del modelo base.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con `transformers` + `peft` (version 0.22.0 declarada) y puede servirse con frameworks compatibles con PEFT como vLLM (soporte de adaptadores LoRA) o TGI. llama.cpp y Ollama requeririan fusionar el adaptador en el modelo base y convertirlo a GGUF, paso no documentado por el autor.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada adaptadores comparables de la misma categoria (LoRA SFT orientados a comportamiento adversario sobre el mismo modelo base), ni se dispone de especificaciones del modelo base para compararlo con alternativas.

## Limitaciones y advertencias

- Documentacion ausente: la model card es una plantilla sin rellenar; no hay informacion sobre datos de entrenamiento, hiperparametros ni evaluacion.
- Licencia no declarada: no puede determinarse si el uso comercial esta permitido. El uso del adaptador queda ademas sujeto a la licencia del modelo base `thinkingmachines/Inkling-2-Mini`, que no se detalla.
- Riesgo de comportamiento adversario: el adaptador esta disenado, por su nombre, para actuar como "atacante"; su uso fuera de entornos controlados de evaluacion puede producir contenido danino o manipulador. Requiere sandboxing y supervision.
- Riesgo de alucinacion: no evaluado; se hereda el del modelo base, que no esta documentado.
- Sesgos conocidos: no documentados.
- Limitaciones de contexto e idioma: no disponibles.
- Reproducibilidad: sin datos de entrenamiento ni semillas, el adaptador no es reproducible.
- Madurez: cero descargas y cero likes en el momento de la consulta, creado en diciembre de 2026; sin senales de validacion por parte de la comunidad.
- Advertencia de seguridad: antes de cualquier uso, verificar el contenido del repositorio y los pesos, dado que un adaptador entrenado para comportamiento adversario puede incorporar patrones no deseados dificiles de auditar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hyungjoochae/trojenv-inkling-2-mini-agentic-attacker-lora
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Paper de referencia citado en la model card (Lacoste et al., 2019, impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental ML: https://mlco2.github.io/impact
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria TRL: https://github.com/huggingface/trl
