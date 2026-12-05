# empiriolabsai/kokoro-polish

## Resumen

Canora Polish es un modelo de síntesis de voz (text-to-speech) para polaco desarrollado por EmpirioLabs. Se trata de un ajuste fino (finetune) del conocido Kokoro-82M de hexgrad, lo que le confiere el mismo tamaño compacto de 82 millones de parámetros y una velocidad de inferencia equivalente a la del modelo base. Incorpora dos voces: `zofia` (femenina) y `jakub` (masculina), y está publicado bajo licencia Apache 2.0, lo que permite su uso comercial sin restricciones adicionales.

El modelo resuelve el problema de la síntesis de voz en polaco de calidad con un coste computacional muy bajo. Frente a las alternativas basadas en Piper, que son el estándar de facto para TTS ligero en este idioma, Canora Polish obtiene mejores puntuaciones de naturalidad (UTMOS) y una tasa de error de palabra (WER) competitiva, según las mediciones del propio autor. Incluye pesos en formato ONNX en precisión completa, media precisión e int8, lo que facilita su despliegue tanto en ONNX Runtime como en transformers.js para ejecución en el navegador.

La relevancia actual del modelo radica en su combinación de licencia permisiva, tamaño reducido (el archivo ONNX int8 ocupa 115 MB), soporte de dos voces y manejo correcto de números, fechas, horas y precios en polaco. Está pensado para integrarse en aplicaciones de accesibilidad, asistentes de voz, lectura de contenido y sistemas de respuesta interactiva por voz sin necesidad de infraestructura GPU dedicada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Kokoro-82M (transformer ligero para TTS, estilo StyleTTS2) |
| Parámetros totales | 82 millones |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada por fonemas, recomendación de ~500 fonemas por llamada) |
| Tipos de cuantización | ONNX en precisión completa, media precisión (fp16) e int8 |
| Idiomas soportados | polaco (pl) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pth), ONNX (fp32, fp16, int8) |
| Frecuencia de muestreo de salida | 24 kHz |
| Voces disponibles | `zofia` (femenina), `jakub` (masculina) |
| Tamaño del repositorio | 0,9 GB |

## Arquitectura y entrenamiento

Canora Polish hereda la arquitectura de Kokoro-82M, un modelo de síntesis de voz basado en el enfoque StyleTTS2 con un decodificador ligero y un generador de voz condicionado por estilo. El modelo base Kokoro-82M es conocido por su eficiencia: con solo 82 millones de parámetros logra una calidad de voz competitiva frente a modelos mucho más grandes. Canora Polish es un ajuste fino sobre este modelo base, adaptado específicamente al polaco mediante un módulo de conversión de texto a fonemas (grapheme-to-phoneme, G2P) incluido en el repositorio como `g2p_pl.py`, que utiliza `espeak-ng` para la fonemización.

El autor no detalla en la model card el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se especifica el número de tokens o horas de audio utilizadas en el ajuste fino. La innovación técnica destacable es la inclusión de pesos ONNX en tres precisiones (fp32, fp16, int8) para su uso con ONNX Runtime y transformers.js, lo que permite ejecución en navegador y en dispositivos sin GPU. El modelo mantiene el rendimiento del Kokoro-82M original en términos de velocidad, con 3,2x tiempo real en PyTorch y 3,7x en ONNX fp32 sobre 4 hilos de un AMD EPYC 7452.

## Capacidades

- Síntesis de voz en polaco con dos voces diferenciadas: `zofia` (femenina) y `jakub` (masculina).
- Lectura correcta de números, fechas, horas y precios según la convención del polaco hablado (por ejemplo, "14:35" se lee como hora, "12,50 zł" como precio).
- Generación de audio a 24 kHz en formato WAV.
- Control de velocidad de habla mediante un parámetro (1.0 es velocidad normal).
- Ejecución en CPU mediante ONNX Runtime y en navegador mediante transformers.js.
- Integración con el paquete estándar `kokoro` de Python.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo exclusivamente de TTS).
- No dispone de modo thinking, visión ni audio de entrada.
- Capacidad multilingüe limitada al polaco; no se documentan otros idiomas.

## Casos de uso

- **Lectura de contenido web y artículos**: el modelo puede convertir texto polaco en audio de forma eficiente gracias a su reducido tamaño y a la velocidad de 3,7x tiempo real en ONNX, lo que permite generar audio bajo demanda en servidores modestos o incluso en el navegador con transformers.js.
- **Asistentes de voz para atención al cliente**: con dos voces diferenciadas y lectura correcta de horas y precios, el modelo es adecuado para sistemas de respuesta interactiva por voz (IVR) que necesiten comunicar horarios de trenes, disponibilidad o tarifas en polaco.
- **Accesibilidad para personas con discapacidad visual**: integración en lectores de pantalla o aplicaciones de lectura que requieran síntesis de voz en polaco con licencia Apache 2.0, sin coste por uso comercial.
- **Anuncios y megafonía automatizada**: generación de avisos en estaciones, aeropuertos o comercios donde se requiera una voz clara y natural en polaco, con la posibilidad de alternar entre voz masculina y femenina según el contexto.
- **Aplicaciones móviles sin conexión**: el archivo ONNX int8 de 115 MB puede empaquetarse en una aplicación móvil o de escritorio para síntesis de voz local sin depender de servicios en la nube, gracias a la licencia permisiva y al reducido tamaño.
- **Generación de audiolibros y pódcast**: el modelo permite convertir textos largos en audio dividiendo el contenido en fragmentos de aproximadamente 500 fonemas, con una calidad de naturalidad (UTMOS 4,04–4,10) superior a las voces Piper probadas por el autor.
- **Pruebas automatizadas de sistemas de voz**: al ser un modelo ligero y de código abierto, puede utilizarse para generar datasets de audio sintético en polaco para entrenar o evaluar sistemas de reconocimiento de voz.

## Benchmarks y rendimiento

El autor publica resultados medidos el 2026-11-20 sobre 200 frases en polaco no vistas durante el entrenamiento. La transcripción se realizó con `openai/whisper-large-v3` y se comparó con el texto original para calcular el WER (menor es mejor). UTMOS es una estimación automática de naturalidad en escala de 1 a 5 (mayor es mejor).

| Sistema | WER | UTMOS |
|---|---:|---:|
| Canora Polish `zofia` | 2,25% | 4,04 |
| Canora Polish `jakub` | 1,15% | 4,10 |
| Piper `pl_PL-gosia-medium` | 1,73% | 3,47 |
| Piper `pl_PL-darkman-medium` | 2,51% | 3,40 |
| Piper `pl_PL-mc_speech-medium` | 3,35% | 3,18 |
| Piper `pl_PL-bass-high` | 7,79% | 2,33 |
| Piper `pl_PL-mls_6892-low` | 12,76% | 2,67 |

Resultados de la versión ONNX int8 sobre las mismas frases:

| Voz (int8) | WER | UTMOS |
|---|---:|---:|
| `zofia` | 1,88% | 3,55 |
| `jakub` | 1,31% | 3,67 |

Velocidad medida sobre 60 frases en 4 hilos de un AMD EPYC 7452 (segundos de audio por segundo de cómputo):

| Formato | Velocidad |
|---|---:|
| PyTorch | 3,2x tiempo real |
| ONNX precisión completa | 3,7x tiempo real |
| ONNX int8 | 3,5x tiempo real |

## Requisitos de hardware

- **VRAM estimada**: al tratarse de un modelo de 82 millones de parámetros, la inferencia en PyTorch requiere menos de 1 GB de VRAM en fp32. La versión ONNX int8 (115 MB) puede ejecutarse íntegramente en CPU.
- **GPU recomendadas**: cualquier GPU con al menos 1 GB de memoria es suficiente; no se requiere una GPU de datacenter. Funciona en RTX 4090, RTX 3060, GTX 1650 o incluso en GPUs integradas.
- **Consumer GPU**: sí, cabe en cualquier GPU de consumo e incluso en CPU sin GPU dedicada.
- **Opciones de despliegue**: paquete `kokoro` de Python con PyTorch, ONNX Runtime (fp32, fp16, int8) y transformers.js para navegador. Requiere `espeak-ng` instalado en el sistema para la fonemización.
- **Latencia y throughput**: 3,2x tiempo real en PyTorch y 3,7x en ONNX fp32 sobre 4 hilos de CPU (AMD EPYC 7452). El rendimiento depende del procesador y del número de hilos; la arquitectura es la de Kokoro-82M, por lo que iguala al modelo base en la misma máquina.

## Comparativa con modelos similares

| Modelo | Parámetros | Idioma | Licencia | WER (mejor voz) | UTMOS (mejor voz) | Formato |
|---|---|---:|---|---:|---:|---|
| Canora Polish | 82 M | pl | Apache 2.0 | 1,15% | 4,10 | PyTorch, ONNX |
| Piper `pl_PL-gosia-medium` | no disponible | pl | MIT (Piper) | 1,73% | 3,47 | ONNX |
| Piper `pl_PL-darkman-medium` | no disponible | pl | MIT (Piper) | 2,51% | 3,40 | ONNX |
| Kokoro-82M (base) | 82 M | en (principal) | Apache 2.0 | no disponible para pl | no disponible para pl | PyTorch, ONNX |

Canora Polish supera a las voces Piper probadas por el autor tanto en WER como en UTMOS, con la ventaja adicional de incluir dos voces en un mismo modelo y soporte para transformers.js. Frente al Kokoro-82M base, Canora Polish añade el soporte específico para polaco mediante el módulo G2P incluido, manteniendo el mismo tamaño y velocidad.

## Limitaciones y advertencias

- **Idioma único**: el modelo solo soporta polaco; no se ha entrenado ni evaluado para otros idiomas.
- **Riesgo de alucinación**: como todo modelo de TTS, puede producir pronunciaciones incorrectas en palabras poco frecuentes, nombres propios o siglas no contempladas en el módulo G2P.
- **Dependencia de espeak-ng**: la fonemización requiere `espeak-ng` instalado en el sistema, lo que añade una dependencia externa al despliegue.
- **Longitud de entrada**: se recomienda limitar cada llamada a unos 500 fonemas; textos más largos deben dividirse en frases y unir el audio resultante, lo que puede introducir discontinuidades en la prosodia.
- **Sesgos**: no se documentan sesgos específicos, pero al ser un ajuste fino sobre Kokoro-82M, podría heredar sesgos prosódicos o de estilo del modelo base.
- **Licencia**: Apache 2.0 permite uso comercial sin restricciones adicionales, pero se recomienda conservar el aviso de licencia y atribución.
- **Datos de entrenamiento no disponibles**: el autor no detalla el volumen ni la composición del dataset de ajuste fino, lo que limita la evaluación independiente de la cobertura lingüística.
- **Evaluación limitada**: los benchmarks publicados son mediciones del propio autor sobre 200 frases; no se dispone de evaluaciones independientes de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/empiriolabsai/kokoro-polish
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Demo en Spaces (Canora text-to-speech): https://huggingface.co/spaces/empiriolabsai/canora-text-to-speech
- Sitio web de EmpirioLabs: https://empiriolabs.ai
- Plataforma de EmpirioLabs: https://platform.empiriolabs.ai
- Todos los modelos de EmpirioLabs: https://huggingface.co/empiriolabsai
- Discord de EmpirioLabs: https://discord.gg/bM52azW4ZD
- Repositorio de espeak-ng (dependencia para fonemización): https://github.com/espeak-ng/espeak-ng
