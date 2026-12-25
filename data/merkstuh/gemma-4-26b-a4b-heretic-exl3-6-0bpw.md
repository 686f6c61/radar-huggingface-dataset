# merkstuh/Gemma-4-26B-A4B-Heretic-EXL3-6.0bpw

## Resumen

`merkstuh/Gemma-4-26B-A4B-Heretic-EXL3-6.0bpw` es una cuantizacion en formato EXL3 (ExLlamaV3) a 6,0 bits por peso del modelo `Luni/Gemma-4-26B-A4B-Heretic`, una variante comunitaria ("Heretic") del Gemma 4 26B-A4B de Google. Se trata de un modelo de mezcla de expertos (MoE) con 26 mil millones de parametros totales y aproximadamente 4 mil millones activos por token, disenado para generacion de texto conversacional con un coste de inferencia cercano al de un modelo de 4B.

La relevancia de esta ficha reside en que combina tres capas de modificacion sobre el modelo original: el ajuste "Heretic" del autor Luni, la cuantizacion EXL3 de 6,0 bpw y el empaquetado para ExLlamaV3. El resultado es un checkpoint de 22,6 GB en safetensors pensado para servirse en GPU con ExLlamaV3, manteniendo la licencia Gemma del modelo base y con acceso restringido (gated) en el Hub.

No se dispone de informacion publicada sobre el dataset de entrenamiento, los idiomas soportados ni resultados de benchmarks en los metadatos proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), familia Gemma 4 (transformer) |
| Parametros totales | 26B (nominal, segun nombre del modelo); 11.267.197.390 parametros en pesos completos segun metadatos del Hub |
| Parametros activos | ~4B (A4B, segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 6,0 bits por peso (6.0bpw) |
| Idiomas soportados | no disponible |
| Licencia | Gemma (licencia de Google, con acceso gated) |
| Formato de pesos | safetensors (formato EXL3 para ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo base es un Gemma 4 26B-A4B de arquitectura MoE: 26 mil millones de parametros totales repartidos en expertos, de los cuales se activan aproximadamente 4 mil millones por token. Esta configuracion permite una calidad cercana a un modelo denso de mayor tamano con un coste computacional de inferencia propio de un 4B, lo que reduce drasticamente la latencia y la VRAM necesaria frente a un denso de 26B.

Sobre ese base, el autor Luni publica una variante "Heretic" (el termino se asocia en la comunidad a ajustes que eliminan o reducen mecanismos de rechazo/seguridad del modelo original) y merkstuh la cuantiza con EXL3 a 6,0 bpw para ExLlamaV3. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO o cualquier otra etapa de alineamiento. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas (idiomas exactos no disponibles).
- Razonamiento y respuesta multi-turno, segun la etiqueta `conversational` del pipeline.
- Capacidad de codigo y matematicas: no confirmada en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo "thinking" o vision/audio: no disponible en los metadatos.
- El ajuste "Heretic" sugiere una reduccion de los mecanismos de rechazo del modelo base, aunque el alcance exacto no esta documentado.

## Casos de uso

- **Asistente conversacional de bajo coste en GPU unica**: al ser un MoE con ~4B activos, puede servirse en una GPU de consumo o de gama media con ExLlamaV3 y mantener conversaciones multi-turno a una fraccion del coste de un denso de 26B.
- **Prototipado rapido de aplicaciones de chat**: el formato EXL3 de 6,0 bpw reduce el peso a 22,6 GB, lo que permite cargar el modelo en una sola GPU de 24 GB (RTX 3090/4090) para pruebas de prompt engineering y evaluacion cualitativa.
- **Generacion de texto en produccion con requisitos de latencia estrictos**: la activacion de solo ~4B parametros por token reduce el tiempo por token frente a un denso equivalente, adecuado para servicios de chat de alto throughput.
- **Evaluacion de ajustes "Heretic" frente al Gemma 4 original**: util para investigadores que quieran comparar el comportamiento del modelo sin mecanismos de rechazo frente al checkpoint oficial en tareas de red teaming o analisis de seguridad.
- **Fine-tuning ligero o adaptadores sobre la base cuantizada**: aunque EXL3 no es el formato ideal para entrenamiento, el checkpoint sirve como referencia para validar LoRA o adaptadores sobre el modelo base antes de cuantizar.
- **Despliegue en entornos con VRAM limitada**: la cuantizacion a 6,0 bpw permite servir un MoE de 26B en configuraciones donde un denso de 26B en FP16 (mas de 50 GB) no cabria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: el repo ocupa 22,6 GB en EXL3 a 6,0 bpw; se recomienda al menos 24 GB de VRAM para cargar los pesos con margen para el contexto KV.
- **GPU recomendadas**: RTX 3090 / RTX 4090 (24 GB) para inferencia en una sola tarjeta; A6000 (48 GB), A100 (40/80 GB) o H100 para mayor contexto y throughput.
- **Cabe en GPU de consumo**: si, en RTX 3090/4090 de 24 GB con contexto moderado; en tarjetas de 16 GB no cabe en este formato.
- **Opciones de despliegue**: ExLlamaV3 (formato nativo EXL3); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- **Latencia y throughput**: no disponibles. Al ser MoE con ~4B activos, se espera una latencia por token inferior a la de un denso de 26B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-Heretic-EXL3-6.0bpw (este) | 26B totales / ~4B activos | no disponible | EXL3 6,0 bpw | Gemma (gated) | Hugging Face, acceso restringido |
| Luni/Gemma-4-26B-A4B-Heretic (base) | 26B totales / ~4B activos | no disponible | safetensors (sin cuantizar) | Gemma | Hugging Face |
| Gemma 4 26B-A4B oficial | 26B totales / ~4B activos | no disponible | safetensors | Gemma | Hugging Face |

No se dispone de datos de rendimiento comparativos ni de otros modelos cuantizados en EXL3 de la misma familia en la informacion proporcionada.

## Limitaciones y advertencias

- **Acceso restringido**: el checkpoint es gated; es necesario aceptar las condiciones de la licencia Gemma en Hugging Face antes de descargarlo.
- **Licencia Gemma**: impone restricciones de uso comercial y obligaciones de atribucion; conviene revisar los terminos antes de desplegarlo en produccion.
- **Variante "Heretic"**: al tratarse de un ajuste comunitario que reduce los mecanismos de rechazo del modelo base, el comportamiento en temas sensibles puede diferir del Gemma 4 oficial y requerir filtros adicionales en produccion.
- **Riesgo de alucinacion**: no hay evaluaciones publicadas de fidelidad; como cualquier LLM, puede generar contenido incorrecto con apariencia de certeza.
- **Idiomas y contexto**: no disponibles; no se puede garantizar el soporte multilingue ni la ventana de contexto maxima sin consultar la model card del modelo base.
- **Formato EXL3**: la cuantizacion a 6,0 bpw introduce perdida de precision frente al modelo en FP16/BF16; el impacto exacto en calidad no esta medido en la informacion disponible.
- **Compatibilidad de despliegue limitada**: el formato EXL3 esta orientado a ExLlamaV3; no se confirma soporte en otros motores de inferencia.
- **Madurez**: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/merkstuh/Gemma-4-26B-A4B-Heretic-EXL3-6.0bpw
- Modelo base: https://huggingface.co/Luni/Gemma-4-26B-A4B-Heretic
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
