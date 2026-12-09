# kimjihuin/kiosk-guide-qwen2.5-vl-3b-lora

## Resumen

kiosk-guide-qwen2.5-vl-3b-lora es un adaptador LoRA (entrenado con QLoRA) sobre el modelo vision-lenguaje Qwen2.5-VL-3B-Instruct, desarrollado por el autor kimjihuin como parte de un proyecto academico de vision por computador. El adaptador recibe una fotografia de la pantalla de un kiosco de autoservicio y el objetivo del usuario en lenguaje natural (por ejemplo, "quiero pedir un americano") y devuelve un JSON con las coordenadas del cuadro delimitador del boton que debe pulsar y una frase de guia sencilla.

El modelo base Qwen2.5-VL-3B-Instruct es un transformer vision-lenguaje de aproximadamente 3.000 millones de parametros con capacidades de grounding visual. Sobre el se aplico un ajuste fino de bajo rango (LoRA r=16, alpha=32, solo en el modelo de lenguaje) que entrena 29,9 millones de parametros, el 0,79 % del total. El entrenamiento se realizo con cuantizacion 4-bit NF4 en una GPU Colab T4.

La relevancia es acotada: se trata de un experimento de investigacion con 1.000 ejemplos, licencia "other" y un unico idioma soportado (coreano). No es un modelo de produccion, sino una prueba de concepto sobre grounding visual aplicado a interfaces de kiosco. El autor indica explicitamente que en sus demostraciones reales combino el adaptador con reglas OCR y un juez basado en Gemini, y que este adaptador sirve para evaluacion y comparacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (Qwen2.5-VL) con adaptador LoRA sobre el modelo de lenguaje |
| Parametros totales | ~3.000 millones (modelo base) + 29,9 millones del adaptador LoRA |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-VL-3B-Instruct) |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4 (QLoRA); el adaptador se distribuye en formato PEFT |
| Idiomas soportados | Coreano (ko) |
| Licencia | other |
| Formato de pesos | Adaptador PEFT/LoRA (safetensors) sobre el modelo base Qwen/Qwen2.5-VL-3B-Instruct |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-VL-3B-Instruct, un modelo vision-lenguaje que procesa imagenes y texto de forma conjunta y que en su version original soporta grounding visual (localizacion de elementos mediante coordenadas). El ajuste fino emplea QLoRA: cuantizacion 4-bit NF4 del modelo base, LoRA con r=16 y alpha=32 aplicado unicamente al modelo de lenguaje, con 29,9 millones de parametros entrenables (0,79 % del total). La configuracion de entrenamiento fue batch 1 con acumulacion de gradiente de 8, learning rate 2e-4 con scheduler coseno, en una GPU Colab T4 con precision fp16.

El dataset consta de 1.000 ejemplos: 894 para entrenamiento (510 sinteticos y 384 reales, de las tiendas 1 a 4) y 106 para validacion (tiendas 5 y 6, no vistas durante el entrenamiento). Durante el entrenamiento se excluyen del calculo de la perdida los turnos de pregunta e imagen, de modo que solo se aprende la respuesta JSON correcta. El formato de salida objetivo es `{"bbox_2d": [x1, y1, x2, y2], "guide": "frase de guia"}`.

## Capacidades

- Grounding visual: localiza el boton relevante en una captura de pantalla de kiosco y devuelve sus coordenadas en formato `bbox_2d`.
- Generacion de guia en lenguaje natural en coreano, orientada a instrucciones simples paso a paso.
- Salida estructurada en JSON con dos campos fijos (cuadro delimitador y frase de guia).
- Comprension de objetivos del usuario expresados en lenguaje natural (por ejemplo, "quiero pedir un americano").
- Capacidades heredadas del modelo base Qwen2.5-VL-3B-Instruct (vision general, OCR, comprension de imagenes), aunque el ajuste esta especializado en la tarea de kiosco.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso especifico en el adaptador.

## Casos de uso

- Asistencia a usuarios en kioscos de restauracion: dado un objetivo en coreano y una foto de la pantalla, el adaptador senala el boton a pulsar y ofrece una frase de guia, util para personas mayores o poco familiarizadas con interfaces tactiles.
- Prototipado academico de grounding visual: sirve como referencia para experimentos de localizacion de elementos de interfaz en imagenes, con metricas de IoU y centro documentadas.
- Evaluacion comparativa de adaptadores LoRA: al ser un adaptador pequeno (29,9 M parametros) sobre un modelo base publico, permite comparar estrategias de ajuste fino en tareas de vision-lenguaje.
- Generacion de datos de instruccion para interfaces: el formato JSON de salida puede reutilizarse como esquema para anotar capturas de pantalla con coordenadas y textos de ayuda.
- Base para sistemas de accesibilidad en terminales de autoservicio: combinado con reglas OCR y un juez externo, como describe el autor, puede integrarse en un pipeline de guia interactiva.
- Investigacion sobre robustez en dominios no vistos: el conjunto de validacion usa tiendas no vistas, lo que permite estudiar la generalizacion del grounding a interfaces nuevas.

## Benchmarks y rendimiento

Evaluacion sobre 106 casos de tiendas no vistas (tiendas 5 y 6):

| Metrica | Zero-shot | 1 epoca |
|---|---|---|
| IoU medio | 0,088 | 0,192 |
| IoU >= 0,5 | 7,5 % | 15,1 % |
| Acierto de centro | 21,7 % | 39,6 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene ~3.000 millones de parametros; en fp16 requiere aproximadamente 6-7 GB solo para los pesos, y en cuantizacion 4-bit alrededor de 2-3 GB, mas el overhead del procesador de vision y del adaptador.
- GPU recomendadas: el autor entreno en una Colab T4 (16 GB), por lo que la inferencia cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090; para mayor throughput, A100 o H100.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8-12 GB de VRAM segun cuantizacion.
- Opciones de despliegue: transformers con PEFT (como muestra la model card), vLLM con soporte de adaptadores LoRA, TGI; llama.cpp/Ollama solo si se dispone de una conversion GGUF del modelo base con el adaptador fusionado (no documentada).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kiosk-guide-qwen2.5-vl-3b-lora | ~3.000 M + 29,9 M LoRA | no disponible | Grounding visual en kioscos (coreano) | other | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-VL-3B-Instruct | ~3.000 M | no disponible | Vision-lenguaje general | no disponible en la informacion | Hugging Face (modelo base publico) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El autor reconoce que en tiendas desconocidas el modelo inventa nombres de botones inexistentes y lee mal texto coreano de tamano pequeno.
- Rendimiento limitado: IoU medio de 0,192 y solo 15,1 % de aciertos con IoU >= 0,5 tras una epoca; no es adecuado para uso autonomo en produccion.
- Entrenado con solo 1.000 ejemplos y una epoca; el sobreajuste y la escasa generalizacion son riesgos evidentes.
- Unico idioma soportado: coreano. No hay garantia de funcionamiento en castellano ni en otras lenguas.
- Licencia "other": es necesario consultar los terminos exactos antes de cualquier uso comercial; no se especifican en la informacion disponible.
- El adaptador esta pensado para evaluacion y comparacion; el propio autor indica que en sus demostraciones reales uso reglas OCR y un juez basado en Gemini junto al adaptador.
- Riesgo de alucinacion en las coordenadas y en el texto de guia, especialmente con interfaces no vistas.
- Sin descargas ni likes en el momento de la consulta; no hay evidencia de uso comunitario ni validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kimjihuin/kiosk-guide-qwen2.5-vl-3b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Codigo del proyecto: https://github.com/kimjihun-ssk0326/kiosk-guide-vlm
- Dataset (Google Drive): https://drive.google.com/drive/folders/1_GV2vUk9WZPWIaYxgO_ZmWYF05dwcADg
