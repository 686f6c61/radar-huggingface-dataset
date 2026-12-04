# GhaythMahadin/nano-voca-arabic

## Resumen

nano-voca-arabic es un modelo de síntesis de voz (text-to-speech) para árabe estándar moderno (فصحى) desarrollado por GhaythMahadin, publicado bajo licencia Apache-2.0. Se trata de la variante de un cuarto de tamaño del modelo tiny-voca-arabic v2.1 de oddadmix, entrenada desde cero sobre el mismo conjunto de datos y con la misma receta, pero con capas más estrechas. Con solo 1.155.211 parámetros, genera audio a 24 kHz a partir de texto y funciona íntegramente en CPU con una velocidad de aproximadamente 330 veces el tiempo real sobre cuatro hilos.

El modelo reutiliza la arquitectura y el código de entrenamiento del proyecto tiny-voca de Muhammed Nazeem (n4ze3m), aunque no reutiliza ningún peso del modelo original: todos los parámetros se entrenaron sobre datos árabes. La relevancia de este modelo radica en su extrema ligereza (5 MB en formato PyTorch, 8 MB en ONNX), lo que lo hace apto para despliegues en dispositivos con recursos limitados, entornos embebidos o aplicaciones de accesibilidad donde el coste computacional y el tamaño del binario son críticos.

Ofrece ocho voces en cuatro estilos de habla (asistente, noticias, relato y promoción), con una voz femenina y otra masculina por estilo, y es un reemplazo directo de tiny-voca-arabic v2.1 en cuanto a entradas, salidas y orden de voces. Incluye el generador de forma de onda, de modo que la entrada es texto y la salida es audio, sin necesidad de un vocoder neuronal separado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | tiny-voca (red neuronal ligera con predictor de duraciones, pausas, tono, sonoridad y energía; sintetizador fuente-filtro) |
| Parámetros totales | 1.155.211 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (se distribuye en safetensors y ONNX) |
| Idiomas soportados | árabe (árabe estándar moderno, فصحى) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura tiny-voca, una red neuronal ligera que predice duraciones, pausas, tono, sonoridad y energía a partir de una representación fonémica, y que posteriormente alimenta un sintetizador fuente-filtro para generar la forma de onda. No emplea un vocoder neuronal separado. Las capas son más estrechas que en tiny-voca-arabic v2.1: 96 canales, 320 en la capa feed-forward y 64 en el predictor, frente a 192/640/128 del modelo completo. El número de capas es el mismo.

El entrenamiento se realizó desde cero sobre el conjunto de datos oddadmix/tiny-voca-arabic-v2.1-dataset, con la misma receta que la versión completa. El front-end procesa los números como palabras en árabe estándar moderno, aplica diacritización mediante CATT y utiliza un fonemizador basado en reglas de 49 símbolos (`code/arabic_frontend.py`). No se dispone de información sobre el número total de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Síntesis de voz en árabe estándar moderno a partir de texto, con salida de audio a 24 kHz.
- Ocho voces predefinidas en cuatro estilos (asistente, noticias, relato, promoción), con una voz femenina y otra masculina por estilo.
- Conversión de números a palabras en árabe estándar moderno.
- Diacritización automática mediante CATT.
- Fonemización basada en reglas de 49 símbolos para árabe estándar moderno.
- Predicción de duraciones, pausas, tono, sonoridad y energía para generar prosodia natural.
- Generación de forma de onda mediante sintetizador fuente-filtro, sin vocoder neuronal.
- Ejecución en CPU con ONNX Runtime, sin necesidad de GPU.
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Lectura de textos largos en árabe estándar moderno: el modelo convierte documentos, artículos o libros en audio a 24 kHz, con una velocidad de aproximadamente 330 veces el tiempo real en cuatro hilos de CPU, lo que permite procesar grandes volúmenes de texto en servidores sin GPU.
- Asistentes de voz para aplicaciones móviles o embebidas: con solo 8 MB en ONNX y ejecución en CPU, puede integrarse en aplicaciones Android, iOS o dispositivos de bajo consumo para respuestas habladas en árabe sin depender de servicios en la nube.
- Accesibilidad para personas con discapacidad visual: la ligereza del modelo permite incorporar lectura de pantalla en árabe en dispositivos de asistencia con recursos limitados, manteniendo una latencia baja gracias a la inferencia en CPU.
- Sistemas de anuncios y megafonía: el estilo de promoción (voces `pf4` y `pm2`) está pensado para mensajes publicitarios o avisos en comercios, aeropuertos o transporte público, donde se requiere una voz clara y con energía.
- Generación de audiolibros y contenido educativo: los estilos de relato (voces `sf1` y `sm3`) y de noticias (voces `nf2` y `nm2`) permiten producir narraciones con prosodia adecuada para cuentos, cursos o boletines informativos.
- Prototipado rápido de interfaces de voz: al ser un reemplazo directo de tiny-voca-arabic v2.1 con las mismas entradas y salidas, permite desarrollar y probar aplicaciones de TTS en árabe con un modelo mucho más pequeño y rápido antes de escalar a la versión completa.
- Servicios de atención al cliente automatizada por voz: el estilo de asistente (voces `a000` y `am6`) puede utilizarse para respuestas habladas en sistemas IVR o chatbots telefónicos en árabe, con una tasa de error de caracteres baja (0,3 %–1,5 % en validación y prueba para estas voces).

## Benchmarks y rendimiento

Los datos de evaluación provienen de transcripciones con Whisper large-v3 del habla generada frente al texto de entrada, con diacríticos y puntuación eliminados. Se usaron 25 frases de validación, 25 de prueba y 8 frases nuevas por voz. La tasa de error de caracteres (CER) se presenta con la CER de las grabaciones originales entre paréntesis.

| Voz | Validación | Prueba | Frases nuevas |
|---|---|---|---|
| `a000` asistente F | 0,3 % (0,6 %) | 1,5 % (1,8 %) | 0,0 % |
| `am6` asistente M | 0,5 % (0,5 %) | 0,1 % (0,2 %) | 0,0 % |
| `nf2` noticias F | 1,1 % (1,7 %) | 3,1 % (3,5 %) | 0,8 % |
| `nm2` noticias M | 0,4 % (0,5 %) | 0,5 % (1,0 %) | 0,8 % |
| `sf1` relato F | 0,4 % (0,3 %) | 0,4 % (0,5 %) | 0,0 % |
| `sm3` relato M | 0,3 % (0,5 %) | 0,2 % (0,3 %) | 0,0 % |
| `pf4` promoción F | 2,4 % (2,5 %) | 1,2 % (2,0 %) | 0,9 % |
| `pm2` promoción M | 1,0 % (0,9 %) | 1,2 % (1,5 %) | 0,6 % |

La calidad de audio medida con DNSMOS P.808 sobre las 40 muestras del modelo es de 3,63, frente a 3,76 de tiny-voca-arabic v2.1. La velocidad en CPU con ONNX y cuatro hilos es de aproximadamente 330 veces el tiempo real, frente a 200 veces del modelo completo. Las duraciones generadas están dentro del 6 % de las grabaciones originales para todas las voces.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para ejecutarse en CPU.
- GPU recomendadas: no se requieren; cualquier CPU moderna es suficiente.
- Cabe en GPU consumer: sí, aunque no es necesario; el modelo ocupa 8 MB en ONNX y 5 MB en PyTorch.
- Opciones de despliegue: ONNX Runtime (librería oficial del modelo), con dependencias de numpy, soundfile y tqdm. No se documentan otros backends como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: aproximadamente 330 veces el tiempo real en cuatro hilos de CPU con ONNX, lo que equivale a generar unos 330 segundos de audio por segundo de cómputo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER (validación/prueba/nuevas) | DNSMOS P.808 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| nano-voca-arabic | 1.155.211 | no disponible | 0,8 % / 1,0 % / 0,4 % (media) | 3,63 | Apache-2.0 | Hugging Face |
| tiny-voca-arabic v2.1 | 4.534.411 | no disponible | 0,8 % / 1,1 % / 0,5 % (media) | 3,76 | Apache-2.0 | Hugging Face |
| micro-voca-arabic | 2,3 M (aproximado) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |
| pico-voca-arabic | 0,56 M (aproximado) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El modelo solo soporta árabe estándar moderno; no se ha documentado soporte para dialectos árabes ni para otros idiomas.
- La calidad de audio es inferior a la de tiny-voca-arabic v2.1 (DNSMOS 3,63 frente a 3,76), aunque la diferencia es pequeña.
- La voz `nf2` (noticias femenina) presenta la CER más alta en el conjunto de prueba (3,1 %), lo que puede afectar a la inteligibilidad en ese estilo.
- La voz `pf4` (promoción femenina) muestra un aumento de la CER en frases nuevas (0,9 % frente a 0,0 % de v2.1), lo que indica cierta pérdida de generalización en ese estilo.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación (en el sentido de generar audio no solicitado) ni limitaciones de contexto.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones de los datos de entrenamiento (oddadmix/tiny-voca-arabic-v2.1-dataset) y del código base de tiny-voca.
- El modelo está pensado para ejecución en CPU; no se han documentado optimizaciones para GPU ni para otros backends de inferencia.
- No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, ya que no es un modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GhaythMahadin/nano-voca-arabic
- Modelo base tiny-voca-arabic v2.1: https://huggingface.co/oddadmix/tiny-voca-arabic-v2.1
- Modelo tiny-voca original: https://huggingface.co/n4ze3m/tiny-voca
- Repositorio de código tiny-voca: https://github.com/n4ze3m/tiny-voca
- Dataset de entrenamiento: https://huggingface.co/datasets/oddadmix/tiny-voca-arabic-v2.1-dataset
- Demo: https://huggingface.co/spaces/oddadmix/nano-voca-arabic
- Modelo micro-voca-arabic (mitad de tamaño): https://huggingface.co/oddadmix/micro-voca-arabic
- Modelo pico-voca-arabic (un octavo de tamaño): https://huggingface.co/oddadmix/pico-voca-arabic
- Modelo femto-voca-arabic (un dieciseisavo de tamaño): https://huggingface.co/oddadmix/femto-voca-arabic
- Modelo atto-voca-arabic (1/32 de tamaño): https://huggingface.co/oddadmix/atto-voca-arabic
- Herramienta CATT de diacritización: https://github.com/abjadai/catt
