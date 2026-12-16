# client-onnx-hub/supertonic-3

## Resumen

`client-onnx-hub/supertonic-3` es una conversión a ONNX del modelo de síntesis de voz `Supertone/supertonic-3`, publicada por el usuario `client-onnx-hub` con el objetivo de habilitar inferencia en navegador mediante WebGPU y WASM. No se trata de un modelo nuevo, sino de un artefacto derivado (cuantizado y exportado) del modelo original de Supertone, empaquetado en la librería `onnxruntime` y con un tamaño total de repositorio de aproximadamente 0,2 GB.

La ficha del repositorio indica que se incluyen variantes de precisión `fp16`, con el predictor de duración (`duration_predictor.onnx`) mantenido en FP32 por motivos de estabilidad numérica, y que se han fusionado y deduplicado grafos del decodificador durante la exportación. La licencia declarada es `openrail` (OpenRAIL-M), heredada del modelo original, y se incluye el fichero `LICENSE` upstream de forma literal.

Su relevancia radica en que permite ejecutar un modelo TTS de calidad en entornos cliente sin servidor dedicado, algo útil para aplicaciones web, extensiones y despliegues edge. La información pública disponible es muy escasa: no hay datos de arquitectura, parámetros, idiomas ni benchmarks en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de text-to-speech; arquitectura interna del upstream no especificada en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (decodificador y predictor de duracion en FP32); cuantizacion adicional no detallada |
| Idiomas soportados | no disponible |
| Licencia | openrail (OpenRAIL-M, heredada de Supertone/supertonic-3) |
| Formato de pesos | ONNX (onnxruntime) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo: solo indica que es un modelo de text-to-speech (`pipeline: text-to-speech`) y que esta build concreta es una exportacion a ONNX pensada para WebGPU/WASM. Se menciona que se han fusionado y deduplicado grafos del decodificador "donde aplica" y que el predictor de duracion se mantiene en FP32 para preservar estabilidad, lo que sugiere una arquitectura de tipo TTS con etapas separadas de prediccion de duracion y decodificacion acustica, aunque no se detalla su naturaleza (diffusion, flow matching, autoregresiva, etc.).

No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset, ni sobre si hubo tecnicas de alineamiento o ajuste fino (RLHF, DPO u otras). Tampoco se documentan innovaciones tecnicas del modelo upstream en la informacion proporcionada.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto.
- Inferencia en navegador mediante ONNX Runtime con backends WebGPU y WASM.
- Ejecucion en cliente sin servidor (edge/client-side inference).
- Variantes de precision fp16 para reducir huella de memoria, con predictor de duracion en FP32.
- No se documenta soporte de tool calling, agentes, vision, audio de entrada, modo de razonamiento ni capacidades multilingues en la informacion disponible.

## Casos de uso

- Lectura de articulos y contenido web en el navegador: el modelo puede integrarse en una extension o pagina web para leer en voz alta texto seleccionado por el usuario, aprovechando la inferencia ONNX en WebGPU/WASM sin enviar datos a un servidor.
- Accesibilidad para personas con discapacidad visual: conversion de texto de interfaces, formularios o documentos a voz directamente en el cliente, reduciendo latencia y dependencia de servicios externos.
- Asistentes conversacionales en aplicaciones web: sintetizar respuestas de un chatbot en el propio navegador para evitar el coste y la latencia de un endpoint TTS remoto.
- Sistemas de navegacion por voz en aplicaciones offline: generar avisos hablados en aplicaciones de escritorio o web que funcionan sin conexion, gracias al empaquetado ONNX autocontenido.
- Prototipado rapido de demos TTS: al ser un repositorio de ~0,2 GB en ONNX, permite montar demos en paginas estaticas y entornos serverless sin infraestructura de GPU.
- Educacion y e-learning: narracion de contenidos formativos en el cliente, con control de privacidad al no requerir subir el texto a un servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repositorio completo ocupa ~0,2 GB, por lo que la huella en memoria es reducida y compatible con entornos de poca memoria.
- GPU recomendadas: no especificadas. El objetivo declarado es WebGPU/WASM, por lo que se orienta a GPUs integradas y discretas de consumo en navegador.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con soporte WebGPU (incluidas integradas modernas), aunque no se aportan requisitos minimos concretos.
- Opciones de despliegue: ONNX Runtime (WebGPU, WASM), y en general cualquier runtime compatible con ONNX (por ejemplo, ONNX Runtime en Python/C++); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS ONNX).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar con alternativas concretas (parametros, contexto, rendimiento y licencia de posibles modelos TTS comparables no estan en la informacion proporcionada). Comparativa: no disponible.

## Limitaciones y advertencias

- Informacion muy escasa: no hay datos de arquitectura, parametros, idiomas ni benchmarks, lo que dificulta evaluar calidad y adecuacion en produccion.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingue ni castellano.
- Riesgo de alucinacion y artefactos de sintesis: no evaluado en la informacion disponible; en TTS conviene validar pronunciacion, prosodia y estabilidad en textos largos.
- Licencia OpenRAIL-M: incluye restricciones de uso (uso responsable) ademas de obligaciones de atribucion; revisar el fichero LICENSE upstream antes de uso comercial.
- Build derivada y cuantizada: al ser una exportacion ONNX con fusiones de grafos y fp16, puede haber diferencias de calidad respecto al modelo original `Supertone/supertonic-3`; no se documenta una evaluacion comparativa.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia publica de uso ni validacion por la comunidad.
- Predictor de duracion en FP32: implica que no toda la pipeline es fp16, con posibles requisitos mixtos de precision en el runtime.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/client-onnx-hub/supertonic-3
- Modelo base: https://huggingface.co/Supertone/supertonic-3
