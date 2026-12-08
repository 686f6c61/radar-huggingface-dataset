# mradermacher/Tiamat_70B-i1-GGUF

## Resumen

Tiamat_70B-i1-GGUF es una colección de cuantizaciones en formato GGUF realizada por mradermacher sobre el modelo base Tiamat_70B, desarrollado por SicariusSicariiStuff. Se trata de un modelo de lenguaje de 70.553.706.560 parámetros (aproximadamente 70,5 mil millones) orientado a roleplay, personajes y narrativa conversacional, según indican las etiquetas de la model card (adventure, character, persona, roleplay). El modelo base deriva de la familia Llama 3.3, como indica su licencia.

La relevancia de esta publicación radica en que permite ejecutar un modelo de 70B en hardware de consumo mediante cuantizaciones que van desde 15,4 GB (i1-IQ1_S) hasta 58,0 GB (i1-Q6_K), usando la técnica de imatrix para preservar la calidad en los niveles de compresión más agresivos. El repositorio incluye 23 variantes de cuantización más el fichero imatrix, lo que facilita el despliegue local con llama.cpp u Ollama.

No se dispone de información sobre la longitud de contexto, los datos de entrenamiento ni los resultados de benchmarks del modelo base en la información proporcionada. La model card del cuantizador se limita a documentar el proceso de cuantización y los ficheros generados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado de Llama 3.3) |
| Parametros totales | 70.553.706.560 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.3 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base Tiamat_70B en la documentación proporcionada. Por el nombre, el tamaño (70,5 mil millones de parámetros) y la licencia llama3.3, se infiere que se trata de un transformer denso derivado de la familia Llama 3.3, pero no se confirma en la información disponible. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La contribución técnica de esta publicación es el proceso de cuantización con imatrix (importance matrix) llevado a cabo por mradermacher. El fichero imatrix se genera a partir de datos de calibración y permite ponderar la importancia de cada tensor durante la cuantización, de modo que las capas más sensibles conservan mayor precisión. Esto explica que las cuantizaciones i1 (con imatrix) ofrezcan mejor calidad que las cuantizaciones estáticas equivalentes en tamaño, según las notas de la propia model card (por ejemplo, "i1-IQ3_S beats Q3_K*"). El repositorio también enlaza a las cuantizaciones estáticas en mradermacher/Tiamat_70B-GGUF.

## Capacidades

- Generación de texto conversacional orientada a roleplay y personajes, según las etiquetas adventure, character, persona y roleplay.
- Interpretación de personajes (persona) y mantenimiento de estilo narrativo en conversaciones multi-turno.
- Generación de narrativa de aventuras y ficción interactiva.
- Capacidad multilingüe limitada: la model card declara únicamente inglés (en).
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso en la información disponible.
- No se documenta modo thinking, visión ni audio en la información disponible.

## Casos de uso

- Roleplay conversacional local: el modelo puede mantener diálogos de personaje con coherencia narrativa en un entorno de escritorio, usando la cuantización i1-Q4_K_M (42,6 GB) en una GPU con 48 GB de VRAM o en configuraciones multi-GPU.
- Escritura creativa y ficción interactiva: adecuado para generar narrativa de aventuras y diálogos de personajes gracias a su orientación declarada a adventure y character, con la cuantización i1-Q6_K (58,0 GB) para máxima fidelidad.
- Prototipado de chatbots de personaje: permite experimentar con personalidades y estilos sin depender de APIs externas, usando cuantizaciones pequeñas como i1-IQ2_M (24,2 GB) en hardware de consumo.
- Investigación sobre cuantización: el repositorio ofrece 23 variantes del mismo modelo más el fichero imatrix, lo que permite comparar el impacto de cada nivel de compresión en la calidad de salida sobre una misma tarea de roleplay.
- Despliegue en estaciones de trabajo con una sola GPU de 48 GB: la variante i1-Q4_K_S (40,4 GB) está marcada por el autor como "optimal size/speed/quality" y cabe en tarjetas como RTX A6000 o RTX 6000 Ada.
- Evaluación comparativa de cuantizaciones IQ frente a K-quants: útil para equipos que necesitan decidir qué formato GGUF adoptar en producción, ya que la model card incluye notas sobre qué variantes superan a otras de tamaño similar.
- Generación de texto en inglés para entornos sin conexión: al ser un GGUF ejecutable con llama.cpp, puede desplegarse en máquinas aisladas para tareas de escritura creativa en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (tamaño del fichero GGUF, sin contar overhead de contexto y KV cache):
  - i1-IQ1_S: 15,4 GB
  - i1-IQ2_M: 24,2 GB
  - i1-IQ3_M: 32,0 GB
  - i1-IQ4_XS: 38,0 GB
  - i1-Q4_K_M: 42,6 GB
  - i1-Q5_K_M: 50,0 GB
  - i1-Q6_K: 58,0 GB
- GPU recomendadas: para las cuantizaciones de 40 GB o más, se requiere una GPU de 48 GB (RTX A6000, RTX 6000 Ada, L40S) o configuraciones multi-GPU. Para las cuantizaciones de 24-32 GB, cabe en una RTX 4090 (24 GB) solo en los niveles más bajos (i1-IQ2_M o inferiores) y con overhead mínimo; en la práctica, una RTX 4090 puede ejecutar i1-IQ2_M (24,2 GB) de forma ajustada o recurrir a offloading parcial a RAM.
- ¿Cabe en GPU de consumo? Solo las cuantizaciones de 15-24 GB (i1-IQ1_S a i1-IQ2_M) caben en tarjetas de 24 GB como la RTX 4090, y de forma muy ajustada. El resto requiere offloading a RAM del sistema o GPUs profesionales.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. El repositorio declara endpoints_compatible y la librería transformers, pero el formato principal es GGUF.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tiamat_70B-i1-GGUF (este) | 70,5B | no disponible | llama3.3 | GGUF (23 cuants) | Roleplay/personajes, cuantizado con imatrix |
| Tiamat_70B (base, SicariusSicariiStuff) | 70,5B | no disponible | llama3.3 | safetensors | Modelo original sin cuantizar |
| Tiamat_70B-GGUF (mradermacher) | 70,5B | no disponible | llama3.3 | GGUF (cuants estáticas) | Versión sin imatrix del mismo modelo |

No se dispone de información sobre otros modelos comparables de la misma categoría (roleplay de 70B) en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo está orientado a roleplay y personajes; su uso para tareas de razonamiento técnico, código o matemáticas no está documentado y probablemente sea limitado.
- Idioma: la model card declara únicamente inglés, por lo que el rendimiento en castellano no está garantizado.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad factual; en modelos orientados a ficción y roleplay, la generación de contenido inventado es esperable y debe asumirse en producción.
- Sesgos: no se documentan análisis de sesgos en la información disponible.
- Licencia llama3.3: impone restricciones de uso comercial y requiere cumplir la política de uso aceptable de Llama 3.3. Es responsabilidad del usuario revisar los términos antes de un despliegue comercial.
- Las cuantizaciones de menor tamaño (i1-IQ1_S, i1-IQ1_M, i1-Q2_K_S) están marcadas por el autor como de baja calidad ("for the desperate", "very low quality"); no son adecuadas para producción.
- El repositorio ocupa 753,2 GB, lo que implica un coste de almacenamiento considerable si se descargan todas las variantes.
- No se documenta la longitud de contexto del modelo base, un dato crítico para planificar el despliegue (KV cache y memoria).
- El modelo base no incluye información sobre datos de entrenamiento ni evaluaciones, lo que dificulta la reproducibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Tiamat_70B-i1-GGUF
- Modelo base: https://huggingface.co/SicariusSicariiStuff/Tiamat_70B
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Tiamat_70B-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Tiamat_70B-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Gráfico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
