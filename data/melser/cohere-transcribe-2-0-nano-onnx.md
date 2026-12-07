# melser/cohere-transcribe-2.0-nano-onnx

## Resumen

Cohere Transcribe 2.0 Nano ONNX es una conversion al formato ONNX del modelo de reconocimiento automatico del habla CohereLabs/cohere-transcribe-2.0-nano, desarrollado originalmente por Cohere / Cohere Labs. El modelo resuelve la tarea de transcripcion de audio a texto en 14 idiomas y esta pensado para despliegues ligeros donde el peso del modelo y la compatibilidad con ONNX Runtime son prioritarios frente a la maxima precision.

La conversion la firma el usuario whisperian y este repositorio (melser/cohere-transcribe-2.0-nano-onnx) la republica en formato ONNX external-data desempaquetado, con checksums verificados y notas de validacion. El bundle ocupa aproximadamente 0,5 GB e incluye tres grafos ONNX: encoder acustico, inicializador de cache de atencion cruzada y decoder autorregresivo con cache.

La relevancia actual reside en que permite ejecutar un modelo de transcripcion de Cohere en entornos donde PyTorch no es viable (CPU, edge, pipelines ONNX nativos) gracias a una cuantizacion simetrica 4-bit de los pesos MatMul. El contexto de audio, el numero de parametros y los datos de entrenamiento del modelo base no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder con atencion cruzada (tres grafos ONNX: encoder, cache init, decoder autorregresivo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio mono a 16 kHz, batch size 1) |
| Tipos de cuantizacion | MatMul simetrico 4-bit en encoder, cache init y decoder; block size 32; accuracy_level=4; activaciones cuantizadas internamente a INT8 por ONNX Runtime |
| Idiomas soportados | arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con external data (.onnx + .onnx.data), frontend.f32, tokenizer.json |
| Tamano restaurado | ~482 MB (repo ~0,5 GB) |
| Entrada de audio | mono, 16 kHz |
| Batch size | 1 |

## Arquitectura y entrenamiento

El modelo base es un sistema de reconocimiento automatico del habla de tipo encoder-decoder con atencion cruzada. La conversion ONNX separa el grafo en tres componentes: un encoder acustico que procesa las caracteristicas de audio, un inicializador de cache de atencion cruzada y un decoder de texto autorregresivo con cache, que se ejecuta en modo greedy. El frontend de preprocesado se entrega como `frontend.f32` y el tokenizador como `tokenizer.json`.

La cuantizacion aplicada es simetrica de 4 bits sobre los pesos MatMul del encoder, el inicializador de cache y el decoder, con block size 32 y `accuracy_level=4`, lo que permite a ONNX Runtime cuantizar internamente las activaciones a INT8 en esas operaciones. El resto de operadores y las interfaces del grafo mantienen tipos en coma flotante. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original.

## Capacidades

- Transcripcion de audio a texto en 14 idiomas (ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh).
- Decodificacion greedy autorregresiva con cache de atencion para inferencia eficiente.
- Procesamiento de audio mono a 16 kHz con batch size 1.
- Ejecucion en ONNX Runtime con soporte del operador `com.microsoft::MatMulNBits`.
- Generacion de transcripcion en texto plano (sin timestamps ni alineacion).
- No incluye cabezas de timestamps ni de alineacion: la conversion produce solo texto.
- No implementa chunking de audio largo ni postprocesado de hablantes dentro de los grafos ONNX.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion de reuniones y notas de voz: el modelo convierte audio mono a 16 kHz en texto en cualquiera de los 14 idiomas soportados, adecuado para integrarse en aplicaciones de productividad que ya usan ONNX Runtime.
- Subtitulado offline en aplicaciones de escritorio: al pesar ~482 MB y ejecutarse en CPU, puede empaquetarse dentro de una app de escritorio para generar subtitulos sin depender de servicios en la nube.
- Pipeline de accesibilidad en tiempo casi real: la decodificacion con cache y batch 1 permite procesar fragmentos cortos de audio de forma secuencial en dispositivos con recursos limitados.
- Procesamiento por lotes en servidores sin GPU: la version ONNX cuantizada a 4 bits reduce el coste de memoria y permite desplegar transcripcion masiva en CPU dentro de un servicio backend.
- Transcripcion multilingue en centros de atencion al cliente: con soporte para espanol, ingles, frances, aleman, portugues, italiano y otros, sirve para generar transcripciones de llamadas en varios idiomas con un unico modelo.
- Integracion en aplicaciones edge o embebidas: el formato ONNX external-data y el reducido tamano facilitan su despliegue en dispositivos con memoria limitada donde PyTorch no es viable.
- Prototipado e investigacion: el script `validate_onnx.py` y los ficheros `manifest.json` y `FORMAT.md` permiten reproducir la inferencia y comparar resultados con el checkpoint original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion documentada es cualitativa: un clip de prueba de FLEURS en ingles de 10 segundos se transcribio de extremo a extremo (encoder, inicializacion de cache y decoder greedy con cache) y produjo una transcripcion que coincide con la referencia del clip.

## Requisitos de hardware

- VRAM estimada para inferencia: el bundle ocupa ~482 MB en disco; al ejecutarse en CPU no requiere VRAM dedicada, aunque puede desplegarse en GPU mediante ONNX Runtime con CUDA o TensorRT.
- GPU recomendadas: no se especifican; cualquier GPU compatible con ONNX Runtime (por ejemplo, RTX 4090, A100, H100) podria acelerar la inferencia, pero no hay datos publicados de rendimiento.
- Cabe en GPU de consumo: si, dado el reducido tamano del modelo, aunque la informacion no confirma requisitos minimos de memoria.
- Opciones de despliegue: ONNX Runtime (CPU o GPU) con soporte de `com.microsoft::MatMulNBits`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| melser/cohere-transcribe-2.0-nano-onnx | no disponible | no disponible | 14 | Apache 2.0 | ONNX (4-bit) |
| CohereLabs/cohere-transcribe-2.0-nano (original) | no disponible | no disponible | 14 | Apache 2.0 | PyTorch (safetensors, presumiblemente) |
| whisper-small (referencia generica) | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada; la comparativa se limita a formato, licencia e idiomas.

## Limitaciones y advertencias

- La conversion solo genera texto: se omiten las cabezas de timestamps y alineacion, por lo que no se pueden obtener marcas temporales por palabra.
- La cuantizacion 4-bit puede alterar los resultados de transcripcion respecto al checkpoint original en PyTorch.
- No se implementa chunking de audio largo ni postprocesado de hablantes o alineacion dentro de los grafos ONNX; hay que gestionarlo externamente segun `FORMAT.md` y la documentacion del modelo original.
- Requiere ONNX Runtime con soporte del operador `com.microsoft::MatMulNBits`; otros runtimes no podran cargar los grafos.
- Entrada restringida a audio mono a 16 kHz y batch size 1.
- Los ficheros `.onnx.data` deben permanecer junto a sus `.onnx` correspondientes; moverlos rompe la carga.
- No se documentan sesgos conocidos ni tasas de alucinacion; al ser un modelo de transcripcion, el riesgo principal es la sustitucion o omision de palabras en audio ruidoso o con acentos no representados.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que su adopcion en produccion es practicamente nula.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/melser/cohere-transcribe-2.0-nano-onnx
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Conversion original: https://huggingface.co/whisperian/cohere-transcribe-2.0-nano-onnx
- Revision del modelo base: `1ea4724e9732ff393f54a14063c70fe1641fd6a6`
- SHA256 del checkpoint: `4b59b6cec716eb988ac7e2e519293d42c5ddd6c615f58914849508f6d2bedc14`
