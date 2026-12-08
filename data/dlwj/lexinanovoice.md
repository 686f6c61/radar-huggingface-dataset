# dlwj/lexinanovoice

## Resumen

LexiNanoVoice v3.1 es un modelo de síntesis de voz (text-to-speech) bilingüe inglés-chino desarrollado por el usuario dlwj. Se distribuye como un único fichero ONNX de 15,89 MiB (13,97 MiB comprimido con gzip) cuantizado a Q4 mediante `MatMulNBits`, diseñado específicamente para inferencia en el navegador con WebAssembly y sin servidor. El modelo integra en un solo grafo el codificador acústico, el módulo Reflow CFM, un decodificador Vocos-24k congelado y un ISTFT en FP32, produciendo directamente una forma de onda mono a 24 kHz.

La propuesta de valor es la latencia y el tamaño: en su variante S2 rinde 23,5 ms por palabra y 90,1 ms por frase en `onnxruntime-web` con 4 hilos WASM (aproximadamente 24 veces tiempo real), lo que lo hace viable para aplicaciones interactivas de pronunciación, tarjetas de vocabulario y coaching lingüístico que deben funcionar íntegramente en el cliente.

El modelo está orientado a un caso de uso muy concreto (flashcards y corrección de pronunciación EN/ZH) más que a TTS generalista. Incluye dos voces de estudio (una inglesa y otra mandarina bilingüe), soporte de entrada directa en pinyin e IPA, y utilidades auxiliares como un fonemizador en TypeScript y un léxico inglés de 178.434 entradas. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TTS neural: codificador acústico + Reflow CFM (flow matching condicional) + vocoder Vocos-24k + ISTFT FP32, empaquetado en un único grafo ONNX (`ir_version=9`) |
| Parámetros totales | no disponible (repo de 0,0 GB; solo se indica tamaño de fichero de 15,89 MiB) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada por fonemas; se recomienda fragmentar para mantener cada llamada bajo ~10 s de audio) |
| Tipos de cuantización | Q4 `MatMulNBits` (checkpoints publicados en Q4) |
| Idiomas soportados | inglés (en) y chino mandarín (zh), con mezcla bilingüe en la voz ZH |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (un solo fichero por checkpoint) |

## Arquitectura y entrenamiento

El modelo es un sistema TTS en cascada empaquetado en un único ONNX. La entrada son identificadores de fonemas (`phoneme_ids`, int64) delimitados por BOS/EOS con token 0, más un `speaker_id` y un factor de velocidad (`speed`, float32, rango 0,75–1,35). El grafo contiene el codificador acústico, un módulo Reflow CFM (flow matching condicional) que genera el mel, un vocoder Vocos-24k congelado y una ISTFT en FP32, y devuelve directamente la forma de onda a 24 kHz. El número de pasos de Reflow es configurable por checkpoint: S1 (1 paso, "Turbo"), S2 (2 pasos, recomendado) y S4 (4 pasos, máxima calidad cepstral).

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Sí menciona paridad exacta con `misaki.en` para el léxico inglés y describe el fonemizador incluido, que cubre pinyin directo, IPA directo, G2P EN+ZH y reglas de sandhi del mandarín (variantes de `一`, `不`, secuencias 3+3, erhua y tono neutro). La innovación destacable es la integración de todo el pipeline en un solo fichero cuantizado a Q4 que cabe en 13,97 MiB comprimido y se ejecuta en WASM.

## Capacidades

- Síntesis de voz a partir de texto en inglés y chino mandarín, con salida de audio mono a 24 kHz en float32.
- Entrada directa por fonemas: pinyin (por ejemplo `di4 yi1 ming2`) e IPA (por ejemplo `/ˈθɜːrəli/`), útil para control exacto de pronunciación en flashcards.
- Fonemización EN+ZH incluida (`phonemizer.ts`), con reglas de sandhi del mandarín (variantes de `一` y `不`, secuencias 3+3, erhua, tono neutro).
- Léxico inglés compacto de 178.434 entradas (`us_lexicon.json`) para G2P instantáneo sin WASM en navegador.
- Enrutado de voz por `speaker_id`: voz 0 (`lexi_en`, solo inglés americano) y voz 1 (`lexi_zh`, mandarín nativo con inglés embebido inteligible).
- Soporte de code-switching mediante voz única (ZH dominante) o división por tramos con pausa de 45 ms y fundido coseno de 8 ms.
- Control de velocidad de habla entre 0,75 y 1,35.
- Ejecución íntegra en cliente (navegador) mediante `onnxruntime-web` y WASM, sin servidor.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Tarjetas de vocabulario con audio en el navegador: la aplicación envía los fonemas de cada palabra al modelo y reproduce la pronunciación sin backend, con 23,5 ms por palabra en WASM de 4 hilos, lo que permite audio instantáneo al voltear la tarjeta.
- Corrección de pronunciación de inglés: usando entrada IPA directa, la app puede sintetizar la pronunciación objetivo exacta de una palabra y compararla con la del alumno, sin depender de un diccionario de audio pregrabado.
- Aprendizaje de mandarín con tonos: la voz ZH y las reglas de sandhi (variantes de `一`/`不`, 3+3, erhua) permiten generar audio correcto de frases con cambios tonales que los diccionarios estáticos suelen errar.
- Aplicaciones educativas offline o de bajo coste: al pesar 13,97 MiB comprimidos y ejecutarse en WASM, el modelo puede cachearse y funcionar sin conexión ni servidor, adecuado para PWA y entornos con conectividad limitada.
- Lectura de frases bilingües en material didáctico: para párrafos con términos técnicos en inglés dentro de texto chino se usa la voz 1 en modo voz única, evitando saltos de timbre.
- Prototipado rápido de interfaces de voz: el contrato ONNX simple (tres entradas, una salida) y el ejemplo en TypeScript permiten integrar TTS en demos web en minutos.
- Herramientas de accesibilidad en navegador: lectura en voz alta de contenido EN/ZH en páginas web sin enviar texto a un servidor, con control de velocidad para distintos usuarios.

## Benchmarks y rendimiento

La model card incluye una comparación frente a NanoVoice v6 (`dlwj/nanovoice-10m`) sobre un benchmark propio de 42 ítems de pronunciación de flashcards (20 EN, 20 ZH, 2 frases con code-switching), medido con ASR y ejecución en WASM de 4 hilos. No se aportan resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.), que no aplican a un modelo TTS.

| Métrica | NanoVoice v6 | LexiNanoVoice v3.1 (S2) | Delta |
|---|---|---|---|
| Tamaño (bruto / gz) | 17,63 / 15,47 MiB | 15,89 / 13,97 MiB | -10% |
| Latencia por palabra (4T WASM) | 38,6 ms | 23,5 ms | 1,64× más rápido |
| Latencia por frase (4T WASM) | 158,1 ms | 90,1 ms | 1,75× más rápido |
| ASR estricto / norm. tradicional (42 ítems) | 38,1% / 40,5% | 59,5% / 66,7% | +26,2 pts |
| ASR estricto EN (20 ítems) | 40,0% | 70,0% | +30,0 pts |
| ASR estricto / norm. ZH (20 ítems) | 40,0% / 45,0% | 55,0% / 70,0% | +25,0 pts |
| Voces | 8 bilingües (4M/4F) | 2 de estudio (F: 0=EN, 1=ZH+mezcla) | NV6 gana en variedad |

Rendimiento por checkpoint (4T WASM, palabra / frase):

| Checkpoint | Pasos Reflow | Bruto / gz | Palabra / Frase | ASR estricto / norm. |
|---|---|---|---|---|
| S2 (recomendado) | 2 | 15,89 / 13,97 MiB | 23,5 / 90,1 ms | 59,5% / 66,7% |
| S1 (Turbo) | 1 | 15,88 / 13,97 MiB | 20,1 / 79,2 ms | 59,5% / 66,7% |
| S4 (máx. pasos) | 4 | 15,92 / 13,97 MiB | 27,3 / 110,2 ms | 57,1% / 64,3% |

## Requisitos de hardware

- VRAM: no aplica en el escenario objetivo; el modelo se ejecuta en navegador vía WASM y ocupa unos 15,89 MiB en memoria (13,97 MiB comprimido).
- GPU: no requiere GPU. La model card solo documenta ejecución con `onnxruntime-web` en WASM; no se detallan aceleradores (WebGPU, CUDA) ni requisitos de GPU dedicada.
- Consumer GPU: irrelevante para el caso de uso; el modelo está pensado para CPU del cliente vía WASM.
- Despliegue: `onnxruntime-web` con `executionProviders: ['wasm']`; se recomienda activar `crossOriginIsolated` para usar hasta 4 hilos (`numThreads`), degradando a 1 hilo en su defecto.
- Latencia: 23,5 ms por palabra y 90,1 ms por frase en S2 con 4 hilos WASM (S1: 20,1 / 79,2 ms; S4: 27,3 / 110,2 ms). Se indica aproximadamente 24 veces tiempo real en S2.
- Fragmentación: dividir el texto en límites de frase (`. ! ? 。 ！ ？`) para que cada llamada ONNX no supere ~10 s de audio.

## Comparativa con modelos similares

| Modelo | Enfoque | Tamaño | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| LexiNanoVoice v3.1 | TTS ONNX Q4 para navegador (WASM) | 15,89 MiB bruto / 13,97 MiB gz | EN, ZH | Apache 2.0 | 2 voces; 23,5 ms/palabra en 4T WASM |
| NanoVoice v6 (`dlwj/nanovoice-10m`) | TTS ONNX para navegador | 17,63 / 15,47 MiB | EN, ZH | no disponible en la información | 8 voces; 38,6 ms/palabra; peor ASR en el benchmark del autor |
| Otros TTS pequeños tipo Piper (p. ej. voces VITS) | TTS ONNX para edge | variable, típicamente decenas de MiB | múltiples | MIT (según variante) | no disponible en la información proporcionada |

La comparación con alternativas externas al repositorio no está cubierta en la información disponible; solo se documenta el contraste con NanoVoice v6.

## Limitaciones y advertencias

- Solo dos voces de estudio, ambas femeninas; NanoVoice v6 ofrecía 8 voces bilingües, por lo que la variedad de timbres es limitada.
- `speaker_id = 0` es estrictamente inglés: enviar tokens en mandarín a esa voz produce salida corrupta. Es un contrato que la aplicación debe respetar.
- El ASR estricto del benchmark propio es del 59,5% (66,7% con normalización tradicional) en 42 ítems; es un benchmark reducido y autoevaluado, no un conjunto estándar, y la inteligibilidad no es perfecta.
- El modelo está orientado a palabras y frases cortas; para párrafos largos hay que fragmentar y, en code-switching, coser tramos con pausa y fundido, lo que añade complejidad de integración.
- No se documentan sesgos lingüísticos, de acento o de género más allá de la limitación a dos voces femeninas; tampoco se detallan los datos de entrenamiento, lo que impide evaluar sesgos de origen.
- Riesgo de alucinación acústica o pronunciación incorrecta en palabras fuera del léxico o en fonemas mal formados; el fonemizador incluido mitiga parte del problema pero no lo elimina.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar que el vocoder Vocos-24k congelado y el léxico derivado de `misaki.en` mantienen licencias compatibles; la model card no lo detalla.
- No hay soporte documentado de GPU, WebGPU ni de tool calling; el alcance es exclusivamente TTS en WASM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dlwj/lexinanovoice
- Demo interactiva (Space): https://huggingface.co/spaces/dlwj/lexinanovoice
- Modelo predecesor NanoVoice v6: https://huggingface.co/dlwj/nanovoice-10m
