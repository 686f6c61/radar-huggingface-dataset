# Beinsezii/Qwen4-35B-A3B-Unbound-GGUF-HALO

## Resumen

Qwen4-35B-A3B-Unbound-GGUF-HALO es una cuantización GGUF del modelo nokeepai/Qwen4-35B-A3B-Unbound, publicada por el usuario Beinsezii. Se trata de una conversión de pesos orientada a maximizar la relación calidad/velocidad en un sistema concreto: una máquina con APU AMD Strix Halo y 128 GiB de memoria unificada. El autor también apunta a que la receta puede resultar beneficiosa en sistemas con memoria unificada similares, como NVIDIA DGX Spark.

El modelo base es un Qwen4 de la familia 35B-A3B, lo que sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 35 mil millones de parámetros totales y unos 3 mil millones de parámetros activos por token. No obstante, los datos reales de safetensors del repositorio indican 56.376.690.560 parámetros, una cifra que no coincide con la nomenclatura del nombre y que conviene tener en cuenta. Esta ficha se limita a lo que puede verificarse en la información disponible.

La relevancia de esta publicación es acotada: es una cuantización de nicho, sin descargas ni valoraciones en el momento de la consulta, y con una model card muy escueta. Resulta útil para quienes quieran reproducir el despliegue del autor en hardware de memoria unificada, pero no aporta información técnica detallada sobre el modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere MoE con 35B totales y 3B activos, no confirmado) |
| Parámetros totales | 56.376.690.560 (según safetensors del repo); la nomenclatura indica 35B |
| Parámetros activos | no disponible (la nomenclatura sugiere ~3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF con receta mixta de tipos de tensor (ver tensor_types.txt del repo); niveles concretos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base más allá de lo que sugiere su nombre: un transformer de tipo MoE con 35B de parámetros totales y 3B activos. El dato de safetensors del repositorio (56.376.690.560 parámetros) contradice esa nomenclatura y no puede resolverse con la información proporcionada. Tampoco hay datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

Respecto a esta publicación concreta, la innovación es la receta de cuantización: el autor ha elegido tipos de tensor por capa para optimizar calidad y velocidad en un sistema Strix Halo con 128 GiB de memoria unificada. La receta exacta está en el archivo tensor_types.txt del repositorio. No se documentan técnicas de decodificación especulativa, atención lineal ni otras innovaciones de inferencia.

## Capacidades

- Generación de texto conversacional: la etiqueta "conversational" del repositorio indica uso previsto para diálogo.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" sugiere que puede servirse mediante infraestructura compatible con la API de endpoints de Hugging Face.
- Razonamiento, código, matemáticas y visión: no disponible; no hay información que confirme ni descarte estas capacidades.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; los idiomas no están declarados.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Despliegue en estaciones con memoria unificada: el caso principal es ejecutar el modelo en un sistema Strix Halo de 128 GiB, donde la receta de cuantización está afinada para equilibrar calidad y velocidad sin depender de VRAM dedicada.
- Pruebas en DGX Spark y hardware similar: el autor indica que la receta puede beneficiar a sistemas con memoria unificada parecidos, por lo que sirve para evaluar el modelo en ese tipo de equipos.
- Experimentación con cuantizaciones GGUF: útil para desarrolladores que quieran comparar la receta del autor con otras cuantizaciones del mismo modelo base y medir el impacto en calidad.
- Chat conversacional local: al estar etiquetado como conversacional y en formato GGUF, puede cargarse en runtimes de inferencia local para prototipos de asistente.
- Servicio mediante endpoints compatibles: la etiqueta endpoints_compatible permite integrarlo en infraestructuras que hablan ese protocolo para pruebas de integración.
- Reproducción de entornos de investigación: permite replicar el setup del autor en estudios comparativos de cuantización sobre hardware de memoria unificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de calidad, latencia ni throughput, y se limita a indicar que la cuantización está optimizada para calidad y velocidad en Strix Halo 128 GiB.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 61,5 GB, por lo que se necesita al menos esa cantidad de memoria disponible para cargar los pesos, más overhead del runtime y de la caché KV.
- Hardware objetivo: sistema con APU AMD Strix Halo y 128 GiB de memoria unificada; el autor menciona también NVIDIA DGX Spark y equipos similares.
- GPU consumer: no hay información que confirme que quepa en GPU de consumo convencionales; por el tamaño del repo, no cabría en tarjetas de 24 GB sin una cuantización más agresiva.
- Opciones de despliegue: al ser GGUF, es compatible con runtimes de inferencia GGUF como llama.cpp u Ollama; la etiqueta endpoints_compatible apunta a servidores compatibles con la API de endpoints. No se confirma soporte de vLLM ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones verificables de alternativas comparables, y el modelo base no está suficientemente documentado en esta ficha como para establecer una comparación rigurosa.

## Limitaciones y advertencias

- Información muy escasa: la model card no documenta arquitectura, entrenamiento, idiomas ni capacidades; cualquier evaluación de producción exige pruebas propias.
- Discrepancia de parámetros: el nombre indica 35B-A3B, pero los safetensors del repo declaran 56.376.690.560 parámetros; conviene verificar la configuración real antes de dimensionar hardware.
- Riesgo de alucinación: no cuantificado por el autor; sin benchmarks ni evaluación de alineación, no puede descartarse.
- Sesgos: no documentados.
- Idiomas: no declarados; no debe asumirse soporte multilingüe.
- Licencia MIT: permite uso comercial y modificación, pero se heredan las obligaciones y condiciones del modelo base, que conviene revisar por separado.
- Madurez: cero descargas y cero valoraciones en el momento de la consulta; es una publicación reciente y sin validación comunitaria.
- Hardware específico: la receta está pensada para Strix Halo 128 GiB; en otros sistemas el equilibrio calidad/velocidad puede no ser el mismo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Beinsezii/Qwen4-35B-A3B-Unbound-GGUF-HALO
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Receta de tipos de tensor: ./tensor_types.txt (incluido en el repositorio)
