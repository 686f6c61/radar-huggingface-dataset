# kimjihuin/kiosk-guide-qwen2.5-vl-3b-lora

## Resumen

kiosk-guide-qwen2.5-vl-3b-lora es un adaptador LoRA (entrenado con QLoRA) sobre el modelo vision-lenguaje Qwen2.5-VL-3B-Instruct de Alibaba Qwen. Lo desarrolla kimjihuin (Kim Jihoon) como parte de un proyecto de fin de curso de visión por computador y visión artificial (referencia 2493015). El adaptador recibe una fotografía de la pantalla de un kiosco de autoservicio y el objetivo del usuario (por ejemplo, "quiero pedir un americano") y devuelve un JSON con las coordenadas del cuadro delimitador del botón que hay que pulsar y una frase de guía sencilla.

El modelo resuelve un problema muy concreto de grounding visual: localizar el elemento interactivo correcto en una interfaz de kiosco y explicar al usuario qué hacer. No es un modelo generalista, sino un ajuste fino orientado a una tarea y a un dominio (kioscos de restauración, en coreano). Su relevancia es la de un ejemplo práctico y reproducible de cómo un VLM pequeño de 3B parámetros, adaptado con LoRA de rango 16, puede abordar una tarea de interacción persona-máquina con muy pocos recursos (entrenado en una Colab T4).

El adaptador ocupa unos 0,1 GB y solo modifica la parte de lenguaje del modelo base (29,9 M de parámetros entrenables, el 0,79 % del total). El repositorio aloja el checkpoint de 2 épocas (checkpoint-224), aunque el autor publica también métricas de 1 época y de cero disparos para comparar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA) sobre transformer vision-lenguaje Qwen2.5-VL-3B-Instruct |
| Parametros totales | 3B (modelo base); adaptador LoRA de 29,9 M de parametros entrenables (0,79 %) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-VL-3B-Instruct, no especificada en la informacion) |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4; el adaptador se distribuye en safetensors (se aplica sobre el base en la precision que se elija) |
| Idiomas soportados | coreano (ko) |
| Licencia | other (heredada del modelo base; consultar terminos de Qwen2.5-VL) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-VL-3B-Instruct, un transformer vision-lenguaje que combina un codificador visual con un modelo de lenguaje. El ajuste se realiza con QLoRA: cuantizacion de 4 bits NF4 del modelo base, LoRA con rango 16 y alpha 32, aplicado únicamente a la parte de lenguaje (no al codificador visual). El entrenamiento usa lote 1 con acumulacion de gradiente de 8, tasa de aprendizaje 2e-4 con scheduler coseno, en una GPU Colab T4 en fp16.

El conjunto de datos consta de 1.000 ejemplos: 894 de entrenamiento (510 sintéticos y 384 reales, de las tiendas 1 a 4) y 106 de validación (tiendas 5 y 6, nunca vistas durante el entrenamiento). En la funcion de perdida se excluyen los tramos de pregunta e imagen y solo se aprende la respuesta JSON correcta, de modo que el modelo se especializa en producir la estructura `{"bbox_2d": [x1, y1, x2, y2], "guide": "..."}`.

## Capacidades

- Localizacion visual (visual grounding) de botones en capturas de pantalla de kioscos, devolviendo coordenadas de cuadro delimitador en formato `bbox_2d`.
- Generacion de una frase de guia en coreano sencillo para indicar al usuario el siguiente paso.
- Salida estructurada en JSON con dos campos: coordenadas y texto de guia.
- Comprension de la intencion del usuario expresada en lenguaje natural (por ejemplo, "quiero pedir un americano").
- Procesamiento de imagen y texto de forma conjunta (vision-lenguaje), heredado del modelo base.
- No se documentan capacidades de tool calling, agentes, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Asistencia en kioscos de autoservicio: el adaptador recibe la foto de la pantalla y el objetivo del cliente y devuelve el boton que debe pulsar y una instruccion clara, reduciendo la friccion de usuarios poco familiarizados con la interfaz.
- Accesibilidad para personas mayores o con dificultades de lectura: la frase de guia en coreano sencillo y la senalizacion del boton concreto facilitan la interaccion sin necesidad de interpretar toda la pantalla.
- Prototipado rapido de asistentes de interfaz: al ser un adaptador LoRA de 0,1 GB, se puede cargar junto al modelo base en entornos de desarrollo para experimentar con nuevas pantallas o flujos.
- Investigacion en grounding visual de interfaces: sirve como referencia reproducible (dataset, codigo y pesos publicados) para estudiar el ajuste fino de VLMs pequenos en tareas de localizacion de elementos de UI.
- Evaluacion comparativa de estrategias de guiado: el autor compara el adaptador con un juez externo (Gemini) y con reglas de OCR, por lo que el modelo puede usarse como componente en un pipeline hibrido de demostracion.
- Formacion y docencia: ejemplo completo de QLoRA sobre un VLM de 3B con metricas de IoU y acierto de centro, util para ensenar ajuste eficiente de parametros en vision-lenguaje.

## Benchmarks y rendimiento

Resultados sobre 106 casos de tiendas nunca vistas (tiendas 5 y 6), segun la model card:

| Metrica | Cero disparos | 1 epoca | 2 epocas (este repositorio) |
|---|---|---|---|
| IoU medio | 0,088 | 0,192 | 0,159 |
| IoU >= 0,5 | 7,5 % | 15,1 % | 10,4 % |
| Acierto de centro | 21,7 % | 39,6 % | 40,6 % |
| Parseo JSON correcto | 83,0 % | 81,1 % | 83,0 % |

Como referencia externa, el autor indica que Gemini (gemini-3.5-flash-lite), con una sola imagen, obtiene IoU medio 0,292 y acierto de centro 41,5 % en los mismos 106 casos. El propio autor atribuye el aproximadamente 17 % de fallos de parseo a un problema de calculo en fp16 en la T4, no al entrenamiento (pendiente de confirmar).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base es de 3B parametros; en fp16 ronda los 6-7 GB y en cuantizacion de 4 bits puede situarse en torno a 2-3 GB, mas el codificador visual y el adaptador (estimacion orientativa, no publicada en la informacion).
- GPU recomendadas: el entrenamiento se realizo en una Colab T4; para inferencia son suficientes GPUs consumer con 8 GB o mas (por ejemplo, RTX 3060/4060 en adelante), y para mayor throughput se recomiendan A100 o H100.
- Cabe en GPU consumer: si, en tarjetas con al menos 8 GB de VRAM en cuantizacion, segun el tamano del modelo base.
- Opciones de despliegue: transformers con peft (como muestra la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kiosk-guide-qwen2.5-vl-3b-lora | 3B (adaptador 29,9 M) | no disponible | Grounding de botones en kioscos (coreano) | other | Hugging Face (adaptador) |
| Qwen2.5-VL-3B-Instruct (base) | 3B | no disponible | Vision-lenguaje general | segun Qwen | Hugging Face |
| Gemini (gemini-3.5-flash-lite) | no disponible | no disponible | Vision-lenguaje general, usado como juez | propietaria | API de Google |

El adaptador mejora al modelo base en acierto de centro (40,6 % frente a 21,7 % en cero disparos) pero queda por debajo de Gemini en IoU medio (0,159 frente a 0,292) en la evaluacion del autor. No se dispone de comparaciones con otros adaptadores de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- En tiendas desconocidas el modelo puede inventar nombres de botones inexistentes o leer mal texto coreano pequeno.
- El IoU medio es bajo (0,159 en 2 epocas) y el acierto de IoU >= 0,5 es del 10,4 %, por lo que la localizacion precisa no es fiable para produccion.
- Aproximadamente el 17 % de las salidas no se pueden parsear como JSON; el autor lo atribuye a problemas de calculo en fp16 en la T4, sin confirmar.
- El adaptador esta especializado en kioscos de restauracion en coreano; no se ha evaluado en otros dominios ni idiomas.
- El autor indica que en la demostracion real combino reglas de OCR y un juez Gemini, y que este adaptador es para evaluacion y comparacion, no para uso directo en produccion.
- La licencia es "other" y hereda las condiciones del modelo base Qwen2.5-VL; es necesario revisar los terminos de Qwen para uso comercial.
- No se documentan sesgos especificos ni evaluaciones de robustez mas alla de las tiendas no vistas.

## Enlaces

- Hugging Face: https://huggingface.co/kimjihuin/kiosk-guide-qwen2.5-vl-3b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Codigo: https://github.com/kimjihun-ssk0326/kiosk-guide-vlm
- Dataset: https://drive.google.com/drive/folders/1_GV2vUk9WZPWIaYxgO_ZmWYF05dwcADg
