# gnehs/BreezyVoice-ONNX

## Resumen

BreezyVoice-ONNX es una exportación a formato ONNX del modelo de síntesis de voz BreezyVoice desarrollado por MediaTek Research, especializado en mandarín taiwanés. La versión que nos ocupa, publicada por el usuario gnehs, reescribe los grafos del modelo original para que puedan ejecutarse íntegramente en el navegador mediante onnxruntime-web sobre WebGPU, sin necesidad de servidor ni de subir datos a la nube. El repositorio ocupa 0,9 GB e incluye pesos cuantizados a 4 bits en el modelo de lenguaje y el codificador de texto, fp16 en el encoder y estimador de flow-matching, y fp32 en el vocoder HiFT.

El modelo resuelve el problema de desplegar TTS neuronal de calidad en entornos cliente (navegador, dispositivos sin GPU dedicada) manteniendo una huella de descarga de aproximadamente 500 MB y una latencia compatible con uso interactivo. La arquitectura subyacente combina un modelo de lenguaje autorregresivo que genera tokens de habla, un módulo de flow-matching para la predicción de mel-espectrogramas y un vocoder HiFT que sintetiza la forma de onda a 22.050 Hz. El contexto de texto no se expresa en tokens de ventana al uso, sino en la longitud de la frase de entrada: la model card recomienda una frase por llamada.

La relevancia actual radica en que demuestra que un pipeline TTS completo (tokenizador de texto, LM de tokens de habla, flow-matching con classifier-free guidance y vocoder) puede fragmentarse en grafos ONNX independientes y orquestarse desde JavaScript, habilitando aplicaciones de voz privadas y de baja latencia en el propio dispositivo del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline TTS: tokenizador de texto (tiktoken BPE), LM autorregresivo de tokens de habla con caché K/V, flow-matching (encoder + estimador de velocidad), vocoder HiFT |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la model card recomienda una frase por llamada) |
| Tipos de cuantizacion | 4 bits (MatMulNBits) en LM y text encoder; fp16 en flow encoder/estimator y proyección de entrada del LM; 8 bits por canal en el tokenizador de habla; fp32 en vocoder HiFT, CAM++ y embeddings auxiliares |
| Idiomas soportados | zh (mandarín taiwanés) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (grafos), tablas `.f16`/`.f32` auxiliares, tokenizador en `tokenizer/` |

## Arquitectura y entrenamiento

El pipeline exportado se compone de varias etapas encadenadas. Primero, un tokenizador de texto basado en tiktoken BPE convierte la entrada en tokens; después, `text_encoder.onnx` genera los embeddings y representaciones del texto. El modelo de lenguaje de tokens de habla (`llm_step.onnx` para decodificación paso a paso con caché K/V explícita, o `llm.onnx` para decodificación por lotes) muestrea tokens de habla con top-25 sampling. A continuación, `flow_encoder.onnx` y `flow_estimator.onnx` implementan un esquema de flow-matching con pasos de Euler (10 pasos, schedule coseno, CFG 0,7) condicionado por el clip de prompt de la voz, y finalmente `hift.onnx` convierte el mel-espectrograma en forma de onda a 22.050 Hz.

La exportación introduce cambios relevantes respecto al modelo original: los grafos se reescriben para que el LM opere un paso cada vez con caché K/V explícita y para que el bucle de Euler y el muestreo top-25 se ejecuten en JavaScript. Los pesos se cuantizan con MatMulNBits a 4 bits, salvo la proyección de entrada del LM, que se mantiene en fp16 porque cuantizarla provocaba un fin de habla prematuro. El vocoder permanece en fp32 y algunas convoluciones se rellenan para sortear problemas de kernels de onnxruntime-web 1.31 en WebGPU. El tokenizador de habla se cuantiza a 8 bits por canal solo en MatMul, con un 93 % de coincidencia de tokens respecto al modelo fp32 en un clip de prueba. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Síntesis de voz (text-to-speech) en mandarín taiwanés a 22.050 Hz.
- Clonación de voz a partir de un clip: requiere `speech_tokenizer.onnx` (CosyVoice v1) y `campplus.onnx` (encoder de hablante CAM++).
- Dos voces integradas (`female_zh`, `male_zh`), sintéticas, generadas con Qwen3-TTS voice design, no grabaciones de personas reales.
- Decodificación por lotes de dos frases simultáneas mediante `llm.onnx` y caché K/V gestionada por el llamador.
- Ajuste de velocidad mediante el parámetro `flowSteps` (5 pasos reducen a la mitad el coste del flow-matching).
- Ejecución íntegra en el navegador con onnxruntime-web sobre WebGPU, sin subida de datos.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Lectura por voz en aplicaciones web: integrar `example/breezyvoice.js` como módulo ES permite añadir TTS a una página sin backend, cargando unos 500 MB desde el repositorio y sintetizando en el dispositivo del usuario.
- Privacidad en la síntesis: al ejecutarse todo en WebGPU local, el texto del usuario no sale del navegador, lo que encaja en entornos sanitarios, legales o educativos con requisitos de confidencialidad.
- Accesibilidad para contenido en mandarín taiwanés: convertir artículos o interfaces en audio para usuarios con discapacidad visual, con la ventaja de que el modelo está especializado en esa variante lingüística.
- Prototipado rápido de voces: la clonación con `speech_tokenizer.onnx` y `campplus.onnx` permite generar una voz a partir de un clip corto para demos y pruebas de concepto.
- Aplicaciones offline o de borde: al no requerir servidor, puede desplegarse en quioscos, dispositivos educativos o entornos con conectividad limitada, siempre que el navegador soporte WebGPU.
- Generación de audio para contenido multimedia: síntesis de locuciones para vídeos, audiolibros o podcasts en mandarín taiwanés con control de velocidad mediante `flowSteps`.
- Evaluación de TTS neuronal en el navegador: sirve como referencia para comparar latencia y calidad de pipelines ONNX frente a alternativas en servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta que el tokenizador de habla cuantizado a 8 bits coincide en un 93 % de tokens con el modelo fp32 en un clip de prueba, y que reducir `flowSteps` a 5 aproximadamente duplica la velocidad del flow-matching.

## Requisitos de hardware

- Descarga inicial de aproximadamente 500 MB para el pipeline completo en el navegador.
- Repositorio total de 0,9 GB.
- Requiere un navegador con soporte de WebGPU (Chrome/Edge recientes, Safari en versiones compatibles); sin WebGPU el pipeline no puede ejecutarse tal cual.
- VRAM estimada: no disponible de forma explícita; el diseño está pensado para GPUs integradas y dedicadas de consumo que expongan WebGPU.
- GPU recomendadas: no disponibles en la información proporcionada; el modelo está orientado a ejecución en navegador, no a servidores A100/H100.
- Cabe en GPU de consumo: sí, siempre que el navegador exponga WebGPU; no se especifican modelos concretos.
- Opciones de despliegue: onnxruntime-web sobre WebGPU (soporte oficial del repositorio); otros runtimes ONNX no están documentados en la model card.
- Latencia y throughput: no disponibles; solo se indica que `flowSteps: 5` reduce aproximadamente a la mitad el coste del flow-matching.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|
| BreezyVoice-ONNX (este) | no disponible | no disponible (frase por llamada) | zh (mandarín taiwanés) | Apache-2.0 | Navegador, ONNX + WebGPU |
| MediaTek-Research/BreezyVoice (original) | no disponible | no disponible | zh (mandarín taiwanés) | Apache-2.0 | Servidor, framework original |
| CosyVoice (referencia del tokenizador) | no disponible | no disponible | zh y otros | no disponible en la información | Servidor |
| Qwen3-TTS (usado para generar las voces integradas) | no disponible | no disponible | no disponible | no disponible en la información | no disponible |

La comparación cuantitativa de rendimiento entre estas alternativas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta mandarín taiwanés (`zh`); no se documentan otros idiomas.
- La model card recomienda una frase por llamada; entradas largas deben dividirse, lo que limita el contexto efectivo.
- Riesgo de alucinación acústica y de pronunciación incorrecta en textos con números, siglas o nombres propios no vistos en entrenamiento; no se documentan métricas de inteligibilidad.
- Las dos voces integradas son sintéticas (generadas con Qwen3-TTS voice design), no grabaciones de personas reales; su uso debe revisarse según la normativa aplicable.
- La clonación de voz exige `speech_tokenizer.onnx` y `campplus.onnx` y plantea riesgos de suplantación; no se documentan salvaguardas en el repositorio.
- La cuantización a 4 bits del LM y a 8 bits del tokenizador de habla introduce degradación (93 % de coincidencia de tokens en el tokenizador); la proyección de entrada del LM debe permanecer en fp16 para evitar fin de habla prematuro.
- Dependencia de WebGPU y de onnxruntime-web 1.31; los rellenos en convoluciones y el vocoder en fp32 son parches para problemas de kernels que pueden variar entre versiones.
- Licencia Apache-2.0 permite uso comercial, pero la atribución al modelo original de MediaTek Research debe mantenerse; conviene revisar la model card original para condiciones de uso previsto.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/gnehs/BreezyVoice-ONNX
- Modelo base: https://huggingface.co/MediaTek-Research/BreezyVoice
- Demo online: https://tools.gnehs.net/text-to-speech/
- Ejemplo de navegador: carpeta `example/` del repositorio (`breezyvoice.js`, `index.html`)
- Tokenizador de habla CosyVoice v1: referenciado en la model card, sin enlace directo disponible
