# marcosremar2/firefox-translations-ucast-onnx

## Resumen

Firefox Translations ucast ONNX int8 es un paquete de veintitrés modelos de traducción automática neuronal derivados de los que Mozilla distribuye con la función de traducción local de Firefox. El autor, marcosremar2, los publica en formato ONNX Runtime con cuantización int8 para que puedan ejecutarse en CPU sin GPU, orientados a la aplicación de escritorio ucast.me en su modo local. Cada modelo es un transformer Marian de tipo estudiante (student-finetuned), resultado de destilación de conocimiento sobre los modelos originales de Mozilla, y cubre pares de traducción hacia y desde el inglés.

La relevancia del paquete está en que replica exactamente los binarios que Firefox envía a los usuarios: el autor verifica que el checkpoint en coma flotante del que deriva cada archivo int8 coincide con el SHA-256 del adjunto de Firefox, lo que garantiza paridad funcional con el traductor del navegador. Para los pares que no existen de forma directa, la aplicación encadena dos modelos a través del inglés o combina con OPUS-MT. El repositorio ocupa 1,3 GB y cada modelo individual pesa entre 35 y 58 MB, lo que permite despliegues en dispositivos sin aceleración hardware.

La arquitectura subyacente es Marian, con decodificador basado en SSRU (Simple Recurrent Unit) y solo cuatro capas en la mayoría de los pares (dos capas y dimensión 256 en los modelos tiny más antiguos). El contexto es limitado, propio de un traductor de frases, y el conjunto cubre quince idiomas: inglés, chino, japonés, coreano, árabe, hindi, ruso, ucraniano, turco, neerlandés, español, polaco, alemán, portugués, francés e italiano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Marian con decodificador SSRU (student-finetuned, destilado) |
| Parametros totales | no disponible (modelos de 35-58 MB en int8; L=4, dim=384 en la mayoria) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (orientado a traduccion frase a frase) |
| Tipos de cuantizacion | int8 (ONNX Runtime) |
| Idiomas soportados | en, zh, ja, ko, ar, hi, ru, uk, tr, nl, es, pl, de, pt, fr, it |
| Licencia | MPL-2.0 |
| Formato de pesos | ONNX (encoder_model.int8.onnx, decoder_model_merged.int8.onnx), vocabularios JSON, modelos SentencePiece (.spm) y configuracion Marian (model.yml) |

## Arquitectura y entrenamiento

Cada carpeta contiene un par encoder-decoder Marian exportado a ONNX. El encoder recibe `input_ids` y `attention_mask` y produce `last_hidden_state`. El decodificador se ha fusionado en un único grafo (`decoder_model_merged.int8.onnx`) que ejecuta un paso de decodificación por invocación, con estado recurrente SSRU por capa en lugar de caché de atención clásica: las claves pasadas (`past_key_values.{0..L-1}.decoder.key`) tienen forma 1×1×T×dim con T=0 en el primer paso, y una clave adicional `past_key_values.L.decoder.key` de forma 1×1×P×1 acumula la posición. La mayoría de los modelos tienen L=4 capas y dimensión 384; `uk-en`, `en-tr` y `en-hi` son los modelos tiny antiguos con L=2 y dim=256.

El entrenamiento original es de Mozilla: los checkpoints `student-finetuned` proceden de procesos de destilación sobre modelos profesor, con variantes identificadas por nombres de ejecución como `retrain_hr`, `spring-2024`, `cjk_retrain_base-memory` o `llmaat_finetune10M`. El autor no reentrena: convierte a ONNX, cuantiza a int8 y verifica la integridad frente al SHA-256 del adjunto de Firefox en dieciséis de los veintitrés pares. Los siete restantes (pt-en, en-fr, fr-en, en-pt, es-en, it-en, en-it), añadidos el 8 de noviembre de 2026, no se comprobaron contra Firefox y se destinan a la extensión de navegador. No se documentan en la información disponible detalles sobre volumen de tokens, composición del corpus ni uso de RLHF o DPO.

## Capacidades

- Traducción automática neuronal frase a frase en veintitrés direcciones, todas con el inglés como origen o destino.
- Traducción entre dos idiomas distintos del inglés mediante encadenamiento de dos modelos a través del inglés, o combinando uno con OPUS-MT.
- Ejecución en CPU pura: 25-90 ms por frase en cuatro hilos de un Apple M-series; 128 ms por frase pt→en y 256 ms pt→fr en onnxruntime-web con dos hilos sobre un Intel i7-6700HQ.
- Inferencia en navegador mediante onnxruntime-web, además de en aplicaciones de escritorio.
- Tokenización con SentencePiece específica por dirección (`source.spm`, `target.spm`), con vocabularios separados de origen y destino.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio: es exclusivamente un traductor.
- Capacidad multilingüe limitada a los quince idiomas listados; no cubre pares sin inglés salvo por encadenamiento.

## Casos de uso

- Traducción local en aplicaciones de escritorio sin conexión: integrar los archivos ONNX con ONNX Runtime en una app tipo ucast.me permite traducir texto en el dispositivo sin enviar datos a servidores, con latencia de decenas de milisegundos por frase en CPU.
- Extensión de navegador con traducción en el cliente: onnxruntime-web ejecuta los modelos en el propio navegador; el autor documenta su uso en la extensión de ucast.me para los pares entre inglés, francés, portugués, español e italiano.
- Traducción de contenido web y documentos ofimáticos: el tamaño de 35-58 MB por modelo y la ejecución en CPU lo hacen adecuado para procesar lotes de párrafos en segundo plano sin GPU.
- Atención al cliente multilingüe con requisitos de privacidad: al no requerir red, encaja en entornos con datos sensibles donde no se permite enviar texto a APIs externas.
- Preprocesamiento en pipelines de datos: traducir corpus entre idiomas para alimentar sistemas de búsqueda, clasificación o análisis de sentimiento, aprovechando el encadenamiento a través del inglés para pares no directos.
- Aplicaciones móviles o embebidas con recursos limitados: los modelos tiny (uk-en, en-tr, en-hi con L=2 y dim=256) reducen aún más el coste computacional para dispositivos de gama baja.
- Traducción de subtítulos o chats en tiempo real: la latencia de 25-90 ms por frase permite procesar flujos conversacionales con buffering mínimo.

## Benchmarks y rendimiento

Resultados en FLEURS test (100 frases, decodificación greedy; COMET = Unbabel/wmt22-comet-da), según la model card:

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
| pt-en | no comprobada | 72.6 | no disponible |
| en-fr | no comprobada | 70.9 | no disponible |
| fr-en | no comprobada | 67.6 | no disponible |
| en-pt | no comprobada | 73.0 | no disponible |
| es-en | no comprobada | 60.1 | no disponible |
| it-en | no comprobada | 60.8 | no disponible |
| en-it | no comprobada | 58.4 | no disponible |

## Requisitos de hardware

- VRAM: no requiere GPU; los modelos están diseñados para CPU. El peso en disco y memoria por modelo es de 35-58 MB en int8.
- GPU recomendadas: no aplica; el despliegue documentado es en CPU (Apple M-series, Intel i7-6700HQ).
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU dedicada, dado el reducido tamaño.
- Opciones de despliegue: ONNX Runtime (escritorio y servidor) y onnxruntime-web (navegador). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no son modelos de lenguaje generativos.
- Latencia: 25-90 ms por frase en cuatro hilos de CPU Apple M-series; 128 ms (pt→en) y 256 ms (pt→fr) en onnxruntime-web con dos hilos en Intel i7-6700HQ. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Firefox Translations ucast ONNX int8 | 35-58 MB por par (int8) | no disponible | Marian + SSRU, CPU/navegador | MPL-2.0 | Hugging Face |
| OPUS-MT (Helsinki-NLP) | variable por par | no disponible | Marian transformer | mayoritariamente CC-BY-4.0 | Hugging Face |
| NLLB-200 (Meta) | 600M-54B | no disponible | Transformer denso, 200 idiomas | CC-BY-NC-4.0 (no comercial) | Hugging Face |

Frente a OPUS-MT, este paquete ofrece cuantización int8 verificada contra los binarios de Firefox y ejecución en navegador, pero cubre menos pares y carece de la amplitud de idiomas de OPUS. Frente a NLLB-200, la diferencia es de escala y licencia: NLLB cubre 200 idiomas pero con licencia no comercial y modelos mucho mayores; este paquete es comercialmente usable bajo MPL-2.0 y ejecutable en CPU. No se dispone de comparaciones directas de calidad entre estos sistemas en la información proporcionada.

## Limitaciones y advertencias

- Calidad desigual: los pares hacia chino, japonés y coreano presentan chrF notablemente inferior (35,6, 38,6 y 39,9) frente a los pares europeos (hasta 73,0 en en-pt), lo que refleja la dificultad de estos idiomas para la arquitectura y los datos de entrenamiento.
- Contexto limitado: son traductores de frase, no de documento; la coherencia entre frases no está garantizada y no se documenta una ventana de contexto formal.
- Traducción entre idiomas sin inglés solo por encadenamiento, con propagación de errores en dos saltos.
- Siete pares (pt-en, en-fr, fr-en, en-pt, es-en, it-en, en-it) no se verificaron contra el SHA-256 de Firefox, por lo que su paridad exacta con el navegador no está confirmada.
- Riesgo de alucinación y de traducciones literalmente incorrectas en dominios especializados (técnico, legal, médico), dado el tamaño reducido de los modelos.
- Sesgos: no se documentan análisis de sesgo en la información disponible; al derivar de corpus de Mozilla, pueden heredar sesgos de esos datos.
- Licencia MPL-2.0: permite uso comercial, pero exige compartir las modificaciones de los archivos cubiertos bajo la misma licencia y conservar los avisos; conviene revisar las obligaciones antes de redistribuir.
- Sin soporte para tool calling, agentes ni razonamiento; no debe emplearse como modelo conversacional.
- El repositorio no declara métricas de rendimiento en producción ni pruebas de estrés; la latencia indicada es orientativa y depende del hardware.

## Enlaces

- Hugging Face: https://huggingface.co/marcosremar2/firefox-translations-ucast-onnx
- Aplicación ucast.me (modo local y extensión): https://ucast.me
- Firefox Translations (Mozilla): https://github.com/mozilla/firefox-translations
- Bergamot (motor de traducción de Mozilla): https://browser.mt
- OPUS-MT (Helsinki-NLP): https://huggingface.co/Helsinki-NLP
- ONNX Runtime: https://onnxruntime.ai
- Métrica COMET (Unbabel/wmt22-comet-da): https://huggingface.co/Unbabel/wmt22-comet-da
