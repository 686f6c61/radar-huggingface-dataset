# doran-ai/Midm-2.0-Mini-Instruct-GGUF

## Resumen

Midm-2.0-Mini-Instruct-GGUF es una cuantización no oficial en formato GGUF del modelo K-intelligence/Midm-2.0-Mini-Instruct, desarrollado originalmente por KT Corporation (K-intelligence). La conversión la ha realizado el usuario doran-ai y su propósito es facilitar la inferencia local del modelo mediante llama.cpp, sin necesidad de GPU de datacenter ni de frameworks pesados. El modelo original es un transformer decoder-only de tipo instruct, con 2.305.517.312 parámetros totales (aproximadamente 2,3 mil millones), orientado a generación de texto conversacional en coreano e inglés.

La relevancia de esta publicación radica en que empaqueta un modelo instruct bilingüe coreano-inglés en un único fichero de 1,4 GB con cuantización Q4_K_M, lo que permite ejecutarlo en hardware de consumo. El repositorio no incluye información sobre arquitectura interna, datos de entrenamiento ni resultados de benchmarks; toda la documentación disponible se limita al proceso de conversión y a notas de uso sobre el tokenizador y la plantilla de chat.

La licencia es MIT, heredada del modelo original, y el autor de la conversión advierte explícitamente de que no está afiliado, revisado ni respaldado por KT Corporation. Se trata, por tanto, de una ficha centrada en el artefacto GGUF y en las características verificables del modelo base a partir de los metadatos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (arquitectura interna no detallada en la informacion disponible) |
| Parametros totales | 2.305.517.312 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado); la receta de conversion parte de un GGUF f16 intermedio |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | MIT (Copyright (c) 2025 KT Corporation) |
| Formato de pesos | GGUF (fichero `Midm-2.0-Mini-Instruct-Q4_K_M-doran.gguf`, 1.426.272.832 bytes) |
| SHA-256 del fichero | b06f59da6528336f9bb5bb18fae5e418f54731ce87c2db80dcb33e72758d9c1a |
| Revision del modelo base | 383eb221c52a32278f1985257b264ade8d982e60 |
| Herramienta de conversion | llama.cpp (`convert_hf_to_gguf.py`, build b11869) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base más allá de su naturaleza como modelo de generación de texto tipo instruct. Los metadatos de Hugging Face no indican si emplea atención estándar, atención lineal, mezcla de expertos u otra variante, ni el número de capas, dimensión oculta o cabezas de atención. Tampoco se documenta el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO.

Lo que sí está documentado es el proceso de cuantización: se partió de los pesos oficiales del modelo base en la revisión indicada, se convirtieron a GGUF en precisión f16 mediante `convert_hf_to_gguf.py --outtype f16` (resultando un fichero de 4.617.053.376 bytes) y posteriormente se cuantizaron a Q4_K_M con `llama-quantize` usando la build b11869 de llama.cpp. El autor afirma que no se modificó ningún peso y que la plantilla de chat y el tokenizador son los del modelo original.

## Capacidades

- Generación de texto conversacional en coreano e inglés, con formato instruct.
- Respuesta a instrucciones multi-turno mediante plantilla de chat estilo Llama 3.
- Soporte de conversación con mensaje de sistema (la plantilla GGUF inyecta un system prompt por defecto y la fecha actual).
- Terminación controlada de respuestas mediante los tokens de parada `<|end_of_text|>` (id 2) y `<|eot_id|>`.
- Inferencia local en CPU y GPU mediante llama.cpp.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en los metadatos).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Asistentes conversacionales en coreano en dispositivos locales: el modelo puede gestionar diálogos multi-turno en coreano e inglés dentro de una aplicación de escritorio o móvil, ejecutándose en CPU con llama.cpp y sin depender de servicios en la nube.
- Traducción coreano-inglés en el borde: al ser bilingüe y ligero (1,4 GB en Q4_K_M), encaja en flujos de traducción o reescritura de textos donde la privacidad impide enviar datos a una API externa.
- Prototipado rápido de chatbots: la cuantización Q4_K_M permite levantar un servidor llama.cpp en minutos en una estación de trabajo, útil para validar prompts y plantillas de chat antes de pasar a un modelo mayor.
- Generación de texto asistida en entornos con hardware limitado: portátiles sin GPU dedicada o mini-PC pueden ejecutar el modelo en CPU con un consumo de memoria moderado, para tareas de redacción, resumen o clasificación de texto.
- Aplicaciones de escritorio offline: integración en herramientas tipo editor o cliente de correo que necesiten sugerencias de texto sin conexión, aprovechando el formato GGUF y la compatibilidad con llama.cpp.
- Filtrado y preprocesado de datos en pipelines de NLP: uso como modelo pequeño para tareas auxiliares (normalización, etiquetado, reescritura de consultas) dentro de un pipeline mayor donde el coste por token importa.
- Evaluación y experimentación académica: servir de baseline ligero y reproducible (con SHA-256 publicado) para comparar técnicas de cuantización o de prompting en coreano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el fichero Q4_K_M ocupa 1,4 GB; en la práctica se necesita aproximadamente 2-3 GB de memoria libre contando contexto y buffers de llama.cpp.
- Cabe en GPU de consumo: sí, en cualquier GPU con 4 GB o más de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060). También puede ejecutarse íntegramente en CPU.
- GPU de datacenter (A100, H100): compatibles pero sobredimensionadas para un modelo de 2,3 mil millones de parámetros; no aportan ventaja frente a una GPU de consumo salvo por agregación de peticiones.
- Opciones de despliegue: llama.cpp (referencia directa del autor), Ollama (importando el GGUF), servidores compatibles con la API de llama.cpp y cualquier runtime que acepte GGUF.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de sus competidores directos en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

| Modelo | Parametros | Contexto | Licencia | Formato disponible |
|---|---|---|---|---|
| Midm-2.0-Mini-Instruct (este, Q4_K_M) | 2,3 mil millones | no disponible | MIT | GGUF Q4_K_M |
| Qwen2.5-1.5B-Instruct | 1,5 mil millones | no disponible en esta ficha | Apache 2.0 (modelo base) | safetensors, GGUF |
| Llama 3.2 1B Instruct | 1,2 mil millones | no disponible en esta ficha | Llama 3.2 Community License | safetensors, GGUF |
| Gemma 2 2B Instruct | 2,6 mil millones | no disponible en esta ficha | Gemma Terms of Use | safetensors, GGUF |

La comparación de rendimiento con estas alternativas no está disponible; los datos de contexto y benchmarks de los modelos de la tabla no forman parte de la información proporcionada y deben consultarse en sus respectivas fichas.

## Limitaciones y advertencias

- Conversión no oficial: el artefacto no está revisado ni respaldado por KT Corporation; para producción conviene validar el GGUF frente al modelo original.
- Idiomas limitados a coreano e inglés; el rendimiento en castellano no está documentado y previsiblemente será deficiente.
- No se documentan sesgos conocidos, pero al no haber información sobre el dataset de entrenamiento no es posible evaluar sesgos de género, culturales o políticos.
- Riesgo de alucinación inherente a un modelo instruct de 2,3 mil millones de parámetros; no se han publicado evaluaciones de fidelidad.
- Longitud de contexto desconocida: no se puede garantizar el comportamiento en conversaciones largas ni en tareas de recuperación sobre documentos extensos.
- La plantilla de chat GGUF añade un mensaje de sistema largo y la fecha actual; si se necesita un prompt corto, hay que construir manualmente el formato Llama 3, lo que puede introducir inconsistencias entre despliegues.
- Es obligatorio configurar `<|end_of_text|>` (id 2) junto con `<|eot_id|>` como tokens de parada; de lo contrario, las respuestas pueden continuar indebidamente.
- La licencia MIT permite uso comercial, pero el aviso de copyright original (KT Corporation) debe conservarse.
- Solo se publica una cuantización (Q4_K_M); no hay variantes Q5, Q8 ni f16 en este repositorio, lo que limita el ajuste fino de la relación calidad/memoria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/doran-ai/Midm-2.0-Mini-Instruct-GGUF
- Modelo base: https://huggingface.co/K-intelligence/Midm-2.0-Mini-Instruct
- llama.cpp: https://github.com/ggml-org/llama.cpp
