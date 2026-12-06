# mradermacher/MASID-v1.2-GGUF

## Resumen

MASID-v1.2-GGUF es la distribucion en formato GGUF del modelo MASID-v1.2, un modelo de lenguaje de 7.615.616.512 parametros (aproximadamente 7,6 mil millones) desarrollado originalmente por el usuario joackimagno y cuantizado por mradermacher. El modelo base esta construido sobre la arquitectura Qwen2, segun indican las etiquetas del repositorio, y esta especializado en generacion de texto, con un enfasis particular en recetas de cocina, a juzgar por los datasets empleados en su entrenamiento (general-recipes y FILIPINO_RECIPES_2K_V2).

La relevancia de esta publicacion radica en que ofrece el modelo en multiples niveles de cuantizacion GGUF (desde Q2_K hasta f16), lo que facilita su despliegue en hardware de consumo mediante llama.cpp u Ollama, algo imposible con los pesos completos en precision original. El repositorio acumula 314 descargas y esta publicado bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

No se dispone de informacion publica sobre la longitud de contexto, el volumen de tokens de entrenamiento ni los detalles del proceso de alineacion del modelo base. La model card del repositorio cuantizado se limita a describir los ficheros GGUF disponibles y no incluye especificaciones tecnicas del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 7.615.616.512 (aproximadamente 7,6 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base MASID-v1.2 emplea la arquitectura Qwen2, un transformer decoder-only con atencion causal estandar, segun la etiqueta `qwen2` presente en el repositorio. El modelo cuantizado conserva la estructura del original y solo modifica la precision de los pesos. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, cabezas de atencion ni sobre la longitud de contexto nativa.

En cuanto al entrenamiento, la model card unicamente referencia dos datasets: `joackimagno/general-recipes` y `joackimagno/FILIPINO_RECIPES_2K_V2`, lo que sugiere un ajuste fino orientado a la generacion de recetas de cocina, posiblemente con contenido en filipino pese a que el idioma declarado sea unicamente ingles. No se especifica el numero de tokens de entrenamiento, la composicion completa del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Generacion de recetas de cocina y contenido culinario, dado el enfasis de los datasets de ajuste.
- Procesamiento de conversaciones multi-turno (capacidad heredada de la arquitectura Qwen2, aunque no documentada explicitamente).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue mas alla del ingles declarado.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Generacion de recetas personalizadas: el modelo puede producir recetas completas a partir de ingredientes o preferencias del usuario, aprovechando el ajuste fino sobre datasets culinarios.
- Asistente culinario en aplicaciones moviles: al disponer de cuantizaciones Q4_K_S y Q4_K_M de menos de 5 GB, puede desplegarse en dispositivos con recursos limitados para sugerir platos y tecnicas de cocina.
- Prototipado rapido en local: con llama.cpp u Ollama, un desarrollador puede validar flujos de generacion de texto sin depender de APIs externas.
- Generacion de contenido para blogs de cocina: el modelo puede redactar descripciones de platos, pasos de preparacion y listas de ingredientes de forma automatizada.
- Educacion y formacion culinaria: puede emplearse para generar explicaciones paso a paso de tecnicas de cocina en entornos de aprendizaje.
- Experimentacion academica: sirve como caso de estudio de ajuste fino sobre dominios especificos y de distribucion de modelos en formato GGUF para investigacion sobre cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,1 GB con Q2_K, 4,6-4,8 GB con Q4_K_S/Q4_K_M, 6,4 GB con Q6_K, 8,2 GB con Q8_0 y 15,3 GB con f16.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 o H100 para las cuantizaciones mas altas y para mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB de VRAM para cuantizaciones Q4 y Q5; las cuantizaciones Q8_0 y f16 requieren 10-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-inference (segun etiquetas), y cualquier runtime compatible con GGUF. El modelo base puede servirse con vLLM o TGI en formato safetensors.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MASID-v1.2-GGUF | 7,6 B | no disponible | Apache 2.0 | GGUF | Ajuste culinario, solo ingles |
| Qwen2-7B-Instruct | 7,6 B | 32.768 tokens (segun documentacion publica de Qwen2) | Apache 2.0 | safetensors, GGUF | Modelo generalista con soporte multilingue |
| Mistral-7B-Instruct-v0.3 | 7,2 B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Modelo generalista, amplia comunidad |
| Llama-3.1-8B-Instruct | 8,0 B | 128.000 tokens | Llama 3.1 Community License | safetensors, GGUF | Mayor contexto, licencia con restricciones |

La comparacion con Qwen2-7B-Instruct es la mas directa, ya que MASID-v1.2 deriva de esa familia arquitectonica. No obstante, no se dispone de datos de rendimiento de MASID-v1.2 que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- El modelo esta declarado unicamente para ingles; su rendimiento en castellano u otros idiomas no esta garantizado.
- El ajuste fino sobre datasets de recetas puede provocar que el modelo derive hacia contenido culinario incluso en consultas generales.
- Riesgo de alucinacion inherente a los modelos de 7B, especialmente en tareas de razonamiento o datos factuales.
- No se documentan sesgos conocidos, pero al no haber informacion sobre el dataset completo de entrenamiento no puede descartarse la presencia de sesgos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base podria heredar restricciones no documentadas; se recomienda revisar el repositorio original de joackimagno/MASID-v1.2.
- El repositorio tiene 0 likes y 314 descargas, lo que indica una adopcion muy limitada y escasa validacion por parte de la comunidad.
- No se dispone de informacion sobre la longitud de contexto, lo que impide garantizar el manejo de conversaciones largas.
- Las cuantizaciones Q2_K y Q3_K_M pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/MASID-v1.2-GGUF
- Modelo base: https://huggingface.co/joackimagno/MASID-v1.2
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#MASID-v1.2-GGUF
- Dataset general-recipes: https://huggingface.co/datasets/joackimagno/general-recipes
- Dataset FILIPINO_RECIPES_2K_V2: https://huggingface.co/datasets/joackimagno/FILIPINO_RECIPES_2K_V2
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
