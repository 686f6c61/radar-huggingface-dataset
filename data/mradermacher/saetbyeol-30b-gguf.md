# mradermacher/Saetbyeol-30B-GGUF

## Resumen

Saetbyeol-30B es un modelo de lenguaje de 30 mil millones de parámetros (29.954.167.356 según los pesos en safetensors), desarrollado originalmente por el usuario gilje y publicado en Hugging Face. La versión aquí documentada es una cuantización estática en formato GGUF realizada por mradermacher, un conocido cuantizador de la comunidad que distribuye versiones optimizadas de modelos open source para su uso con llama.cpp y herramientas compatibles. El modelo base se etiqueta con el tag "gemma4", lo que sugiere que deriva de la familia Gemma de Google, aunque no se dispone de confirmación oficial en la información proporcionada.

El modelo está orientado a generación de texto conversacional y declara soporte para coreano (ko) e inglés (en). Su relevancia actual radica en que ofrece una alternativa de 30B parámetros con licencia Apache 2.0, lo que permite uso comercial sin las restricciones habituales de otras licencias de modelos abiertos, y en que la disponibilidad de cuantizaciones GGUF facilita su despliegue en hardware de consumo o en entornos sin GPUs de datacenter.

La ficha se centra en la versión GGUF distribuida por mradermacher, que incluye un conjunto de cuantizaciones estáticas (Q2_K hasta Q8_0, además de IQ4_XS y F16). No se han publicado detalles sobre arquitectura interna, datos de entrenamiento ni benchmarks en la información disponible, por lo que varios apartados técnicos se marcan como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (el tag "gemma4" sugiere base Gemma, sin confirmar) |
| Parámetros totales | 29.954.167.356 |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base en la documentación proporcionada. El tag "gemma4" en la model card sugiere una posible relación con la familia Gemma de Google, pero no se confirma ni la arquitectura exacta (transformer denso, MoE, híbrido) ni el número de capas, dimensiones ocultas o mecanismo de atención. Tampoco se especifican los datos de entrenamiento: número de tokens, composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO.

La contribución técnica de esta ficha es la cuantización estática realizada por mradermacher. Según la model card, se trata de cuantizaciones estáticas (no ponderadas ni con imatrix) generadas con un proceso de conversión desde el formato Hugging Face (convert_type: hf) y cuantización de tensores de salida (output_tensor_quantised: 1). El autor indica que las cuantizaciones ponderadas con imatrix no estaban disponibles en el momento de la publicación y que podrían no planificarse. La cuantización Q4_K_S se marca como "rápida, recomendada" y ocupa 17,4 GB.

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Razonamiento y generación de contenido general (capacidad inferida por el pipeline text-generation, sin detalles específicos publicados).
- No se documenta soporte explícito de tool calling o function calling.
- No se documenta soporte explícito de agentes o razonamiento multi-paso.
- Capacidades multilingües limitadas a coreano e inglés según los metadatos.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Generación de texto en coreano para productos editoriales o de marketing: el modelo declara soporte nativo de coreano, lo que permite redactar contenido, resúmenes y variaciones estilísticas en ese idioma sin depender de traducción intermedia.
- Asistentes conversacionales bilingües coreano-inglés: adecuado para atención al cliente en empresas que operan en ambos mercados, con despliegue local mediante llama.cpp u Ollama para evitar enviar datos a la nube.
- Prototipado rápido en hardware de consumo: la cuantización Q4_K_S (17,4 GB) permite ejecutar el modelo en GPUs de consumo con 24 GB de VRAM, como la RTX 4090, facilitando experimentación sin infraestructura de datacenter.
- Generación de documentación técnica bilingüe: útil para equipos que mantienen documentación en coreano e inglés y necesitan borradores coherentes en ambos idiomas.
- Fine-tuning posterior sobre dominios específicos: al tener licencia Apache 2.0 y pesos en safetensors en el modelo base, se puede adaptar con LoRA o QLoRA para tareas verticales (legal, sanitario, atención al cliente) sin restricciones comerciales.
- Investigación en cuantización y eficiencia: la disponibilidad de múltiples niveles de cuantización (Q2_K a Q8_0) permite estudiar el compromiso entre tamaño, velocidad y calidad en un modelo de 30B.
- Despliegue en entornos con requisitos de soberanía de datos: al poder ejecutarse localmente con llama.cpp, encaja en escenarios donde los datos no pueden salir de la infraestructura propia, especialmente en coreano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización (tamaños de archivo publicados):
  - Q4_K_S: 17,4 GB (recomendada por el autor).
  - Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, F16: tamaños no disponibles en la información proporcionada, aunque se pueden estimar proporcionalmente al número de parámetros.
- GPU recomendadas: para Q4_K_S, una GPU con al menos 24 GB de VRAM (RTX 4090, A10G, L4) o dos GPUs de 16 GB. Para Q8_0 o F16 se requiere una A100 40/80 GB o H100.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con Q4_K_S; en GPUs de 16 GB probablemente solo con cuantizaciones Q2_K o Q3_K_S, sujeto a verificación.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF. El tag "endpoints_compatible" sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con modelos de la misma categoría (30B, licencia Apache 2.0, soporte de coreano). Se indica "no disponible" en lugar de inventar datos. Como referencia cualitativa, la familia Gemma (si se confirma la base) y modelos como Qwen2.5-32B ofrecen tamaños comparables, pero no se han proporcionado sus especificaciones en esta información.

## Limitaciones y advertencias

- No se han publicado detalles sobre sesgos conocidos del modelo base; se recomienda evaluar en el dominio de uso, especialmente en coreano.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay evaluaciones publicadas que lo cuantifiquen.
- La longitud de contexto no está documentada, lo que impide garantizar el rendimiento en tareas de contexto largo.
- Soporte limitado a coreano e inglés; otros idiomas pueden degradarse notablemente.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base (gilje/Saetbyeol-30B) por si hubiera restricciones adicionales no reflejadas en los metadatos.
- Las cuantizaciones estáticas de baja precisión (Q2_K, Q3_K_S) pueden degradar la calidad de forma significativa; el autor recomienda Q4_K_S.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse en producción sin validación previa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Saetbyeol-30B-GGUF
- Modelo base: https://huggingface.co/gilje/Saetbyeol-30B
- Página de descargas del cuantizador: https://hf.tst.eu/model#Saetbyeol-30B-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Guía sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización del autor: https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador: https://www.nethype.de/
