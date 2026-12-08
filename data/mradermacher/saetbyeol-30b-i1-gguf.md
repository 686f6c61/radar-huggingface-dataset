# mradermacher/Saetbyeol-30B-i1-GGUF

## Resumen

Saetbyeol-30B-i1-GGUF es la version cuantizada en formato GGUF del modelo Saetbyeol-30B, desarrollado originalmente por el usuario gilje y cuantizado por mradermacher. Se trata de un modelo de generacion de texto de aproximadamente 30.000 millones de parametros (29.954.167.356 exactamente, segun los safetensors del modelo base), orientado principalmente al coreano y al ingles, y etiquetado por el autor como perteneciente a la familia "gemma4", lo que sugiere una arquitectura derivada de la familia Gemma.

El modelo base es un modelo conversacional afinado, y esta version GGUF emplea cuantizacion con imatrix (matriz de importancia) para preservar la calidad en tamanos reducidos. La relevancia de esta ficha radica en que permite ejecutar un modelo de 30B en hardware de consumo mediante cuantizaciones de 2 a 6 bits, algo inviable con los pesos originales en safetensors.

La informacion disponible es limitada: no se publican detalles sobre el dataset de entrenamiento, el numero de tokens, ni resultados de benchmarks. Esta ficha refleja unicamente lo que puede verificarse a partir de los metadatos y la model card del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de la familia "gemma4", segun etiquetas del autor) |
| Parametros totales | 29.954.167.356 (~30B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q4_0, Q4_1, Q4_K_S, Q4_K_M, IQ4_XS, IQ4_NL (small), Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, imatrix |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna mas alla de las etiquetas del repositorio, que la asocian a "gemma4". Por el numero de parametros (~30B) y la nomenclatura, se trata presumiblemente de un transformer decoder-only derivado de la familia Gemma, pero no se confirma en la model card. Tampoco se especifican el numero de capas, dimensiones ocultas, mecanismos de atencion ni si incorpora innovaciones como atencion lineal o decodificacion especulativa.

Respecto al entrenamiento, la model card no documenta el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o SFT. El modelo base (gilje/Saetbyeol-30B) es un modelo afinado de caracter conversacional, segun la etiqueta "conversational", pero se desconoce el proceso exacto. La cuantizacion i1 con imatrix realizada por mradermacher emplea una matriz de importancia para ponderar la cuantizacion de los tensores, lo que en la practica mejora la calidad frente a cuantizaciones estaticas del mismo tamano.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento y respuesta multi-turno (etiqueta "conversational").
- Generacion de texto general; no se documentan capacidades especificas de codigo o matematicas.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues limitadas a coreano e ingles segun los metadatos.
- Capacidades especiales (vision, audio, modo thinking): no disponible en la informacion.

## Casos de uso

- Asistente conversacional en coreano: el modelo puede gestionar dialogos multi-turno en coreano, su idioma principal, adecuado para aplicaciones de atencion al usuario en ese mercado.
- Traduccion coreano-ingles: al soportar ambos idiomas, puede emplearse en tareas de traduccion y adaptacion de contenido entre ambos.
- Generacion de contenido editorial en coreano: redaccion de articulos, resumenes y textos divulgativos con un modelo afinado para conversacion.
- Despliegue en hardware de consumo: gracias a las cuantizaciones GGUF de 2 a 6 bits, puede ejecutarse en equipos con GPU de gama alta para prototipado y pruebas locales.
- Chatbot de soporte interno: integrable mediante llama.cpp u Ollama en entornos con requisitos de privacidad, al ejecutarse localmente.
- Experimentacion e investigacion: util como base para estudiar el comportamiento de modelos de 30B cuantizados en tareas de generacion en coreano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. La cuantizacion i1-Q2_K ocupa 11,7 GB; las cuantizaciones de 4 bits rondarian los 17-18 GB y las de 6 bits (Q6_K) cerca de 24-25 GB, segun el tamano habitual para 30B.
- GPU recomendadas: para cuantizaciones de 4 bits, una RTX 4090 (24 GB) o A100/H100 para mayor comodidad; para Q6_K se recomienda 24 GB o mas.
- Cabe en GPU de consumo: si, en tarjetas con 16-24 GB para cuantizaciones de 2-4 bits; las de 6 bits requieren 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base admite transformers.
- Latencia y throughput: no disponible en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Saetbyeol-30B-i1-GGUF | ~30B | no disponible | Apache 2.0 | GGUF | Coreano/ingles, cuantizado con imatrix |
| Modelos Gemma de ~27B | ~27B | no disponible | Gemma license | safetensors/GGUF | Base de la familia segun etiquetas |
| Otros 30B cuantizados (p. ej. variantes de Mistral/Llama) | ~30B | variable | variable | GGUF | Alternativas genericas de tamano similar |

No se dispone de datos de rendimiento comparativo verificables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un modelo afinado en coreano e ingles, puede presentar sesgos culturales y linguisticos de esos corpus.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay evaluaciones publicadas que lo cuantifiquen.
- Limitaciones de contexto e idioma: solo se declaran coreano e ingles; el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base (gilje/Saetbyeol-30B) por si impone condiciones adicionales.
- Caveat para produccion: la informacion disponible es muy escasa (sin benchmarks, sin detalles de entrenamiento), por lo que se recomienda evaluacion propia antes de desplegar.
- Las cuantizaciones de 2 bits (Q2_K) pueden degradar notablemente la calidad; el propio autor sugiere IQ3_XXS como alternativa preferible.

## Enlaces

- Repositorio Hugging Face (GGUF i1): https://huggingface.co/mradermacher/Saetbyeol-30B-i1-GGUF
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Saetbyeol-30B-GGUF
- Modelo base: https://huggingface.co/gilje/Saetbyeol-30B
- Pagina de descarga del cuantizador: https://hf.tst.eu/model#Saetbyeol-30B-i1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
