# GhaythMahadin/micro-voca-arabic

## Resumen

micro-voca-arabic es un modelo de síntesis de voz (text-to-speech) para árabe estándar moderno (MSA, فصحى) con tan solo 2.285.707 parámetros. Lo desarrolla GhaythMahadin como variante de tamaño reducido de la familia tiny-voca-arabic, construida sobre la arquitectura y el código de entrenamiento originales de tiny-voca de Muhammed Nazeem (@n4ze3m). El modelo se entrenó desde cero sobre datos árabes, sin reutilizar pesos del modelo original en inglés, y genera audio a 24 kHz directamente desde texto: la entrada es texto y la salida es onda de audio, sin vocoder neuronal separado.

Su relevancia radica en la combinación de tamaño mínimo (9 MB en PyTorch, 12 MB en ONNX) con una velocidad de aproximadamente 300 veces tiempo real sobre cuatro hilos de CPU. Esto lo hace apto para despliegue en entornos sin GPU, dispositivos embebidos o servicios de altísima concurrencia donde el coste por petición es determinante. Ofrece ocho voces en cuatro estilos de habla (assistant, news, story y promo), con una voz femenina y otra masculina por estilo, y mantiene la misma interfaz de entrada, salida y orden de voces que su hermano mayor tiny-voca-arabic v2.1, por lo que funciona como reemplazo directo cuando priman el tamaño o la velocidad.

La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales, y el pipeline declarado es text-to-speech con librería onnxruntime. El modelo está pensado exclusivamente para árabe estándar moderno y no cubre otros idiomas ni dialectos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | tiny-voca (red neuronal propia con predictor de duraciones, pausas, tono, sonoridad y energía; sintetizador fuente-filtro, sin vocoder neuronal) |
| Parámetros totales | 2.285.707 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantización | no disponible (se distribuyen pesos PyTorch y ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | árabe (árabe estándar moderno, MSA) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch, 9 MB) y ONNX (12 MB) |
| Anchura de capas (canales / feed-forward / predictor) | 128 / 512 / 96 |
| Frecuencia de muestreo de salida | 24 kHz |
| Voces | 8 (4 estilos × 2 géneros) |
| Velocidad en CPU (ONNX, 4 hilos) | ~300× tiempo real |
| Tamaño del repositorio | 0.0 GB (según Hugging Face) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura tiny-voca original con capas más estrechas: 128 canales, 512 en la capa feed-forward y 96 en el predictor, frente a 192/640/128 en tiny-voca-arabic v2.1. El mismo número de capas que la variante completa. La red predice duraciones, pausas, tono, sonoridad y energía a partir del texto, y un sintetizador fuente-filtro genera la forma de onda; no hay vocoder neuronal independiente, lo que explica en parte el reducido número de parámetros y la velocidad de inferencia.

El pipeline de texto incluye normalización de números leídos como palabras MSA, diacritización mediante CATT (herramienta de abjadai), y un fonemizador basado en reglas de 49 símbolos para árabe estándar moderno (`code/arabic_frontend.py`). El entrenamiento se realizó desde cero sobre el dataset oddadmix/tiny-voca-arabic-v2.1-dataset, con la misma receta que la variante de 4,5M de parámetros. No se reutilizaron pesos de tiny-voca. No se especifican en la información disponible el número de tokens de audio, la composición detallada del dataset ni si hubo etapas de RLHF o DPO (no aplicables habitualmente a TTS, pero no confirmado).

## Capacidades

- Síntesis de voz en árabe estándar moderno (MSA) a 24 kHz desde texto de entrada.
- Ocho voces multi-hablante: cuatro estilos (assistant, news, story, promo) con una voz femenina y una masculina cada uno.
- Normalización de números leídos como palabras en MSA.
- Diacritización automática del texto de entrada mediante CATT.
- Fonemización basada en reglas con un alfabeto de 49 símbolos para MSA.
- Predicción de prosodia: duraciones, pausas, tono, sonoridad y energía.
- Inferencia en CPU con ONNX Runtime a aproximadamente 300× tiempo real con cuatro hilos.
- Interfaz compatible con tiny-voca-arabic v2.1 (mismas entradas, salidas y orden de voces), lo que permite sustitución directa.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni visión: es un modelo especializado en TTS.

## Casos de uso

- Lectura de artículos y noticias en árabe: con las voces de estilo news (`nf2`, `nm2`) y una velocidad de 300× tiempo real en CPU, se puede generar audio para grandes volúmenes de contenido editorial sin coste de GPU.
- Asistentes de voz para aplicaciones en árabe: las voces de estilo assistant (`a000`, `am6`) están pensadas para respuestas conversacionales; el modelo cabe en 12 MB en ONNX y puede ejecutarse en el mismo servidor o dispositivo que el resto del asistente.
- Audiolibros y narración de historias: las voces de estilo story (`sf1`, `sm3`) ofrecen una prosodia adecuada para narración; el modelo predice pausas y entonación de forma explícita, lo que resulta útil para textos largos divididos en fragmentos.
- Anuncios y promociones locutadas: las voces de estilo promo (`pf4`, `pm2`) permiten generar cuñas publicitarias en árabe estándar de forma automatizada y a bajo coste.
- Accesibilidad y lectura de pantalla en árabe: al ejecutarse en CPU a alta velocidad, puede integrarse en lectores de pantalla o aplicaciones de accesibilidad que necesitan sintetizar texto en tiempo real sin hardware especializado.
- Despliegue en dispositivos embebidos o de bajo consumo: con 9 MB en PyTorch y 12 MB en ONNX, el modelo cabe en dispositivos con memoria limitada y puede ejecutarse sin GPU, lo que facilita su integración en terminales, kioscos o sistemas empotrados.
- Generación masiva de audio para doblaje o preproducción: la velocidad de inferencia permite procesar lotes grandes de texto en paralelo en un servidor de CPU, reduciendo el coste frente a soluciones que requieren GPU.

## Benchmarks y rendimiento

Los datos de evaluación publicados en la model card miden la tasa de error de caracteres (CER) transcribiendo el audio generado con Whisper large-v3 y comparándolo con el texto de entrada, tras eliminar diacríticos y puntuación. Se evaluaron 25 frases de validación, 25 de test y 8 frases nuevas por voz; las frases nuevas no aparecen en ningún split. Entre paréntesis figura el CER de las grabaciones originales.

| Voz | Validación | Test | Frases nuevas |
|---|---|---|---|
| `a000` assistant F | 0,4% (0,6%) | 1,7% (1,8%) | 0,3% |
| `am6` assistant M | 0,5% (0,5%) | 0,1% (0,2%) | 0,8% |
| `nf2` news F | 0,7% (1,7%) | 2,9% (3,5%) | 0,8% |
| `nm2` news M | 0,5% (0,5%) | 1,0% (1,0%) | 1,1% |
| `sf1` story F | 0,4% (0,3%) | 0,4% (0,5%) | 0,6% |
| `sm3` story M | 0,2% (0,5%) | 0,3% (0,3%) | 0,6% |
| `pf4` promo F | 2,3% (2,5%) | 1,4% (2,0%) | 0,3% |
| `pm2` promo M | 1,0% (0,9%) | 1,3% (1,5%) | 1,1% |

El CER agregado de validación, test y frases nuevas es 0,7%, 1,1% y 0,7% respectivamente. La puntuación de calidad DNSMOS P.808 sobre las 40 muestras publicadas es 3,73. Las duraciones generadas se sitúan dentro del 5,5% de las grabaciones originales en todas las voces; `sf1` es la más rápida, con un factor de 0,95.

Comparación directa con tiny-voca-arabic v2.1 según la model card:

| Métrica | micro-voca-arabic | tiny-voca-arabic v2.1 |
|---|---|---|
| Parámetros | 2.285.707 | 4.534.411 |
| Velocidad CPU, 4 hilos (ONNX) | ~300× tiempo real | ~200× tiempo real |
| CER validación / test / nuevas | 0,7% / 1,1% / 0,7% | 0,8% / 1,1% / 0,5% |
| DNSMOS P.808 | 3,73 | 3,76 |

Cada voz se mantiene dentro de 0,8 puntos de CER respecto a v2.1; el mayor cambio es `nm2` en frases nuevas (0,3% → 1,1%). No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo CPU; el modelo ONNX ocupa 12 MB y los pesos PyTorch 9 MB, por lo que la huella de memoria es mínima. No se documenta el consumo en GPU.
- GPU recomendadas: no disponible; el modelo está diseñado y evaluado para CPU con ONNX Runtime. Cualquier GPU con soporte ONNX Runtime podría ejecutarlo, pero no se publican cifras de rendimiento en GPU.
- ¿Cabe en GPU de consumo? Sí, con margen amplio, dado su tamaño de 12 MB en ONNX; cualquier GPU consumer moderna puede alojarlo, aunque el caso de uso principal es CPU.
- Opciones de despliegue: ONNX Runtime (soporte oficial documentado), con dependencias `onnxruntime`, `numpy`, `soundfile` y `tqdm`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: aproximadamente 300× tiempo real con cuatro hilos de CPU en ONNX Runtime, según la model card. No se publican cifras de latencia por petición ni de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| micro-voca-arabic | 2.285.707 | no aplica (TTS) | CER 0,7% / 1,1% / 0,7%; DNSMOS 3,73; ~300× tiempo real en CPU | Apache 2.0 | Hugging Face, ONNX y PyTorch |
| tiny-voca-arabic v2.1 | 4.534.411 | no aplica (TTS) | CER 0,8% / 1,1% / 0,5%; DNSMOS 3,76; ~200× tiempo real en CPU | Apache 2.0 | Hugging Face |
| nano-voca-arabic | ~1,2M (un cuarto de tamaño) | no aplica (TTS) | no disponible | Apache 2.0 | Hugging Face |
| pico-voca-arabic | ~0,56M (un octavo de tamaño) | no aplica (TTS) | no disponible | Apache 2.0 | Hugging Face |
| femto-voca-arabic | ~0,28M (un dieciseisavo) | no aplica (TTS) | no disponible | Apache 2.0 | Hugging Face |
| atto-voca-arabic | ~0,14M (un treintaidosavo) | no aplica (TTS) | no disponible | Apache 2.0 | Hugging Face |

Las variantes nano, pico, femto y atto pertenecen a la misma familia y comparten arquitectura y receta; la model card no incluye sus métricas de calidad, por lo que la comparación cuantitativa con micro-voca-arabic no está disponible. No se han identificado en la información proporcionada otros modelos TTS en árabe comparables de otros autores.

## Limitaciones y advertencias

- El modelo solo cubre árabe estándar moderno (MSA); no soporta dialectos árabes ni otros idiomas, y el texto de entrada debe estar en MSA para obtener resultados correctos.
- Al ser un modelo de 2,3M de parámetros, la calidad es inferior a la de sistemas TTS neuronales de gran tamaño; el DNSMOS de 3,73 y los CER de hasta 2,9% en test (voz `nf2`) indican que la inteligibilidad es buena pero no perfecta.
- La evaluación se basa en transcripciones de Whisper large-v3, lo que introduce el error del propio transcriptor y no sustituye una evaluación perceptiva humana a gran escala.
- No se documentan sesgos conocidos ni evaluaciones de sesgo; al entrenarse sobre un dataset concreto, puede heredar las características de las voces y el estilo del corpus.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero el modelo puede producir pronunciaciones incorrectas o prosodia inadecuada en textos con nombres propios, siglas o construcciones no vistas en entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan garantías ni soporte por parte del autor; el modelo se publica tal cual.
- La model card no especifica el número de tokens de audio de entrenamiento, la composición del dataset ni si se aplicaron etapas de refinamiento (RLHF/DPO), lo que limita la reproducibilidad completa del entrenamiento.
- El rendimiento en GPU no está documentado; las cifras de velocidad (300× tiempo real) corresponden a CPU con cuatro hilos en ONNX Runtime y pueden variar según el hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GhaythMahadin/micro-voca-arabic
- Demo (Space): https://huggingface.co/spaces/oddadmix/micro-voca-arabic
- Dataset: https://huggingface.co/datasets/oddadmix/tiny-voca-arabic-v2.1-dataset
- Modelo base tiny-voca (arquitectura original): https://huggingface.co/n4ze3m/tiny-voca
- Repositorio de código tiny-voca: https://github.com/n4ze3m/tiny-voca
- Variante completa tiny-voca-arabic v2.1: https://huggingface.co/oddadmix/tiny-voca-arabic-v2.1
- Variante nano-voca-arabic (1,2M): https://huggingface.co/oddadmix/nano-voca-arabic
- Variante pico-voca-arabic (0,56M): https://huggingface.co/oddadmix/pico-voca-arabic
- Variante femto-voca-arabic (0,28M): https://huggingface.co/oddadmix/femto-voca-arabic
- Variante atto-voca-arabic (0,14M): https://huggingface.co/oddadmix/atto-voca-arabic
- Herramienta CATT de diacritización: https://github.com/abjadai/catt
