# Fraunhofer-IEM/tiny-voca-de-en

## Resumen

Tiny Voca German/English es un par de modelos de sintesis de voz (text-to-speech) de roster fijo desarrollados por Fraunhofer-IEM, entrenados desde inicializacion aleatoria sobre la arquitectura tiny-voca. No son un fine-tune de los pesos preentrenados de tiny-voca: cada variante se entreno durante 104.000 pasos fijos con supervision de voces ficticias generadas localmente con Qwen. El objetivo es ofrecer un TTS ligero (alrededor de 4,5 millones de parametros) con voces sinteticas disenadas, sin grabaciones humanas reales, para aleman e ingles.

El repositorio incluye dos variantes: `voca8` (4.541.899 parametros, 4 voces en aleman y 4 en ingles) y `voca64` (4.563.403 parametros, 32 voces en aleman y 32 en ingles). La entrada no es texto plano ni audio de referencia, sino una secuencia de fonemas y estres de 88 simbolos (ABI append-only); la inferencia completa de texto requiere los componentes `nrmlz` y `Phony`. La salida es audio mono a 24 kHz.

Su relevancia radica en que demuestra un enfoque de TTS extremadamente compacto y ejecutable en CPU, con voces ficticias que evitan problemas de suplantacion de identidad, y con trazabilidad de procedencia (hashes de checkpoint y pesos en la configuracion). Es un modelo de investigacion y demostracion mas que un sistema listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | tiny-voca (arquitectura TTS de roster fijo) |
| Parametros totales | 4.541.899 (`voca8`) / 4.563.403 (`voca64`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada por secuencia de fonemas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | aleman (de), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (18.186.220 bytes en `voca8`, 18.272.244 bytes en `voca64`) |

## Arquitectura y entrenamiento

Los modelos siguen la arquitectura tiny-voca con roster de voces fijo: cada variante dispone de embeddings de voz propios del checkpoint (4 o 32 voces por idioma), etiquetados de forma local al checkpoint aunque las etiquetas coincidan entre variantes. La entrada es un ABI de fonemas y estres de 88 simbolos, append-only, y la salida es una forma de onda a 24 kHz en mono. La inferencia de texto completo requiere un frontend de normalizacion (`nrmlz`) y un fonemizador (`Phony`).

El entrenamiento se realizo desde inicializacion aleatoria, no como fine-tune de pesos preentrenados de tiny-voca, con 104.000 pasos fijos en ambas variantes. La supervision proviene de voces ficticias generadas localmente con Qwen, y el dataset asociado es `Fraunhofer-IEM/designed-voices-de-en`. El autor advierte que igual numero de pasos no implica igual exposicion por voz ni una comparacion aislada de capacidad. Los tensores sobreviven exactamente a la exportacion: cuatro casos nativos fijos por variante coincidieron muestra a muestra con la forma de onda original. La semilla de ruido neutro por defecto es 20261119.

## Capacidades

- Sintesis de voz a partir de fonemas y estres (ABI de 88 simbolos), no de texto plano directo.
- Roster de voces fijo: 4 voces por idioma en `voca8` y 32 por idioma en `voca64`, todas ficticias y disenadas.
- Soporte de aleman e ingles.
- Salida de audio mono a 24 kHz.
- Inferencia en CPU mediante el paquete de referencia `designed-tts` y demo en navegador ejecutable en CPU.
- Metadatos de marcado de voz generada por IA en los WAV exportados por la demo (comentario RIFF INFO y entrada XMP con tipo `trainedAlgorithmicMedia`).
- No soporta clonacion zero-shot, inferencia con audio de referencia ni control fiable de emocion.

## Casos de uso

- Prototipado de interfaces de voz en aleman e ingles: el modelo permite generar avisos y prompts hablados en CPU sin GPU, lo que facilita iterar en entornos de desarrollo y demos web.
- Investigacion en TTS ligero: con 4,5 millones de parametros y entrenamiento reproducible desde cero, sirve como linea base para estudiar arquitecturas compactas de sintesis de voz.
- Generacion de contenido sintetico etiquetado: los WAV de la demo incluyen metadatos que acreditan que el audio es generado por IA, util para pipelines que exigen trazabilidad de origen.
- Sistemas de accesibilidad en local: lectura de avisos o textos normalizados en un dispositivo sin GPU, aprovechando la inferencia en CPU y el bajo consumo de memoria.
- Pruebas de pipeline de fonemizacion: al requerir `nrmlz` y `Phony`, el modelo sirve para validar frontends de texto a fonemas en aleman e ingles antes de integrar un TTS mayor.
- Evaluacion comparativa de rosters de voces: las variantes `voca8` y `voca64` permiten estudiar el efecto del numero de voces sobre la calidad percibida en un mismo presupuesto de parametros.
- Demostraciones educativas de TTS en navegador: la Space de Fraunhofer-IEM ejecuta el pipeline completo en CPU, adecuada para talleres y formacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no debe tratarse una puntuacion numerica o de ASR como medida de naturalidad, y que la calidad varia segun la voz.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo es de ~4,5 millones de parametros y los pesos safetensors ocupan unos 18 MB por variante, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: no disponible; la inferencia de referencia esta pensada para CPU.
- Cabe en GPU consumer: si, con margen amplio, aunque no se documentan requisitos especificos.
- Opciones de despliegue: paquete de referencia `designed-voices-tts` (instalable con `uv pip install` desde el archivo fijado en el repositorio de GitHub) y demo en Space de Hugging Face ejecutable en CPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. El autor aclara que no es una cualificacion de ONNX/WASM, telefono, streaming TTFA ni RAM minima.
- Los tamanos indicados excluyen assets de frontend y runtime.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos TTS.

## Limitaciones y advertencias

- No soporta clonacion zero-shot, inferencia con audio de referencia ni control fiable de emocion.
- La calidad varia segun la voz; el registro grave puede sonar metalico o con fase.
- No debe usarse para imitar la voz o identidad de una persona real, presentar voz generada como grabacion real, enganar (llamadas fraudulentas, noticias falsas, desinformacion) ni producir contenido ilegal, acosador, difamatorio o discriminatorio.
- Las voces son ficticias y disenadas; no se incluyen grabaciones humanas ni rankings privados.
- La entrada es un ABI de fonemas y estres, no texto ni audio; la inferencia de texto completo depende de `nrmlz` y `Phony`.
- Los embeddings de voz son locales al checkpoint aunque las etiquetas coincidan entre variantes.
- El dataset publico del propietario esta en proceso de subida; no hay revision publica completa que reproduzca todo el subconjunto de entrenamiento congelado.
- El tooling completo de entrenamiento y la Space cliente estan en progreso.
- El modelo no esta cualificado para ONNX/WASM, telefono, streaming TTFA ni RAM minima.
- Licencia Apache 2.0: uso comercial permitido segun la licencia, pero sujeto a las prohibiciones de uso del autor y a la legislacion aplicable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Fraunhofer-IEM/tiny-voca-de-en
- Dataset: https://huggingface.co/datasets/Fraunhofer-IEM/designed-voices-de-en
- Demo en Space: https://huggingface.co/spaces/Fraunhofer-IEM/designed-voices-tts
- Repositorio de inferencia de referencia: https://github.com/fraunhofer-iem/designed-voices-tts
- Revision fijada: `24bc402df7fdb29adb07e27e4f707edd523788dc`
- Proyecto ENGAGE-KI: https://engage-ki.de/
