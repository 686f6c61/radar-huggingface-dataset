# edbrdi/bouture

## Resumen

Bouture es un modelo de síntesis de voz (text-to-speech) en francés desarrollado por edbrdi, diseñado para clonar una voz a partir de unos segundos de grabación y ejecutarse íntegramente en el navegador mediante WebAssembly. Con solo 610.205 parámetros (145 de ellos en el sintetizador), el modelo prioriza la ligereza extrema sobre la fidelidad: el archivo de pesos `bouture.alk` ocupa 841 KB en int8 y el conjunto completo, incluyendo el motor WebAssembly y la huella de voz, cabe en 1,8 MB.

El modelo es un recorte de Brindille y se apoya en la librería `alkove` (motor de inferencia on-device del mismo autor) junto con dos componentes auxiliares: Timbre 1 para la huella de voz y Lex 1 para la pronunciación en francés. No emplea vocoder neuronal: la red predice tono, sonoridad y envolventes espectrales, y un sintetizador armónico más ruido genera la forma de onda. Su relevancia radica en demostrar qué capacidades de clonación de voz caben en un presupuesto de menos de 2 MB, sin servidor, sin ONNX Runtime y sin GPU, a una velocidad de aproximadamente 20 veces el tiempo real en WebAssembly monohilo.

El propio autor lo describe explícitamente como un experimento y no como un clonador de producción: conserva el timbre general y el tono de la voz de referencia, pero no permite suplantar a una persona.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal pequeña (codificador, flujo de prosodia y decodificador) con sintetizador armónico más ruido; sin vocoder neuronal |
| Parámetros totales | 610.205 (145 en el sintetizador) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (referencia de audio de 3 s mínimo, 10-15 s recomendado) |
| Tipos de cuantización | int8 (pesos en `bouture.alk`) |
| Idiomas soportados | Francés |
| Licencia | Apache-2.0 |
| Formato de pesos | `.alk` (formato propio del motor Alkove); no hay pesos ONNX ni PyTorch |

## Arquitectura y entrenamiento

Bouture consta de cuatro planes de red (voz, codificador, flujo de prosodia y decodificador) que operan sobre una representación de la voz de referencia. La clonación funciona en dos fases: primero se analiza una grabación de referencia para extraer la huella de voz de Timbre 1, el tono mediano, la tasa de sílabas, el rango melódico y las pausas; después, una red pequeña convierte esas medidas en términos de voz que modulan el codificador y cada capa del decodificador, desplazan el tono, colorean las envolventes espectrales y condicionan un flujo de prosodia que dibuja la duración y el tono de cada sonido. No se conserva ninguna palabra de la referencia.

La síntesis de la forma de onda corre a cargo de un sintetizador armónico más ruido que renderiza la salida a 24.000 Hz mono, sin vocoder neuronal. La arquitectura de la red y del sintetizador está tomada de AuroraTTS-100K (AuroraAI-Research, Apache-2.0). No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. El procesamiento de texto en francés se apoya en Lex 1 y en el diccionario de Brindille (`fr.dict.bin`), derivado del diccionario francés del Montreal Forced Aligner (CC BY 4.0) con géneros de sustantivos procedentes de Wiktionary (CC BY-SA 4.0).

## Capacidades

- Síntesis de voz en francés a 24.000 Hz mono.
- Clonación de voz a partir de una referencia de 3 segundos mínimo (10-15 s de habla limpia recomendado), con cualquier frecuencia de muestreo.
- Gestión de múltiples voces: `addReference` devuelve el índice de la voz y `use(i)` permite alternar entre las voces añadidas.
- Control de velocidad de habla mediante el parámetro `speed` de `speak(text, speed)`.
- Ejecución íntegra en el navegador mediante WebAssembly (632 KB, 228 KB gzip), sin servidor.
- Análisis de la referencia para extraer tono mediano, tasa de sílabas, rango melódico y pausas.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada más allá de la referencia de voz.

## Casos de uso

- Demostración educativa de TTS on-device: el modelo permite mostrar en una página web cómo se clona una voz y se sintetiza habla sin backend, gracias a que todo el pipeline (motor, pesos y huella de voz) cabe en 3,8 MB de página (2,9 MB gzip).
- Prototipado de interfaces de accesibilidad en francés: lectura de texto en el navegador con una voz personalizada del usuario, sin enviar datos a un servidor, aprovechando la licencia Apache-2.0 y la ausencia de dependencias externas.
- Pruebas de concepto de clonación de voz en dispositivos con recursos muy limitados: con 841 KB de pesos en int8 y ejecución a ~20 veces el tiempo real en WebAssembly monohilo, es viable en entornos donde no cabe un clonador de cientos de MB.
- Investigación sobre arquitecturas TTS ultraligeras: el modelo sirve como referencia reproducible (610.205 parámetros, sintetizador armónico más ruido sin vocoder) para estudiar el compromiso entre tamaño y calidad de voz.
- Generación de voces de marcador de posición en prototipos de videojuegos o aplicaciones web en francés: permite disponer de una voz con timbre y tono consistentes durante el desarrollo sin depender de servicios externos.
- Evaluación de la librería Alkove y de sus componentes Timbre 1 y Lex 1: Bouture actúa como caso de integración completa del motor WebAssembly con huella de voz y pronunciación francesa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento proporcionados por el autor son de velocidad: aproximadamente 20 veces el tiempo real en WebAssembly monohilo, con una referencia de 14 segundos analizada en 0,7 segundos (Apple M1 Max, Node).

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en CPU mediante WebAssembly, sin GPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier dispositivo con navegador capaz de ejecutar WebAssembly (632 KB, 228 KB gzip); el conjunto de la página ocupa 3,8 MB (2,9 MB gzip), Lex incluido.
- Opciones de despliegue: motor Alkove compilado a WebAssembly, cargado desde JavaScript con `Bouture.load('./')`; no hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: ~20 veces el tiempo real en WebAssembly monohilo; análisis de una referencia de 14 s en 0,7 s (Apple M1 Max, Node).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / referencia | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bouture | 610.205 (145 en el sintetizador) | Referencia de 3 s mínimo, 10-15 s recomendado | ~20× tiempo real en WebAssembly monohilo | Apache-2.0 | Hugging Face (edbrdi/bouture), demo en Spaces |
| Brindille | No disponible | No disponible | No disponible | No disponible | Hugging Face (edbrdi/brindille); modelo del que Bouture es un recorte |
| AuroraTTS-100K | No disponible | No disponible | No disponible | Apache-2.0 | Hugging Face (AuroraAI-Research/AuroraTTS-100K); origen de la arquitectura de red y sintetizador |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El autor lo califica explícitamente como un experimento, no como un clonador de producción: conserva la familia de timbre y el tono, no la identidad de la persona.
- El sonido es zumbante ("buzzy"), especialmente en voces graves.
- Las voces alejadas de las de entrenamiento (niños, voces muy agudas o muy graves, acentos marcados) producen clones peores.
- El ritmo de lectura solo sigue aproximadamente el de la referencia, porque se estima a partir de su energía y tono.
- Una referencia con ruido, música o una segunda voz empeora el clon.
- Solo procesa texto en francés, mediante las reglas de texto de Alkove, igual que Brindille.
- Los pesos están en formato `.alk`, exclusivo del motor Alkove: no hay pesos ONNX ni PyTorch, lo que impide usarlo con otros runtimes.
- Licencia Apache-2.0 para el modelo, el módulo WebAssembly, `bouture.js` y la página; `model/fr.dict.bin` deriva del diccionario francés del Montreal Forced Aligner (CC BY 4.0) e incluye géneros de sustantivos de Wiktionary (CC BY-SA 4.0), con avisos completos en `NOTICE`.
- Uso responsable: clonar solo la propia voz o la de alguien que haya dado su consentimiento; no usar el modelo para suplantar, engañar o acosar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/edbrdi/bouture
- Demo en Spaces: https://huggingface.co/spaces/edbrdi/bouture
- Motor Alkove: https://github.com/alkove-ai/alkove
- Modelo Brindille: https://huggingface.co/edbrdi/brindille
- Timbre 1: https://huggingface.co/alkove-ai/alkove-timbre-1
- Lex 1: https://huggingface.co/alkove-ai/alkove-lex-1
- AuroraTTS-100K: https://huggingface.co/AuroraAI-Research/AuroraTTS-100K
- Pocket TTS (Kyutai): https://github.com/kyutai-labs/pocket-tts
- Dataset Vibravox: https://huggingface.co/datasets/Cnam-LMSSC/vibravox
