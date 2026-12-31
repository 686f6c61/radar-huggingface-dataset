# Fendrix-Studio/Stera-AI

## Resumen

Stera-AI (Version 16.0.5) es un modelo multimodal de vision-lenguaje publicado por Fendrix-Studio, una organizacion sin animo de lucro desarrollada en Francia por un equipo de personas menores de 17 anos. Se distribuye en formato GGUF cuantizado y esta construido sobre el modelo base Qwen/Qwen3-VL-4B-Instruct, con 4.022.468.096 parametros de pesos completos segun los metadatos del Hub.

El modelo combina un decodificador de lenguaje cuantizado en Q4_K_M con un proyector de vision en F16 (archivo mmproj), lo que permite entrada de imagenes y texto en el mismo prompt. Su repo ocupa 10,1 GB e incluye los pesos GGUF y la proyecccion visual necesaria para el analisis de imagenes. El pipeline declarado en el Hub no esta disponible.

Es relevante ahora porque ofrece un modelo multimodal de ~4B en un formato listo para consumo en GPU de gama media, con compatibilidad con endpoints tipo OpenAI y carga directa en LM Studio, a menos de dos meses de su publicacion inicial (octubre de 2026) y con 3.970 descargas registradas. La licencia Apache 2.0 facilita su integracion en productos comerciales, aunque las capacidades declaradas se limitan a vision e interaccion conversacional, y no se documentan datos propios de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje), basada en Qwen/Qwen3-VL-4B-Instruct; detalles internos no disponibles |
| Parametros totales | 4.022.468.096 (4B, segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (modelo de lenguaje, GGUF) y F16 (proyector de vision, GGUF) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (model-Stera_V16.0.5-Q4_K_M.gguf y mmproj-Stera_V16.0.5-f16.gguf) |

## Arquitectura y entrenamiento

La informacion disponible indica que Stera-AI es un modelo multimodal (vision-language) desarrollado por Fendrix Studio, publicado el 30 de diciembre de 2026 en su version 16.0.5. Los metadatos del Hub identifican como modelo base Qwen/Qwen3-VL-4B-Instruct, lo que implica una arquitectura de transformer multimodal con un proyector de vision separable, empaquetado en dos archivos GGUF: el decodificador de lenguaje cuantizado en Q4_K_M y el proyector visual en F16.

No se publica informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas propias (decodificacion especulativa, atencion lineal, modos de razonamiento, etc.). Tampoco se detalla si el ajuste respecto al modelo base consistio en fine-tuning supervisado, destilacion o unicamente conversion de formato y cuantizacion. Las etiquetas del repositorio incluyen "vision", "conversational" y "endpoints_compatible".

## Capacidades

- Generacion de texto conversacional en espanol e ingles no verificados por el autor; los idiomas no estan declarados.
- Comprension de imagenes (vision-lenguaje) mediante el proyector mmproj en F16.
- Interaccion multimodal texto+imagen en un mismo prompt.
- Compatibilidad con API de tipo OpenAI ("endpoints_compatible"), pensada para clientes como LM Studio.
- Carga nativa en LM Studio y, potencialmente, en otros motores con soporte GGUF y mmproj (llama.cpp).
- No se documenta soporte explicito de tool calling o function calling.
- No se documenta soporte de agentes, razonamiento multi-paso ni modo de pensamiento con etiquetas think.
- El autor presenta datos comparativos en tareas de codigo agente y agentes autónomos, aunque descritos como "estimated" y no verificables con la informacion disponible.

## Casos de uso

- Asistente multimodal local en escritorio: carga del modelo Q4_K_M + mmproj en LM Studio para consultar imagenes (capturas, fotos de documentos) y mantener conversacion tipica, sin depender de la nube gracias al formato GGUF y cuantizacion de 4 bits.
- Clasificacion y descripcion de imagenes en pipelines de contenido: el archivo mmproj permite pasar imagenes al modelo para generar descripciones o etiquetas en lotes; adecuado por el tamano reducido (~4B) frente a modelos VL de mayor coste.
- Prototipado de aplicaciones de vision conversacional: con API compatible OpenAI, los desarrolladores pueden conectar el modelo a clientes existentes sin reescribir integraciones.
- Educacion y demos tecnicas: el repo incluye demo en video (Stera OS) y enlace de aplicacion, orientado a pruebas de vision en entornos academicos o no comerciales.
- Evaluacion comparativa de modelos VL pequenos: el modelo sirve como referencia practica de cuantizacion Q4_K_M sobre un Qwen3-VL-4B para medir calidad-precision en tareas visuales.
- Analisis de capturas en flujos de desarrollo: uso en asistentes que revisan imagenes de errores o interfaces para sugerir correcciones, aunque las capacidades de codigo no estan respaldadas por benchmarks verificables.
- Integracion en productos de la propia organizacion (Fendrix Studio), incluyendo la aplicacion Stera AI anunciada como "coming soon".

## Benchmarks y rendimiento

Los datos presentes en la model card se presentan como "Estimated Comparative Performance" y no incluyen metodologia ni condiciones de ejecucion; se reproducen tal cual figuran en la informacion proporcionada. No hay benchmarks verificables de MMLU, HumanEval, GSM8K u otros por la ausencia de documentacion.

| Metric / Benchmark | Stera-AI (4B) | Qwen3-32B | DeepSeek-V4-Flash | Claude Opus 5 |
| :--- | :---: | :---: | :---: | :---: |
| Coding: Agentic coding (DeepSWE 1.1) | 23.8 | 31.5 | 54.4 | 57.2 |
| Coding: Agentic coding (SWE-bench Pro) | 35.2 | 55.8 | 56.0 | 58.1 |
| Coding: SWE-bench Multilingual | 39.4 | 75.8 | -- | 79.4 |
| Coding: NL2Repo-Bench | 29.6 | 41.1 | 54.2 | 50.8 |
| Agent: CoWorkBench | 42.1 | 65.1 | 45.1 | 71.3 |
| Agent: JobBench | 28.6 | 27.6 | 41.3 | 39.8 |
| Agent: Agents' Last Exam | 24.9 | 33.6 | -- | 38.5 |
| Agent: Toolathlon Verified | 45.7 | 50.6 | 70.3 | 73.1 |

Caveat: los valores son declarados por el autor como estimados y no se acompañan de trazabilidad; no deben usarse como evidencia de rendimiento en produccion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de contexto, el modelo base tiene 4B parametros y el repositorio completo pesa 10,1 GB; con el archivo Q4_K_M (4 bits) y el proyector F16, se espera un consumo de memoria del orden de 3-5 GB en inferencia, cifra no confirmada por el autor.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano de cuantizacion, cabria en RTX 4090, RTX 4080 y tarjetas consumer con 6-8 GB o mas, sin datos oficiales.
- Cabida en GPU de consumo: probable con cuantizacion Q4_K_M y proyector F16, sujeto a validacion en cada motor; no hay pruebas publicadas.
- Opciones de despliegue: LM Studio (indicado por el autor), llama.cpp (formato GGUF + mmproj) y aplicacion Stera AI (en anuncio). No se menciona soporte de vLLM o TGI para este repo.
- Latencia y throughput: no disponibles.
- Requisito adicional: el proyector de vision mmproj es imprescindible para tareas de imagen; sin el, el modelo solo opera sobre texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad / notas |
|---|---|---|---|---|
| Stera-AI V16.0.5 (sobre Qwen3-VL-4B) | 4B | No disponible | Apache 2.0 | GGUF en HF, 3.970 descargas, 9 likes |
| Qwen/Qwen3-VL-4B-Instruct | ~4B | No disponible en esta ficha | Segun modelo base (no declarada aqui) | Modelo base referenciado en metadatos |
| Qwen3-32B (comparativa del autor) | 32B | No disponible | No declarada | Aparece en tabla estimada del autor |
| DeepSeek-V4-Flash (comparativa del autor) | No disponible | No disponible | No declarada | Aparece en tabla estimada del autor |
| Claude Opus 5 (comparativa del autor) | No disponible | No disponible | No declarada | Comparativa cerrada; no es open source |

La comparativa efectiva es limitada: el propio autor asocia Stera-AI a Qwen/Qwen3-VL-4B-Instruct, por lo que la principal referencia verificable es el modelo base de Qwen (su tarjeta no se incluye en la informacion proporcionada). Las otras referencias son cifras estimadas del autor sobre modelos de mayor escala y sobre un servicio propietario, sin disponibilidad de pesos abiertos. No hay datos suficientes para comparar parametros, contexto o rendimiento de forma homogenea.

## Limitaciones y advertencias

- No se documentan idiomas soportados; es posible que el modelo se comporte de forma irregular fuera de los idiomas habituales del modelo base.
- La ventana de contexto no se declara, lo que impide planificar usos con prompts largos o muchas imagenes.
- Los benchmarks del repositorio son "estimados" y carecen de metodologia; no deben citarse como rendimiento comprobado.
- Riesgo de alucinacion inherente a modelos de 4B; sin RLHF ni evaluaciones publicadas, la fiabilidad de respuestas factuales no puede garantizarse.
- El modelo no declara soporte de tool calling, function calling, agentes ni modo de pensamiento; los tags "endpoints_compatible" no garantizan esas capacidades.
- El proyector visual va en F16 y el LLM en Q4_K_M: la cuantizacion 4-bit puede degradar tareas de razonamiento y precision, especialmente respecto al modelo base.
- El proyecto se presenta como desarrollado por un equipo de menores de edad y organizacion sin animo de lucro: no hay garantia de mantenimiento a largo plazo, soporte ni seguridad de cadena de suministro (revisar conectores de archivos y hashes antes de usar en produccion).
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las obligaciones heredadas del modelo base Qwen3-VL-4B-Instruct (no incluidas en esta ficha).
- La aplicacion Stera AI figura como "coming soon"; no es una via de despliegue operativa.
- El repositorio ocupa 10,1 GB, mayor de lo que sugiere el archivo Q4_K_M, por archivos adicionales (imagenes, video demo, logos); revisar que se descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Fendrix-Studio/Stera-AI
- Archivo de modelo: https://huggingface.co/Fendrix-Studio/Stera-AI/resolve/main/model-Stera_V16.0.5-Q4_K_M.gguf
- Proyector de vision: https://huggingface.co/Fendrix-Studio/Stera-AI/resolve/main/mmproj-Stera_V16.0.5-f16.gguf
- Video demo: https://huggingface.co/Fendrix-Studio/Stera-AI/resolve/main/Stera%20OS.mp4
- Aplicacion Stera AI (coming soon): https://stera-ai-fendrix-studio.netlify.app/
- Fendrix Studio: https://fendrixstudio.netlify.app/
- LM Studio: https://lmstudio.ai/
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
