# mradermacher/Tess-4.5-26B-A3B-Prime-heretic-GGUF

## Resumen

Tess-4.5-26B-A3B-Prime-heretic-GGUF es una cuantizacion estatica en formato GGUF del modelo Tess-4.5-26B-A3B-Prime-heretic, publicado por el usuario mradermacher (conocido en Hugging Face por distribuir versiones GGUF de modelos de terceros). El modelo original lo desarrolla WaveCut. Se trata de un modelo de lenguaje conversacional con arquitectura de mezcla de expertos (MoE), segun se deduce de la nomenclatura "A3B" (aproximadamente 3.000 millones de parametros activos) y de un total de 26.070.385.152 parametros, confirmado por los pesos en safetensors.

El modelo base esta etiquetado como "heretic", un termino que en la comunidad open source suele referirse a variantes con el alineamiento de seguridad reducido o eliminado (abliterated o uncensored). Esta version GGUF no incluye informacion sobre el proceso de entrenamiento, los datos utilizados ni los idiomas soportados en la model card proporcionada.

La relevancia de esta ficha es limitada: el repositorio muestra cero descargas y cero likes en el momento de la consulta, y la model card es practicamente un stub que solo indica el origen de los pesos y la lista de cuantizaciones generadas. Toda la informacion tecnica adicional debe considerarse no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), inferida de la nomenclatura "A3B"; detalles no disponibles |
| Parametros totales | 26.070.385.152 (26,07 mil millones) |
| Parametros activos | Aproximadamente 3.000 millones (inferido de "A3B", no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (repo); safetensors en el modelo original |
| Tamano del repositorio | 55,7 GB |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna mas alla de lo que sugiere el nombre del modelo: un transformer con mezcla de expertos de aproximadamente 26.000 millones de parametros totales y alrededor de 3.000 millones activos por token. No se han publicado detalles sobre el numero de expertos, la estrategia de enrutamiento, el numero de capas ni las dimensiones ocultas en la informacion disponible.

Tampoco hay datos sobre el corpus de entrenamiento, el numero de tokens procesados, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO u otras formas de alineamiento. El sufijo "heretic" sugiere que el modelo original ha pasado por un proceso de ablacion o modificacion del alineamiento de seguridad, pero no se documenta el metodo concreto. La cuantizacion es estatica (quantize_version 2) y se genero con la herramienta de mradermacher a partir de los pesos del modelo original de WaveCut.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta "conversational" del repositorio.
- Compatibilidad con endpoints (tag "endpoints_compatible"), lo que indica que puede desplegarse en infraestructuras de inferencia compatibles con la API de Hugging Face.
- Razonamiento multi-turno: no confirmado, pero plausible en un modelo conversacional.
- Soporte de tool calling o function calling: no disponible.
- Capacidades de agente o razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Despliegue local en entornos con recursos limitados: al ser un MoE con aproximadamente 3.000 millones de parametros activos, la inferencia es mas rapida que la de un modelo denso de 26.000 millones, lo que permite ejecutarlo en estaciones de trabajo con GPU de gama alta consumer usando las cuantizaciones Q4_K_M o Q5_K_M.
- Experimentacion con modelos sin alineamiento de seguridad: el sufijo "heretic" indica que el modelo puede responder sin las restricciones habituales, lo que resulta util para investigacion sobre seguridad, red teaming y evaluacion de sesgos, siempre con las precauciones eticas y legales correspondientes.
- Generacion de texto creativo sin filtros: util para escritura de ficcion, guiones o contenido que otros modelos rechazan por politicas de contenido; requiere revision humana antes de cualquier publicacion.
- Prototipado rapido de chatbots conversacionales: la etiqueta "conversational" y la compatibilidad con endpoints permiten integrarlo en aplicaciones de chat mediante llama.cpp, Ollama o servidores compatibles con la API de OpenAI.
- Investigacion sobre cuantizacion: el repositorio ofrece un espectro amplio de cuantizaciones (desde Q2_K hasta Q8_0 y f16), lo que permite estudiar la degradacion de calidad en funcion del nivel de compresion.
- Evaluacion comparativa de variantes heretic: investigadores que estudien el efecto de la ablacion de alineamiento pueden comparar este modelo con su version original usando las mismas cuantizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (calculada sobre 26.070 millones de parametros):
  - Q2_K: aproximadamente 10-11 GB.
  - Q3_K_M: aproximadamente 13-14 GB.
  - Q4_K_M: aproximadamente 16-17 GB.
  - Q5_K_M: aproximadamente 19-20 GB.
  - Q6_K: aproximadamente 22-23 GB.
  - Q8_0: aproximadamente 28-29 GB.
  - f16: aproximadamente 52 GB.
- GPU recomendadas: para Q4_K_M, una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente; para Q6_K y Q8_0 se recomienda una A100 40 GB, L40S o H100. Para f16 se necesita una A100 80 GB o dos GPU de 24-48 GB.
- Cabe en GPU consumer: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB, solo Q2_K/Q3) y tarjetas con 16 GB o mas para cuantizaciones bajas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con la API de OpenAI (por el tag "endpoints_compatible") y vLLM si se convierte a un formato compatible.
- Latencia y throughput: no disponibles; al ser MoE con aproximadamente 3.000 millones de parametros activos, se espera un throughput notablemente superior al de un modelo denso de 26.000 millones, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tess-4.5-26B-A3B-Prime-heretic (este) | 26,07 mil millones | ~3 mil millones (inferido) | no disponible | no disponible | GGUF en HF |
| Modelo original WaveCut/Tess-4.5-26B-A3B-Prime-heretic | 26,07 mil millones | ~3 mil millones (inferido) | no disponible | no disponible | safetensors en HF |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para establecer una comparativa con modelos de la misma categoria, ya que no se conocen los benchmarks ni las caracteristicas del modelo original.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, pero al tratarse de una variante "heretic" es probable que el alineamiento de seguridad este reducido o eliminado, lo que aumenta el riesgo de generar contenido danino, ofensivo o inexacto.
- Riesgo de alucinacion: no cuantificado; al no haber benchmarks publicados, no puede evaluarse su fiabilidad factual.
- Limitaciones de contexto e idioma: no disponibles; no se especifica la ventana de contexto ni los idiomas soportados.
- Restricciones de licencia: la licencia no esta indicada, lo que impide confirmar si el uso comercial esta permitido. Antes de cualquier uso en produccion debe verificarse la licencia del modelo original de WaveCut.
- El repositorio tiene cero descargas y cero likes, y fue creado y actualizado el mismo dia (6 de diciembre de 2026), lo que sugiere que no ha sido validado por la comunidad.
- La cuantizacion introduce perdida de calidad respecto a los pesos originales; las cuantizaciones Q2_K y Q3_K pueden degradar notablemente el rendimiento.
- No hay garantia de que el proceso de ablacion "heretic" haya preservado las capacidades del modelo original; no se documenta ninguna evaluacion al respecto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Tess-4.5-26B-A3B-Prime-heretic-GGUF
- Modelo original: https://huggingface.co/WaveCut/Tess-4.5-26B-A3B-Prime-heretic
- Perfil del autor de la cuantizacion: https://huggingface.co/mradermacher
