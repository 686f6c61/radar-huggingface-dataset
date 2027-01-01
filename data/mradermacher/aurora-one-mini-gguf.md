# mradermacher/Aurora-One-Mini-GGUF

## Resumen

Aurora-One-Mini-GGUF es la coleccion de cuantizaciones en formato GGUF del modelo Aurora-One-Mini, un modelo de lenguaje causal de tipo GPT-2 desarrollado por Profundal (con etiquetas que apuntan a north-ml) y cuantizado por mradermacher. Con aproximadamente 124 millones de parametros totales, esta pensado como un modelo pequeno de generacion de texto en ingles, orientado a tareas basicas de continuacion y generacion donde el coste computacional y la huella de memoria deben ser minimos.

El interes de esta publicacion radica en su formato GGUF: facilita ejecutar el modelo en hardware muy modesto, desde CPU hasta GPU de gama baja, mediante herramientas como llama.cpp u Ollama, sin necesidad de infraestructura de inferencia pesada. El repositorio ocupa 1,3 GB e incluye cuantizaciones desde Q2_K hasta Q8_0 y f16, todas ellas de 0,2 a 0,4 GB, lo que permite desplegarlo en entornos con menos de 1 GB de RAM o VRAM.

Al tratarse de una cuantizacion de un modelo base de 124 millones de parametros con licencia Apache-2.0, su relevancia practica se limita a escenarios ligeros de generacion de texto en ingles, prototipado rapido y pruebas de pipelines de inferencia local, no a tareas de razonamiento complejo o codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 causal-lm (transformer decoder causal) |
| Parametros totales | 124.442.880 (~124M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura de transformer causal de tipo GPT-2 con alrededor de 124 millones de parametros, segun los metadatos del Hub. No se dispone de informacion detallada sobre el numero de capas, dimensiones de atencion, numero de tokens de entrenamiento, composicion del dataset ni sobre si se aplicaron tecnicas de RLHF o DPO; la model card de la cuantizacion no incluye estos datos.

La publicacion de mradermacher es una conversion directa del modelo base Profundal/Aurora-One-Mini desde su formato original (transformers/safetensors) a GGUF, con 12 variantes de cuantizacion estatica. No se mencionan cuantizaciones ponderadas por imatrix ("weighted/imatrix quants"), que el autor indica que probablemente no estaran disponibles. No se documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto en ingles mediante completado autoregresivo.
- Modelo de lenguaje base (causal-lm): no se documentan modos de chat o instruccion especificos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Prototipado rapido de pipelines de generacion: por su tamano (~0,2 GB en Q4_K_S), permite validar integraciones con llama.cpp u Ollama en cuestion de minutos antes de escalar a modelos mayores.
- Generacion de texto en dispositivos de borde: cabe en CPU y en GPUs integradas al ocupar menos de 1 GB en formatos de 2-4 bits, lo que facilita su uso en demos offline.
- Continuacion de texto en herramientas de autocompletado simple en ingles: puede servir para completar frases o parrafos cortos en aplicaciones donde la latencia y el coste importan mas que la calidad.
- Data augmentation o generacion masiva de texto sintetico en ingles a bajo coste: con f16 o Q8_0 en GPU de gama baja se pueden generar muchos tokens por segundo.
- Evaluacion comparativa de cuantizaciones: las 12 variantes de GGUF permiten medir el impacto de la cuantizacion en perplejidad y calidad en tareas de la libreria de llama.cpp.
- Educacion y experimentacion con cuantizaciones GGUF: util como ejemplo practico de conversion y ejecucion de un modelo GPT-2 pequeno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 0,5 GB en cuantizaciones Q2_K a Q8_0 (0,2 GB de fichero) y alrededor de 0,5-1 GB en f16 (0,4 GB de fichero) contando la cache KV.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (RTX 3060, RTX 4060, incluso integradas) es mas que suficiente. A100 o H100 serian excesivas para este tamano.
- Cabe en GPU consumer: si, ampliamente; incluso en CPU y memoria RAM de gama baja.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base tambien puede cargarse con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Aurora-One-Mini (GGUF) | ~124M | no disponible | Apache-2.0 | GGUF | Hugging Face |
| GPT-2 (124M) | ~124M | 1.024 tokens | MIT | safetensors/GGUF (comunidad) | Hugging Face |
| DistilGPT-2 | ~82M | 1.024 tokens | Apache-2.0 | safetensors | Hugging Face |

No se dispone de datos de rendimiento comparativos en la informacion obtenida; la tabla solo refleja datos de identidad y licencia conocidos para los modelos de referencia.

## Limitaciones y advertencias

- Al ser un modelo de 124 millones de parametros sin datos de entrenamiento documentados, es probable que presente alucinaciones frecuentes y coherencia limitada en generaciones largas.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- No hay informacion sobre la longitud de contexto ni datos sobre sesgos; debe asumirse un comportamiento propio de un modelo GPT-2 pequeno.
- No se documentan mecanismos de seguridad ni filtros de contenido; no recomendado para produccion sin moderacion.
- La licencia Apache-2.0 permite uso comercial, pero la cuantizacion depende de las condiciones del modelo base (Apache-2.0 segun los metadatos).
- Las cuantizaciones Q2_K y Q3_K_M estan marcadas por el autor con notas de "lower quality"; para tareas sensibles a la calidad se recomienda Q4_K_M o superior.
- No existen cuantizaciones ponderadas por imatrix; la calidad puede verse afectada frente a esas variantes en formatos de baja precision.

## Enlaces

- [Hugging Face: mradermacher/Aurora-One-Mini-GGUF](https://huggingface.co/mradermacher/Aurora-One-Mini-GGUF)
- [Modelo base: Profundal/Aurora-One-Mini](https://huggingface.co/Profundal/Aurora-One-Mini)
- [Pagina de descarga y vision general de cuantizaciones](https://hf.tst.eu/model#Aurora-One-Mini-GGUF)
- [Ejemplo de uso de ficheros GGUF (README de TheBloke)](https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF)
- [Grafica comparativa de cuantizaciones de ikawrakow](https://www.nethype.de/huggingface_embed/quantpplgraph.png)
- [Notas de Artefact2 sobre cuantizaciones](https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9)
- [Peticiones de modelos de mradermacher](https://huggingface.co/mradermacher/model_requests)
- [nethype GmbH](https://www.nethype.de/)
