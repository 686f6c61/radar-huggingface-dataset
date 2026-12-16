# mradermacher/PMM-9B-GGUF

## Resumen

PMM-9B-GGUF es la version cuantizada en formato GGUF del modelo PMM-9B, desarrollado por Shadow-Weave y convertido por mradermacher. El modelo cuenta con 9.197.093.888 parametros y esta etiquetado para tareas de comprension de video largo, memoria multimodal y uso como agente, lo que sugiere una arquitectura multimodal orientada a mantener contexto extendido sobre entradas de video.

La ficha de Hugging Face lo clasifica como modelo conversacional con licencia Apache 2.0 y lo etiqueta para el idioma ingles. El repositorio ofrece un conjunto amplio de cuantizaciones GGUF estaticas (desde Q2_K hasta f16) junto con ficheros mmproj para el componente multimodal, lo que facilita su despliegue en entornos con recursos limitados mediante llama.cpp u Ollama.

Su relevancia radica en que permite ejecutar localmente un modelo de 9B con capacidades multimodales y de memoria extendida sin depender de infraestructura en la nube, aunque la informacion publica disponible sobre arquitectura, entrenamiento y rendimiento es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 9.197.093.888 (~9,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en transformers |

## Arquitectura y entrenamiento

No se ha publicado informacion detallada sobre la arquitectura del modelo base Shadow-Weave/PMM-9B en los datos disponibles. Los tags de la model card indican que se trata de un modelo multimodal (incluye ficheros mmproj para el proyector multimodal) orientado a comprension de video largo, memoria multimodal y uso como agente, lo que apunta a un transformer con un componente de proyeccion visual y mecanismos de memoria extendida.

Tampoco se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras. El proceso de cuantizacion realizado por mradermacher es estatico (quantize_version 2, output_tensor_quantised 1) y no incluye cuantizaciones con imatrix o ponderadas en el momento de la publicacion.

## Capacidades

- Generacion de texto conversacional en ingles.
- Comprension de video largo (segun los tags del modelo).
- Memoria multimodal, orientada a mantener informacion de entradas visuales a lo largo de la interaccion.
- Uso como agente, con soporte implicito para flujos multi-paso.
- Procesamiento multimodal mediante los ficheros mmproj (Q8_0 y f16).
- Capacidades de razonamiento, codigo o matematicas: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos.

## Casos de uso

- Analisis de video largo en local: el modelo puede procesar secuencias de video extensas gracias a su orientacion a long-video-understanding, permitiendo resumir o responder preguntas sobre grabaciones sin enviar datos a la nube.
- Agentes autonomos con memoria: su etiqueta de agent y multimodal-memory lo hace adecuado para asistentes que recuerdan informacion visual entre turnos, por ejemplo en tareas de seguimiento de documentos o pantallas.
- Asistente conversacional en ingles con entrada visual: integrable en aplicaciones de escritorio que necesiten describir imagenes o fotogramas de video en tiempo real.
- Prototipado de pipelines multimodales: con las cuantizaciones Q4_K_S o Q4_K_M (5,6-5,9 GB) se puede desplegar en una GPU de consumo para experimentar con memoria multimodal.
- Revision de contenido audiovisual: clasificacion y resumen de videos largos en entornos con requisitos de privacidad, ejecutando el modelo con llama.cpp.
- Educacion y accesibilidad: generacion de descripciones y resumenes de material audiovisual en ingles para personas con discapacidad visual, con coste de infraestructura reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache ni overhead):
  - Q2_K (4,1 GB): ~5 GB de VRAM.
  - Q4_K_S / Q4_K_M (5,6-5,9 GB): ~6-7 GB de VRAM.
  - Q8_0 (9,9 GB): ~11 GB de VRAM.
  - f16 (18,5 GB): ~20 GB de VRAM.
  - Anadir 0,7-1,0 GB si se usa el proyector multimodal mmproj.
- GPU recomendadas: RTX 3060 12 GB o superior para Q4; RTX 4090 o A100/H100 para Q8_0 o f16 con contexto largo.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando cuantizaciones Q3/Q4; en 12 GB o mas con Q5/Q6.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base puede cargarse con transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PMM-9B-GGUF | ~9,2B | no disponible | si (mmproj) | Apache 2.0 | GGUF en HF |
| Qwen2.5-VL-7B | 7B | 32K+ (segun version) | si | Apache 2.0 | HF, GGUF comunitario |
| Llama-3.2-11B-Vision | 11B | 128K | si | Llama 3.2 Community | HF, GGUF comunitario |
| InternVL2-8B | 8B | no disponible | si | MIT | HF, GGUF comunitario |

La comparativa se ofrece como referencia de categoria; no se dispone de datos de rendimiento de PMM-9B para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- La informacion publica sobre arquitectura, contexto y entrenamiento es muy escasa; no se puede verificar el rendimiento real del modelo.
- El modelo esta etiquetado unicamente para ingles, por lo que su uso en castellano u otros idiomas puede degradarse.
- Al ser un modelo de 9B cuantizado, las versiones Q2_K y Q3 pueden perder calidad notablemente; se recomienda Q4_K_M o superior para produccion.
- Riesgo de alucinacion inherente a modelos de este tamano, especialmente en tareas de memoria multimodal de largo alcance.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Shadow-Weave/PMM-9B por si impone restricciones adicionales.
- No se han publicado evaluaciones de sesgos ni de seguridad.
- El repositorio ocupa 85,6 GB por incluir todas las cuantizaciones; descargar solo el fichero necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/PMM-9B-GGUF
- Modelo base: https://huggingface.co/Shadow-Weave/PMM-9B
- Listado de cuantizaciones: https://hf.tst.eu/model#PMM-9B-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
