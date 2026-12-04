# Evelyntangafacil/Llama3.2_1b_NOVA-Castellano_y_Sin_Censura

## Resumen

Llama3.2_1b_NOVA-Castellano_y_Sin_Censura es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-1B, publicado por el usuario Evelyntangafacil. Se distribuye principalmente en formato GGUF para su uso con llama.cpp y koboldcpp, y está orientado a generación de texto conversacional en castellano e inglés, con un énfasis explícito en roleplay y en la ausencia de filtros de contenido (etiqueta "not-for-all-audiences"). El modelo base es un transformer denso de 1.235.814.432 parámetros, por lo que el ajuste hereda su arquitectura y ventana de contexto.

La propuesta del autor es ofrecer una variante "sin censura" y centrada en el español que pueda ejecutarse en hardware muy modesto: la model card afirma que corre en dispositivos con 3 GB de RAM, como smartphones o tablets. El repositorio ocupa 0,8 GB, lo que corresponde a una cuantización de pocos bits del modelo de 1B. No se documentan detalles sobre el dataset de ajuste, el proceso de entrenamiento ni evaluaciones cuantitativas.

La relevancia de esta ficha es acotada: se trata de una publicación con 0 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados, y cuya model card mezcla instrucciones de uso con afirmaciones no verificadas. Debe evaluarse como un experimento comunitario de bajo perfil, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Llama 3.2 1B) |
| Parametros totales | 1.235.814.432 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada del modelo base; no confirmada en la informacion proporcionada) |
| Tipos de cuantizacion | GGUF (cuantizacion concreta no especificada; repo de 0,8 GB) |
| Idiomas soportados | es, en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien etiquetado como llama-cpp) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Llama-3.2-1B de Meta, un transformer decoder-only denso de aproximadamente 1,24 mil millones de parámetros. Al estar construido sobre ese base, conserva su tokenizador, su disposición de capas y su esquema de atención, aunque la model card no aporta ninguna confirmación técnica sobre estos puntos ni sobre la ventana de contexto efectiva tras el ajuste.

No se dispone de información sobre el dataset de ajuste, el número de tokens utilizados, la composición de los datos ni si se aplicaron técnicas de alineación como RLHF o DPO. La model card menciona únicamente que el modelo está "sin censura" y que domina el español, pero no documenta el procedimiento. Tampoco se describe ninguna innovación técnica (atención lineal, decodificación especulativa, mezcla de expertos) más allá de la cuantización GGUF con la que se distribuye.

## Capacidades

- Generación de texto conversacional en español e inglés.
- Roleplay e interpretación de personajes, con capacidad declarada por el autor para mantener tramas e interacciones multi-turno.
- Escritura creativa: narrativa, ficción, guiones y diseño de personajes.
- Redacción de borradores y resúmenes de carácter académico o técnico.
- Traducción y localización entre español e inglés, según la model card.
- Exploración de temas sin restricciones de contenido (el autor lo presenta como modelo "sin censura").
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Roleplay y juegos narrativos: el modelo puede asumir personalidades y sostener conversaciones multi-turno, lo que lo hace adecuado para campañas de rol por texto y simulaciones narrativas en dispositivos de bajos recursos.
- Escritura creativa asistida: generación de borradores de ficción, descripción de personajes y tramas, aprovechando el ajuste orientado a narrativa del autor.
- Prototipado rápido en móvil o hardware limitado: al caber en cuantizaciones GGUF pequeñas y ejecutarse con koboldcpp o llama.cpp, sirve para probar flujos conversacionales en Android vía Termux o en equipos con 3 GB de RAM.
- Traducción informal español-inglés: útil para localización ligera de textos creativos o conversacionales, no para documentación técnica crítica.
- Generación de borradores académicos o divulgativos: resúmenes y esquemas de documentos, siempre con revisión humana dada la falta de benchmarks.
- Experimentación con modelos sin filtros: investigación sobre comportamiento de modelos pequeños sin alineación de seguridad, en entornos controlados y con supervisión.
- Asistente conversacional offline: despliegue local en entornos sin conectividad, donde la privacidad de los datos sea prioritaria y la calidad exigida sea moderada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el autor indica un mínimo de 3 GB de RAM para la cuantización distribuida; el repositorio de 0,8 GB sugiere una cuantización de 4-5 bits aproximadamente.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer con 4 GB o más de VRAM puede alojar el modelo (GTX 1650, RTX 3050, RTX 4060, etc.).
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU dedicadas modernas y en muchas integradas.
- Opciones de despliegue: llama.cpp, koboldcpp (incluido Colab oficial de koboldcpp), Ollama y otros runners compatibles con GGUF. No se documenta soporte verificado para vLLM o TGI.
- Latencia y throughput: no disponibles. En CPU moderna y con 1B de parámetros, la generación es viable en tiempo interactivo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Llama3.2_1b_NOVA-Castellano_y_Sin_Censura | 1,24 B | no disponible | apache-2.0 | GGUF | Fine-tune comunitario sin benchmarks ni tracción (0 descargas) |
| meta-llama/Llama-3.2-1B | 1,24 B | 128 K (modelo base oficial) | Llama 3.2 Community License | safetensors, GGUF | Modelo oficial de Meta, con evaluación publicada y amplio soporte de herramientas |
| Qwen2.5-1.5B | 1,54 B | 32 K | Apache 2.0 | safetensors, GGUF | Alternativa de tamaño similar con benchmarks públicos y buen rendimiento multilingüe |
| Gemma-2-2B | 2,6 B | 8 K | Gemma Terms of Use | safetensors, GGUF | Algo mayor, pero con evaluaciones publicadas y ecosistema maduro |

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de calidad, por lo que el rendimiento real es desconocido.
- Model card poco rigurosa: mezcla afirmaciones comerciales ("corre en una papa"), instrucciones de instalación y enlaces externos; no documenta el dataset ni el proceso de ajuste.
- Riesgo elevado de alucinación: al ser un modelo de 1B sin alineación documentada, la fiabilidad factual es baja, especialmente en dominios técnicos.
- Contenido sin filtrar: la etiqueta "not-for-all-audiences" y la ausencia declarada de censura implican riesgo de generar contenido ofensivo, sexual o inapropiado; no es apto para aplicaciones dirigidas al público general sin moderación adicional.
- Idiomas: solo se declaran español e inglés; el rendimiento en otros idiomas no está verificado.
- Contexto: no se confirma la ventana de contexto efectiva tras el ajuste; no debe asumirse la del modelo base.
- Licencia: aunque se declara apache-2.0, el modelo base Llama 3.2 está sujeto a la Llama 3.2 Community License, cuyos términos pueden imponer restricciones adicionales al uso comercial y a la redistribución; conviene verificar la compatibilidad antes de un despliegue comercial.
- Tracción nula: 0 descargas y 0 likes en el momento de la consulta, sin issues ni discusión pública que permitan validar su funcionamiento.
- No apto para producción crítica: sin garantías de soporte, mantenimiento ni evaluación de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Evelyntangafacil/Llama3.2_1b_NOVA-Castellano_y_Sin_Censura
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- Página del modelo en Dataloop: https://dataloop.ai/library/model/novaciano_llama32_1b_nova-castellano_y_sin_censura/
- Koboldcpp (repositorio): https://github.com/LostRuins/koboldcpp
- Koboldcpp Colab: https://colab.research.google.com/github/LostRuins/koboldcpp/blob/concedo/colab.ipynb
- Guía de instalación de koboldcpp en Android vía Termux: https://www.reddit.com/r/KoboldAI/comments/14uxmsn/guide_how_install_koboldcpp_in_android_via_termux/
- Termux (F-Droid): https://f-droid.org/repo/com.termux_1020.apk
