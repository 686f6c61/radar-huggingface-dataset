# GhaythMahadin/atto-voca-arabic

## Resumen

atto-voca-arabic es un modelo de síntesis de voz (text-to-speech) para árabe estándar moderno (fusha) desarrollado por GhaythMahadin. Se trata de la variante más pequeña de la familia voca-arabic: con tan solo 142.491 parámetros (0,14 M), es la versión de 1/32 de tamano respecto a tiny-voca-arabic v2.1, manteniendo la misma arquitectura, receta de entrenamiento y conjunto de datos. El modelo incluye el generador de forma de onda completo: recibe texto y devuelve audio a 24 kHz, con una velocidad de aproximadamente 390 veces el tiempo real sobre cuatro hilos de CPU.

El modelo está pensado para escenarios donde el tamano y la velocidad priman sobre la calidad absoluta: despliegue en CPU, dispositivos embebidos, aplicaciones en tiempo real con recursos limitados. Ofrece ocho voces en cuatro estilos de habla (asistente, noticias, relato y promoción), con una voz femenina y otra masculina por estilo. Está entrenado desde cero sobre datos en árabe estándar moderno, sin reutilizar pesos de tiny-voca, aunque emplea su arquitectura y código de entrenamiento (Apache-2.0).

La relevancia de este modelo radica en su extrema ligereza: 0,6 MB en formato PyTorch y 3,8 MB en ONNX, lo que permite ejecutarlo en hardware muy modesto sin GPU. Es un reemplazo directo de tiny-voca-arabic v2.1 (mismas entradas, salidas y orden de voces) cuando el tamano o la velocidad son prioritarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | tiny-voca (red predictora de duraciones, pausas, tono, sonoridad y energía + sintetizador fuente-filtro; sin vocoder neuronal separado) |
| Parametros totales | 142.491 (0,14 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX y safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | árabe (árabe estándar moderno, fusha) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch, 0,6 MB) y ONNX (3,8 MB) |

Anchura de capas: 32 canales, 112 en feed-forward y 24 en el predictor. Mismo número de capas que tiny-voca-arabic v2.1.

## Arquitectura y entrenamiento

atto-voca-arabic emplea la arquitectura tiny-voca de Muhammed Nazeem (@n4ze3m), con capas más estrechas que la versión completa. El pipeline es el siguiente: el texto pasa por un frontend que lee los números como palabras en árabe estándar moderno, aplica diacritización con CATT y un fonemizador basado en reglas de 49 símbolos (`code/arabic_frontend.py`). A continuación, la red tiny-voca predice duraciones, pausas, tono, sonoridad y energía, y un sintetizador fuente-filtro genera la forma de onda. No hay vocoder neuronal separado.

El modelo se entrenó desde cero sobre el dataset `oddadmix/tiny-voca-arabic-v2.1-dataset`, con la misma receta que la versión completa. No se reutilizaron pesos de tiny-voca. No se dispone de información sobre el número de tokens de audio, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente en TTS). La innovación principal es la reducción extrema de parámetros manteniendo ocho voces y cuatro estilos, con una velocidad en CPU de aproximadamente 390 veces el tiempo real sobre cuatro hilos.

## Capacidades

- Síntesis de voz a partir de texto en árabe estándar moderno (fusha), con salida de audio a 24 kHz.
- Ocho voces diferenciadas: cuatro estilos (asistente, noticias, relato, promoción) con una voz femenina y otra masculina por estilo.
- Lectura de números como palabras en árabe estándar moderno.
- Diacritización automática mediante CATT.
- Fonemización basada en reglas específica para árabe estándar moderno (49 símbolos).
- Generación de forma de onda completa sin vocoder neuronal externo.
- Ejecución en CPU con ONNX Runtime, sin necesidad de GPU.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo puramente TTS).
- No dispone de modo thinking, visión ni audio de entrada.

## Casos de uso

- **Lectura de noticias en árabe en entornos sin GPU**: el modelo puede generar locuciones con las voces de estilo noticias (`nf2`, `nm2`) en servidores CPU modestos, gracias a su velocidad de ~390× tiempo real y su tamano de 3,8 MB en ONNX.
- **Asistentes de voz embebidos en dispositivos de bajo consumo**: con 0,14 M de parámetros y ejecución en CPU, cabe en dispositivos con recursos muy limitados para respuestas habladas en árabe estándar.
- **Generación de audiolibros o contenido narrado**: las voces de estilo relato (`sf1`, `sm3`) permiten narrar textos largos con una calidad de CER baja (0,4–0,7 % en validación) y velocidades muy superiores al tiempo real.
- **Anuncios y promociones automatizadas**: las voces de estilo promoción (`pf4`, `pm2`) están diseñadas para contenido publicitario; el modelo puede generar múltiples variantes de un mismo texto con distintas voces de forma rápida.
- **Sistemas de atención al cliente por voz**: las voces de estilo asistente (`a000`, `am6`) permiten construir respuestas habladas para IVR o chatbots de voz en árabe, con latencia muy baja al ejecutarse en CPU.
- **Prototipado y pruebas de integración TTS**: al ser un reemplazo directo de tiny-voca-arabic v2.1 (mismas entradas, salidas y orden de voces), sirve para desarrollar y validar pipelines TTS antes de escalar a modelos mayores de la familia.
- **Accesibilidad y lectura de textos en pantalla**: integración en aplicaciones que necesiten leer contenido en árabe en voz alta sin depender de servicios en la nube.

## Benchmarks y rendimiento

Los datos de evaluación provienen de transcripciones con Whisper large-v3 del habla generada frente al texto de entrada (sin diacríticos ni puntuación). Se usaron 25 frases de validación, 25 de test y 8 frases nuevas por voz. El CER se muestra con el CER de las grabaciones originales entre paréntesis.

| Voz | Validación | Test | Frases nuevas |
|---|---|---|---|
| `a000` asistente F | 0,4 % (0,6 %) | 1,6 % (1,8 %) | 1,3 % |
| `am6` asistente M | 0,7 % (0,5 %) | 0,2 % (0,2 %) | 0,7 % |
| `nf2` noticias F | 0,9 % (1,7 %) | 3,3 % (3,5 %) | 1,5 % |
| `nm2` noticias M | 0,5 % (0,5 %) | 1,0 % (1,0 %) | 2,0 % |
| `sf1` relato F | 0,4 % (0,3 %) | 0,5 % (0,5 %) | 0,7 % |
| `sm3` relato M | 0,4 % (0,5 %) | 0,4 % (0,3 %) | 0,7 % |
| `pf4` promoción F | 2,6 % (2,5 %) | 2,1 % (2,0 %) | 0,8 % |
| `pm2` promoción M | 0,8 % (0,9 %) | 1,5 % (1,5 %) | 1,1 % |

CER global: 0,9 % en validación, 1,3 % en test y 1,1 % en frases nuevas. Calidad DNSMOS P.808: 3,59 sobre las 40 muestras evaluadas (frente a 3,76 de tiny-voca-arabic v2.1). Las duraciones generadas están dentro del 7 % de las grabaciones para todas las voces. Cada voz está a menos de 1,7 puntos de CER de v2.1.

Comparativa directa con tiny-voca-arabic v2.1:

| Métrica | atto-voca-arabic | tiny-voca-arabic v2.1 |
|---|---|---|
| Parámetros | 142.491 | 4.534.411 |
| Tamano PyTorch / ONNX | 0,6 MB / 3,8 MB | 18 MB / 21 MB |
| Anchura (canales / FF / predictor) | 32 / 112 / 24 | 192 / 640 / 128 |
| Velocidad CPU, 4 hilos (ONNX) | ~390× tiempo real | ~200× tiempo real |
| CER validación / test / nuevas | 0,9 % / 1,3 % / 1,1 % | 0,8 % / 1,1 % / 0,5 % |
| DNSMOS P.808 | 3,59 | 3,76 |

## Requisitos de hardware

- **VRAM estimada para inferencia**: no requiere GPU; el modelo ONNX ocupa 3,8 MB y se ejecuta en CPU.
- **GPU recomendadas**: no aplica; el modelo está diseñado para CPU. Cualquier GPU podría ejecutarlo, pero no es necesario.
- **¿Cabe en GPU de consumo?**: sí, con un consumo de memoria despreciable, pero su uso previsto es CPU.
- **Opciones de despliegue**: ONNX Runtime (librería declarada), con dependencias `onnxruntime`, `numpy`, `soundfile` y `tqdm`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- **Latencia y throughput**: aproximadamente 390 veces el tiempo real sobre cuatro hilos de CPU en ONNX, según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER (validación) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| atto-voca-arabic | 142.491 | no disponible | 0,9 % | Apache-2.0 | Hugging Face |
| tiny-voca-arabic v2.1 | 4.534.411 | no disponible | 0,8 % | Apache-2.0 | Hugging Face |
| femto-voca-arabic | 0,28 M (según model card) | no disponible | no disponible | Apache-2.0 | Hugging Face |
| pico-voca-arabic | 0,56 M (según model card) | no disponible | no disponible | Apache-2.0 | Hugging Face |
| nano-voca-arabic | 1,2 M (según model card) | no disponible | no disponible | Apache-2.0 | Hugging Face |
| micro-voca-arabic | 2,3 M (según model card) | no disponible | no disponible | Apache-2.0 | Hugging Face |

Todas las variantes de la familia comparten arquitectura, receta y dataset, diferenciándose únicamente en el tamano. atto-voca-arabic es la más pequeña y rápida, con una penalización de calidad moderada (DNSMOS 3,59 frente a 3,76; CER 0,9 % frente a 0,8 % en validación).

## Limitaciones y advertencias

- Solo soporta árabe estándar moderno (fusha); no está entrenado para dialectos árabes ni otros idiomas.
- La calidad de voz es inferior a la de la versión completa tiny-voca-arabic v2.1 (DNSMOS 3,59 frente a 3,76), especialmente en la voz de promoción femenina `pf4` (CER de 2,6 % en validación).
- El CER en test para la voz `nf2` (noticias femenina) alcanza el 3,3 %, y para `nm2` en frases nuevas llega al 2,0 %, lo que indica mayor variabilidad en esas voces.
- El modelo depende del diacritizador CATT y de un fonemizador basado en reglas; textos sin diacritizar o con caracteres no contemplados pueden degradar la pronunciación.
- Riesgo de alucinación en la lectura de números o términos ambiguos, aunque el frontend aplica reglas para leer números como palabras en árabe estándar.
- No dispone de control de prosodia más allá de los cuatro estilos predefinidos; no se documentan parámetros de emoción o velocidad ajustables.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda conservar la atribución a tiny-voca (n4ze3m) y revisar las condiciones del dataset de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un modelo recién publicado (creado el 2026-12-03) sin validación externa por parte de la comunidad.
- No se documentan resultados de benchmarks estándar de TTS (como MOS de evaluadores humanos) más allá del DNSMOS y el CER con Whisper.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GhaythMahadin/atto-voca-arabic
- Demo (Space): https://huggingface.co/spaces/oddadmix/atto-voca-arabic
- Dataset: https://huggingface.co/datasets/oddadmix/tiny-voca-arabic-v2.1-dataset
- tiny-voca-arabic v2.1 (modelo completo): https://huggingface.co/oddadmix/tiny-voca-arabic-v2.1
- femto-voca-arabic (0,28 M): https://huggingface.co/oddadmix/femto-voca-arabic
- pico-voca-arabic (0,56 M): https://huggingface.co/oddadmix/pico-voca-arabic
- nano-voca-arabic (1,2 M): https://huggingface.co/oddadmix/nano-voca-arabic
- micro-voca-arabic (2,3 M): https://huggingface.co/oddadmix/micro-voca-arabic
- tiny-voca (modelo original de n4ze3m): https://huggingface.co/n4ze3m/tiny-voca
- Repositorio de tiny-voca (arquitectura y código de entrenamiento): https://github.com/n4ze3m/tiny-voca
- CATT (diacritizador): https://github.com/abjadai/catt
