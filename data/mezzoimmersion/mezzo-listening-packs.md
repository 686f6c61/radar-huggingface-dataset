# MezzoImmersion/mezzo-listening-packs

## Resumen

Mezzo listening packs es un paquete de modelos de reconocimiento de voz para alineamiento forzado (forced alignment) distribuido por MezzoImmersion, desarrollado para la aplicación Mezzo. El objetivo es sincronizar un audiolibro con su texto de forma que las palabras se iluminen mientras el narrador las lee. Se compone de un archivo ONNX por idioma, cada uno derivado de los modelos wav2vec2-large-xlsr-53 afinados por Jonatas Grosman.

Los modelos originales se basan en la arquitectura wav2vec2-large-xlsr-53 de Meta AI (un transformer preentrenado con XLSR-53 sobre 53 idiomas y afinado por idioma con Common Voice y otros datos abiertos). Cada archivo es una exportación a ONNX en cuantización dinámica de 8 bits (QUInt8) para MatMul y Gemm, lo que reduce el tamaño y permite ejecución local ligera.

Es relevante porque ofrece una solución práctica y abierta para sincronización audio-texto multilingüe en ocho idiomas (inglés, español, francés, alemán, italiano, portugués, ruso y neerlandés) con licencia Apache 2.0, y con un formato (ONNX + int8) orientado a inferencia en dispositivos y aplicaciones embebidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2-large-xlsr-53 (transformer) |
| Parametros totales | no disponible (modelo base wav2vec2-large, ~317M por idioma; no especificado en la información) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio; salida de una fila de logits por cada 20 ms de audio) |
| Tipos de cuantizacion | ONNX int8 (QUInt8 en MatMul y Gemm) |
| Idiomas soportados | en, es, fr, de, it, pt, ru, nl |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (archivos read_along_<idioma>_int8.onnx) |

## Arquitectura y entrenamiento

Cada archivo es una exportación a ONNX de modelos wav2vec2-large-xlsr-53 afinados para un idioma concreto. El modelo base, `facebook/wav2vec2-large-xlsr-53`, es un transformer preentrenado por Meta AI con XLSR-53 sobre audio de 53 idiomas. Jonatas Grosman afinó versiones por idioma sobre Common Voice y otros datos abiertos de voz. El modelo produce logits con clasificación CTC para alineamiento forzado entre audio y texto.

Las exportaciones provienen de varios repositorios existentes: español, alemán e italiano de XDcobra (`wav2vec2-large-xlsr-53-*-ONNX`); francés de Poulpidot; portugués y ruso de onnx-community; inglés de Okello (`wav2vec2-large-xlsr-53-english.onnx`, con transposiciones de pesos plegadas y entrada/salida renombradas). Posteriormente se aplicó cuantización dinámica con ONNX Runtime (`weight_type=QUInt8` en MatMul y Gemm). Neerlandés es el archivo int8 propio de XDcobra sin cambios.

La entrada es `input_values` (audio mono a 16 kHz, normalizado a media cero y varianza unitaria) y la salida son `logits` (una fila por cada 20 ms de audio sobre el `vocab.json` del modelo base).

## Capacidades

- Reconocimiento automático de voz (ASR) con salida CTC por idioma.
- Alineamiento forzado de audio y texto (forced alignment) para sincronizar narración con texto de audiolibros.
- Procesamiento de audio mono a 16 kHz con resolución temporal de 20 ms.
- Ejecución local ligera mediante ONNX Runtime con cuantización int8.
- Soporte multilingüe en ocho idiomas: inglés, español, francés, alemán, italiano, portugués, ruso y neerlandés.
- No incluye soporte de generación de texto, tool calling, agentes ni vision.

## Casos de uso

- Sincronización de audiolibros con texto: el modelo permite alinear la narración con el libro para iluminar palabras a medida que se leen, gracias a la salida CTC a 20 ms y al alineamiento forzado.
- Aplicaciones de lectura asistida y accesibilidad: resaltar texto en tiempo real sincronizado con audio para usuarios con discapacidad visual o dificultades de lectura.
- Indexación de audios: generar marcas temporales por palabra o segmento para búsqueda y navegación en archivos de audio.
- Subtitulado y transcripción local: inferencia en dispositivos con ONNX int8 sin necesidad de GPU dedicada ni conexión a la nube.
- Aplicaciones móviles o escritorio de idiomas: integración en apps de aprendizaje de idiomas para resaltar pronunciación de texto leído.
- Procesamiento offline de archivos de audio con requisitos de privacidad: al ejecutarse localmente, se evita enviar datos de audio a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño total del repositorio: 2.8 GB (ocho archivos ONNX int8, uno por idioma).
- El uso es por idioma: se carga un único archivo `read_along_<idioma>_int8.onnx`, no todos a la vez.
- Ejecución mediante ONNX Runtime (CPU o GPU). No se especifican VRAM ni GPU recomendadas en la información.
- La cuantización int8 con QUInt8 en MatMul y Gemm busca reducir memoria y facilitar inferencia en CPU o dispositivos de borde; no hay cifras de latencia ni throughput proporcionadas.
- La resolución temporal de salida es de 20 ms por fila de logits.
- No se dispone de datos sobre si cabe en GPU de consumo ni sobre frameworks concretos como vLLM, llama.cpp o Ollama (son modelos de audio, no de lenguaje).

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Formato | Licencia | Tamaño |
|---|---|---|---|---|---|
| Mezzo listening packs | wav2vec2-large-xlsr-53 int8 | 8 idiomas | ONNX int8 | Apache 2.0 | 2.8 GB total |
| jonatasgrosman/wav2vec2-large-xlsr-53-* (base) | wav2vec2-large-xlsr-53 | por idioma | PyTorch/safetensors (no especificado) | Apache 2.0 | mayor que int8 |
| facebook/wav2vec2-large-xlsr-53 | wav2vec2 | 53 idiomas preentrenado | PyTorch | Apache 2.0 | ~1.2 GB aprox. (no disponible) |

Los datos exactos de rendimiento y especificaciones adicionales no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de alineamiento/ASR, no un modelo de lenguaje generativo; no sirve para tareas de texto general.
- Los resultados CTC pueden contener errores de transcripción o alineamiento en audio ruidoso o con solapamientos.
- Cada archivo cubre un solo idioma; no hay cobertura multilingüe simultánea en una única inferencia.
- La cuantización int8 puede introducir pequeñas pérdidas de precisión respecto al modelo base.
- Licencia Apache 2.0 permite uso comercial, pero se deben respetar las atribuciones de los modelos base y los autores originales.
- No se proporcionan métricas de rendimiento, por lo que la calidad debe validarse en el dominio concreto (audiolibros) antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/MezzoImmersion/mezzo-listening-packs
- Modelo base: https://huggingface.co/jonatasgrosman/wav2vec2-large-xlsr-53-english (y variantes por idioma)
- Modelo original de Meta: https://huggingface.co/facebook/wav2vec2-large-xlsr-53
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
