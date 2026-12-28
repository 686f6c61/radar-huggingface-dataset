# mradermacher/Amoral-Fallen-Omega-Gemma3-12B-GGUF

## Resumen

Amoral-Fallen-Omega-Gemma3-12B-GGUF es la version cuantizada en formato GGUF del modelo ReadyArt/Amoral-Fallen-Omega-Gemma3-12B, un fine-tune de Gemma 3 12B orientado a roleplay explicito y contenido para adultos (etiquetado como NSFW, ERP y "unaligned"). La cuantizacion la publica mradermacher, que mantiene una coleccion extensa de conversiones GGUF de modelos open source.

El modelo base cuenta con 11.765.792.256 parametros (aproximadamente 12B), hereda la arquitectura de Gemma 3 y esta etiquetado para ingles ("en"). Su interes principal es que permite ejecutar en local un modelo afinado para conversacion de rol sin censura sobre hardware de consumo, gracias a las cuantizaciones Q2_K a Q8_0 que reducen el peso de los ficheros desde 4,9 GB hasta 12,6 GB, ademas de ficheros mmproj para el componente multimodal.

El repositorio ocupa 83,8 GB en total y presenta 111 descargas y 2 likes en el momento de la consulta, lo que indica una difusion reducida. Los metadatos del Hub solo registran el pipeline como "no disponible" y la licencia como "gemma", heredada del modelo original de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Gemma 3), segun el modelo base; detalles especificos de la variante no disponibles |
| Parametros totales | 11.765.792.256 (~12B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj-Q8_0 y mmproj-f16 para multimodal; versiones imatrix en el repo -i1-GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF (`transformers` como libreria declarada) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion estatica (quantize_version 2, output_tensor_quantised) del fine-tune ReadyArt/Amoral-Fallen-Omega-Gemma3-12B, que a su vez parte de Gemma 3 12B. La model card no aporta detalles sobre la arquitectura interna (atencion, numero de capas, atencion local/global) ni sobre el dataset o el proceso de entrenamiento del fine-tune original: no hay informacion sobre numero de tokens, composicion de datos, RLHF, DPO u otras tecnicas de alineacion. El autor etiqueta el modelo como "unaligned", "nsfw", "explicit" y "dangerous", lo que sugiere que el fine-tune se ha orientado deliberadamente a eliminar restricciones de contenido en lugar de reforzarlas.

La parte tecnica documentada corresponde al proceso de cuantizacion de mradermacher: cuantizaciones "static" (sin iMatrix) en el repositorio principal, con una variante separada de cuantizaciones ponderadas/imatrix en mradermacher/Amoral-Fallen-Omega-Gemma3-12B-i1-GGUF. Los ficheros mmproj (Q8_0 de 0,7 GB y f16 de 1,0 GB) permiten usar la componente multimodal del modelo base en llama.cpp. El repo incluye enlaces a la grafica comparativa de perplejidad de ikawrakow y a las notas de Artefact2 sobre tipos de cuantizacion.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a roleplay y conversaciones para adultos (ERP).
- Contenido explicito y NSFW sin las restricciones tipicas de los modelos alineados.
- Componente multimodal disponible a traves de los ficheros mmproj (Q8_0 y f16), heredada de Gemma 3; el alcance exacto en esta variante no esta detallado.
- Capacidad de seguir personajes y dialogos multi-turno, por su orientacion a roleplay.
- No hay informacion sobre soporte de tool calling, function calling, agentes o razonamiento multi-paso.
- Sin capacidades documentadas de vision, audio o modo de razonamiento (etiquetas think).

## Casos de uso

- Roleplay conversacional en local: el modelo esta afinado especificamente para personajes y narrativa interactiva; con las cuantizaciones Q4_K_M (7,4 GB) o Q5_K_M (8,5 GB) se puede ejecutar en una GPU de consumo manteniendo una calidad de cuantizacion razonable.
- Investigacion sobre desalineacion y seguridad: el tag "unaligned" y "dangerous" lo convierte en una muestra util para estudiar como los fine-tunes sin alineacion responden a prompts sensibles, en entornos aislados.
- Evaluacion comparativa de cuantizaciones: al ofrecer un rango completo de Q2_K a Q8_0 y una variante i1, permite medir el impacto de la cuantizacion en perplejidad y calidad conversacional sobre un mismo modelo.
- Generacion de ficcion interactiva: el modelo puede usarse como motor narrativo en proyectos de ficcion para adultos con control total del contenido, mediante llama.cpp u Ollama integrados en una interfaz propia.
- Pruebas de pipelines con llama.cpp: los mmproj permiten validar flujos multimodales (imagen y texto) en local sin depender de APIs externas.
- Desarrollo de prototipos de chatbots con filtros propios: al carecer de alineacion fuerte, tiene sentido como capa base sobre la que aplicar filtros o moderadores propios en la aplicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una grafica comparativa generica de perplejidad entre tipos de cuantizacion (ikawrakow) y no aporta metricas del modelo fine-tuneado (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): Q2_K 4,9 GB; Q3_K_M 6,1 GB; IQ4_XS 6,7 GB; Q4_K_S 7,0 GB; Q4_K_M 7,4 GB; Q5_K_M 8,5 GB; Q6_K 9,8 GB; Q8_0 12,6 GB. Hay que sumar el contexto (KV cache) y, si se usa multimodal, los mmproj (0,7-1,0 GB).
- Cabe en GPU de consumo: las cuantizaciones Q4_K_M y Q5_K_M encajan en GPUs de 8-12 GB de VRAM; Q8_0 requiere entorno a 12-16 GB. Las cuantizaciones Q2/Q3 pueden ejecutarse tambien en hardware mas modesto o con descarga parcial a CPU.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070/4080/4090 para cuantizaciones altas; A100 o H100 para Q8_0 con contextos largos.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, LM Studio y cualquier runtime compatible con GGUF; la etiqueta endpoints_compatible sugiere compatibilidad con endpoints de Inferencia.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amoral-Fallen-Omega-Gemma3-12B-GGUF (este) | ~12B | no disponible | sin benchmarks | gemma | GGUF en HF |
| ReadyArt/Amoral-Fallen-Omega-Gemma3-12B | ~12B | no disponible | sin benchmarks | gemma | Peso completo en HF (modelo base del que deriva) |
| mradermacher/Amoral-Fallen-Omega-Gemma3-12B-i1-GGUF | ~12B | no disponible | sin benchmarks | gemma | GGUF imatrix |
| Modelos comparables de roleplay/NSFW de ~12B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de modelos comparables de la misma categoria con datos verificables de contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Contenido explicito y NSFW: el modelo esta etiquetado como "nsfw", "explicit" y "ERP"; no es apto para menores ni para entornos comerciales generalistas sin moderacion.
- Etiquetas "unaligned" y "dangerous": el fine-tune ha reducido deliberadamente la alineacion de seguridad, con mayor riesgo de generar contenido dañino, ilegal o no filtrado.
- Riesgo de alucinacion elevado y no cuantificado: no hay evaluaciones de fiabilidad publicadas.
- Idioma: solo ingles; no hay soporte documentado de castellano ni de otros idiomas.
- Contexto: no se especifica la ventana de contexto, por lo que debe consultarse la documentacion de Gemma 3 antes de disenar aplicaciones multi-turno largas.
- Licencia gemma: se heredan las Gemma Terms of Use de Google, con obligaciones particulares para uso comercial y redistribucion; hay que revisarlas antes de cualquier despliegue en produccion.
- Calidad de las cuantizaciones bajas: Q2_K y Q3_K_M pierden calidad de forma notable; mradermacher recomienda Q4_K_S o Q4_K_M como compromiso "fast, recommended".
- Uso en produccion: el modelo no debe exponerse directamente a usuarios sin filtros y moderacion propios, dado su caracter explicito y desalineado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Amoral-Fallen-Omega-Gemma3-12B-GGUF
- Modelo base (fine-tune): https://huggingface.co/ReadyArt/Amoral-Fallen-Omega-Gemma3-12B
- Cuantizaciones imatrix/ponderadas: https://huggingface.co/mradermacher/Amoral-Fallen-Omega-Gemma3-12B-i1-GGUF
- Pagina de resumen y descargas de mradermacher: https://hf.tst.eu/model#Amoral-Fallen-Omega-Gemma3-12B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de perplejidad por tipo de cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
