# AnosVoldigoad1/PAI-Pocket-AI-Models

## Resumen

PAI Pocket AI Models es un repositorio de modelos (hub) orientado a inferencia 100 % offline en Android, creado por el usuario AnosVoldigoad1. No se trata de un unico modelo entrenado desde cero, sino de un catalogo curado de 11 modelos (9 de chat y 2 de embeddings para RAG) empaquetados en dos motores de ejecucion: LiteRT-LM (Google) y llama.cpp, con pesos en formato .litertlm y GGUF respectivamente.

El objetivo es ofrecer un registro listo para produccion, bilingue ingles y persian (farsi), que cubra desde dispositivos de 3 GB de RAM hasta moviles de 8 GB o mas. Incluye builds oficiales y variantes "uncensored" (abliterated o heretic) de Gemma 4 E2B/E4B, Qwen 3.5 4B, MiniCPM5 1B/2B y LFM3 1.7B, ademas de EmbeddingGemma 2 270M y 740M para indexacion semantica local.

La relevancia actual radica en que consolida en un unico registro descargas directas verificables con prefijos SHA-256, requisitos minimos de RAM por modelo, cuantizaciones especificas (INT4 QAT+MTP, INT2/INT4 mixto, Q4_0 dinamico, GPTQ, WI4B32/WI8) y compatibilidad con aceleracion GPU via KleidiAI y Vulkan en Android. Los metadatos del Hub indican un total de 1.728.801.600 parametros de pesos y un tamano de repositorio de 40,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (catalogo heterogeneo: transformers multimodales con MTP, MoE y modelos densos; motores LiteRT-LM y llama.cpp) |
| Parametros totales | 1.728.801.600 (metadatos del Hub, agregado del repositorio; por modelo, no disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 64.000 tokens en Gemma 4 E4B Uncensored 64K; 8K en MiniCPM5 1B/2B; resto no disponible |
| Tipos de cuantizacion | INT4 QAT+MTP, INT4 abliterated+MTP, INT2/INT4 mixto (Heretic GSQ-RCO+MTP), INT4 GPTQ v0200, Q4_0 dinamico con Q6_K en head/embedding, WI4B32/WI8 AFP32, imatrix |
| Idiomas soportados | Ingles (en) y persian/farsi (fa) |
| Licencia | Apache 2.0 |
| Formato de pesos | .litertlm (LiteRT-LM), GGUF (llama.cpp) y mmproj F16 para vision |

## Arquitectura y entrenamiento

El repositorio no describe el entrenamiento de un modelo propio, sino la curacion, cuantizacion y empaquetado de modelos de terceros para Android. Los modelos se distribuyen en dos formatos: .litertlm para el runtime LiteRT-LM de Google, con soporte de GPU en Android mediante KleidiAI y Vulkan, y GGUF para llama.cpp, con cuantizacion Q4_0 dinamica y cabezas/embeddings en Q6_K. Las builds alineadas a paginas de 16 KB estan pensadas para las versiones recientes de Android basadas en ese tamano de pagina.

Las innovaciones destacadas son la decodificacion especulativa multi-token prediction (MTP) presente en las builds Gemma 4 E2B y E4B, la cuantizacion mixta INT2/INT4 de la variante Heretic GSQ-RCO con contexto de 64K sobre ring-buffer y head-split masking, y el uso de imatrix para reducir la perdida de calidad en cuantizaciones GGUF agresivas. No se proporcionan datos sobre volumen de tokens, composicion del dataset ni si estos modelos han recibido RLHF o DPO; esa informacion debe consultarse en las model cards de los modelos base originales, no disponibles en el material proporcionado.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y persian.
- Razonamiento con modo "thinking" (etiquetas think) en las builds Gemma 4 E2B y E4B.
- Vision multimodal en Gemma 4 E2B/E4B (nativo) y Qwen 3.5 4B Vision mediante mmproj F16.
- Audio de entrada y salida en Gemma 4 E2B/E4B, segun el catalogo.
- Llamada a herramientas en formato JSON en LFM3 1.7B (optimizado para ARM KleidiAI) y tool calling en el resto segun el modelo base.
- Generacion de codigo y multilingue persian/espanol destacado en Qwen 3.5 4B.
- Embeddings para busqueda semantica y RAG local con EmbeddingGemma 2 270M (solo texto) y 740M (multimodal).
- Ejecucion 100 % offline con aceleracion GPU mediante LiteRT-LM en Android y, segun el modelo, llama.cpp con Vulkan.
- Compatibilidad con endpoints estilo OpenAI (tag endpoints_compatible).

## Casos de uso

- Asistente conversacional offline en Android en dispositivos de gama media: Gemma 4 E2B (2,31 GiB) o Qwen 3.5 4B (2,56 GiB) caben en 6 GB de RAM y permiten conversaciones multi-turno sin conexion con razonamiento y tool calling.
- Atencion al cliente en farsi e ingles: Gemma 4 E2B/E4B y Qwen 3.5 4B cubren ambos idiomas en el dispositivo, lo que permite desplegar soporte de primera linea o centros de datos con estrictos requisitos de privacidad.
- RAG documental en el movil: combinar EmbeddingGemma 2 740M para indexar PDFs y notas del usuario con Gemma 4 E2B para responder preguntas sobre esos documentos, todo sin enviar datos a servidores externos.
- Agentes locales con function calling: LFM3 1.7B (0,98 GiB) y su salida JSON estructurada encajan en flujos de automatizacion de tareas del dispositivo con poca RAM, como rellenar formularios, lanzar apps o consultas de claves y valores.
- Analisis de imagenes en el dispositivo: Qwen 3.5 4B Vision o Gemma 4 E2B/E4B con entrada visual permiten OCR de recibos, descripcion de escenas o accesibilidad para usuarios con discapacidad visual sin subir imagenes a la nube.
- Codificacion asistida en el terminal Android: Qwen 3.5 4B esta orientado a codigo y persian, por lo que sirve para autocompletar y revisar pequenos fragmentos de codigo en entornos de desarrollo en el dispositivo o en CI local.
- Resumen y transcripcion de audio con Gemma 4 E4B: su soporte nativo de audio permite resumir notas de voz o reuniones grabadas localmente en un dispositivo de 8 GB o mas.
- Pruebas de concepto con variantes uncensored: las builds abliterated de Qwen 3.5 4B y Gemma 4 E4B permiten evaluar seguridad o contenido sensible en entornos controlados sin filtros de moderacion del proveedor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye cifras de MMLU, HumanEval, GSM8K ni comparativas de latencia o throughput; la seleccion se guia por tamano de RAM del dispositivo, motor y tipo de capacidad, no por metricas publicadas.

## Requisitos de hardware

- Gemma 4 E4B (oficial y Uncensored 64K): 3,25 GiB y 3,38 GiB respectivamente; 8 GB de RAM minimos.
- Gemma 4 E2B (oficial y Uncensored): 2,31 GiB y 2,41 GiB; 6 GB de RAM minimos.
- Qwen 3.5 4B (texto GPU y vision): 2,56 GiB y 2,37 GiB; 6 GB de RAM minimos.
- MiniCPM5 2B: 1,44 GiB; 4 GB de RAM minimos.
- MiniCPM5 1B: 756,29 MiB; 3 GB de RAM minimos.
- LFM3 1.7B: 0,98 GiB; 3 GB de RAM minimos.
- EmbeddingGemma 2 740M: 4 GB de RAM; 270M: 3 GB de RAM.
- Todo el catalogo esta orientado a GPU integrada en moviles Android con KleidiAI y Vulkan; no se especifican GPU de escritorio (A100, H100, RTX 4090) ni requisitos de VRAM en PC, no disponibles.
- Despliegue: LiteRT-LM (principal en .litertlm) y llama.cpp (GGUF, con mmproj para vision); el repositorio emite compatibilidad con endpoints OpenAI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Motor Android | Licencia | Notas |
|---|---|---|---|---|---|
| PAI Pocket AI Models (catalogo) | Repositorio agregado de 1,728.801.600 parametros; builds de 0,75 a 3,4 GiB | Hasta 64K en una variante; 8K en MiniCPM5; resto no disponible | LiteRT-LM y llama.cpp | Apache 2.0 | Catalogo curado, no modelo propio; builds oficiales y uncensored |
| Gemma 4 (litert-community) | E2B y E4B oficiales | No disponible | LiteRT-LM | Apache 2.0 | Modelo original del que PAI incluye la build oficial |
| Qwen 3.5 4B | 4B aprox. | No disponible | LiteRT-LM (texto) y llama.cpp (vision) | Apache 2.0 | Referencia para codigo y persian; PAI anade builds abliterated |
| MiniCPM5 1B/2B | 1B y 2B | 8K | LiteRT-LM | No disponible en el material | Alternativas ligeras; PAI empaqueta cuantizaciones GPU |
| EmbeddingGemma 2 270M/740M | 270M y 740M | No disponible | LiteRT-LM | No disponible en el material | Modelos de embeddings para RAG local |

## Limitaciones y advertencias

- El repositorio es un catalogo de modelos de terceros: no hay informacion sobre datos de entrenamiento, sesgos o deterioro cuantitativo mas alla de los propios modelos base.
- Las builds "uncensored" (abliterated, heretic GSQ-RCO) eliminan o debilitan controles de moderacion; su uso en produccion exige validacion o filtros externos.
- La cuantizacion mixta INT2/INT4 de Gemma 4 E4B Heretic 64K puede degradar notablemente el razonamiento en comparacion con la build oficial INT4 QAT+MTP; no se han publicado evaluaciones.
- Contexto limitado a 64K en la variante E4B Uncensored; el resto de modelos no declara contexto en el material (MiniCPM5 8K).
- El catalogo cubre solo ingles y persian; el rendimiento en otros idiomas no esta declarado.
- La licencia Apache 2.0 permite uso comercial, pero cada modelo empaquetado puede tener condiciones propias; las builds oficiales de Google requieren revisar su propia licencia y terminos.
- Riesgo de alucinacion comun en modelos pequenos (1B-4B) y en cuantizaciones agresivas; conviene anadir verificacion y citas en flujos RAG.
- Requisitos estrictos de Android 16 KB en algunas builds y dependencia de KleidiAI y Vulkan reducen la portabilidad a dispositivos mas antiguos.
- En Qwen 3.5 4B Vision, el soporte es solo mediante llama.cpp y mmproj; la build LiteRT-LM de texto no incluye vision.

## Enlaces

- Hugging Face: https://huggingface.co/AnosVoldigoad1/PAI-Pocket-AI-Models
- Registro de modelos: https://huggingface.co/AnosVoldigoad1/PAI-Pocket-AI-Models/resolve/main/registry.json
- Gemma 4 E2B oficial (litert-community): https://huggingface.co/litert-community/gemma-4-E2B-it-litert-lm
- Gemma 4 E2B litertlm: https://huggingface.co/litert-community/gemma-4-E2B-it-litert-lm/resolve/main/gemma-4-E2B-it.litertlm
- Gemma 4 E4B oficial (litert-community): https://huggingface.co/litert-community/gemma-4-E4B-it-litert-lm
- Gemma 4 E4B litertlm: https://huggingface.co/litert-community/gemma-4-E4B-it-litert-lm/resolve/main/gemma-4-E4B-it.litertlm
- Gemma 4 E2B Uncensored: https://huggingface.co/AnosVoldigoad1/PAI-Pocket-AI-Models/resolve/main/gemma4-litertlm-uncensored/gemma-4-E2B-it-abliterated.litertlm
- Gemma 4 E4B Uncensored 64K: https://huggingface.co/AnosVoldigoad1/PAI-Pocket-AI-Models/resolve/main/gemma4-litertlm-uncensored/gemma-4-E4B-it-ultra-uncensored-heretic-gsq-rco-int2-mixed-mtp-vision-64k-ring2048-headsplit-mask.litertlm
- Qwen 3.5 4B Uncensored Texto GPU: https://huggingface.co/AnosVoldigoad1/PAI-Pocket-AI-Models/resolve/main/qwen3.5-4b-abliterated-litertlm/Huihui-Qwen3.5-4B-abliterated_int4.litertlm
- Qwen 3.5 4B Uncensored Vision (GGUF): https://huggingface.co/AnosVoldigoad1/PAI-Pocket-AI-Models/resolve/main/qwen3.5-4b-abliterated/qwen3.5-4b-abliterated-dynamic-Q4_0.gguf
- Qwen 3.5 4B mmproj (vision): https://huggingface.co/AnosVoldigoad1/PAI-Pocket-AI-Models/resolve/main/qwen3.5-4b-abliterated/qwen3.5-4b-mmproj-f16.gguf
- MiniCPM5 2B: https://huggingface.co/AnosVoldigoad1/PAI-Pocket-AI-Models/resolve/main/minicpm5-litertlm/MiniCPM5-2B_int4_gptq_v0200.litertlm
- MiniCPM5 1B: https://huggingface.co/AnosVoldigoad1/PAI-Pocket-AI-Models/resolve/main/minicpm5-litertlm/minicpm_wi4b32_wi8_afp32_gpu_opt.litertlm
- LFM3 1.7B: https://huggingface.co/AnosVoldigoad1/PAI-Pocket-AI-Models/resolve/main/lfm3-1.7b/lfm3-1.7b-dynamic-Q4_0.gguf
- Documentacion Android sobre paginas de 16 KB: https://developer.android.com/guide/practices/page-sizes
