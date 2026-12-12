# mradermacher/Gemma-4-E4B-RP-Uncensored-Abliterated-i1-GGUF

## Resumen

Gemma-4-E4B-RP-Uncensored-Abliterated-i1-GGUF es una cuantizacion en formato GGUF del modelo Gemma-4-E4B-RP-Uncensored-Abliterated, publicado por el usuario master-is-six en Hugging Face, y reconvertido a GGUF por mradermacher. Se trata de un modelo derivado de la familia Gemma 4 (variante E4B, presumiblemente una version eficiente de 4 mil millones de parametros) que ha sido sometido a un proceso de "abliteration" y ajuste fino orientado a role-play (RP) y contenido sin censura. El repositorio contiene unicamente los pesos cuantizados, no el modelo original en safetensors.

La relevancia de esta ficha es limitada pero concreta: se trata de un artefacto de cuantizacion publicado el 12 de diciembre de 2026, con cero descargas y cero likes en el momento de la consulta, lo que indica que es un modelo de nicho, probablemente de reciente creacion y sin validacion comunitaria. El tamano del repositorio (52,8 GB) es desproporcionado para un modelo de 7.463.013.674 parametros (7,46 mil millones), lo que sugiere que incluye multiples variantes de cuantizacion en un mismo repositorio.

El modelo base declarado es master-is-six/Gemma-4-E4B-RP-Uncensored-Abliterated, y la model card indica que las cuantizaciones son del tipo "weighted/imatrix", es decir, generadas con un dataset de calibracion de importancia (imatrix) para mejorar la calidad de las cuantizaciones de baja precision. No se dispone de informacion sobre la licencia, los idiomas soportados ni el pipeline de la tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4, variante E4B); detalles no disponibles |
| Parametros totales | 7.463.013.674 (7,46 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (multiples variantes de cuantizacion) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base. Por el nombre "Gemma-4-E4B" se infiere que deriva de la familia Gemma 4 de Google, en una variante "E4B" que probablemente corresponde a una version eficiente de aproximadamente 4 mil millones de parametros nominales, aunque el recuento real de parametros en safetensors es de 7,46 mil millones, lo que sugiere que el sufijo E4B no coincide exactamente con el numero de parametros o que incluye componentes adicionales (por ejemplo, capas de embedding o cabezas de salida). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

El proceso de "abliteration" es una tecnica de modificacion de pesos que busca eliminar la direccion de rechazo (refusal direction) aprendida durante el ajuste por alineamiento, de modo que el modelo deja de rechazar solicitudes que normalmente rechazaria. El sufijo "RP" indica role-play, y "Uncensored" confirma que el ajuste fino se ha orientado a eliminar la censura. La cuantizacion se ha realizado con imatrix (matriz de importancia) y con el esquema "i1" de mradermacher, que emplea calibracion ponderada para preservar la calidad en cuantizaciones agresivas. No se dispone de informacion sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional orientada a role-play y dialogos multi-turno.
- Contenido sin censura: el proceso de abliteration elimina los rechazos tipicos del modelo alineado, permitiendo generar contenido que el modelo original rechazaria.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Gemma 4, aunque no verificadas en esta cuantizacion.
- Soporte de tool calling / function calling: no disponible (no se menciona en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Role-play conversacional sin restricciones: el modelo esta especificamente ajustado para mantener personajes y tramas en conversaciones largas, y la abliteration elimina los rechazos que interrumpirian la narracion. Adecuado para proyectos de ficcion interactiva y juegos de rol por texto.
- Generacion de ficcion adulta: la eliminacion de la censura permite generar narrativa con contenido explicito o temas sensibles que el modelo base rechazaria, util para escritores que necesitan explorar temas sin filtros.
- Prototipado de chatbots de personaje: al estar en formato GGUF, se puede desplegar localmente con llama.cpp u Ollama para experimentar con personalidades y estilos conversacionales sin depender de APIs externas.
- Investigacion sobre alineamiento y abliteration: el modelo sirve como caso de estudio para analizar como la modificacion de pesos afecta al comportamiento de rechazo y a la coherencia del modelo, comparandolo con el Gemma 4 original.
- Generacion de dialogos para videojuegos independientes: la cuantizacion Q4_K_M o Q5_K_M permite ejecutar el modelo en hardware de consumo, integrandolo en motores de juego para dialogos dinamicos de NPC.
- Experimentacion con cuantizaciones de baja precision: el repositorio incluye variantes desde IQ1_S hasta Q6_K, lo que permite estudiar el compromiso entre tamano, velocidad y calidad en un modelo de 7,46 mil millones de parametros.
- Despliegue en entornos con recursos limitados: las cuantizaciones IQ2 e IQ3 permiten ejecutar el modelo en GPUs con poca VRAM o incluso en CPU, aunque con perdida de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (7,46 mil millones de parametros):
  - Q2_K / IQ2_XXS / IQ2_XS / IQ2_S / IQ2_M: aproximadamente 2,5-3,5 GB.
  - IQ3_XXS / IQ3_XS / IQ3_S / IQ3_M / Q3_K_S / Q3_K_M / Q3_K_L: aproximadamente 3,5-4,5 GB.
  - IQ4_XS / IQ4_NL / Q4_0 / Q4_1 / Q4_K_S / Q4_K_M: aproximadamente 4,5-5,5 GB.
  - Q5_K_S / Q5_K_M: aproximadamente 5,5-6,5 GB.
  - Q6_K: aproximadamente 6,5-7,5 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090 para las cuantizaciones altas; A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, practicamente todas las cuantizaciones caben en GPUs consumer con 8 GB o mas de VRAM; las variantes IQ2 e IQ3 caben en GPUs de 4-6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y cualquier runtime compatible con GGUF. No se recomienda vLLM ni TGI para GGUF (aunque vLLM tiene soporte experimental).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-RP-Uncensored-Abliterated-i1-GGUF (este) | 7,46 mil millones | no disponible | no disponible | GGUF | Hugging Face, 0 descargas |
| mradermacher/Qwen3-30B-A3B-abliterated-GGUF | 30 mil millones (MoE, 3 mil millones activos) | no disponible | no disponible | GGUF | Hugging Face |
| Gemma 4 original (familia) | variable | no disponible | licencia Gemma | safetensors, GGUF | Hugging Face, amplia adopcion |
| Modelos RP sin censura de 7-8B (por ejemplo, variantes de Mistral o Llama) | 7-8 mil millones | 8K-32K tipico | variable | GGUF, safetensors | Hugging Face |

La comparativa es limitada porque no se dispone de datos de rendimiento del modelo ni de especificaciones completas del modelo base. El modelo se posiciona en la categoria de modelos de role-play sin censura de tamano medio (7-8 mil millones), donde compite con variantes abliterated de Llama, Mistral y Qwen. Su principal diferenciador es la base Gemma 4, pero carece de validacion comunitaria (0 descargas) frente a alternativas mas establecidas.

## Limitaciones y advertencias

- Sesgos conocidos: al derivar de Gemma 4 y haber sido sometido a abliteration, el modelo puede amplificar sesgos presentes en el modelo base y carece de los filtros de seguridad originales, lo que aumenta el riesgo de generar contenido sesgado, ofensivo o danino.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; al ser un modelo de 7,46 mil millones con cuantizaciones agresivas (IQ1, IQ2), la calidad puede degradarse notablemente en las variantes de menor precision.
- Limitaciones de contexto o idioma: no se dispone de informacion sobre la longitud de contexto ni los idiomas soportados; se desconoce si el ajuste fino RP ha reducido el soporte multilingue del modelo base.
- Restricciones de licencia para uso comercial: la licencia no esta disponible en la informacion proporcionada; dado que deriva de Gemma, es probable que herede la licencia Gemma de Google, que impone restricciones de uso comercial y requiere aceptar terminos adicionales, pero esto no esta confirmado.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validacion por parte de la comunidad; no hay benchmarks publicados; el modelo esta disenado para contenido sin censura, lo que puede violar politicas de plataformas y legislaciones locales; la cuantizacion IQ1_S e IQ2_XXS probablemente produce una calidad muy degradada; no se recomienda su uso en produccion sin una evaluacion exhaustiva previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Gemma-4-E4B-RP-Uncensored-Abliterated-i1-GGUF
- Modelo base declarado: https://huggingface.co/master-is-six/Gemma-4-E4B-RP-Uncensored-Abliterated
- Perfil de mradermacher en Hugging Face: https://huggingface.co/mradermacher
- Repositorio GitHub de mradermacher: https://github.com/mradermacher
- Repositorio de solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Ejemplo de otra cuantizacion de mradermacher: https://huggingface.co/mradermacher/Qwen3-30B-A3B-abliterated-GGUF
- Perfil de mradermacher en aimodels.fyi: https://www.aimodels.fyi/creators/huggingFace/mradermacher
