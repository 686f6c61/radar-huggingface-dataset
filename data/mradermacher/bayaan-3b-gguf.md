# mradermacher/Bayaan-3B-GGUF

## Resumen

Bayaan-3B es un modelo de lenguaje bilingue urdu-ingles de 3.085 millones de parametros (3,08 B) desarrollado por Asadbuilds y distribuido en formato GGUF por mradermacher. Segun las etiquetas de la model card, esta construido sobre la arquitectura Qwen2.5 y entrenado con el dataset GanjinaUrdu, con enfasis en el idioma urdu y en la escritura nastaliq.

Esta ficha corresponde a la version cuantizada en GGUF del modelo original, que facilita su despliegue en entornos locales y con recursos limitados mediante llama.cpp, Ollama u otros motores compatibles con GGUF. El repositorio ofrece cuantizaciones estaticas desde Q2_K (1,4 GB) hasta f16 (6,3 GB), lo que permite ajustar el equilibrio entre calidad y requisitos de memoria.

Su relevancia radica en la escasez de modelos abiertos con soporte especifico para urdu y escritura nastaliq, un nicho poco cubierto por los grandes modelos multilingues. La licencia Apache 2.0 permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (basada en Qwen2.5, segun etiquetas) |
| Parametros totales | 3.085.383.680 (3,08 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Urdu (ur) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo base en formato transformers) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer derivada de Qwen2.5, con 3,08 B de parametros. Las etiquetas indican que el modelo base es Asadbuilds/Bayaan-3B, del que esta version GGUF es una cuantizacion estatica generada por mradermacher mediante conversion desde el formato Hugging Face (convert_type: hf).

El entrenamiento se asocia al dataset Asadbuilds/GanjinaUrdu, orientado al urdu y a la escritura nastaliq. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en urdu e ingles (el repositorio esta marcado como "conversational").
- Soporte especifico para urdu y escritura nastaliq, con enfasis en el par bilingue urdu-ingles.
- Capacidad de razonamiento y generacion de codigo: no documentada de forma explicita en la informacion disponible, aunque heredada potencialmente de la base Qwen2.5.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a urdu e ingles segun las etiquetas del modelo.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Atencion al cliente en urdu: el modelo puede gestionar conversaciones en urdu e ingles, lo que permite atender a usuarios paquistanies en su idioma nativo con un despliegue local de bajo coste (cuantizacion Q4_K_M de 2,0 GB).
- Traduccion urdu-ingles: util para traduccion bidireccional en aplicaciones de documentacion, correo o soporte, aprovechando su entrenamiento bilingue.
- Procesamiento de texto en nastaliq: aplicaciones de OCR o normalizacion de texto que requieran generar o completar texto en escritura nastaliq.
- Despliegue en dispositivos con recursos limitados: al caber en cuantizaciones de 1,4-2,0 GB, es adecuado para portatiles, Raspberry Pi o entornos edge sin GPU dedicada.
- Prototipado de asistentes conversacionales regionales: para desarrolladores que necesiten un chatbot en urdu sin depender de APIs en la nube.
- Educacion y contenido en urdu: generacion de material didactico o resumenes en urdu para plataformas educativas locales.
- Investigacion en NLP de bajos recursos: como punto de partida para fine-tuning en tareas especificas del urdu.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): entre 1,4 GB (Q2_K) y 6,3 GB (f16). Con overhead de contexto y KV cache, se recomienda anadir 0,5-2 GB adicionales segun la longitud de contexto.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4_K_M o superiores; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM; tambien en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y otros motores compatibles con GGUF. El repositorio esta marcado como "endpoints_compatible".
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Bayaan-3B (GGUF) | 3,08 B | No disponible | Urdu, ingles | Apache 2.0 | GGUF |
| Qwen2.5-3B | 3,09 B | 32K (segun documentacion publica de Qwen2.5) | Multilingue (29+ idiomas) | Apache 2.0 | safetensors, GGUF |
| Llama-3.2-3B | 3,21 B | 128K (segun documentacion publica) | Multilingue (8 idiomas) | Llama 3.2 Community | safetensors, GGUF |

Bayaan-3B se diferencia de Qwen2.5-3B y Llama-3.2-3B por su especializacion en urdu y nastaliq, aunque con un soporte multilingue mucho mas limitado (solo urdu e ingles). Los datos de contexto de Bayaan-3B no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero al estar entrenado principalmente con datos en urdu, puede presentar sesgos culturales y linguisticos propios de esa fuente.
- Riesgo de alucinacion: presente como en cualquier modelo de 3 B de parametros; no se han publicado evaluaciones de fidelidad.
- Limitaciones de contexto o idioma: solo soporta urdu e ingles; el contexto maximo no esta documentado, lo que dificulta planificar aplicaciones que requieran ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de licencia.
- Caveats para produccion: las cuantizaciones Q2_K y Q3_K_M pueden degradar la calidad; se recomienda Q4_K_M o superior para produccion. No hay cuantizaciones ponderadas/imatrix disponibles segun la model card. El modelo tiene solo 1.590 descargas y 0 likes, lo que indica una validacion comunitaria muy limitada.
- Al ser una cuantizacion estatica de terceros (mradermacher), la calidad depende de la fidelidad de la conversion respecto al modelo base Asadbuilds/Bayaan-3B.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Bayaan-3B-GGUF
- Modelo base: https://huggingface.co/Asadbuilds/Bayaan-3B
- Dataset: https://huggingface.co/datasets/Asadbuilds/GanjinaUrdu
- Pagina de descargas y vision general: https://hf.tst.eu/model#Bayaan-3B-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
