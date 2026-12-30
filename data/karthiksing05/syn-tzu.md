# karthiksing05/syn-tzu

## Resumen

Syn Tzu es un adaptador LoRA sobre el modelo base google/gemma-4-E4B-it, publicado por el usuario karthiksing05, que genera consejos para decisiones cotidianas en ingles con la voz de *El arte de la guerra*. El problema que aborda es el de la personalizacion estilistica mediante ajuste fino supervisado seguido de aprendizaje por refuerzo generativo (GRPO), un flujo que combina SFT, recompensas generadas por un modelo juez y transferencia entre dominios.

El checkpoint publicado corresponde a la segunda ronda de GRPO respecto al modelo base Gemma 4 E4B IT, e incluye en la carpeta checkpoints los adaptadores completos de cada etapa del entrenamiento. Es un proyecto de investigacion de tamano reducido (el repositorio ocupa aproximadamente 0,1 GB, coherente con pesos de adaptador PEFT), pensado para experimentacion sobre personalidad y refuerzo con modelos pequenos, no para despliegue en produccion.

La relevancia es metodologica: documenta un pipeline reproducible con cuatro fases (SFT, GRPO, transferencia supervisada y segunda ronda de GRPO) y publica el dataset, el protocolo de entrenamiento y una demo en Space. La arquitectura subyacente, la longitud de contexto y el resto de especificaciones no se detallan en la ficha del modelo y se dejan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador PEFT LoRA sobre google/gemma-4-E4B-it) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo se distribuye como adaptador LoRA mediante la libreria peft, con gemma4 y lora entre sus etiquetas, cargado sobre google/gemma-4-E4B-it. Cada adaptador en la carpeta checkpoints representa una actualizacion completa respecto al modelo base Gemma 4 E4B IT, de modo que no son incrementos acumulativos entre si. No se especifica la arquitectura interna del modelo base ni su numero de parametros en la informacion disponible.

El entrenamiento sigue una secuencia de cuatro etapas: un epoch supervisado seleccionado, una primera ronda de GRPO generativo, dos epochs de transferencia supervisada entre dominios y una segunda ronda de GRPO. En cada ronda de GRPO se muestrearon cuatro respuestas sin restricciones por pregunta sobre 192 preguntas y se utilizaron juicios de Gemma 4 31B como senal de recompensa; el estudiante aprendio unicamente las respuestas finales. Los datos provienen del dataset karthiksing05/art-of-war-persona. El autor advierte que el contenido de la raiz corresponde a la segunda ronda de GRPO y que la validacion final de los ajustes de entrega estaba en curso en el momento de publicar.

## Capacidades

- Generacion de texto en ingles con estilo deliberadamente aforistico, inspirado en *El arte de la guerra*.
- Generacion de consejos aplicados a decisiones cotidianas.
- Produccion de aforismos: el autor indica que el modelo puede inventar maximas o perder el punto de la pregunta.
- Personalizacion estilistica obtenida mediante SFT y GRPO con senal de recompensa de un modelo juez.
- Entrenamiento por refuerzo generativo con muestreo de multiples respuestas por consulta.
- Transferencia entre dominios mediante epochs supervisados intermedios.
- Capacidades de tool calling, vision, audio, agentes y razonamiento multi-paso: no disponibles.

## Casos de uso

- Experimentacion en investigacion de alineamiento: util como referencia reproducible de un pipeline SFT + GRPO con cuatro respuestas por pregunta y modelo juez, para comparar disenos de recompensa.
- Estudio de personalidad y estilo en modelos pequenos: permite analizar cuanto peso de un adaptador LoRA hace falta para imponer una voz concreta sobre un modelo base ya instruido.
- Generacion de contenido ludico y editorial: redaccion de maximas y microtextos de tono estrategico para juegos, newsletters o prototipos creativos.
- Educacion y divulgacion: ejemplos de como aplicar metaforas estrategicas a decisiones cotidianas, siempre con la advertencia de que el modelo no debe atribuirse a Sun Tzu.
- Banco de pruebas para evaluacion de sesgo y alucinacion: sus respuestas aforisticas permiten estudiar el riesgo de afirmaciones inventadas en estilos persuasivos.
- Cliente ligero con vLLM o llama.cpp en entornos de prueba: al ser un adaptador de 0,1 GB sobre Gemma 4 E4B IT, resulta viable para demos y pruebas de integracion en notebooks o Spaces.
- Replicacion academica: el protocolo, el dataset y la notebook de Colab permiten reproducir o modificar el flujo de entrenamiento sin reentrenar el modelo base completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser un adaptador PEFT, los requisitos vendran determinados por el modelo base google/gemma-4-E4B-it, cuyas especificaciones no se detallan en la ficha.
- Tamano del repositorio: aproximadamente 0,1 GB, compatible con el almacenamiento de un adaptador LoRA y no con pesos completos.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base y de la cuantizacion elegida.
- Opciones de despliegue: la libreria declarada es peft; no se documentan otros motores como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| karthiksing05/syn-tzu | Adaptador LoRA (GRPO + SFT) | google/gemma-4-E4B-it | en | no disponible | Hugging Face, Space y GitHub |
| karthiksing05/art-of-war-gemma-4-e4b-persona-sft | Adaptador LoRA (SFT) | google/gemma-4-E4B-it | no disponible | no disponible | Hugging Face |
| google/gemma-4-E4B-it | Modelo base | no disponible | no disponible | no disponible | Hugging Face |

No se han identificado otros modelos comparables en la informacion proporcionada; los datos de parametros, contexto y rendimiento de los tres no estan disponibles.

## Limitaciones y advertencias

- El autor advierte explicitamente de que el modelo puede inventar aforismos o perder el punto de la consulta.
- Sus salidas no deben atribuirse a Sun Tzu ni usarse para decisiones de alto riesgo.
- Solo soporta ingles (en); no hay informacion sobre otros idiomas.
- No se especifica licencia en la ficha, por lo que el uso comercial y la redistribucion quedan sin determinar.
- El checkpoint de la raiz corresponde a la segunda ronda de GRPO con fuerza de entrenamiento, y la validacion final de los ajustes de entrega estaba en curso.
- Al ser un adaptador PEFT, hereda los sesgos, la tasa de alucinacion y las limitaciones del modelo base, no documentadas en la informacion disponible.
- No hay benchmarks publicados que respalden su calidad frente a alternativas.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por la comunidad.
- Cada adaptador de la carpeta checkpoints es una actualizacion completa respecto a Gemma 4 E4B IT: cargar varios como incrementos acumulativos produciria un resultado incorrecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karthiksing05/syn-tzu
- Repositorio GitHub: https://github.com/karthiksing05/syn-tzu
- Demo en Space: https://huggingface.co/spaces/karthiksing05/syn-tzu
- Archivo de edicion desplegada: https://huggingface.co/spaces/karthiksing05/syn-tzu/blob/main/edition.json
- Dataset: https://huggingface.co/datasets/karthiksing05/art-of-war-persona
- Protocolo de entrenamiento: https://huggingface.co/datasets/karthiksing05/art-of-war-persona/blob/main/suite/README.md
- Adaptador supervisado original: https://huggingface.co/karthiksing05/art-of-war-gemma-4-e4b-persona-sft
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
