# mradermacher/Shadow-Core-1.7B-i1-GGUF

## Resumen

Shadow-Core-1.7B-i1-GGUF es la recopilación de cuantizaciones en formato GGUF del modelo Shadow-Core-1.7B, publicada por mradermacher utilizando el método i1 (imatrix) para mejorar la calidad de las cuantizaciones de baja precisión. El modelo original pertenece a shadowtalkai y cuenta con 1.728.801.600 parámetros (aproximadamente 1,7 mil millones), lo que lo sitúa en la categoría de modelos pequeños optimizados para ejecución local.

El paquete incluye más de veinte variantes de cuantización que abarcan desde IQ1_S (0,6 GB) hasta Q6_K (1,5 GB), lo que permite ejecutar el modelo en hardware muy limitado, desde equipos de escritorio con GPU de gama baja hasta Raspberry Pi o CPUs sin aceleración. La disponibilidad de cuantizaciones de 1 bit a 6 bits con archivos imatrix ofrece un abanico de compromisos entre tamaño, velocidad y calidad de generación.

Su relevancia radica en la combinación de un modelo conversacional de tamaño reducido (1,7B) con empaquetado GGUF listo para usar en llama.cpp, Ollama y otros motores de inferencia local. El repositorio acumula 1804 descargas desde su creación el 23 de diciembre de 2026, lo que indica un interés activo por parte de la comunidad de inferencia en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles especificos no disponibles) |
| Parametros totales | 1.728.801.600 (~1,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | imatrix (i1): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q2_K, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (imatrix) |

## Arquitectura y entrenamiento

El modelo base es shadowtalkai/Shadow-Core-1.7B, un transformer de aproximadamente 1,73 mil millones de parámetros orientado a conversación. No se dispone de información detallada sobre el número de capas, dimensiones internas, mecanismo de atención ni el proceso de entrenamiento (tokens empleados, composición del dataset o si se aplicó RLHF/DPO).

La contribución específica de este repositorio es el proceso de cuantización con imatrix (importance matrix), una técnica que calcula la importancia de cada tensor a partir de una matriz derivada de la activación durante la inferencia, y la utiliza para asignar más bits a los pesos más sensibles y menos a los menos relevantes. Esto permite obtener variantes de baja precisión (IQ2, IQ3) con una degradación de perplejidad menor que las cuantizaciones estáticas tradicionales del mismo tamaño, a costa de un tiempo de cuantización mayor. El repositorio también incluye el archivo imatrix.gguf (0,1 GB) para que otros usuarios puedan generar sus propias cuantizaciones.

## Capacidades

- Generación de texto conversacional en inglés.
- Conversación multi-turno (etiqueta `conversational` en los metadatos).
- Razonamiento básico y generación de respuestas en dominios generales, condicionado por el tamaño del modelo.
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- No se documentan capacidades de código, matemáticas avanzadas, tool calling, agentes, visión ni audio en la información disponible.
- Capacidades multilingües: solo inglés según los metadatos; no se confirma soporte de otros idiomas.

## Casos de uso

- Inferencia local en portátiles y equipos de escritorio sin GPU dedicada: las variantes Q4_K_M (1,2 GB) o IQ4_XS (1,1 GB) caben en memoria RAM y se ejecutan con llama.cpp o Ollama en CPU, ofreciendo un chatbot conversacional en inglés con requisitos mínimos.
- Prototipado rápido de aplicaciones conversacionales: la variante Q4_K_M permite levantar un endpoint compatible con la API de OpenAI en minutos mediante llama.cpp server o Ollama, útil para pruebas de integración.
- Despliegue en dispositivos de borde (edge): las variantes IQ2_XS o IQ3_XXS (0,7-0,8 GB) permiten ejecutar el modelo en placas como Raspberry Pi o dispositivos ARM con 2-4 GB de RAM, aunque con calidad reducida.
- Aplicaciones con restricciones de memoria en servidores compartidos: las variantes Q3_K_M o IQ4_XS permiten atender múltiples instancias concurrentes en una sola GPU de 4-8 GB de VRAM.
- Investigación sobre cuantización: la disponibilidad del archivo imatrix y de más de veinte variantes de precisión permite estudiar el impacto de la cuantización en la calidad de la generación y calibrar métodos propios.
- Educación y demostraciones: el tamaño reducido y la variedad de cuantizaciones facilitan demostraciones de modelos de lenguaje en aulas o talleres con hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en cuantización Q4_K_M (1,2 GB): entre 1,5 y 2,5 GB de VRAM o RAM total considerando el contexto y los buffers de llama.cpp.
- VRAM estimada en cuantización Q6_K (1,5 GB): entre 2 y 3 GB.
- VRAM estimada en cuantización IQ2_XS (0,7 GB): entre 1 y 1,5 GB.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1050 Ti 4 GB o superior, RTX 2060 6 GB, RTX 3060 12 GB) es suficiente para cargar las variantes Q4-Q6; también funciona en CPU sin GPU.
- Cabe en GPU consumer: si, en todas las variantes; las de menor tamaño (IQ2/IQ3) caben incluso en iGPU con memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, koboldcpp y cualquier motor compatible con GGUF. No se recomienda vLLM por el tamaño reducido y la ausencia de soporte GGUF en versiones estándar.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del hardware y del tamaño de la cuantización.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Shadow-Core-1.7B-i1-GGUF | 1,73B | no disponible | no disponible | GGUF via Hugging Face | Conjunto de 24 cuantizaciones imatrix |
| Qwen2.5-1.5B-Instruct | 1,54B | 32K | Apache 2.0 | HF, GGUF, Ollama | Modelo generalista muy extendido con soporte multilingüe |
| SmolLM2-1.7B-Instruct | 1,7B | 8K | Apache 2.0 | HF, GGUF, Ollama | Orientado a dispositivos de borde, entrenado con 11T tokens |
| Llama-3.2-1B-Instruct | 1,2B | 128K | Llama 3.2 Community License | HF, GGUF, Ollama | Contexto largo y ecosistema amplio |

Comparado con estos modelos, Shadow-Core-1.7B destaca por el número de variantes de cuantización disponibles (24, incluidas IQ1 e IQ2 de 0,6-0,8 GB), pero no se dispone de datos de rendimiento que permitan valorar su calidad frente a ellos. Qwen2.5 y SmolLM2 ofrecen licencias permisivas y benchmarks públicos; la licencia de Shadow-Core no está especificada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el modelo permite uso comercial; debe consultarse la ficha del modelo base (shadowtalkai/Shadow-Core-1.7B) antes de desplegarlo en producción.
- Solo inglés: los metadatos indican `language: en`, por lo que no se espera buen rendimiento en castellano u otros idiomas.
- Las cuantizaciones IQ1 e IQ2 (0,6-0,8 GB) tienen degradación significativa de calidad (el propio autor las etiqueta como "for the desperate", "mostly desperate", "very low quality" o "lower quality").
- Riesgo de alucinación alto en modelos de 1,7B parámetros, especialmente en tareas de razonamiento complejo, matemáticas y hechos verificables.
- No se documentan capacidades de tool calling, agentes, visión ni contexto largo.
- No se ha publicado longitud de contexto soportada; conviene validar empíricamente antes de usarlo en conversaciones largas.
- El autor de las cuantizaciones no es el autor del modelo; el rendimiento del modelo base no está verificado en esta ficha.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Shadow-Core-1.7B-i1-GGUF
- Modelo base: https://huggingface.co/shadowtalkai/Shadow-Core-1.7B
- Página de resumen del autor: https://hf.tst.eu/model#Shadow-Core-1.7B-i1-GGUF
- Cuantizaciones estáticas (no imatrix): https://huggingface.co/mradermacher/Shadow-Core-1.7B-GGUF
- Peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Referencia de uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
