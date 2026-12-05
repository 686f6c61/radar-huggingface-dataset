# mradermacher/MiniCPM5-15B-A2.5B-i1-GGUF

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje conversacional de arquitectura Mixture of Experts (MoE) desarrollado por OpenBMB, con 15.002.556.640 par\u00e1metros totales y aproximadamente 2.500 millones de par\u00e1metros activos por token (seg\u00fan indica el nombre del modelo). Esta ficha corresponde a la versi\u00f3n cuantizada en formato GGUF publicada por el usuario mradermacher, que ofrece m\u00faltiples niveles de cuantizaci\u00f3n para facilitar su ejecuci\u00f3n en hardware de consumo.

El modelo se distribuye como cuantizaciones generadas con imatrix (importance matrix) a partir de los pesos originales en formato Hugging Face de openbmb/MiniCPM5-15B-A2.5B. La p\u00e1gina incluye un amplio conjunto de variantes que abarcan desde IQ1_S hasta Q6_K, lo que permite ajustar el equilibrio entre tama\u00f1o y calidad seg\u00fan los recursos disponibles.

La relevancia de esta publicaci\u00f3n radica en que pone a disposici\u00f3n de la comunidad un modelo MoE de 15B par\u00e1metros totales con solo 2,5B activos, lo que en teor\u00eda reduce el coste computacional de inferencia frente a un modelo denso del mismo tama\u00f1o. No obstante, la informaci\u00f3n disponible sobre el modelo original es muy limitada: no se han publicado en esta ficha datos sobre licencia, idiomas, contexto ni benchmarks.

## Especificaciones t\u00e9cnicas

| Par\u00e1metro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), seg\u00fan el nombre del modelo |
| Par\u00e1metros totales | 15.002.556.640 |
| Par\u00e1metros activos | ~2.500 millones (seg\u00fan el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizaci\u00f3n | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones con imatrix); pesos originales en formato Hugging Face |

## Arquitectura y entrenamiento

La informaci\u00f3n disponible indica que el modelo base es openbmb/MiniCPM5-15B-A2.5B, con una arquitectura de tipo Mixture of Experts en la que se activan aproximadamente 2.500 millones de par\u00e1metros de un total de 15.000 millones por cada token procesado. Esta configuraci\u00f3n busca mantener la capacidad de un modelo de 15B con un coste de c\u00f3mputo m\u00e1s cercano al de un modelo de 2,5B.

No se dispone de datos sobre el n\u00famero de tokens de entrenamiento, la composici\u00f3n del dataset, el uso de RLHF/DPO ni innovaciones t\u00e9cnicas espec\u00edficas. Las cuantizaciones publicadas por mradermacher emplean imatrix (importance matrix) para mejorar la calidad de los niveles de cuantizaci\u00f3n bajos, una t\u00e9cnica habitual en la comunidad llama.cpp para reducir la p\u00e9rdida de rendimiento en cuantizaciones agresivas.

## Capacidades

- Generaci\u00f3n de texto conversacional: la etiqueta del repositorio indica uso conversacional, lo que sugiere un ajuste orientado a di\u00e1logo multi-turno.
- Razonamiento y generaci\u00f3n de texto general: capacidades esperables en un modelo de esta familia, aunque no se detallan en la informaci\u00f3n disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multiling\u00fces: no disponible.
- Capacidades especiales (modo thinking, visi\u00f3n, audio): no disponible.

## Casos de uso

- Asistentes conversacionales de bajo coste: al activar solo ~2,5B par\u00e1metros por token, el modelo puede desplegarse con requisitos de c\u00f3mputo moderados en comparaci\u00f3n con un modelo denso de 15B, lo que lo hace adecuado para chatbots de atenci\u00f3n al usuario en entornos con recursos limitados.
- Despliegue en hardware de consumo: las cuantizaciones GGUF (desde IQ1_S hasta Q6_K) permiten ejecutar el modelo con llama.cpp u Ollama en GPU de consumo, ajustando el nivel de cuantizaci\u00f3n al VRAM disponible.
- Prototipado r\u00e1pido y experimentaci\u00f3n: la disponibilidad de 24 variantes de cuantizaci\u00f3n facilita comparar el equilibrio entre calidad y tama\u00f1o en distintas configuraciones de hardware antes de elegir una versi\u00f3n para producci\u00f3n.
- Procesamiento de texto por lotes en CPU: las cuantizaciones m\u00e1s agresivas (IQ1_S, IQ2_XXS) reducen el tama\u00f1o del modelo lo suficiente para ejecutarlo en CPU con RAM limitada, \u00fatil para tareas de generaci\u00f3n no interactiva.
- Evaluaci\u00f3n comparativa de cuantizaciones: investigadores pueden usar este repositorio para estudiar el impacto de imatrix y de los distintos niveles de cuantizaci\u00f3n en la calidad de un modelo MoE.
- Integraci\u00f3n en pipelines locales de generaci\u00f3n de texto: mediante llama.cpp o servidores compatibles con la API de OpenAI (la etiqueta endpoints_compatible sugiere esta posibilidad), el modelo puede integrarse en aplicaciones de escritorio o herramientas internas sin depender de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informaci\u00f3n disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizaci\u00f3n elegida. El repositorio completo ocupa 5,7 GB, pero cada variante individual tiene un tama\u00f1o distinto; las cuantizaciones Q4_K_M o IQ4_XS de un modelo de 15B suelen rondar los 9-10 GB, mientras que las de Q2_K o IQ2 se sit\u00faan en torno a 5-6 GB (estimaci\u00f3n orientativa, no confirmada en la informaci\u00f3n disponible).
- GPU recomendadas: no disponible en la informaci\u00f3n proporcionada.
- \u00bfCabe en GPU de consumo? Las cuantizaciones bajas (IQ1, IQ2, Q2_K) probablemente quepan en GPU con 8 GB de VRAM; las cuantizaciones medias y altas requieren 12-24 GB. No confirmado en la informaci\u00f3n disponible.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; la etiqueta endpoints_compatible apunta a servidores con API compatible con OpenAI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo original ni de sus alternativas en la informaci\u00f3n proporcionada, por lo que no es posible establecer una comparativa rigurosa. Como referencia estructural, se podr\u00eda comparar con otros modelos MoE de tama\u00f1o similar (por ejemplo, familias como Mixtral o Qwen MoE), pero no se dispone de sus especificaciones en esta ficha para elaborar una tabla fiable.

| Modelo | Par\u00e1metros totales | Par\u00e1metros activos | Contexto | Licencia |
|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (esta ficha) | 15,0B | ~2,5B | no disponible | no disponible |
| Alternativas MoE comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia no est\u00e1 indicada en la informaci\u00f3n disponible; antes de usar el modelo en producci\u00f3n o con fines comerciales es imprescindible consultar la licencia del modelo original openbmb/MiniCPM5-15B-A2.5B.
- No se han publicado datos sobre sesgos, alucinaci\u00f3n ni limitaciones de idioma en la informaci\u00f3n disponible.
- Se desconoce la longitud de contexto soportada, lo que impide garantizar su idoneidad para tareas que requieran ventanas largas.
- Las cuantizaciones agresivas (IQ1_S, IQ2_XXS, Q2_K_S) pueden degradar notablemente la calidad de las respuestas; se recomienda validar la variante elegida con evaluaciones propias antes de desplegarla.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de la comunidad sobre su calidad o estabilidad.
- Al ser una cuantizaci\u00f3n de terceros, no est\u00e1 respaldada oficialmente por OpenBMB; posibles errores de conversi\u00f3n no est\u00e1n cubiertos por el autor original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/MiniCPM5-15B-A2.5B-i1-GGUF
- Modelo original: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
