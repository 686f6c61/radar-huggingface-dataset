# CevaIP/Qwen3-0.6B-FP8-g32

## Resumen

Qwen3-0.6B-FP8-g32 es una version cuantizada del modelo Qwen/Qwen3-0.6B publicada por CevaIP, el brazo de propiedad intelectual de CEVA. Se trata de un checkpoint de 751.632.440 parametros de pesos completos (aproximadamente 0,75 mil millones) cuantizado en FP8 (formato E4M3) con agrupacion de 32 elementos mediante el flujo LiteML de CEVA, concretamente con cuantizacion round-to-nearest (RTN) y escalas de activacion calibradas.

El modelo no es un lanzamiento generico para produccion en la nube, sino la entrada oficial del flujo NeuPro-M de CEVA: se exporta a un grafo QDQ ONNX por etapas y se compila con el compilador de grafos de CEVA para su despliegue en hardware NeuPro-M. Su relevancia radica en que demuestra una cuantizacion FP8 agrupada (g32) sobre un transformer pequeno con una perdida de perplejidad muy contenida: +1,3 % sobre wikitext-2 respecto al modelo base en bfloat16.

El modelo conserva la licencia Apache 2.0 del Qwen3-0.6B original y esta pensado para evaluacion en el ecosistema NeuPro-M. No incluye datos de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible, solo la evaluacion de perplejidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), cuantizado con LiteML |
| Parametros totales | 751.632.440 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha; la exportacion a ONNX usa context_len 1024 |
| Tipos de cuantizacion | FP8 (E4M3) simetrico en pesos y activaciones; pesos en grupos de 32 con escalas en bfloat16; activaciones dinamicas en grupos de 32; embeddings, norms y KV cache en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (checkpoint LiteML formato 2.0, 253 capas cuantizadas); exportable a QDQ ONNX |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen/Qwen3-0.6B, un transformer decoder-only de la familia Qwen3. La cuantizacion se realizo con CEVA GenAI Model Factory 0.19.1 y LiteML 30.10.0 usando round-to-nearest (RTN) y calibracion de escalas de activacion sobre el 10 % del split de entrenamiento de wikitext-2-raw-v1 en ventanas de 1024 tokens.

Detalles tecnicos de la cuantizacion: los pesos se almacenan en FP8 E4M3 simetrico con grupos de 32 y escalas en bfloat16; las activaciones se cuantizan en FP8 E4M3 simetrico dinamico por grupos de 32. Las operaciones de atencion tienen tratamiento especifico: en `matmul_qkt` los pesos no se cuantizan y las activaciones son FP8 dinamicas por cabeza y token, mas una escala estatica por tensor; en `matmul_pv` los pesos tampoco se cuantizan y las activaciones son FP8 dinamicas por grupos de 32, mas una escala estatica por tensor. Embeddings, normas y KV cache permanecen en bfloat16. El checkpoint contiene 253 capas cuantizadas en formato LiteML 2.0.

Una restriccion arquitectonica derivada de la cuantizacion es que la longitud de secuencia debe ser multiplo de 32, porque los pesos de atencion se cuantizan en grupos de 32 a lo largo de la secuencia. Esto impide usar `model.generate()` y el harness lm-evaluation-harness en PyTorch con longitudes arbitrarias.

## Capacidades

- Generacion de texto conversacional en el marco de la familia Qwen3.
- Razonamiento y matematicas basicas heredadas del modelo base Qwen3-0.6B, aunque no hay benchmarks publicados que lo verifiquen en esta version cuantizada.
- Generacion de codigo y soporte de tool calling / function calling, segun las capacidades del Qwen3-0.6B original (no verificadas especificamente en este checkpoint).
- Capacidades multilingues heredadas del modelo base; los idiomas concretos no estan disponibles en la informacion proporcionada.
- Modo de razonamiento con etiquetas think, segun la familia Qwen3 (no documentado explicitamente en esta ficha).
- Exportacion a QDQ ONNX por etapas para compilacion con el compilador de grafos de CEVA y despliegue en NeuPro-M.
- Inferencia en PyTorch mediante LiteML, con la restriccion de longitudes multiplo de 32.

## Casos de uso

- Evaluacion de cuantizacion FP8 en hardware NeuPro-M: el modelo es la entrada del flujo NeuPro-M, se exporta a QDQ ONNX con `genai-export` y se compila para medir fidelidad y rendimiento en el acelerador de CEVA.
- Prototipado de asistentes conversacionales ligeros en entornos embebidos: con 0,75 mil millones de parametros y pesos FP8, el checkpoint cabe en memoria reducida y permite validar dialogos multi-turno en ventanas de 1024 tokens.
- Validacion de pipelines de cuantizacion: sirve como caso de referencia para comprobar que una receta FP8-g32 con RTN mantiene la perplejidad dentro de margenes aceptables (+1,3 % en wikitext-2).
- Generacion de texto en aplicaciones de bajo consumo: el modelo puede integrarse en dispositivos con aceleradores CEVA para tareas de resumen, clasificacion o generacion corta con contexto de 1024 tokens.
- Banco de pruebas para tool calling en entornos compilados: permite verificar que las llamadas a funciones del Qwen3-0.6B sobreviven a la cuantizacion antes de desplegar en produccion.
- Comparacion de fidelidad entre bfloat16 y FP8: el checkpoint facilita medir la degradacion de perplejidad y decidir si la cuantizacion es aceptable para una tarea concreta.
- Exportacion a ONNX para integracion en pipelines de compilacion de grafos: util para equipos que necesitan un grafo QDQ por etapas con contexto de 1024 tokens como entrada del compilador.

## Benchmarks y rendimiento

| Benchmark | Metrica | Qwen/Qwen3-0.6B | CevaIP/Qwen3-0.6B-FP8-g32 | Recuperacion |
|---|---|---|---|---|
| wikitext-2 | perplejidad (menor es mejor) | 23,886 | 24,186 | +1,3 % |

La perplejidad se calcula sobre el split de test completo de wikitext-2-raw-v1 en ventanas no solapadas de 1024 tokens. La ultima columna es el cambio relativo. No se ha registrado ninguna ejecucion de benchmarks de tareas para esta version.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 1,0 GB; con pesos FP8 y escalas en bfloat16, la huella en memoria es del orden de 1 GB o algo inferior, mas la KV cache en bfloat16.
- GPU recomendadas: no disponible. El modelo esta orientado a evaluacion en NeuPro-M de CEVA; no se especifican GPU concretas.
- Cabe en GPU consumer: si, por tamano (0,75 mil millones de parametros en FP8), aunque la carga requiere LiteML 30.10.0 o superior y la integracion de HuggingFace importada antes de `from_pretrained`.
- Opciones de despliegue: LiteML con transformers en PyTorch (con longitudes multiplo de 32); exportacion a QDQ ONNX por etapas con `genai-export` para el compilador de grafos de CEVA; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en esta ficha.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CevaIP/Qwen3-0.6B-FP8-g32 | 751.632.440 | no disponible (exportacion a 1024) | perplejidad wikitext-2: 24,186 | apache-2.0 | Hugging Face, requiere LiteML |
| Qwen/Qwen3-0.6B | no disponible en la informacion | no disponible | perplejidad wikitext-2: 23,886 | apache-2.0 | Hugging Face |
| Otros modelos de ~0,6B cuantizados en FP8 | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es contra el modelo base Qwen/Qwen3-0.6B, con una degradacion de perplejidad del +1,3 %. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La longitud de secuencia debe ser multiplo de 32; `model.generate()` y lm-evaluation-harness no funcionan en PyTorch con este checkpoint.
- Requiere LiteML 30.10.0 o superior y la importacion de `liteml.ailabs_liteml.hf` antes de `from_pretrained`; sin ello la carga falla.
- No hay benchmarks de tareas (MMLU, HumanEval, GSM8K) publicados para esta version; solo perplejidad en wikitext-2.
- Los idiomas soportados no estan disponibles en la informacion proporcionada.
- Riesgo de alucinacion y sesgos: no documentados en la ficha; son los heredados del Qwen3-0.6B base, no verificados aqui.
- Licencia Apache 2.0, con el texto incluido en el repositorio como `LICENSE`; permite uso comercial segun los terminos de esa licencia.
- El modelo se ofrece "as is" para evaluacion en CEVA NeuPro-M; el soporte se gestiona a traves de un representante de CEVA.
- Creado con CEVA GenAI Model Factory 0.19.1 y LiteML 30.10.0; otras versiones pueden producir numeros distintos.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un artefacto de evaluacion reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/CevaIP/Qwen3-0.6B-FP8-g32
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-0.6B/blob/main/LICENSE
