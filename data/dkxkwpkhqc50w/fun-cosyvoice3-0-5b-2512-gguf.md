# dkXKwPKhQc50W/Fun-CosyVoice3-0.5B-2512-GGUF

## Resumen

Fun-CosyVoice3-0.5B-2512-GGUF es una distribucion no oficial en formato GGUF del modelo de sintesis de voz FunAudioLLM/Fun-CosyVoice3-0.5B-2512, publicada por el usuario comunitario dkXKwPKhQc50W. El modelo base pertenece a la familia CosyVoice3 de Alibaba FunAudioLLM, orientada a text-to-speech (TTS) de calidad conversacional, y esta pensado para ejecutarse sobre el runtime en C++ cosyvoice.cpp, que reimplementa el pipeline de inferencia original sobre GGML.

La relevancia de este paquete reside en que permite desplegar un modelo TTS de aproximadamente 0,86 mil millones de parametros en entornos sin Python ni dependencias pesadas, con variantes cuantizadas que van desde 3,21 GiB (F32) hasta 0,42 GiB (Q2_K). La recomendacion del autor es Q8_0 (0,88 GiB) como opcion por defecto por su calidad casi sin perdida perceptible.

Se trata de un artefacto comunitario, no oficial, con licencia Apache-2.0 sobre los pesos y MIT sobre el runtime. No incluye informacion sobre idiomas soportados ni benchmarks en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS de la familia CosyVoice3; runtime GGML/C++) |
| Parametros totales | 859.171.197 (segun safetensors del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_1, Q5_K_M, Q5_K_S, Q5_K_XXS, Q5_0, Q4_K_M, Q4_K_S, Q4_1, Q4_K_XXS, Q4_0, Q3_K_M, Q3_K_S, Q3_K_XXS, Q2_K_L, Q2_K |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 (pesos); MIT (runtime cosyvoice.cpp) |
| Formato de pesos | GGUF (tambien ONNX en los tags del repo) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base. Se sabe que sigue la arquitectura y el comportamiento de inferencia de las versiones upstream de CosyVoice, reimplementadas para despliegue en C++/GGML. El tokenizer esta adaptado de llama.cpp y modificado para este proyecto. No se proporcionan datos sobre volumen de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

El paquete incluye un fichero adicional de prompt-speech en formato GGUF (`prompt_speech.gguf`) que se pasa al runtime mediante el flag `--prompt-speech`, lo que sugiere un modo de clonacion de voz o condicionamiento por audio de referencia. El runtime requiere soporte AVX2 en algunas de sus partes.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto plano, generando ficheros WAV.
- Condicionamiento mediante audio de referencia en formato GGUF (prompt-speech), presumiblemente para clonacion o estilo de voz.
- Ejecucion local en C++ sobre GGML, sin dependencia de Python.
- Backend GPU dependiente de la pila GGML y del driver disponibles.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada distinto al prompt o modo thinking.
- Cobertura multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Sintesis de voz en dispositivos con recursos limitados: la variante Q4_K_M (0,59 GiB) permite generar audio en equipos sin GPU dedicada, usando el runtime C++ con AVX2.
- Integracion en pipelines nativos: al ser un binario `cosyvoice-cli`, se puede invocar desde scripts de shell o servicios en C++ sin arrancar un stack Python.
- Generacion de audiolibros o narracion por lotes: la variante Q8_0 (0,88 GiB) ofrece calidad casi sin perdida y cabe en memoria de cualquier maquina moderna, permitiendo procesar textos largos en serie.
- Prototipado de asistentes de voz embebidos: el bajo peso del modelo (menos de 1 GiB cuantizado) facilita su inclusion en imagenes de contenedor ligeras.
- Clonacion o adaptacion de voz: el flag `--prompt-speech` permite condicionar la salida con un audio de referencia, util para demos de personalizacion de voz.
- Evaluacion comparativa de cuantizaciones: el paquete incluye 19 variantes, lo que permite medir el compromiso calidad/tamano en un mismo pipeline antes de fijar una version para produccion.
- Pruebas de integracion en CI: al ser un binario determinista y ligero, se puede usar en tests automatizados que verifiquen la generacion de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye valoraciones subjetivas de calidad de audio por cuantizacion (por ejemplo, Q8_0 sin perdida audible, Q4_K_M con audio ocasionalmente apagado, Q2_K con artefactos severos).

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 0,42 GiB (Q2_K) y 3,21 GiB (F32); la opcion recomendada Q8_0 ocupa 0,88 GiB.
- GPU recomendadas: no se especifican modelos concretos; el backend GPU depende de GGML y del driver. Cualquier GPU con soporte GGML deberia poder ejecutar el modelo.
- Cabe en GPU de consumo: si, todas las variantes cuantizadas caben ampliamente en GPUs de consumo con 4 GB o mas de VRAM; incluso en CPU con AVX2.
- Opciones de despliegue: `cosyvoice.cpp` (CLI `cosyvoice-cli`) es el runtime previsto. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Distribucion no oficial: no es un release de CosyVoice ni de FunAudioLLM; el mantenimiento depende de un desarrollador comunitario.
- Runtime especifico: esta pensado exclusivamente para `cosyvoice.cpp`; no es directamente compatible con llama.cpp, Ollama u otros runners GGUF genericos.
- Requiere AVX2 en partes del runtime, lo que excluye CPUs antiguas.
- El fichero de prompt-speech debe estar en formato GGUF; no se aceptan WAV directamente en el flag `--prompt-speech`.
- Calidad degradada en cuantizaciones bajas: Q4 y Q3 presentan artefactos audibles; Q2_K es practicamente ruido con habla discernible.
- Idiomas soportados no documentados: no se puede asumir cobertura multilingue sin verificacion.
- Riesgo de alucinacion o artefactos de pronunciacion en cuantizaciones agresivas.
- Licencia Apache-2.0 en pesos y MIT en runtime, lo que permite uso comercial, pero conviene verificar la licencia del modelo base upstream antes de produccion.
- Sin benchmarks publicados: no hay evidencia objetiva de calidad frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dkXKwPKhQc50W/Fun-CosyVoice3-0.5B-2512-GGUF
- Modelo base: https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512
- Runtime cosyvoice.cpp: https://github.com/Lourdle/cosyvoice.cpp
