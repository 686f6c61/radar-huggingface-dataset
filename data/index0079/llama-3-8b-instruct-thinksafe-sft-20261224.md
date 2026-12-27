# index0079/Llama-3-8B-Instruct-ThinkSafe-SFT-20261224

## Resumen

Llama-3-8B-Instruct-ThinkSafe-SFT-20261224 es un modelo de lenguaje de 8.030.261.248 parametros derivado de meta-llama/Meta-Llama-3-8B-Instruct mediante un ajuste fino supervisado (SFT) de parametros completos sobre 38.464 ejemplos del conjunto ThinkSafe. Lo publica el usuario index0079 en Hugging Face el 24 de diciembre de 2026 y se distribuye bajo la licencia llama3 de Meta.

El modelo resuelve el problema de alinear una base instructiva ya existente con un comportamiento orientado a la seguridad en el razonamiento, mediante una funcion de perdida que cubre unicamente la respuesta del asistente y el token de fin de turno. Se ofrecen tres checkpoints (epoca 1, 2 y 3) en subdirectorios mas la version final en la raiz del repositorio, lo que facilita comparar el efecto del numero de epocas.

Es relevante ahora porque documenta de forma transparente el coste de entrenamiento (4.808 pasos de optimizador por epoca, hasta 14.424 en la epoca 3) y porque ejemplifica el patron de publicacion de checkpoints intermedios para evaluacion de seguridad, aunque el autor no aporta evaluaciones cuantitativas ni datos de idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3 8B Instruct) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (la base Llama 3 8B Instruct soporta 8.192 tokens) |
| Tipos de cuantizacion | no se publican pesos cuantizados; el entrenamiento usa BF16 y `dtype="auto"` en carga |
| Idiomas soportados | no disponible |
| Licencia | llama3 (Meta Llama 3 Community License y Acceptable Use Policy) |
| Formato de pesos | safetensors (BF16), libreria transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3 8B Instruct: un transformer decoder-only denso con 8.030.261.248 parametros. El ajuste realizado es un SFT de parametros completos (no LoRA ni adaptadores) sobre 38.464 ejemplos de ThinkSafe, con la perdida calculada sobre la respuesta del asistente y el token de fin de turno, de modo que los tokens del prompt no contribuyen al gradiente. Todos los pesos estan en BF16.

El entrenamiento se estructuro en tres epocas con 4.808 pasos de optimizador cada una (4.808, 9.616 y 14.424 acumulados). Los checkpoints de las epocas 1 y 2 se publican en los subdirectorios `epoch-1/` y `epoch-2/`, y el de la epoca 3 en la raiz del repositorio. Para cargar un checkpoint en subdirectorio hay que pasar el mismo valor de `subfolder` tanto al tokenizer como al modelo. No se documentan datos sobre composicion del dataset, uso de RLHF o DPO, tasas de aprendizaje ni longitud de secuencia.

## Capacidades

- Generacion de texto conversacional en formato instruct, heredada de la base Meta-Llama-3-8B-Instruct.
- Ajuste especifico sobre ejemplos ThinkSafe orientado a producir razonamiento mas seguro; la model card no detalla el formato exacto de etiquetas think ni si el modelo las emite.
- Razonamiento multi-turno y respuesta a instrucciones dentro de la ventana de contexto de la base.
- Generacion de codigo y matematicas: no se documentan evaluaciones que confirmen o midan estas capacidades tras el SFT.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y planificacion multi-paso: no disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Evaluacion academica del impacto del SFT de seguridad: comparar el checkpoint de la epoca 1 (`epoch-1/`), el de la epoca 2 (`epoch-2/`) y el final de la epoca 3 para medir como evoluciona la utilidad frente a la seguridad a lo largo de 4.808, 9.616 y 14.424 pasos de optimizador.
- Generacion de respuestas de asistente con mayor cautela en dominios sensibles: al estar afinado sobre ejemplos ThinkSafe y con la perdida restringida a la respuesta del asistente, es adecuado para prototipos de asistentes conversacionales donde se quiera priorizar el comportamiento seguro.
- Base para experimentos de alineacion posteriores: al ser un SFT de parametros completos en BF16, puede usarse como punto de partida para DPO, RLHF o tecnicas de red teaming sobre modelos de 8B.
- Despliegue en entornos con GPUs de consumo: con 8.030 millones de parametros, el checkpoint en BF16 o cuantizado en 8 y 4 bits cabe en tarjetas como RTX 4090 o A6000, lo que permite servir el modelo para pruebas internas.
- Investigacion sobre fuga de razonamiento en prompts: util para estudiar si el ajuste sobre ejemplos ThinkSafe reduce la exposicion de contenido de seguridad en la salida visible, mediante comparacion con la base original.
- Integracion en pipelines de evaluacion con Transformers: la carga mediante `AutoModelForCausalLM` y `AutoTokenizer` con `subfolder` permite incorporarlo a cuadros de evaluacion automatizados y a entornos de text-generation-inference, dado el tag `endpoints_compatible`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: alrededor de 16 GB solo para pesos (8.030 millones de parametros a 2 bytes), mas cache KV y activaciones; con contexto largo se recomienda reservar 24 GB o mas.
- VRAM estimada cuantizado en 8 bits: aproximadamente 8 a 9 GB para pesos; en 4 bits, aproximadamente 5 a 6 GB, sin contar cache KV (los pesos cuantizados no se publican en el repositorio y habria que generarlos).
- GPU recomendadas para produccion: A100 40/80 GB, H100 o L40S para mayor concurrencia y contexto largo.
- GPU de consumo: cabe en RTX 4090 (24 GB) en BF16 con contexto moderado, y en tarjetas de 12 a 16 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: transformers (soporte nativo confirmado en la model card), text-generation-inference (tag `text-generation-inference`), llama.cpp/Ollama si se generan pesos GGUF a partir del checkpoint (no se distribuyen), y vLLM (compatible con modelo Llama de 8B, no documentado por el autor).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Llama-3-8B-Instruct-ThinkSafe-SFT-20261224 | 8.030.261.248 | no disponible (base: 8.192) | safetensors BF16 | llama3 | SFT completo sobre 38.464 ejemplos ThinkSafe, 3 checkpoints |
| meta-llama/Meta-Llama-3-8B-Instruct | 8.030.261.248 | 8.192 | safetensors | llama3 | Modelo base oficial; se desconoce si sus benchmarks se mantienen tras el SFT |
| Llama-3.1-8B-Instruct | no disponible en la informacion | no disponible | safetensors | llama3 | Alternativa de la misma familia con modificador y contexto ampliado; no hay datos comparativos proporcionados |
| Meta-Llama-3-8B (base) | 8.030.261.248 | 8.192 | safetensors | llama3 | Variante pre-instruct; menos util como asistente, pero representa el limite inferior de alineacion |

No dispongo de datos de benchmarks del modelo que permitan comparar rendimiento real frente a estas alternativas.

## Limitaciones y advertencias

- La model card advierte expresamente de que los modelos pueden producir salidas inexactas o daninas y de que hay que evaluar seguridad y utilidad para el uso previsto antes del despliegue.
- No se documentan evaluaciones de sesgo, toxicidad ni tasas de alucinacion; el ajuste sobre ThinkSafe no garantiza que se eliminen.
- No se especifican los idiomas soportados; probablemente hereda el multilingue parcial de Llama 3, pero no esta confirmado.
- Licencia llama3: exige cumplir la Meta Llama 3 Community License y la Acceptable Use Policy, con obligaciones de atribucion (Notice) y restricciones de uso comercial segun el numero de usuarios mensuales.
- El repositorio ocupa 48,2 GB porque contiene varios checkpoints; es necesario descargar solo el subdirectorio deseado o usar copias parciales.
- El autor solo publica 52 descargas y 0 likes; el modelo es un ajuste experimental sin validacion externa publicada.
- La perdida sobre la respuesta del asistente no documenta la longitud media de los ejemplos ThinkSafe ni si el modelo reproduce etiquetas think en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/index0079/Llama-3-8B-Instruct-ThinkSafe-SFT-20261224
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Licencia y Acceptable Use Policy: https://huggingface.co/index0079/Llama-3-8B-Instruct-ThinkSafe-SFT-20261224/blob/main/LICENSE
- Aviso de atribucion: https://huggingface.co/index0079/Llama-3-8B-Instruct-ThinkSafe-SFT-20261224/blob/main/Notice
