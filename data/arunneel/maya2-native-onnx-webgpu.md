# arunneel/maya2-native-onnx-webgpu

## Resumen

Maya 2 Native ONNX WebGPU es una conversión no oficial del modelo de texto a voz Maya 2 Native, desarrollado por Maya Research, empaquetada para ejecutarse en navegador mediante ONNX Runtime Web con aceleración WebGPU. El problema que resuelve es llevar un sistema de síntesis de voz con clonación de voz a clientes ligeros sin backend: inferencia local en Chrome sobre el hardware del usuario. La conversión corre a cargo del autor de Hugging Face `arunneel`, sin afiliación ni respaldo de Maya Research.

El repositorio ocupa 2,2 GB e incluye el backbone cuantizado a 4 bits (`lm.onnx`, con atención fusionada), un decodificador de profundidad (`d32.onnx`, 4 bits, 31 niveles desenrollados con muestreo interno para generar un marco de 80 ms), tablas de embeddings de texto (4 bits) y audio (8 bits), y los componentes auxiliares `mimi_enc`, `mimi_dec`, `ecapa` y `speaker` sin modificar respecto a la conversión `moonbox-dev/maya2-native-ONNX`. Cubre 12 idiomas, con foco en lenguas índicas más inglés.

La relevancia actual está en la combinación de tres factores: clonación de voz, cobertura multilingüe de lenguas índicas y ejecución en navegador. Según el autor, en un Apple M4 Pro con Chrome alcanza aproximadamente 1,8 veces el tiempo real, con una pérdida de precisión leve atribuida a la cuantización. No se publican datos de arquitectura del modelo base, número de parámetros ni ventana de contexto en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible para el modelo base; el paquete contiene un backbone (`lm.onnx`) con atención fusionada, un decodificador de profundidad (`d32.onnx`) y los módulos `mimi_enc`, `mimi_dec`, `ecapa` y `speaker` |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits en backbone, decodificador de profundidad y embeddings de texto; 8 bits en embeddings de audio; módulos auxiliares sin cuantizar segun la model card |
| Idiomas soportados | as, bn, en, gu, hi, kn, ml, mr, or, pa, ta, te (12 idiomas) |
| Licencia | Apache-2.0 y CC-BY-4.0 combinadas (`apache-2.0-and-cc-by-4.0`), con ficheros `NOTICE` y `LICENSE` |
| Formato de pesos | ONNX (`lm.onnx`, `d32.onnx`) más tablas binarias cuantizadas (`text_q4.bin`, `text_scale.bin`, `audio_q8.bin`, `audio_scale.bin`, `small.bin`) |
| Tamano del repositorio | 2,2 GB |
| Pipeline | Text-to-speech con clonación de voz |
| Modelo base | `maya-research/maya2-native` (relación: cuantizado) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo original ni su proceso de entrenamiento, número de tokens, composición del dataset o uso de RLHF/DPO. Lo que sí detalla es el desglose del paquete ONNX: un backbone `lm.onnx` cuantizado a 4 bits con atención fusionada; un decodificador de profundidad `d32.onnx` que genera un marco de audio de 80 ms con 31 niveles desenrollados y muestreo dentro del grafo, también a 4 bits; y tablas de embeddings separadas para texto (4 bits) y audio (8 bits), junto con `small.bin`, que agrupa la normalización de entrada de audio, el vector de fin de audio y los filtros mel.

Los módulos `mimi_enc`, `mimi_dec`, `ecapa` y `speaker` provienen de la conversión previa `moonbox-dev/maya2-native-ONNX` y no se han modificado. Por los nombres y las licencias declaradas, el códec Mimi de Kyutai actúa en la parte de codificación y decodificación de audio, mientras que ECAPA-TDNN de SpeechBrain se emplea en la rama de embeddings de hablante, presumiblemente para la clonación de voz. No se dispone de detalles sobre innovaciones técnicas adicionales del modelo base, como decodificación especulativa o mecanismos de atención lineal.

## Capacidades

- Síntesis de voz (text-to-speech) con salida en audio a partir de texto.
- Clonación de voz a partir de un hablante de referencia, usando los módulos `ecapa` y `speaker` incluidos en el paquete.
- Cobertura multilingüe de 12 idiomas: asamés, bengalí, inglés, guyaratí, hindi, canarés, malayalam, maratí, oriya, punyabí, tamil y telugú.
- Ejecución en navegador mediante ONNX Runtime Web con WebGPU, sin servidor de inferencia.
- Inferencia en streaming a nivel de marco de 80 ms mediante el decodificador de profundidad `d32.onnx`.
- No se documentan capacidades de tool calling, agentes, razonamiento multietapa, visión, audio de entrada distinto del hablante de referencia ni modo de pensamiento.

## Casos de uso

- Lectura por voz de contenido web en el propio cliente: integrar los ficheros ONNX en una aplicación web con ONNX Runtime Web permite sintetizar texto sin enviar datos a un servidor, algo útil para privacidad y para reducir costes de backend.
- Accesibilidad en navegador: convertir artículos, formularios o avisos en audio para usuarios con discapacidad visual, aprovechando el rendimiento medido de aproximadamente 1,8 veces el tiempo real en Apple M4 Pro.
- Aplicaciones educativas multilingües para lenguas índicas: generar narraciones en hindi, bengalí, tamil, telugú, canarés, malayalam, maratí, guyaratí, punyabí, oriya y asamés con un único paquete de modelo.
- Prototipado de asistentes de voz offline: usar la clonación de voz con permiso del hablante para construir demos de asistentes personales que funcionan sin conexión en el navegador.
- Doblaje o locución de contenido corto: generar pistas de voz con una voz de referencia autorizada para vídeos o presentaciones, avisando en todo momento de que la voz es sintética.
- Investigación en TTS en dispositivos cliente: comparar la precisión del backbone a 4 bits frente al modelo original y medir el impacto de la cuantización en la calidad percibida.
- Pruebas de integración de WebGPU: validar el comportamiento de ONNX Runtime Web con grafos cuantizados y decodificadores de profundidad desenrollados en Chrome.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento es una medición cualitativa del autor: aproximadamente 1,8 veces el tiempo real en un Apple M4 Pro con Chrome, con una pérdida de precisión leve atribuida a la cuantización respecto al modelo original.

## Requisitos de hardware

- Tamaño del paquete de pesos: 2,2 GB en disco, lo que implica una huella de memoria en el orden de gigabytes durante la carga completa en el navegador (sin cifra exacta publicada).
- VRAM estimada: no disponible. Al ejecutarse vía WebGPU en navegador comparte memoria con el sistema; no se publican cifras de VRAM ni de memoria unificada requerida.
- GPU recomendadas: no se especifican. La única referencia del autor es un Apple M4 Pro con Chrome.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; depende del soporte de WebGPU del navegador y del backend gráfico del sistema.
- Opciones de despliegue: ONNX Runtime Web con WebGPU en Chrome. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, dado que el formato es ONNX orientado a navegador.
- Latencia y throughput: aproximadamente 1,8 veces el tiempo real en Apple M4 Pro con Chrome; no hay más mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `arunneel/maya2-native-onnx-webgpu` | TTS con clonación de voz, ONNX para WebGPU | 2,2 GB de repo (cuantización 4/8 bits) | 12 | Apache-2.0 y CC-BY-4.0 | Hugging Face, 0 descargas, 0 likes |
| `maya-research/maya2-native` | TTS con clonación de voz (modelo original) | No disponible | No disponible | Apache-2.0 segun la model card | Hugging Face |
| `moonbox-dev/maya2-native-ONNX` | TTS con clonación de voz, ONNX (sin cuantizar los auxiliares) | No disponible | No disponible | No disponible | Hugging Face |

No se han identificado otros modelos comparables en la información disponible más allá de las dos variantes de Maya 2 Native citadas en la model card.

## Limitaciones y advertencias

- Conversión no oficial: el autor indica explícitamente que no está afiliado ni respaldado por Maya Research.
- La cuantización a 4 bits del backbone y del decodificador de profundidad y a 8 bits de los embeddings de audio reduce ligeramente la precisión frente al modelo original, según el propio autor.
- No se detalla la arquitectura del modelo base, el número de parámetros, la longitud de contexto ni los datos de entrenamiento, lo que dificulta evaluar riesgos de sesgo y alucinación en la síntesis.
- Riesgo de uso indebido de la clonación de voz: la model card exige clonar solo voces con permiso del hablante y avisar a la audiencia de que el audio es sintético.
- Licencia compuesta: Apache-2.0 se aplica a Maya 2 Native y ECAPA-TDNN, y CC-BY-4.0 al códec Mimi de Kyutai; el uso comercial requiere cumplir ambas condiciones, incluida la atribución, según `NOTICE` y `LICENSE`.
- Ejecución en navegador sujeta a la disponibilidad de WebGPU en el navegador y en el sistema operativo; no se documentan alternativas de respaldo en CPU.
- No hay métricas objetivas de calidad de audio (MOS, WER sobre ASR inverso, similitud de hablante) ni benchmarks publicados.
- El repositorio no tiene descargas ni likes en el momento de la consulta, lo que reduce la evidencia comunitaria sobre su estabilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/arunneel/maya2-native-onnx-webgpu
- Modelo base: https://huggingface.co/maya-research/maya2-native
- Conversión ONNX previa: https://huggingface.co/moonbox-dev/maya2-native-ONNX
- Fichero de licencias y atribuciones: https://huggingface.co/arunneel/maya2-native-onnx-webgpu/blob/main/NOTICE
