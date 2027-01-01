# Kkauanh/autotradutor-opus-mt-en-pt

## Resumen

`Kkauanh/autotradutor-opus-mt-en-pt` es una conversión a ONNX con cuantización dinámica int8 del modelo de traducción `Helsinki-NLP/opus-mt-tc-big-en-pt`, desarrollado por el proyecto OPUS-MT de la Universidad de Helsinki (Jörg Tiedemann, Santhosh Thottingal y equipo). Se trata de un modelo Marian encoder-decoder especializado en traducción automática inglés → portugués, empaquetado para ejecutarse de forma totalmente offline en el equipo del usuario.

La conversión la mantiene Kauan (kkauanh), autor del mod de Minecraft AutoTradutor, que lo emplea para traducir textos del juego del inglés al portugués de Brasil sin conexión. El interés técnico de esta variante radica en el formato: los pesos originales en PyTorch (~1,4 GB) se han reducido a ~350 MB mediante cuantización dinámica int8 de ONNX Runtime, y el decoder se ha dividido en dos grafos (`cruzado.onnx` y `decoder-kv.onnx`) para habilitar un modo rápido con KV-cache y reordenación de candidatos del beam search dentro del propio modelo.

No se ha realizado ningún entrenamiento nuevo: los pesos y el vocabulario proceden íntegramente del modelo original, por lo que conserva su licencia CC-BY-4.0 y su comportamiento, con posibles diferencias menores derivadas de la cuantización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Marian encoder-decoder (transformer seq2seq) |
| Parámetros totales | no disponible en la información proporcionada |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | dinámica int8 (ONNX Runtime) |
| Idiomas soportados | inglés (en) → portugués (pt) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`encoder.onnx`, `decoder.onnx`, `cruzado.onnx`, `decoder-kv.onnx`) + `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo subyacente es un Marian de tipo transformer encoder-decoder, la familia utilizada por el proyecto OPUS-MT para traducción neuronal. La variante `tc-big-en-pt` pertenece a los modelos "big" entrenados con datos de OPUS y del Tatoeba Translation Challenge. Esta conversión no altera la arquitectura ni reentrena: exporta el encoder y el decoder a ONNX y aplica cuantización dinámica int8 mediante `onnxruntime.quantization.quantize_dynamic`, reduciendo el tamaño de ~1,4 GB a ~350 MB.

La innovación técnica de esta versión está en la inferencia: el decoder se ha dividido en `cruzado.onnx`, que calcula una sola vez por texto las claves y valores de la atención cruzada de cada capa, y `decoder-kv.onnx`, que opera token a token con cache de autoatención (`passado_*` / `novo_*`). Además, la reordenación de los candidatos del beam search se realiza dentro del modelo mediante las entradas `ordem` y `texto`. Se conserva `decoder.onnx` sin cache como alternativa para versiones antiguas del mod y como reserva. El tokenizador combina las piezas de SentencePiece y el vocabulario de origen en un único `tokenizer.json`. No hay información sobre el número de tokens de entrenamiento ni sobre el uso de RLHF/DPO en el modelo original.

## Capacidades

- Traducción automática de texto de inglés a portugués (variante brasileña en el caso de uso del mod).
- Ejecución completamente offline mediante ONNX Runtime, sin dependencia de servicios en la nube.
- Inferencia con KV-cache (modo rápido) y beam search con reordenación de candidatos integrada en el grafo.
- Modo sin cache (`decoder.onnx`) para compatibilidad con versiones anteriores del consumidor.
- Formato optimizado para dispositivos con recursos limitados (~350 MB en int8).
- No soporta tool calling, razonamiento multi-paso, visión, audio ni otras modalidades: es un modelo estrictamente de traducción.

## Casos de uso

- Traducción offline en videojuegos: el caso de uso original del mod AutoTradutor, que traduce textos de Minecraft del inglés al portugués de Brasil en el PC del jugador sin conexión gracias a los ~350 MB del modelo cuantizado.
- Localización de mods y contenido de comunidad: traducir cadenas de idioma, descripciones y diálogos de mods de inglés a portugués antes de su publicación, con un pipeline que invoque ONNX Runtime localmente.
- Traducción de documentación técnica en lote: procesar READMEs, guías y notas de versión en inglés hacia portugués dentro de scripts de CI, ejecutando el grafo ONNX sin necesidad de GPU.
- Subtitulado y transcripciones: traducir transcripciones o subtítulos en inglés a portugués en aplicaciones de escritorio, aprovechando la inferencia local y la ausencia de coste por petición.
- Atención al usuario en portugués: traducir consultas o mensajes en inglés a portugués en herramientas internas de soporte, con el modelo embebido en el cliente para preservar la privacidad de los datos.
- Prototipado de sistemas de traducción: servir como baseline ligero y reproducible en ONNX para comparar frente a modelos mayores o medir el impacto de la cuantización int8 en la calidad de traducción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~350 MB para los pesos int8, más el overhead de ONNX Runtime y las estructuras de KV-cache; no se especifica un valor exacto de pico de memoria.
- GPU recomendadas: no disponible; al ser un modelo pequeño en ONNX, puede ejecutarse en CPU sin problemas y en cualquier GPU consumer con unos pocos cientos de MB libres (por ejemplo, GTX 1650 o superiores), aunque no hay datos publicados de rendimiento por GPU.
- Cabe holgadamente en GPU consumer y en equipos sin GPU dedicada, que es el escenario de diseño del mod.
- Opciones de despliegue: ONNX Runtime (vía los grafos incluidos), con el código de exportación en `ferramentas/exportar_modelo.py` y `ferramentas/exportar_modelo_kv.py` del repositorio del mod; no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Tamaño |
|---|---|---|---|---|---|
| Kkauanh/autotradutor-opus-mt-en-pt | Marian seq2seq | en → pt | CC-BY-4.0 | ONNX int8 | ~350 MB |
| Helsinki-NLP/opus-mt-tc-big-en-pt | Marian seq2seq | en → pt | CC-BY-4.0 | PyTorch / safetensors | ~1,4 GB |
| Otros modelos OPUS-MT en→pt de menor tamaño | Marian seq2seq | en → pt | no disponible | PyTorch | no disponible |

La comparativa directa más relevante es con su modelo base: misma arquitectura, mismos pesos y misma licencia, con la diferencia de formato (ONNX int8 con KV-cache frente a PyTorch) y de tamaño (~350 MB frente a ~1,4 GB). No hay datos de calidad comparativa publicados para esta conversión.

## Limitaciones y advertencias

- La cuantización dinámica int8 puede introducir diferencias de calidad respecto al modelo original; el autor lo advierte explícitamente.
- Es un modelo de traducción unidireccional en → pt; no traduce de portugués a inglés ni a otros idiomas.
- Riesgo de alucinación o traducciones erróneas en textos muy técnicos, nombres propios o jerga de videojuegos, al no haberse hecho fine-tuning sobre el dominio.
- No se dispone de datos sobre sesgos, longitud de contexto soportada ni benchmarks de calidad.
- Licencia CC-BY-4.0: el uso comercial está permitido con atribución al modelo original y a sus autores; la licencia LGPL-3.0 del código del mod no se aplica a estos archivos.
- El modelo no está afiliado ni respaldado por Helsinki-NLP, la Universidad de Helsinki ni el proyecto OPUS-MT.
- No debe eliminarse `decoder.onnx` si se necesita compatibilidad con versiones antiguas del mod.

## Enlaces

- Hugging Face: https://huggingface.co/Kkauanh/autotradutor-opus-mt-en-pt
- Modelo original: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-pt
- Repositorio del mod AutoTradutor: https://github.com/kkauanh/autotradutor
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/deed.pt-br
- Paper OPUS-MT (EAMT 2020): https://aclanthology.org/2020.eamt-1.61
- Paper Tatoeba Translation Challenge (WMT 2020): https://aclanthology.org/2020.wmt-1.139
- Ko-fi del autor: https://ko-fi.com/kkauanh
