# fermentedDairy/Ornith-1.5-35B-A3B-GGUF-Text-Only

## Resumen

Ornith-1.5-35B-A3B-GGUF-Text-Only es una variante derivada del modelo Ornith-1.5-35B-A3B, publicado por el usuario fermentedDairy en Hugging Face. Se trata de una cuantizacion en formato GGUF que conserva unicamente el subconjunto de pesos de texto y la cuantizacion Q4_K_M del modelo original de ornith-ai, eliminando otras variantes de cuantizacion presentes en el repositorio base. El modelo cuenta con 35.505.251.456 parametros totales segun los datos de safetensors, y su nomenclatura "A3B" sugiere una arquitectura de mezcla de expertos con aproximadamente 3 mil millones de parametros activos por token.

La relevancia de esta ficha radica en que se trata de un artefacto de cuantizacion orientado a inferencia local y despliegue ligero, no de un modelo entrenado desde cero. El autor no aporta documentacion tecnica adicional sobre arquitectura, datos de entrenamiento o evaluacion, por lo que la mayor parte de las especificaciones deben inferirse del modelo base o marcarse como no disponibles.

La licencia MIT facilita su uso comercial, pero la ausencia de model card detallada, de idiomas declarados y de resultados de benchmarks obliga a tratarlo con cautela en entornos de produccion hasta validarlo empiricamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), inferida de la nomenclatura A3B; no confirmada en la model card |
| Parametros totales | 35.505.251.456 |
| Parametros activos | Aproximadamente 3 mil millones (inferido de la nomenclatura A3B; no confirmado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unica incluida en esta variante) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (repo de 186 GB, con pesos en formato de cuantizacion) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la model card proporcionada. La denominacion "35B-A3B" es consistente con un transformer de tipo mezcla de expertos con 35 mil millones de parametros totales y alrededor de 3 mil millones activos por token, un patron habitual en modelos disenados para reducir el coste computacional de inferencia manteniendo una capacidad de parametros elevada.

Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Esta variante concreta es un artefacto de cuantizacion: el autor ha filtrado el repositorio base para conservar solo los pesos de texto y la cuantizacion Q4_K_M, lo que reduce el tamano y simplifica el despliegue, pero no aporta ninguna innovacion arquitectonica propia. Cualquier detalle sobre atencion, decodificacion especulativa o tecnicas de optimizacion del modelo original queda fuera del alcance de la informacion disponible.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta "conversational" del repositorio.
- Compatibilidad con endpoints de inferencia (etiqueta "endpoints_compatible").
- Uso de matriz de importancia para cuantizacion (etiqueta "imatrix"), lo que sugiere una cuantizacion calibrada para preservar calidad.
- Capacidad de razonamiento y codigo: no confirmada en la informacion disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponible; esta variante es explicitamente "Text-Only".

## Casos de uso

- Despliegue local en estaciones de trabajo: al estar en formato GGUF con cuantizacion Q4_K_M, puede ejecutarse con llama.cpp u Ollama en equipos con GPU de consumo, lo que facilita prototipado sin infraestructura cloud.
- Generacion de texto conversacional en aplicaciones internas: la etiqueta "conversational" indica que el modelo esta orientado a dialogos multi-turno, adecuado para asistentes internos o chatbots de soporte en entornos controlados.
- Inferencia en el borde o en servidores modestos: la naturaleza MoE con pocos parametros activos reduce el coste por token, lo que lo hace util para servicios con restricciones de latencia y presupuesto.
- Experimentacion e investigacion: al ser una variante filtrada y ligera, sirve para reproducir experimentos con el modelo base sin descargar el repositorio completo de 186 GB en todas sus variantes.
- Pipelines de generacion de texto por lotes: su formato GGUF permite integrarlo en herramientas de procesamiento masivo de documentos con llama.cpp.
- Base para fine-tuning o evaluacion comparativa: al estar bajo licencia MIT, puede usarse como punto de partida para ajustes especificos o como referencia en estudios de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantizacion Q4_K_M, un modelo de 35 mil millones de parametros requiere aproximadamente 20-22 GB de VRAM para los pesos, mas overhead de contexto y cache KV; el calculo exacto depende de la longitud de contexto, que no esta documentada.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para Q4_K_M con contexto moderado; en GPUs de 16 GB puede requerir offloading parcial a CPU.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) o RTX 3090 (24 GB) con Q4_K_M y contexto limitado; en GPUs de 12-16 GB sera necesario dividir capas entre GPU y CPU.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; la etiqueta "endpoints_compatible" sugiere integracion con plataformas de inferencia gestionada.
- Latencia y throughput: no disponibles; al ser un MoE con aproximadamente 3 mil millones de parametros activos, se espera un throughput superior al de un modelo denso de 35 mil millones, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-GGUF-Text-Only | 35,5 B | ~3 B (inferido) | No disponible | MIT | GGUF |
| Modelo base Ornith-1.5-35B-A3B-GGUF | 35,5 B | ~3 B (inferido) | No disponible | MIT (segun repo base) | GGUF (multiples cuantizaciones) |
| Alternativas MoE de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion suficiente para establecer una comparativa con modelos de la misma categoria mas alla del modelo base del que deriva esta variante.

## Limitaciones y advertencias

- La model card es extremadamente escueta: no documenta arquitectura, datos de entrenamiento, contexto ni evaluacion, lo que impide validar afirmaciones tecnicas.
- No se declaran idiomas soportados; el rendimiento en castellano es desconocido y debe evaluarse empiricamente.
- Riesgo de alucinacion inherente a los modelos generativos, agravado por la ausencia de benchmarks publicados.
- La cuantizacion Q4_K_M introduce perdida de precision respecto a los pesos originales; la magnitud de la degradacion no esta medida.
- Aunque la licencia es MIT, el modelo base podria tener condiciones adicionales no reflejadas en esta variante; conviene verificar el repositorio de ornith-ai antes de uso comercial.
- El repositorio ocupa 186 GB, lo que implica requisitos de almacenamiento considerables incluso para una variante filtrada.
- No hay garantias de soporte, mantenimiento ni actualizaciones por parte del autor.
- La etiqueta "Text-Only" excluye cualquier capacidad multimodal que pudiera tener el modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fermentedDairy/Ornith-1.5-35B-A3B-GGUF-Text-Only
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B-GGUF
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
