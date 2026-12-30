# mradermacher/Qwen3.5-9B-Qwythos-Deckard-V4.2-SLERP-Uncensored-GGUF

## Resumen

Qwen3.5-9B-Qwythos-Deckard-V4.2-SLERP-Uncensored-GGUF es una coleccion de cuantizaciones estaticas en formato GGUF generadas por mradermacher a partir del modelo fusionado fengpeisheng1/Qwen3.5-9B-Qwythos-Deckard-V4.2-SLERP-Uncensored. El modelo subyacente es un merge realizado con mergekit mediante SLERP (interpolacion esferica lineal) sobre una base Qwen3.5-9B de aproximadamente 8.953 millones de parametros (8,95B), con el objetivo declarado de retirar los filtros de rechazo ("uncensored").

El paquete cubre doce variantes de cuantizacion, desde Q2_K (4,0 GB) hasta f16 (18,0 GB), lo que lo hace desplegable en un rango amplio de hardware, desde GPUs de consumo con 8 GB de VRAM hasta estaciones de trabajo. Es relevante para desarrolladores que necesitan un modelo conversacional de ~9B sin capas de rechazo, ejecutable con llama.cpp u Ollama, aunque el origen comunitario del merge y la ausencia de benchmarks publicados implican que su calidad debe validarse internamente antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fusion SLERP con mergekit de un modelo base Qwen3.5-9B); detalles internos no disponibles |
| Parametros totales | 8.953.803.264 (~8,95B) segun metadatos del Hub |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 y f16 (16 bpw); variantes weighted/imatrix en repo -i1-GGUF |
| Idiomas soportados | Ingles (etiqueta language: en) |
| Licencia | No disponible (no declarada en el Hub) |
| Formato de pesos | GGUF (cuantizaciones estaticas); repo de 81,9 GB en total |

## Arquitectura y entrenamiento

La ficha del modelo corresponde a una salida de mergekit, no a un entrenamiento desde cero. El autor aplica una fusion SLERP entre componentes del modelo Qwen3.5-9B-Qwythos-Deckard-V4.2 para producir la variante "Uncensored". SLERP interpola los pesos en el espacio de la esfera unitaria, lo que suele preservar mejor la coherencia que una media aritmetica lineal simple. No se publica informacion sobre los componentes exactos del merge, los pesos de interpolacion, los datos de entrenamiento del modelo original, ni si hubo fases de RLHF o DPO.

mradermacher se limita a generar cuantizaciones estaticas GGUF (version de cuantizacion 2, tensor quantization activada, conversion tipo hf) a partir de los pesos originales. No hay datos sobre decodificacion especulativa, atencion lineal, metodos de pensamiento o cualquier innovacion tecnica adicional en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles, con pipeline de texto a texto mediante transformers o llama.cpp.
- Modo conversacional multi-turno y generacion libre de longitud variable.
- Probable soporte de razonamiento y generacion de codigo heredado de la base Qwen3.5-9B, aunque no se documenta especificamente en esta ficha.
- Tool calling / function calling: no documentado.
- Uso como agente y razonamiento de varios pasos: no documentado.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (modo pensamiento, vision, audio): no disponibles.

## Casos de uso

- Asistente conversacional local sin rechazos: el paquete GGUF permite ejecutar el modelo con llama.cpp u Ollama en una estacion con GPU de 8-12 GB, usando Q4_K_M (5,8 GB) como equilibrio entre velocidad y calidad.
- Generacion creativa sin capas de censura: escritura de ficcion, guiones o dialogos con tematicas delicadas donde los filtros de rechazo de los modelos alineados resultan un obstaculo.
- Prototipado rapido de pipelines conversacionales en `transformers` sobre la version f16, y paso a cuantizaciones Q4_K_S/Q4_K_M en cuanto el prototipo esta validado.
- Evaluacion interna de modelos fusionados: el paquete permite comparar doce niveles de cuantizacion con una misma estructura de carpetas, lo que resulta util para elegir el compromiso tamano/calidad en produccion.
- Investigacion sobre tecnicas de merge: la familia SLERP/Qwythos es un caso practico para estudiar el efecto de la interpolacion esferica de pesos en modelos de ~9B.
- Despliegue en entornos air-gapped: los ficheros GGUF son autosuficientes y se pueden distribuir en redes sin acceso a internet, algo relevante para entornos con requisitos especiales de privacidad.
- Inferencia en portatiles o mini-PC con 8-16 GB de RAM/VRAM usando Q2_K (4,0 GB) o Q3_K_M (4,8 GB), aceptando la perdida de calidad documentada en la propia ficha.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (tamano del fichero + overhead de KV cache, tipicamente 1-2 GB adicionales): Q2_K ~5-6 GB, Q3_K_M ~6-7 GB, Q4_K_M ~7-8 GB, Q5_K_M ~8-9 GB, Q6_K ~9-10 GB, Q8_0 ~11-12 GB, f16 ~20 GB.
- GPU recomendadas: RTX 3060 12 GB / RTX 4060 Ti 16 GB para cuantizaciones medias; RTX 4070, 4080 y 4090 para Q5/Q6/Q8; A100, H100 o L40S si se necesita f16 o servir por lotes.
- Cabe en GPU de consumo: si, con Q4_K_S/Q4_K_M en tarjetas de 8 GB o superiores sin problemas; Q2_K/Q3_K en tarjetas de 6 GB con margen reducido.
- Opciones de despliegue: llama.cpp (directo, con soporte GGUF), Ollama, y cualquier runtime compatible con GGUF (LM Studio, koboldcpp, text-generation-webui). La inferencia en `transformers` requiere cargar el repo base fengpeisheng1 en formatos safetensors, no directamente estos GGUF.
- Latencia y throughput estimados: no disponibles, dependen de la GPU y de la cuantizacion elegida. Como referencia general, en una RTX 4090 con Q4_K_M un modelo de ~9B suele alcanzar decenas de tokens por segundo en decodificacion, pero este dato no procede de la informacion publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-Qwythos-Deckard-V4.2-SLERP-Uncensored (GGUF) | 8,95B | No disponible | No disponible | Ingles | Merge SLERP sin filtros; cuantizaciones GGUF de mradermacher |
| fengpeisheng1/Qwen3.5-9B-Qwythos-Deckard-V4.2-SLERP-Uncensored | 8,95B | No disponible | No disponible | Ingles | Repositorio base en safetensors; origen de esta cuantizacion |
| Repositorio mradermacher -i1-GGUF del mismo modelo | 8,95B | No disponible | No disponible | Ingles | Variantes weighted/imatrix, potencialmente mejor calidad a igual tamano |
| Qwen3.5-9B original (modelo de partida) | 9B (aprox.) | No disponible | No disponible | Ingles y otros | Modelo base no fusionado; comportamiento alineado con capas de rechazo |

No hay datos suficientes en la informacion proporcionada para comparar rendimiento numerico con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el proceso de "uncensored" puede amplificar contenido danino o sesgado porque se retiran capas de rechazo, sin que haya evaluacion publicada.
- Riesgo de alucinacion: no cuantificado; sin benchmarks publicados, la fiabilidad en tareas factuales es desconocida.
- Limitaciones de idioma: solo se declara ingles; el rendimiento en castellano no esta validado.
- Limitaciones de contexto: la longitud de contexto no esta publicada en la informacion disponible.
- Restricciones de licencia: la licencia no se declara en el repositorio Hugging Face, lo que impide determinar si el uso comercial esta permitido. Es un bloqueo importante para produccion.
- Origen comunitario: es un merge de autor particular sin validacion de la organizacion Qwen; la calidad en tareas complejas, tool calling o codigo no esta garantizada.
- El modelo no incluye visor de seguridad ni politicas de moderacion; cualquier uso en producto orientado al usuario requerira moderacion adicional.
- Los cuantizados de muy baja precision (Q2_K, Q3_K_M) tienen perdida de calidad reconocida por el propio autor de las cuantizaciones.

## Enlaces

- Repositorio principal (GGUF): https://huggingface.co/mradermacher/Qwen3.5-9B-Qwythos-Deckard-V4.2-SLERP-Uncensored-GGUF
- Modelo base fusionado (safetensors): https://huggingface.co/fengpeisheng1/Qwen3.5-9B-Qwythos-Deckard-V4.2-SLERP-Uncensored
- Repositorio de cuantizaciones weighted/imatrix: https://huggingface.co/mradermacher/Qwen3.5-9B-Qwythos-Deckard-V4.2-SLERP-Uncensored-i1-GGUF
- Guia de uso de GGUF referenciada por el autor: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
