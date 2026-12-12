# mrwine/maya2-native-fast

## Resumen

maya2-native-fast es una conversión optimizada para inferencia en CPU del modelo de síntesis de voz maya-research/maya2-native, publicada por el usuario mrwine. No se trata de un fine-tune: los pesos proceden del checkpoint original y se han convertido a grafos ONNX, con el backbone cuantizado a int8 y el muestreador de profundidad en fp16, eliminando por completo la dependencia de PyTorch. El objetivo es ejecutar TTS neuronal de calidad en hardware sin GPU, incluyendo portátiles de gama baja.

El modelo cubre dos idiomas, marathi (mr) e hindi (hi), y emplea una arquitectura en cascada compuesta por un backbone transformer Qwen3 de 28 capas, un muestreador de profundidad de 15 niveles con decodificación Gumbel top-k dentro del grafo y un decodificador Mimi que produce audio mono a 24 kHz. El repositorio ocupa 4,3 GB e incluye dos conjuntos de assets: v1, más rápido, con unos 4,5 GB de pico de RAM, y v2-lowram, que reduce el pico a unos 3,8 GB a costa de aproximadamente 2,5 veces más latencia.

Su relevancia radica en que demuestra un pipeline TTS completamente libre de torch, con runtime en numpy y onnxruntime, reproducible mediante scripts de exportación y validado con métricas de CER, similitud de hablante y comparación componente a componente frente al modelo PyTorch original. La licencia Apache 2.0 facilita su integración comercial, aunque las cifras de rendimiento publicadas presentan caveats importantes que se detallan más abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cascada TTS: backbone transformer Qwen3 (28 capas) + muestreador de profundidad (15 niveles, Gumbel top-k) + decodificador Mimi |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Backbone int8 (MatMulNBits, bloque 32); profundidad fp16 en v1 e int8 (bloque 32, computo fp32, grupo 8 en fp16) en v2-lowram; decodificador Mimi fp32; embeddings bf16 |
| Idiomas soportados | Marathi (mr), hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafos con ficheros .data asociados), tablas de embeddings en bf16 (.bin), tokenizer.json, voices.json, controls.json, manifest.json con sha256 |

## Arquitectura y entrenamiento

El modelo es una conversión del checkpoint maya-research/maya2-native, no un entrenamiento nuevo; el autor indica explícitamente que no se usaron datos de entrenamiento. La arquitectura subyacente es una cascada de TTS neuronal: un backbone transformer de tipo Qwen3 con 28 capas que procesa el texto y el contexto acústico, un muestreador de profundidad con 15 niveles que genera los tokens acústicos mediante Gumbel top-k sampling implementado dentro del grafo ONNX, y un decodificador Mimi que convierte esos tokens en audio a 24 kHz. El runtime (src/maya_fast) usa únicamente numpy, onnxruntime y tokenizers, sin torch.

La innovación principal es la ingeniería de exportación y cuantización: los scripts en tools/maya_export permiten reconstruir los assets desde el checkpoint original, y tools/make_asset_variant.py genera variantes sustituyendo un solo grafo y reescribiendo el manifest. El manifest.json incluye los sha256 de cada fichero y las formas del runtime, y el motor rechaza cualquier discrepancia. La validación componente a componente reporta errores numéricos muy bajos: profundidad fp32 frente a PyTorch con error relativo 1,6e-6, decodificador Mimi con diferencia absoluta máxima 1,5e-6 y port del prompt con 0 discrepancias de tokens en 500 prompts. No se documenta la composición del dataset de entrenamiento original ni si hubo RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) en marathi e hindi a partir de texto, con salida float32 mono a 24 kHz.
- Selección de voz por nombre desde voices.json (voz por defecto: Charvi), insensible a mayúsculas.
- Control de semilla para reproducibilidad: misma semilla e hilos producen el mismo audio.
- Control de idioma mediante etiqueta (--lang mr|hi).
- Controles a nivel de frase definidos en controls.json.
- Ajuste del número de hilos de onnxruntime para equilibrar latencia y consumo.
- Dos perfiles de assets: v1 (más rápido, más RAM) y v2-lowram (menos RAM, más lento).
- No soporta tool calling, function calling, agentes ni razonamiento multi-step: es un modelo exclusivamente de TTS.
- No dispone de modo thinking, visión ni audio de entrada.

## Casos de uso

- Locución de contenidos en marathi para medios digitales: el modelo genera audio a 24 kHz con voces con nombre, adecuado para narrar artículos o boletines sin depender de servicios en la nube.
- Accesibilidad en aplicaciones para hablantes de marathi e hindi: integración en lectores de pantalla o interfaces que conviertan texto a voz en entornos sin GPU, aprovechando el runtime sin torch.
- Generación por lotes de avisos y notificaciones: la API de Python (MayaFast.synthesize) permite procesar listas de frases con semilla fija para obtener resultados deterministas y auditables.
- Prototipado de asistentes de voz en hindi: aunque la calidad en hindi no está verificada, el soporte mecánico permite experimentar con la etiqueta --lang hi antes de invertir en un modelo específico.
- Investigación en TTS eficiente: el repositorio incluye scripts de exportación, cuantización y evaluación que sirven como referencia para portar otros modelos de voz a ONNX.
- Despliegue en portátiles de gama baja: el objetivo declarado es un Intel i5 de 8.ª generación, con un pico de RAM de 3,8 GB en el perfil v2-lowram.
- Evaluación comparativa de cuantizaciones: los conjuntos v1 y v2-lowram permiten medir el compromiso entre CER, similitud de hablante, RAM y RTF en el mismo hardware.

## Benchmarks y rendimiento

Resultados medidos el 2026-10-29 en Apple M5, CPU, onnxruntime 1.31, con 25 frases de test en marathi por 3 semillas (75 utterances por conjunto), voz Charvi y 8 hilos. La referencia es el modelo PyTorch original evaluado de la misma forma.

| Metrica | v1 | v2-lowram | Objetivo | Estado |
|---|---|---|---|---|
| CER (transcripcion ASR IndicConformer) | 0,137 | 0,122 | <= referencia (0,147) + 0,01 | pasa / pasa |
| Similitud de hablante (coseno ECAPA) vs referencia | -0,009 | -0,013 | >= -0,02 | pasa / pasa |
| Pico de RSS | 4467 MB | 3823 MB | objetivo 3000 MB, limite 5000 MB | por encima del objetivo, bajo el limite |
| RTF medio | 2,21 | 5,46 | RTF offline <= 4 | pasa / falla |
| RTF medio, 4 hilos (semilla 0) | 2,07 | 6,12 | RTF offline <= 4 | pasa / falla |

Comprobaciones de componentes:

| Comprobacion | Resultado | Objetivo | Estado |
|---|---|---|---|
| Profundidad fp16 vs fp32, teacher-forced, 75 ficheros | top-1 >= 0,9965 en todos los niveles, KL <= 6e-6 | top-1 >= 0,98, KL <= 0,02 | pasa |
| Profundidad int8 (v2-lowram) vs fp32 | top-1 minimo 0,9806 (nivel 8) | top-1 >= 0,98, KL <= 0,02 | pasa con margen estrecho |
| Profundidad fp32 vs PyTorch, 20 frames | rel 1,6e-6 | rel <= 1e-4 | pasa |
| Decodificador Mimi vs original | max abs 1,5e-6 | <= 1e-4 | pasa |
| Port del prompt vs original, 500 prompts | 0 discrepancias de tokens, error maximo de embedding 7,5e-9 | <= 1e-5 | pasa |
| Backbone int8 vs fp32, teacher-forced | top-1 0,9677, KL 0,0034 | top-1 >= 0,99 | falla (eximido) |

Coste por frame (un frame equivale a 80 ms de audio):

| Etapa | v1 | v2-lowram |
|---|---|---|
| Backbone (int8, 28 capas) | 53 ms | 39 ms |
| Profundidad (15 niveles) | 117 ms (fp16) | 394 ms (int8, computo fp32) |
| Decodificador Mimi | 3 ms | 2 ms |

Como referencia, la ruta PyTorch original medida en el proyecto alcanza RTF 4,62 (mejor caso, bf16) con un pico de RSS de 7,5 a 8,0 GB.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para CPU.
- RAM: pico aproximado de 4,5 GB con assets/v1 y 3,8 GB con assets/v2-lowram. El backbone ocupa unos 2 GB.
- GPU: no se documenta soporte ni beneficio por GPU; el runtime es onnxruntime sobre CPU.
- Hardware objetivo declarado: portátil con Intel i5 de 8.ª generación (sin mediciones publicadas todavía). Las cifras provienen de un Apple M5.
- Cabe en equipos de consumo sin GPU dedicada, siempre que dispongan de al menos 4-5 GB de RAM libre.
- Despliegue: runtime propio basado en numpy, onnxruntime y tokenizers; requiere Python 3.11 a 3.13 (onnxruntime 1.31 no tiene wheels para Python 3.10). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: RTF medio de 2,21 en v1 y 5,46 en v2-lowram (8 hilos, Apple M5). El autor advierte que estas cifras son aproximadamente el doble de lentas que una ejecución anterior de v1 en la misma máquina (RTF 0,92 a 1,04 con 2-3 frases) por causa desconocida, por lo que deben tomarse como aproximadas.
- No soporta reproducción en tiempo real.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| maya2-native-fast (este) | TTS en cascada, ONNX | mr, hi | no disponible | Apache 2.0 | ONNX | Sin torch, orientado a CPU; RTF 2,21 en v1 |
| maya-research/maya2-native | TTS en cascada, PyTorch | mr, hi | no disponible | no disponible en la informacion | PyTorch | Modelo original; RTF 4,62 y pico de 7,5-8,0 GB en la misma prueba |
| Alternativas TTS multilingues (p. ej. familia MMS/VITS) | TTS | varios | no disponible | varía | varios | No se dispone de datos comparativos en la informacion proporcionada |

La comparación directa más fiable es con el modelo original: la versión fast reduce el pico de memoria a aproximadamente la mitad y mejora el RTF, a cambio de una ligera pérdida de fidelidad en el backbone int8 (top-1 0,9677 frente al objetivo de 0,99).

## Limitaciones y advertencias

- El backbone int8 no alcanza el acuerdo top-1 objetivo (0,9677 frente a 0,99); se esperan pequeñas diferencias en los códigos generados respecto al modelo original.
- Ninguno de los dos conjuntos de assets cumple el objetivo de 3 GB de RAM: el backbone ocupa unos 2 GB y ninguna variante más pequeña superó el control de calidad (int4 RTN/HQQ dio top-1 entre 0,72 y 0,78).
- El perfil v2-lowram incumple el objetivo de RTF offline (5,46 y 6,12 frente a un máximo de 4).
- Las cifras de velocidad son aproximadamente el doble de lentas que una ejecución previa de v1 en la misma máquina, por causa desconocida; deben tratarse como aproximadas.
- Todas las mediciones proceden de un Apple M5; el hardware objetivo (Intel i5 de 8.ª generación) no se ha medido.
- No se han realizado pruebas de escucha: los pares ciegos A/B están generados pero no evaluados.
- El hindi funciona mecánicamente pero no se ha comprobado su calidad.
- No soporta reproducción en tiempo real.
- Riesgo de alucinación acústica y errores de pronunciación no cuantificados más allá del CER de 0,137 (v1) y 0,122 (v2-lowram) medido con un ASR externo.
- Sesgos: no se documentan sesgos de hablante, género o dialecto; las voces disponibles se limitan a las incluidas en voices.json.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción ni sobre la calidad en hindi.
- El runtime rechaza ficheros que no coincidan con los sha256 del manifest, lo que exige mantener intactos los assets.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrwine/maya2-native-fast
- Modelo base: https://huggingface.co/maya-research/maya2-native
