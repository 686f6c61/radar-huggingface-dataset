# geobasinas/supertonic-3-fp16

## Resumen

supertonic-3-fp16 es una conversión cuantizada a FP16 en formato ONNX del modelo de síntesis de voz Supertone/supertonic-3, publicada por el usuario geobasinas. Se trata de un build "trusted" generado directamente a partir de los pesos oficiales del modelo base, sin pesos de terceros, pensado para ejecutarse con ONNX Runtime en lugar de requerir el stack de entrenamiento original. El pipeline declarado es text-to-speech y el repositorio ocupa aproximadamente 0,2 GB.

El modelo resuelve el problema de desplegar TTS multilingüe (31 idiomas) en entornos de producción con requisitos de huella de memoria reducida: al mantener en FP16 los módulos `text_encoder`, `vector_estimator` y `vocoder`, mientras que `duration_predictor` permanece en FP32 por estabilidad (solo ~4 MB), el tamaño total baja de unos 400 MB a unos 200 MB. Es relevante ahora porque permite inferencia TTS ligera en GPU de consumo y aceleración vía DirectML en Windows o CoreML en macOS.

La información disponible no detalla la arquitectura interna del modelo base, el número de parámetros ni la longitud de contexto, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pipeline text-to-speech; componentes `text_encoder`, `vector_estimator`, `vocoder`, `duration_predictor`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (con `duration_predictor` en FP32) |
| Idiomas soportados | 31: ar, bg, cs, da, de, el, en, es, et, fi, fr, hi, hr, hu, id, it, ja, ko, lt, lv, nl, pl, pt, ro, ru, sk, sl, sv, tr, uk, vi |
| Licencia | OpenRAIL-M |
| Formato de pesos | ONNX (FP16, con `duration_predictor` en FP32) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base más allá de enumerar sus componentes: `text_encoder`, `vector_estimator`, `vocoder` y `duration_predictor`. El término "vector_estimator" y la mención a un "flow-matching sampler" en la verificación de calidad sugieren un modelo generativo basado en flow matching para la síntesis de audio, pero no se proporcionan detalles sobre capas, dimensiones ni diseño del encoder de texto.

Tampoco hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La única innovación técnica documentada en esta ficha es la propia conversión a FP16 para ONNX Runtime, que reduce el tamaño a la mitad y acelera la inferencia en proveedores de ejecución como DirectML (Windows) y CoreML (macOS). El sampler de flow matching introduce ruido nuevo en cada ejecución, por lo que las formas de onda a nivel de muestra difieren entre ejecuciones incluso en FP32.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en 31 idiomas.
- Soporte multilingüe amplio, incluyendo griego, hindi, coreano, japonés y la mayoría de lenguas europeas.
- Selección de estilo de voz mediante `get_voice_style` (por ejemplo, la voz "M1" en el ejemplo de la model card).
- Ejecución mediante ONNX Runtime, con aceleración en GPU vía DirectML (Windows) y CoreML (macOS).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio de entrada ni modo de pensamiento.

## Casos de uso

- Atención al cliente automatizada: el modelo puede sintetizar respuestas de voz en 31 idiomas, lo que permite atender usuarios en su idioma nativo con un único despliegue de ~200 MB.
- Audiolibros y narración de contenido: la selección de estilos de voz permite generar narraciones consistentes para artículos, libros o boletines, con huella de memoria reducida apta para servidores modestos.
- Sistemas de accesibilidad: conversión de texto a voz para lectores de pantalla o interfaces de asistencia, aprovechando la inferencia acelerada en Windows (DirectML) y macOS (CoreML).
- Integración en aplicaciones de escritorio: el formato ONNX permite empaquetar el modelo en aplicaciones nativas sin dependencias pesadas de frameworks de deep learning.
- Generación de avisos y notificaciones por voz: anuncios dinámicos en aplicaciones móviles o kioscos, con latencia reducida gracias a FP16.
- Prototipado de asistentes conversacionales: combinado con un LLM, el TTS puede cerrar el bucle de voz en demos y pruebas de concepto con requisitos de hardware bajos.
- Localización de contenido multimedia: doblaje automático de vídeos o podcasts a cualquiera de los 31 idiomas soportados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única verificación cualitativa documentada es una prueba de transcripción con una frase en griego e inglés:

| Build | Transcripción |
|---|---|
| FP32 | "Yes, so this is a test of Greek and English." |
| FP16 | "Yes, this is a test of Greek and English." |

Las palabras coinciden; las formas de onda difieren a nivel de muestra porque el sampler de flow matching usa ruido nuevo en cada ejecución.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa ~0,2 GB, por lo que la huella de memoria es muy reducida y cabe con holgura en cualquier GPU de consumo.
- GPU recomendadas: no se especifican modelos concretos; la model card menciona aceleración mediante DirectML en GPU de Windows y CoreML en macOS.
- Cabe en GPU de consumo: sí, dado el tamaño de ~200 MB en FP16.
- Opciones de despliegue: ONNX Runtime (con proveedores DirectML y CoreML); la librería `supertonic` con `TTS(model_dir=..., auto_download=False)`.
- Latencia y throughput estimados: no disponibles; la model card indica únicamente que FP16 "runs faster" que FP32 en DirectML y CoreML.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. La única referencia es el modelo base Supertone/supertonic-3 en FP32, del que esta ficha es una conversión:

| Modelo | Formato | Tamano | Licencia | Notas |
|---|---|---|---|---|
| geobasinas/supertonic-3-fp16 | ONNX FP16 | ~200 MB | OpenRAIL-M | Conversion del base, `duration_predictor` en FP32 |
| Supertone/supertonic-3 | no disponible | ~400 MB (segun la model card) | OpenRAIL-M | Modelo base oficial |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica de forma directa a un TTS, pero la calidad de la pronunciación puede variar entre idiomas; la verificación documentada se limita a una frase en griego e inglés.
- Limitaciones de contexto o idioma: no se documenta la longitud máxima de texto por síntesis; los 31 idiomas están listados pero no se detalla la calidad por idioma.
- Restricciones de licencia: OpenRAIL-M, la misma que el modelo base; la model card indica que debe marcarse el habla generada como generada por máquina cuando la licencia lo exija.
- Caveats para producción: las formas de onda varían entre ejecuciones por el ruido del sampler de flow matching; `duration_predictor` debe permanecer en FP32 para estabilidad; el repositorio tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria.
- El modelo es una conversión de terceros (geobasinas) del modelo oficial de Supertone; la model card afirma que no contiene pesos de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/geobasinas/supertonic-3-fp16
- Modelo base: https://huggingface.co/Supertone/supertonic-3
