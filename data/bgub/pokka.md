# bgub/pokka

## Resumen

Pokka 1.1 es una familia de modelos de texto a voz (TTS) multilingüe desarrollada por bgub, publicada en Hugging Face con licencia Apache 2.0. Cubre 25 idiomas con clonación de voz zero-shot a partir de grabaciones de 5 a 10 segundos y 40 voces de estudio preincluidas. Se distribuye en dos tamaños: Pokka (421M parámetros, 497 MB en Q8) y Pokka Mini (91M de backbone, 120M con vocoder, 162 MB en Q8).

Su rasgo diferencial es el runtime: una única implementación en Rust con backends nativos para Metal, WebGPU, CPU SIMD y WASM en navegador, sin dependencia de PyTorch ni MLX durante la inferencia. El paquete incluye el transformer Q8, la cabeza flow matching Q8_64, el vocoder Pokka Vocos Q8, el codificador de voz Mimi en FP16, el tokenizador, un etiquetador POS en Rust puro para heterónimos del inglés y diccionarios de pronunciación.

La relevancia de la versión 1.1 está en la mejora de la clonación zero-shot y en la eficiencia: alcanza 75,4× tiempo real en Metal con Pokka Mini (15,1 ms de TTFA) y 24,6× con Pokka completo, lo que lo hace apto para aplicaciones locales y en dispositivo sin llamadas a la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con cabeza de flow matching (Q8_64), vocoder Pokka Vocos y codificador de voz Mimi |
| Parametros totales | 421M (Pokka) / 91M backbone y 120M con vocoder (Pokka Mini) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (segmentacion automatica por frases en `tts.generate` / `tts.stream`) |
| Tipos de cuantizacion | Q8 (transformer, cabeza flow Q8_64, vocoder Q8); FP16 en el codificador de voz Mimi; FP32 en checkpoints PyTorch canonicos |
| Idiomas soportados | 25: en, es, fr, de, it, pt, ru, ar, zh, ja, ko, hi, cs, uk, fa, tr, id, pl, nl, vi, yue, sv, ur, th, bn (Pokka Mini: 15 principales) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, con bundles Q8 empaquetados para el runtime Rust |

## Arquitectura y entrenamiento

Pokka combina un transformer de 421M parámetros (o 91M en la variante Mini) con una cabeza de flow matching para generar latentes de voz, un vocoder Pokka Vocos que convierte esos latentes en audio y un codificador de voz Mimi en FP16 para la clonación. El frontend de pronunciación es determinista y sin componentes GPL: normaliza números, divisas, fechas, unidades y abreviaturas en los 25 idiomas, e incluye un etiquetador POS de perceptrón promediado en Rust (1,29 MB) con un 98,9 % de precisión en heterónimos sobre 731 casos de Misaki y 0,005 ms de sobrecarga.

El entrenamiento de la versión 1.1 incorpora destilación desacoplada de voz y texto con `B=1` y Flow-DPO sobre recortes de 10 segundos. Según la model card, esto eleva la similitud WavLM-Large en Seed-TTS-Eval EN (N=128) en +0,0333 en Pokka (de 0,5343 a 0,5676) y +0,0409 en Pokka Mini (de 0,4946 a 0,5355), además de +0,146 de UTMOS en ocho idiomas no ingleses sin topes. El codificador de voz acepta grabaciones de hasta 30 segundos, recorta silencios con VAD en Rust y empaqueta hasta 10 segundos de habla activa. En textos largos, el chunk 0 se mantiene corto para reducir el TTFA y las frases siguientes se fusionan con `merge_after_0` para evitar saltos de tono y volumen.

## Capacidades

- Síntesis de voz multilingüe en 25 idiomas, incluidas variantes `en-US`, `en-GB`, `en-AU`, `pt-BR`, `pt-PT` y cinco variedades de árabe.
- Clonación de voz zero-shot a partir de grabaciones de 5 a 10 segundos, con recorte automático de silencios en clips de hasta 30 segundos y clonación entre idiomas.
- 40 voces de estudio preincluidas y precodificadas.
- Streaming de baja latencia con segmentación automática por frases.
- Normalización de texto determinista: números, divisas, fechas de calendario, códigos de unidades y abreviaturas.
- Etiquetado POS de heterónimos en inglés mediante perceptrón promediado en Rust.
- Ejecución en Metal (Apple Silicon), WebGPU, CPU SIMD y WASM SIMD128 en navegador.
- No incluye control de emociones teatrales, canto ni efectos de sonido no verbales.

## Casos de uso

- Lectura de artículos y libros en local: el modelo procesa párrafos largos mediante segmentación por frases y mantiene la continuidad de tono y volumen con `merge_after_0`, lo que resulta adecuado para convertir texto extenso a audio sin infraestructura en la nube.
- Asistentes de voz en dispositivo: con 15,1 ms de TTFA en Pokka Mini sobre Metal y 143 MB de bundle WASM, se puede integrar en aplicaciones de escritorio y navegador para respuestas habladas en tiempo real.
- Accesibilidad y lectura de pantalla: el soporte de 25 idiomas y la normalización determinista de números, fechas y unidades facilitan la locución fiable de contenido heterogéneo.
- Clonación de voz para contenido personalizado: a partir de una grabación de 5 a 10 segundos se puede generar una voz consistente para podcast, audiolibros o avisos internos, con codificación de voz en unos 7,6 ms en Metal.
- Localización de productos y aplicaciones: la cobertura de variantes regionales (`en-GB`, `pt-BR`, cinco variedades de árabe) permite generar locuciones adaptadas a mercado sin contratar voces por idioma.
- Sistemas embebidos y edge: las 9,7× tiempo real en CPU puro con Pokka y las 39,7× con Pokka Mini habilitan despliegues sin GPU en Raspberry Pi o servidores modestos.
- Generación de voz en navegador sin servidor: el backend WASM SIMD128 con bundle de 143 MB permite TTS íntegramente en cliente, lo que reduce costes y evita enviar texto a terceros.

## Benchmarks y rendimiento

| Metrica | Pokka 1.1 | Pokka Mini 1.1 |
|---|---|---|
| Seed-TTS-Eval EN WavLM-Large SV (N=128) | 0,5676 (desde 0,5343) | 0,5355 (desde 0,4946) |
| Seed-TTS-Eval EN UTMOS | 4,107 (desde 4,063) | No disponible |
| Seed-TTS-Eval EN WER | 0,97 % | No disponible |
| EN Studio UTMOS22 | 4,325 | No disponible |
| Praat HNR | 11,85 dB | No disponible |
| Curvatura de tono | 12,25 ¢ | No disponible |
| Error macro MiniMax 21 idiomas | 2,88 % | 2,78 % en sus 14 idiomas (0 topes en 2.100 clips) |
| CER en cantonés | 2,08 % | No disponible |
| Velocidad Metal (M4 Pro) | 24,6× tiempo real, 35,5 ms TTFA | 75,4× tiempo real, 15,1 ms TTFA (78,5× / 8,7 ms en párrafos) |
| Velocidad CPU Rust puro | 9,7× tiempo real | 39,7× tiempo real |
| Velocidad WebGPU | 17,6× tiempo real | No disponible |

## Requisitos de hardware

- Pokka Mini: 162 MB en disco (143 MB en bundle web slim); cabe en cualquier equipo con CPU moderna y en navegador vía WASM.
- Pokka: 497 MB en disco; requiere algo más de memoria, pero sigue siendo apto para CPU sin GPU.
- GPU recomendadas: Apple Silicon (Metal, probado en M4 Pro). WebGPU funciona en GPU de escritorio y portátiles compatibles; no se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, dado el tamaño de los bundles Q8 (162 MB y 497 MB) y que el runtime no depende de PyTorch.
- Opciones de despliegue: paquete `pokka-tts` en PyPI (macOS Apple Silicon, Linux x86_64/aarch64, Windows x64, Python 3.12+), backends `metal`, `wgpu` y `cpu`; compilación desde fuente con Rust y Cargo; extra CJK para japonés (`pyopenjtalk-plus`).
- Latencia y throughput: 15,1 ms TTFA y 75,4× tiempo real en Metal con Pokka Mini; 35,5 ms TTFA y 24,6× con Pokka; 17,6× en WebGPU; 39,7× y 9,7× en CPU Rust puro respectivamente.

## Comparativa con modelos similares

No se han publicado comparativas directas con otros modelos TTS en la información disponible. Como referencia de categoría, Pokka compite con modelos de TTS multilingüe con clonación zero-shot como XTTS-v2 (Coqui), Kokoro o los modelos de la familia Seed-TTS, pero no hay datos de benchmarks cruzados en la ficha proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pokka 1.1 | 421M | No disponible | Apache 2.0 | Hugging Face, PyPI |
| Pokka Mini 1.1 | 91M / 120M con vocoder | No disponible | Apache 2.0 | Hugging Face, PyPI |
| Alternativas de la categoría | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No admite direcciones escénicas ni control emocional teatral (susurros, llanto, gritos), canto ni efectos de sonido no verbales.
- Es un modelo TTS, no un sistema de diálogo de audio full-duplex ni un LLM de voz a voz.
- En inglés se usan tokens fonéticos (unos 5,5 tokens por palabra), por lo que los párrafos largos deben pasar por `tts.generate` o `tts.stream` para segmentarse; una llamada única de 1.000 tokens no es el uso previsto.
- La naturalidad no es uniforme en los 25 idiomas: inglés y las principales lenguas europeas y CJK tienen mayor calidad que los idiomas de recursos bajos.
- No se han documentado sesgos específicos en la información disponible; como todo modelo TTS entrenado con datos reales, puede reflejar sesgos de acento, género o procedencia en las voces clonadas.
- Riesgo de alucinación en la pronunciación de nombres propios, siglas o texto fuera de dominio; la normalización determinista mitiga números y fechas, pero no cubre todos los casos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de las voces clonadas por el usuario y de los datos de entrenamiento, no detallados en la ficha.
- La cobertura de japonés requiere instalar el extra CJK; mandarín y cantonés incluyen datos de pronunciación en el bundle.
- El repositorio tiene 0 descargas registradas en el momento de la consulta; el proyecto está recién publicado (diciembre de 2026) y puede tener menor madurez de ecosistema que alternativas consolidadas.

## Enlaces

- Hugging Face: https://huggingface.co/bgub/pokka
- Demos y comparativas ciegas: https://pokka.bgub.dev
- Repositorio GitHub: https://github.com/bgub/pokka
- Patrocinador: https://generaltranslation.com
- PyPI: paquete `pokka-tts`
