# elgohary47/pause-or-say-it-m2-lora

## Resumen

Pause-or-Say-It M2 Convention LoRA es un adaptador LoRA de rango 16 y alpha 32 entrenado sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct, desarrollado por el usuario elgohary47. Su tarea es convertir transcripciones de expresiones matematicas habladas en LaTeX valido, respetando marcadores explicitos de pausa (etiquetas pause) y palabras de agrupacion para determinar el alcance de fracciones, potencias, raices y funciones.

El adaptador se ha entrenado sobre un conjunto de 14.206 filas durante 2 epocas con decodificacion greedy, combinando datos leak-free de explicit_scope_v2 (sintetizados mediante Kokoro TTS y transcritos con Whisper-large-v3) con un mix natural de Speech2LaTeX (S2L). Es relevante porque aborda un problema concreto de la conversion voz-a-formula: la ambiguedad en la delimitacion del ambito de los operadores matematicos cuando la entrada es habla transcrita.

El modelo se distribuye como pesos PEFT en formato safetensors y requiere cargarse sobre el modelo base Qwen2.5-1.5B-Instruct. No se dispone de informacion sobre licencia, idiomas soportados ni pipeline declarado en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-1.5B-Instruct |
| Parametros totales | No disponible (adaptador LoRA r=16, alpha=32 sobre base de 1.5B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el ejemplo usa torch.float16 para el modelo base) |
| Idiomas soportados | No disponible (los ejemplos de uso estan en ingles) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.5B parametros. El LoRA tiene rango 16 y alpha 32. El entrenamiento se realizo durante 2 epocas sobre 14.206 filas con decodificacion greedy, combinando un conjunto leak-free denominado explicit_scope_v2 (generado con Kokoro TTS y transcrito con Whisper-large-v3) y un mix natural de Speech2LaTeX (S2L).

La innovacion principal es el tratamiento explicito del ambito (scope) de los operadores matematicos: el prompt de sistema indica al modelo que respete marcadores de pausa (etiquetas pause) y palabras de agrupacion para decidir si una fraccion, potencia, raiz o funcion abarca uno o varios terminos. El flujo de uso completo encadena Whisper-large-v3 para ASR y el adaptador para la conversion a LaTeX. No se especifican datos sobre RLHF, DPO ni composicion detallada del dataset.

## Capacidades

- Conversion de transcripciones de texto hablado a expresiones LaTeX validas.
- Interpretacion de marcadores explicitos de pausa (etiquetas pause) para delimitar el ambito de operadores.
- Manejo de palabras de agrupacion para determinar el alcance de fracciones, potencias, raices y funciones.
- Generacion determinista mediante decodificacion greedy (do_sample=False) con hasta 96 tokens nuevos.
- Integracion en pipeline de voz a LaTeX junto a Whisper-large-v3 para transcripcion automatica.
- Salida restringida a la expresion LaTeX, segun el prompt de sistema del ejemplo.
- No se documentan capacidades de tool calling, agentes, vision, audio nativo ni modo de razonamiento extendido.

## Casos de uso

- Dictado de formulas matematicas en entornos academicos: un estudiante o investigador dicta una expresion en voz alta, Whisper la transcribe y el adaptador la convierte en LaTeX listo para pegar en un documento, respetando pausas para el ambito de fracciones y raices.
- Accesibilidad para personas con dificultades motoras: permite introducir formulas matematicas por voz en editores LaTeX o sistemas de documentacion cientifica sin teclado.
- Generacion de apuntes y notas de clase: transcripcion de clases de matematicas donde el profesor dicta expresiones, con conversion automatica a LaTeX para material de estudio.
- Preprocesado en pipelines de publicacion cientifica: conversion de grabaciones de derivaciones o demostraciones orales a LaTeX para revision posterior en un editor.
- Asistente de resolucion de problemas matematicos por voz: integrado en una aplicacion que recibe una formula hablada y la entrega a un motor simbolico o a un sistema de calculo.
- Evaluacion de sistemas Speech2LaTeX: el adaptador sirve como componente de referencia para medir Symbolic Exact Match y TeXBLEU en tareas de conversion voz-a-formula.
- Prototipado de interfaces conversacionales para educacion matematica: permite construir demos de dictado de formulas con un modelo de 1.5B parametros y un adaptador ligero.

## Benchmarks y rendimiento

| Conjunto | Tamano (n) | Symbolic Exact Match | CER | TeXBLEU |
|---|---|---|---|---|
| s2l_eval | 31 | 0.645 | 0.125 | 0.947 |
| dev | 19 | 0.842 | 0.029 | 0.988 |
| conv_eval | 151 | 0.583 | 0.353 | 0.909 |

En conv_eval, el adaptador mejora en +30.5 puntos porcentuales respecto a M0, con prueba de McNemar p = 3.80 x 10^-11. No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.5B en float16 ocupa aproximadamente 3 GB de pesos, mas el adaptador LoRA (r=16, alpha=32), lo que situa el consumo en torno a 3-4 GB de VRAM para el modelo y unos pocos cientos de MB adicionales para el pipeline de Whisper-large-v3 si se usa el flujo completo.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para el modelo base; el ejemplo de la model card usa device_map="auto" y torch.float16.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090 (24 GB). El flujo completo con Whisper-large-v3 en float16 requiere mas memoria, en torno a 3 GB adicionales.
- Opciones de despliegue: transformers con peft y accelerate (segun el ejemplo de la model card); no se documentan configuraciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El adaptador se compara internamente con la variante M0 del mismo proyecto, con una mejora de +30.5 puntos porcentuales en Symbolic Exact Match sobre conv_eval, pero no se ofrecen datos de otros modelos externos.

## Limitaciones y advertencias

- La licencia no esta declarada en la informacion disponible, por lo que no se puede confirmar el uso comercial.
- Los idiomas soportados no estan documentados; los ejemplos de la model card estan en ingles.
- El tamano del conjunto de evaluacion es reducido (n=31, n=19 y n=151), lo que limita la generalizacion de los resultados.
- El rendimiento en conv_eval (Symbolic Exact Match 0.583, CER 0.353) indica una tasa de error notable en conversaciones o entradas menos controladas.
- El modelo depende de Whisper-large-v3 para el flujo de audio a LaTeX, lo que anade errores de transcripcion al pipeline.
- No se documentan sesgos conocidos ni comportamiento fuera del dominio de expresiones matematicas habladas.
- El adaptador esta pensado para devolver solo la expresion LaTeX; su uso fuera de ese prompt de sistema puede degradar el resultado.
- No se dispone de informacion sobre cuantizacion del adaptador ni sobre despliegue en motores de inferencia de alto rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/elgohary47/pause-or-say-it-m2-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Whisper-large-v3 (usado en el pipeline de ejemplo): https://huggingface.co/openai/whisper-large-v3
