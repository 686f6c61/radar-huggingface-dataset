# marcosremar2/firefox-translations-ucast-onnx

## Resumen

`firefox-translations-ucast-onnx` es un paquete de 74 modelos de traducción automática neuronal en formato ONNX con cuantización int8, generado a partir de los modelos de traducción que Mozilla desarrolla para Firefox Translations (proyecto Bergamot). El autor del repositorio, `marcosremar2`, publica builds de solo CPU pensados fundamentalmente para la aplicación de escritorio ucast.me y su extensión de navegador, donde se usan en modo local (una alternativa a la traducción en la nube).

La colección cubre 23 pares publicados inicialmente y 51 pares adicionales añadidos el 24 de diciembre de 2026, todos ellos con el inglés como uno de los extremos (X-en o en-X). Para parejas entre dos idiomas distintos del inglés se encadenan dos modelos a través del inglés, o bien uno de ellos con un modelo OPUS-MT. Todos los pesos proceden de los checkpoints flotantes `student-finetuned` de los entrenamientos de Mozilla, y en dieciséis casos se verificó que el fichero cuantizado coincide en SHA-256 con el adjunto que distribuye Firefox.

La relevancia práctica radica en que, según el autor, son los modelos exactos que envía Firefox, cuantizados a int8, con 35-58 MB por modelo y 25-90 ms por frase en 4 hilos de una CPU Apple M-series (128-256 ms en 2 hilos de un Intel i7-6700HQ con onnxruntime-web). No se dispone de información sobre arquitectura, número de parámetros ni longitud de contexto en la información proporcionada; los modelos son de tipo seq2seq Marian.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (seq2seq, familia Bergamot / Firefox Translations); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (ONNX Runtime) |
| Idiomas soportados | 15 idiomas en la metadata de Hugging Face (en, zh, ja, ko, ar, hi, ru, uk, tr, nl, es, pl, de, pt, fr); tags del repo y model card listan 48 idiomas, entre ellos it, af, bg, bs, ca, cs, da, el, et, eu, fa, fi, gl, hr, hu, id, is, lt, lv, mr, ms, nb, ro, sk, sl, sq, sr, sv, th, tl, ur, vi. Cada modelo traduce en un único par (X→en o en→X) |
| Licencia | MPL-2.0 |
| Formato de pesos | ONNX (int8), librería `onnx` |
| Tamano por modelo | 35-58 MB por modelo (74 modelos; repositorio completo 7.9 GB) |
| Pipeline | translation |

## Arquitectura y entrenamiento

Los modelos son de traducción neuronal seq2seq de la familia Marian, empleados en Firefox Translations y en el proyecto Bergamot de Mozilla. Se distribuyen como ficheros ONNX con cuantización int8 optimizados para inferencia en CPU, sin necesidad de GPU. La información proporcionada no detalla capas, número de parámetros, dimensiones de atención ni longitud máxima de secuencia de los modelos.

El autor indica que cada modelo parte del checkpoint flotante `student-finetuned` del entrenamiento correspondiente de Mozilla en el bucket de Firefox Translations (por ejemplo, `retrain_hr2_...`, `llmaat_finetune10M_qe8_f2_...`, `docmt-vocab_...`, `cjk_retrain_base-memory_...`). En muchos pares se especifica la versión de Firefox de la que procede el modelo, y en dieciséis casos se verificó que el fichero cuantizado coincide en SHA-256 con el adjunto que distribuye Firefox, garantizando que son los mismos pesos. No se aportan detalles sobre el conjunto de datos de entrenamiento, número de tokens, composición ni técnicas como RLHF o DPO.

## Capacidades

- Traducción automática de texto entre inglés y los idiomas listados, en un único par por modelo: X→en o en→X.
- Traducción indirecta entre dos idiomas distintos del inglés mediante encadenamiento de dos modelos a través del inglés, o de un modelo con OPUS-MT.
- Ejecución en modo local en CPU sin GPU, con tiempos de 25-90 ms por frase en 4 hilos de Apple M-series y 128-256 ms en 2 hilos de Intel i7-6700HQ vía onnxruntime-web.
- Compatible con ONNX Runtime (escritorio) y onnxruntime-web (navegador).
- Cubre idiomas europeos (de, fr, es, it, pt, nl, pl, ru, uk, ca, gl, eu, cs, sk, ro, hu, bg, hr, sr, sq, ...) y también chino, japonés, coreano, árabe, hindi, turco, persa, tailandés, vietnamita, indonesio y otras lenguas asiáticas segun los tags del repositorio.
- No se documentan capacidades de visión, audio, generación de código, razonamiento general ni tool calling; el pipeline declarado es exclusivamente `translation`.
- No se menciona soporte de etiquetas think ni modos de pensamiento.

## Casos de uso

- Traducción de páginas web en el navegador: los modelos encajan en ucast.me o en una extensión propia y se ejecutan con onnxruntime-web en el cliente, sin enviar el texto a un servidor; el autor indica 128 ms por frase pt→en y 256 ms pt→fr en un Intel i7-6700HQ a 2 hilos.
- Traducción de documentos en una aplicación de escritorio sin conexión: con 35-58 MB por modelo y decenas de milisegundos por frase en CPU, la app ucast.me traduce offline en modo local, útil en entornos aislados o con privacidad estricta.
- Extensión de navegador para parejas europeas: el paquete incluye los modelos para todas las combinaciones entre inglés, francés, portugués, español e italiano (salvo it→en directo), encadenando por inglés cuando procede; permite ofrecer traducción bidireccional entre esos cinco idiomas.
- Subtitulado o transcripción traducida de vídeo en tiempo casi real: el coste de 25-90 ms por frase por modelo es compatible con traducir turnos de conversación en streaming en un portátil.
- Documentación técnica multilingüe: usar en un pipeline con ONNX Runtime (Python, C++ o Java) para traducir README, guías o notas de versión de inglés a los idiomas soportados antes de publicarlos.
- Aplicaciones de correo o chat con traducción bajo demanda: integrar el par X→en y en→X y encadenar a través del inglés para traducir mensajes entre usuarios de distintos idiomas sin salir del dispositivo.
- Traducción de contenido generado por usuarios en foros o comentarios: al ser modelos pequeños, se pueden desplegar muchos pares con un presupuesto de memoria reducido; la cuantización int8 reduce el coste y la latencia en CPU.

## Benchmarks y rendimiento

Calidad de traducción (FLEURS test, 100 frases, decodificación greedy; COMET = Unbabel/wmt22-comet-da), según la model card:

| Par | Version Firefox | FLEURS chrF | COMET |
|---|---|---|---|
| de-en | 2.0 | 67.8 | 0.883 |
| nl-en | 2.0 | 58.8 | 0.862 |
| pl-en | 2.0 | 57.1 | 0.853 |
| ru-en | 2.1 | 60.9 | 0.852 |
| uk-en | 1.1 | 60.9 | 0.845 |
| en-ar | 2.2 | 61.9 | 0.862 |
| en-es | 2.1 | 57.6 | 0.853 |
| en-hi | 1.0 | 59.3 | 0.786 |
| en-nl | 2.1 | 58.6 | 0.865 |
| en-pl | 2.1 | 52.5 | 0.867 |
| en-ru | 2.1 | 58.2 | 0.871 |
| en-tr | 1.0 | 61.3 | 0.873 |
| en-uk | 2.2 | 57.7 | 0.879 |
| en-zh | 2.2 | 35.6 | 0.858 |
| en-ja | 2.3 | 38.6 | 0.901 |
| en-ko | 2.1 | 39.9 | 0.878 |
| pt-en | no comprobado | 72.6 | no disponible |
| en-fr | no comprobado | 70.9 | no disponible |
| fr-en | no comprobado | 67.6 | no disponible |
| en-pt | no comprobado | 73.0 | no disponible |
| es-en | no comprobado | 60.1 | no disponible |
| it-en | no comprobado | 60.8 | no disponible |
| en-it | no comprobado | 58.4 | no disponible |

Para los 51 pares añadidos el 24-12-2026, la model card publica chrF y COMET de FLORES que publica Mozilla para esos entrenamientos (no medidos sobre estos ficheros). Como muestra de mediciones propias sobre FLEURS (chrF): cs-en 64.0, ja-en 56.3, en-cs 58.4, en-sv 68.3. Del resto no se aportan todos los datos en la información disponible.

Rendimiento:

| Escenario | Tiempo por frase |
|---|---|
| Apple M-series, CPU, 4 hilos | 25-90 ms |
| Intel i7-6700HQ, 2 hilos, onnxruntime-web | 128 ms (pt→en), 256 ms (pt→fr) |

## Requisitos de hardware

- No requiere GPU: son modelos ONNX int8 diseñados explícitamente para CPU.
- Memoria: 35-58 MB por modelo según el par; 74 modelos ocupan 7.9 GB en disco si se despliegan todos.
- Cabe en cualquier equipo de sobremesa o portátil con CPU moderna; validado en Apple M-series (4 hilos) e Intel i7-6700HQ (2 hilos).
- Despliegue: ONNX Runtime para escritorio (Python, C++, C#, Java) y onnxruntime-web para navegador; encaja en la aplicación ucast.me y en su extensión, así como en pipelines propios que usen el formato ONNX.
- Latencia: 25-90 ms por frase en Apple M-series a 4 hilos; 128 ms (pt→en) y 256 ms (pt→fr) en Intel i7-6700HQ a 2 hilos con onnxruntime-web.
- Throughput y consumo de memoria por proceso no disponibles en la información proporcionada.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI (son modelos Marian, no generativos en formato GGUF).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| firefox-translations-ucast-onnx | Marian seq2seq ONNX int8, CPU | no disponible | no disponible | 48 en tags (pares X-en/en-X) | MPL-2.0 | Hugging Face |
| Firefox Translations (oficial, modelos flotantes) | Marian seq2seq | no disponible | no disponible | mismos pares, mismos pesos en flotante | MPL-2.0 | Dist. oficial de Mozilla |
| OPUS-MT (Helsinki-NLP) | Marian seq2seq | ~70-80M (familia) | longitud de frase corta | muchos pares | licencias variadas | Hugging Face |
| NLLB-200 | Transformer encoder-decoder | 54M a 54B según variante | oraciones cortas | 200 idiomas | CC-BY-NC 4.0 (restricción comercial) | Hugging Face |

Los datos de OPUS-MT y NLLB-200 no proceden de la información proporcionada en esta búsqueda; se incluyen como referencia de categoría y no deben considerarse cifras verificadas en este contexto.

## Limitaciones y advertencias

- El repositorio contiene modelos por par, no un modelo multilingüe único: para una pareja X-Y sin inglés es necesario encadenar dos modelos (o uno con OPUS-MT), lo que acumula error de traducción.
- El encadenamiento a través del inglés degrada la calidad respecto a una traducción directa, especialmente en pares no europeos.
- Siete pares (pt-en, en-fr, fr-en, en-pt, es-en, it-en, en-it) no se comprobaron contra el SHA-256 del adjunto de Firefox, por lo que su correspondencia exacta con la versión de Firefox no está garantizada.
- La longitud máxima de contexto no se documenta; la patente Marian implica frases cortas, y no hay datos sobre comportamiento con documentos largos.
- Riesgo de alucinación y errores de fidelidad propios de cualquier traducción neuronal; no se documenta evaluación sobre dominios específicos (técnico, médico, jurídico).
- La cuantización int8 puede introducir pérdida de calidad respecto al checkpoint flotante; no se publican comparativas int8 vs flotante.
- Licencia MPL-2.0: permite uso comercial, pero obliga a cumplir las condiciones de copyleft a nivel de fichero de los modelos; revisar compatibilidad antes de redistribuir.
- El autor no publica documentación de entrenamiento, datos ni límites de uso adicionales.
- No hay resultados de benchmarks para los 51 pares añadidos el 24-12-2026 medidas sobre estos ficheros concretos; los CRIST y COMET publicados son los de Mozilla sobre los checkpoints flotantes.
- No existe soporte documentado de tool calling, agentes, visión ni generación abierta; el uso debe limitarse a traducción.

## Enlaces

- Hugging Face: https://huggingface.co/marcosremar2/firefox-translations-ucast-onnx
- Aplicación ucast.me (mencionada en la model card): https://ucast.me (no verificada en la información proporcionada)
- Repositorios de Firefox Translations / Bergamot: no disponibles en la información proporcionada
- Paper de Bergamot: no disponible en la información proporcionada
- Demos: no disponibles en la información proporcionada
