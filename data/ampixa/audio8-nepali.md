# ampixa/audio8-nepali

## Resumen

Eka (audio8-nepali) es un modelo de síntesis de voz (text-to-speech) en nepalí desarrollado por Ampixa como fine-tune del modelo base Audio8-TTS-Preview-0.1b. Su propósito es generar habla natural en nepalí con clonación de voz a partir de unos pocos segundos de audio de referencia, evitando el acento hindi que arrastran otros sistemas entrenados mayoritariamente en lenguas índicas. El checkpoint principal de la release es eka-ft-v7, con una variante eka-ft-v9 que prioriza la precisión de pronunciación sobre el parecido de la voz.

El generador tiene 169,8 millones de parámetros, lo que lo sitúa en la mitad del tamaño de Swar (337M) y en un cuarto de OmniVoice (613M), y está empaquetado en ONNX INT8 para ejecutarse en CPU de portátil sin GPU ni PyTorch. El repositorio incluye los pesos en safetensors además de los artefactos ONNX y el runtime necesario.

Es relevante porque demuestra que un ajuste fino bien dirigido sobre un modelo base pequeño puede reducir drásticamente el error de carácter en nepalí (del 92,0% al 13,8% en NepTTS-Bench) manteniendo el mismo coste computacional, y porque publica benchmarks comparativos frente a modelos de mayor tamaño con métricas automáticas de naturalidad y de fuga de pronunciación hindi.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de TTS con generador de 170M parámetros; se distribuye en ONNX) |
| Parametros totales | 169.779.904 (generador) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX INT8 (builds para CPU); safetensors en precisión original |
| Idiomas soportados | nepalí (ne) |
| Licencia | audio8-community-license-v1.0 (etiquetada como "other") |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

No se detalla en la información disponible la arquitectura interna del generador más allá de su tamaño (170M parámetros) y de que el modelo base es Audio8-TTS-Preview-0.1b, un sistema de TTS con capacidad de clonación de voz zero-shot. El pipeline declarado es text-to-speech y la librería de referencia es onnxruntime, con artefactos ONNX INT8 destinados a inferencia en CPU. El repositorio incluye un directorio `runtime/`, voces predefinidas en `voices/` y ejemplos en `examples/`.

El entrenamiento consistió en un ajuste fino supervisado por oleadas: la release documenta nueve checkpoints (eka-ft-v1 a eka-ft-v9). La wave 1 usó 318,8 horas de audio supervisado (checkpoint en el paso 6000) y la wave 2 amplió a 575 horas (checkpoint en el paso 3000). No se especifica en la información proporcionada si hubo RLHF, DPO u otras fases de alineación, ni la composición exacta del dataset más allá del volumen de horas. La innovación principal es el ajuste específico para nepalí que corrige la deriva hacia pronunciación hindi del modelo base, medida con un "Hindi Leak Scorer" propio de Ampixa.

## Capacidades

- Síntesis de voz en nepalí a partir de texto, con salida de audio en formato WAV.
- Clonación de voz zero-shot: basta con 4 a 10 segundos de audio de una persona y la transcripción exacta de lo que dice en esa muestra.
- Voz incorporada por defecto (hablante 0546 de OpenSLR 43) para uso sin referencia.
- Dos checkpoints con compromisos distintos: eka-ft-v7 prioriza el parecido con la voz de referencia; eka-ft-v9 prioriza la precisión de palabras y pronunciación.
- Modo streaming experimental (`--stream`, `--play`) que entrega audio por fragmentos durante la generación.
- Ejecución en CPU sin GPU, sin PyTorch y sin cuenta, mediante ONNX Runtime.
- Control de semilla (`--seed`) para reproducibilidad y para evitar frases vacías o desbordadas.
- No se documenta soporte de tool calling, agentes, visión ni audio de entrada más allá de la referencia de voz.

## Casos de uso

- Lectura de textos largos en nepalí: el modelo convierte párrafos completos en audio (se midió RTF 1,18 en un párrafo de 39 segundos en un Apple M3 Pro con 4 hilos), adecuado para audiolibros, artículos o documentación accesible.
- Anuncios y avisos institucionales: con eka-ft-v9, que minimiza errores de palabra, encaja en locuciones donde una palabra mal pronunciada es peor que un timbre ligeramente distinto.
- Clonación de voz para creadores de contenido: a partir de 4-10 segundos de muestra se puede generar narración con la voz del propio autor, útil para doblaje o vídeos en nepalí.
- Accesibilidad y lectores de pantalla: al ejecutarse en CPU de portátil con ONNX INT8, puede integrarse en aplicaciones de escritorio o navegador sin dependencia de GPU.
- Atención al cliente automatizada en nepalí: la síntesis permite respuestas habladas en centros de contacto o asistentes telefónicos, con la ventaja de una pronunciación menos contaminada por el hindi.
- Prototipado rápido de interfaces de voz: el ejemplo `examples/speak.py` y el modo streaming permiten validar experiencias conversacionales en local antes de invertir en infraestructura.
- Localización de contenido educativo: generación de material audio en nepalí para cursos y tutoriales, con la opción de mantener una voz consistente mediante la referencia.

## Benchmarks y rendimiento

Resultados publicados por el autor en NepTTS-Bench (205 frases) y en su Hindi Leak Scorer:

| Modelo | Parámetros del generador | UTMOS ↑ | SCOREQ ↑ | Hindi leak flags ↓ |
|---|---|---|---|---|
| Eka (eka-ft-v7) | 170M | 4,07 | 4,50 | 18 / 103 |
| Eka (eka-ft-v9) | 170M | 4,02 | 4,48 | 15 / 103 |
| OmniVoice | 613M | 4,02 | 4,17 | 34 / 104 |
| VoxCPM2 | 2,31B | 3,91 | 4,07 | 55 / 91 |
| Swar | 337M | 3,88 | 4,36 | 36 / 100 |
| Audio8 stock (base) | 170M | 3,67 | 4,22 | no ejecutado |

Frente al modelo base Audio8, el error de carácter en NepTTS-Bench bajó del 92,0% al 13,8% y en el banco de clonación Naamche del 84,5% al 8,8%. En 20 frases públicas de NepTTS-Bench con la voz incorporada y la misma semilla, los builds de CPU obtuvieron 12,5% (v7) y 10,2% (v9) de error de carácter según el reconocedor MMS; v9 fue mejor en 10 frases, peor en 6 y empató en 4.

Rendimiento medido: RTF 1,18 en Apple M3 Pro con 4 hilos sobre un párrafo de 39 segundos. En streaming con fragmentos por defecto de 48 frames (unos 2,2 s), una frase de 5,5 s de audio produjo el primer audio a los 4,5 s y terminó en 11,4 s (frente a 7,7 s sin streaming); un párrafo de 13,9 s dio primer audio a los 4,9 s y terminó en 34,6 s (frente a 16,3 s sin streaming).

## Requisitos de hardware

- VRAM: no requiere GPU; el build ONNX INT8 está pensado para CPU. El paquete completo de descarga ronda 1,6 GB y cada modelo por separado unos 820 MB.
- GPU recomendadas: no se documentan; el modelo está optimizado para CPU. No se proporcionan cifras de VRAM para inferencia en GPU.
- CPU: funciona en portátiles; se midió en Apple M3 Pro con 4 hilos. Advertencia conocida: en un Intel i5-10400 (AVX2 sin VNNI) el build INT8 produjo audio defectuoso en la mayoría de frases de prueba, por lo que debe validarse en cada CPU antes de confiar en él.
- Despliegue: ONNX Runtime 1.23.2 con numpy < 2.5, soundfile, scipy, tokenizers y huggingface_hub; scripts de ejemplo `examples/speak.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: RTF 1,18 en M3 Pro con 4 hilos; las frases cortas tardan más por segundo de audio porque procesan primero el prompt de voz. El streaming en CPU de portátil aún no es fluido.

## Comparativa con modelos similares

| Modelo | Parámetros | UTMOS | SCOREQ | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eka (audio8-nepali) | 170M | 4,07 | 4,50 | audio8-community-license-v1.0 | Hugging Face, ONNX + safetensors |
| Swar | 337M | 3,88 | 4,36 | no disponible | no disponible en la información |
| OmniVoice | 613M | 4,02 | 4,17 | no disponible | no disponible en la información |
| VoxCPM2 | 2,31B | 3,91 | 4,07 | no disponible | no disponible en la información |

Eka es el más pequeño de los cuatro y obtiene el mejor UTMOS y SCOREQ, además del menor número de marcas de fuga hindi junto con su variante v9. La comparativa se limita a los datos publicados por el autor; no se dispone de cifras independientes para el resto de modelos.

## Limitaciones y advertencias

- El modelo solo soporta nepalí; no se documentan otros idiomas.
- Riesgo de alucinación acústica: el autor advierte que algunas frases pueden salir vacías o desbordarse, y recomienda probar otra semilla.
- Problema conocido de compatibilidad: el build INT8 genera audio defectuoso en CPUs Intel sin VNNI (probado en i5-10400); hay que validar en el hardware objetivo.
- El streaming es experimental y en CPU de portátil no es fluido: cada fragmento redecodifica unos 6 segundos de audio previo, lo que provoca pausas audibles.
- La licencia audio8-community-license-v1.0 está etiquetada como "other"; deben revisarse sus términos antes de uso comercial, ya que no se detallan en la información disponible.
- La clonación de voz exige consentimiento y plantea riesgos de suplantación; no se documentan salvaguardas técnicas en la información proporcionada.
- Los benchmarks son internos del autor (NepTTS-Bench, Hindi Leak Scorer) y no se han verificado de forma independiente.
- No se dispone de datos sobre sesgos demográficos, cobertura de dialectos del nepalí ni comportamiento con texto mixto nepalí-inglés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ampixa/audio8-nepali
- Modelo base: https://huggingface.co/Audio8/Audio8-TTS-Preview-0.1b
- Página de release de Eka: https://ampixa.com/eka/
- Blog sobre el Hindi Leak Scorer: https://ampixa.com/blog/does-a-nepali-tts-voice-still-say-it-the-hindi-way/
