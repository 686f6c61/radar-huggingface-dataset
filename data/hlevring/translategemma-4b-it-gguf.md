# hlevring/translategemma-4b-it-GGUF

## Resumen

TranslateGemma 4B IT GGUF es una conversión a formato GGUF del modelo de traducción Google TranslateGemma 4B IT, realizada por el usuario hlevring para su uso con llama.cpp. El modelo base pertenece a la familia Gemma 3 de Google y está especializado en tareas de traducción automática, con un total de 3.880.263.168 parámetros (aproximadamente 4B) y una arquitectura de transformer denso derivada de Gemma 3.

La relevancia de esta ficha radica en que permite ejecutar un modelo de traducción de calidad en hardware de consumo mediante cuantización GGUF, sin necesidad de GPU de datacenter. El repositorio ofrece dos cuantizaciones: Q5_K_M con embedding en Q8_0 (2,99 GB) y Q8_0 (4,13 GB), siendo la primera la recomendada por el autor por ofrecer calidad equivalente a Q8_0 con mayor velocidad.

Es importante señalar que esta es una versión modificada no oficial de Google, sin soporte del fabricante, y que los archivos son solo de texto: la torre de visión del modelo original no está incluida, por lo que no se admite entrada de imágenes. La licencia es Gemma Terms of Use, con restricciones de uso comercial y una política de usos prohibidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Gemma 3 (modelo base: google/translategemma-4b-it) |
| Parametros totales | 3.880.263.168 (aproximadamente 4B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q5_K_M con embedding Q8_0 (2,99 GB) y Q8_0 (4,13 GB) |
| Idiomas soportados | No disponible en la información proporcionada; la evaluación cubre en→da, da→en, fr→en, en→zh, en→ja, en→ko y da→ja |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es google/translategemma-4b-it, un transformer denso de la familia Gemma 3 especializado en traducción. La model card de esta conversión no documenta el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esos datos no están disponibles en la información proporcionada.

La innovación técnica destacable de esta conversión es el proceso de cuantización: el archivo Q5_K_M se generó convirtiendo primero a BF16 y luego cuantizando con `llama-quantize` manteniendo el embedding de tokens y la capa de salida en Q8_0. Como TranslateGemma ata su capa de salida al embedding de tokens, mantener el embedding en Q8_0 preserva también la salida en Q8_0. Por recuento de pesos, el archivo Q5_K_M se compone de un 70 % Q5_K, un 13 % Q6_K (atención V y la mitad de las capas FFN down) y un 17 % Q8_0 (el embedding). La conversión se realizó con `convert_hf_to_gguf.py` de llama.cpp en el commit 692475695 (b13388) y el cuantizador de la release b13385 de llama.cpp para Windows.

## Capacidades

- Traducción automática de texto entre pares de idiomas, con códigos de idioma de origen y destino especificados en el prompt.
- Traducción con contexto: el autor documenta que enviar las tres frases fuente anteriores y sus traducciones como turnos previos de usuario y modelo reduce las invenciones en frases cortas.
- Generación de texto conversacional (etiqueta `conversational` en el Hub).
- Decodificación greedy recomendada (`temperature: 0`) para traducción determinista.
- Soporte de plantilla de chat con campos extra `source_lang_code` y `target_lang_code` en el contenido del mensaje.
- Capacidad multilingüe limitada a los idiomas cubiertos por el modelo base; la evaluación del autor cubre siete pares de idiomas (en→da, da→en, fr→en, en→zh, en→ja, en→ko, da→ja).
- No soporta entrada de imágenes: la torre de visión del modelo original no está incluida.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Traducción de subtítulos y transcripciones: el modelo puede traducir frase a frase manteniendo contexto de las tres frases anteriores, lo que el autor verificó que reduce las invenciones en frases cortas. Es adecuado para flujos de subtitulado donde la coherencia entre frases consecutivas es crítica.
- Traducción de documentación técnica en local: al ejecutarse con llama.cpp en GPU de consumo, permite traducir documentación sin enviar datos a servicios en la nube, relevante para contenido confidencial.
- Localización de contenido web o aplicaciones: con cuantización Q5_K_M (2,99 GB) cabe en GPUs de consumo y puede integrarse en pipelines de localización por lotes.
- Traducción asistida en tiempo real en aplicaciones de escritorio: el rendimiento documentado de 15,1–17,5 tok/s en Vulkan sobre Intel Arc 140T integrada permite traducción interactiva en hardware modesto.
- Procesamiento de grabaciones narradas: el autor evaluó el modelo sobre 131 frases de siete grabaciones de pantalla narradas en siete pares de idiomas, escenario representativo de traducción de tutoriales y vídeos.
- Traducción de conversaciones multi-turno: el formato de chat con turnos previos permite mantener coherencia terminológica en diálogos largos traducidos secuencialmente.
- Despliegue en entornos con OpenVINO: el modelo se probó con OpenVINO 2026.5.1 en GPU integrada, adecuado para equipos Intel sin GPU dedicada.

## Benchmarks y rendimiento

El autor publica una evaluación sobre 131 frases de siete grabaciones de pantalla narradas, en siete pares de idiomas (en→da, da→en, fr→en, en→zh, en→ja, en→ko, da→ja), con tres frases de contexto y decodificación greedy, ejecutada en una Intel Arc 140T integrada.

| Metrica | Q8_0 | Q5_K_M (emb. Q8_0) | Q4_K_M (emb. Q8_0), no subido |
|---|---|---|---|
| Tamano de archivo | 4,13 GB | 2,99 GB | 2,65 GB |
| Tiempo total Vulkan (131 frases) | 347 s (11,5–12,7 tok/s) | 284 s (15,1–17,5 tok/s) | 257 s (15,5–19,4 tok/s) |
| Tiempo total OpenVINO GPU | 295 s (13,6–14,8 tok/s) | 273 s (14,3–16,4 tok/s) | 268 s (14,5–15,9 tok/s) |

Resultados de calidad documentados:

- Q5_K_M: con decodificación greedy, 59 de 131 frases fueron idénticas a Q8_0; casi todas las diferencias fueron sinónimos, con una frase en coreano peor.
- Q4_K_M: errores repetidos que Q8_0 y Q5_K_M no cometen (leyó "power" como potencia eléctrica, abusó de un "consequently" formal en japonés, escribió "20 hours" por "1 h 20"); además fue el menos consistente entre backends (29 de 131 frases idénticas entre Vulkan y OpenVINO, frente a 107 de Q8_0 y 87 de Q5_K_M). Por eso no se subió.
- La model card menciona CometKiwi (wmt22...) como métrica de evaluación, pero el texto está truncado en la información proporcionada y no se dispone de los valores.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB para Q5_K_M (archivo de 2,99 GB) y aproximadamente 4,2 GB para Q8_0 (archivo de 4,13 GB), más overhead de contexto KV.
- GPU recomendadas: el autor probó en Intel Arc 140T (GPU integrada) con resultados funcionales; no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, ambos archivos caben en GPUs de consumo con 4 GB o más de VRAM; el Q5_K_M es el más adecuado para GPUs de 4 GB.
- Opciones de despliegue: llama.cpp (llama-server, endpoint `/completion`), backends Vulkan y OpenVINO (OpenVINO 2026.5.1, seleccionando GPU con `GGML_OPENVINO_DEVICE=GPU.0`). No se documenta compatibilidad con vLLM, Ollama ni TGI.
- Latencia y throughput estimados: 15,1–17,5 tok/s en Vulkan y 14,3–16,4 tok/s en OpenVINO GPU con Q5_K_M sobre Intel Arc 140T; 11,5–12,7 tok/s en Vulkan y 13,6–14,8 tok/s en OpenVINO con Q8_0.
- Nota sobre OpenVINO: la primera carga compila el modelo y tarda 26–45 s; la caché compilada es grande (3,9 GB para Q8_0). OpenVINO convierte los pesos Q5_K y Q6_K a 8 bits en GPU, por lo que Q5_K_M solo corre ligeramente más rápido que Q8_0 en ese backend.
- Nota sobre el endpoint de chat: llama.cpp descarta los campos `source_lang_code` y `target_lang_code` en `/v1/chat/completions` y `/apply-template` (probado con `--jinja` en b13385), haciendo que la plantilla caiga a inglés→inglés. Hay que renderizar el prompt manualmente con el tokenizador del repositorio original y enviarlo a `/completion`, eliminando el `<bos>` inicial porque llama-server lo añade.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| hlevring/translategemma-4b-it-GGUF (este) | 3,88B | No disponible | Gemma Terms of Use | GGUF | Solo texto; cuantizaciones Q5_K_M y Q8_0 |
| google/translategemma-4b-it | 3,88B (pesos completos) | No disponible | Gemma Terms of Use | Safetensors (formato del Hub) | Modelo base oficial; incluye torre de visión |
| Otros modelos de traducción de tamano similar | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

La única comparación directa disponible es con el modelo base oficial google/translategemma-4b-it, del que esta conversión deriva. No se dispone de datos de benchmarks comparativos con otros modelos de traducción en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo oficial de Google: es una conversión y cuantización realizada por hlevring, sin respaldo ni soporte de Google.
- Licencia Gemma Terms of Use: incluye restricciones de uso en la sección 3.2 y la Gemma Prohibited Use Policy; es imprescindible revisarlas antes de cualquier uso comercial.
- Solo texto: la torre de visión del modelo original no está incluida, por lo que no admite imágenes.
- El endpoint de chat de llama.cpp descarta los campos de idioma de origen y destino, provocando un fallback a inglés→inglés; es obligatorio renderizar el prompt manualmente y usar `/completion`.
- Riesgo de invención en frases cortas sin contexto: el autor documenta que, sin las tres frases previas como contexto, las frases cortas perdían la mayoría de las frases inventadas.
- La cuantización Q5_K_M no es bit-idéntica a Q8_0: solo 59 de 131 frases coincidieron en la evaluación, aunque casi todas las diferencias fueron sinónimos.
- La cuantización Q4_K_M presenta errores de calidad reproducibles y menor consistencia entre backends; no se recomienda y no está subida.
- En OpenVINO, los pesos Q5_K y Q6_K se convierten a 8 bits en GPU, reduciendo la ventaja de velocidad de Q5_K_M frente a Q8_0.
- No se documentan sesgos conocidos, limitaciones de contexto específicas ni comportamiento en idiomas fuera de los evaluados.
- El repositorio tiene muy poca tracción (32 descargas, 1 like) y fue creado en diciembre de 2026; la validación comunitaria es mínima.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hlevring/translategemma-4b-it-GGUF
- Modelo base oficial: https://huggingface.co/google/translategemma-4b-it
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Gemma Terms of Use: GEMMA_TERMS_OF_USE.md (incluido en el repositorio)
- Gemma Prohibited Use Policy: GEMMA_PROHIBITED_USE_POLICY.md (incluido en el repositorio)
