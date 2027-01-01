# deshihito/gemma-4-2.4B-Nutoy

## Resumen

`deshihito/gemma-4-2.4B-Nutoy` es un checkpoint de inferencia derivado de `google/gemma-4-26B-A4B-it`, un modelo de mezcla de expertos (MoE) de la familia Gemma 4 de Google. Lo publica el usuario `deshihito` en Hugging Face y su rasgo diferenciador es una representación comprimida de los pesos: mantiene 2,41 mil millones de parámetros residentes en bfloat16 junto con un formato propietario de cuantización sin pérdida denominado `gauge-sorted nibble12_atom32`, con 3,84 mil millones de parámetros activos por token.

El modelo conserva la estructura MoE del modelo base, pero reduce la huella del checkpoint almacenado mediante el formato Nutoy, que separa un único `model.safetensors` de ficheros auxiliares de solo lectura (`operators.pages` y `basis.safetensors`). Aunque el repositorio ocupa 39,2 GB en el Hub, la representación lógica declarada es de 2,41 mil millones de parámetros residentes, lo que redistribuye el coste de memoria hacia el cómputo de las páginas de operadores en tiempo de inferencia.

Su relevancia es limitada y experimental: se publicó el 1 de enero de 2027 con 0 descargas y 0 interacciones, y requiere el paquete `nutoy` (no estándar) para cargarse, por lo que no funciona con las herramientas habituales de despliegue sin integración específica. La licencia es Gemma y está sujeto a los Gemma Terms of Use y a la Prohibited Use Policy de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Gemma 4, `gemma4_text`), derivada de `google/gemma-4-26B-A4B-it` |
| Parametros totales | 2.414.264.380 residentes según metadatos del Hub (base de 26B con 4B activos) |
| Parametros activos | 3.84B (declarados en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat16` + `lossless gauge-sorted nibble12_atom32` (formato Nutoy propietario) |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use + Prohibited Use Policy) |
| Formato de pesos | safetensors (`model.safetensors`) + `basis.safetensors` + `operators.pages` de solo lectura |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Gemma 4 en configuración MoE (`gemma4`), heredada de `google/gemma-4-26B-A4B-it`, con 26B de parámetros totales en el modelo base y 4B activos por token. El checkpoint de `deshihito` reformula la representación de esos pesos en el formato Nutoy: 2,41 mil millones de parámetros residentes almacenados en bfloat16 combinados con una codificación de tono/paquete `gauge-sorted nibble12_atom32` que el autor describe como sin pérdida. La carga se delega a `load_nutoy_model` del paquete `nutoy`, con parámetros `epsilon`, `dtype` y `device_map`.

No hay información sobre el conjunto de datos de entrenamiento, el número de tokens utilizados, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO u otras. Tampoco se describe el procedimiento de transformación de la arquitectura original al formato Nutoy (calibración, ordenación de gauges, criterio de redondeo de nibble12). No se mencionan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional, con la etiqueta `conversational` y el sufijo `-it` del modelo base (instrucciones).
- Razonamiento y matemáticas, heredados de `google/gemma-4-26B-A4B-it` (no se detallan capacidades específicas en la model card del derivado).
- Generación de código vía el modelo base, sin verificación explícita en el checkpoint.
- Capacidad MoE con 3.84B de parámetros activos por token (según la model card).
- Carga mediante Transformers + el paquete `nutoy`; compatible con `endpoints_compatible` según los tags del Hub.
- Idiomas soportados: no disponible.
- Tool calling, function calling, agentes y modo pensamiento: no disponible.

## Casos de uso

- Inferencia experimental en investigación: servir el checkpoint mediante `nutoy` para estudiar el comportamiento del formato de cuantización sin pérdida `nibble12_atom32` frente a la representación original de Gemma 4. Es el único escenario directamente documentado por el autor.
- Evaluación comparada de checkpoints derivados: firma el modelo con el mismo tokenizador y prompt del base `google/gemma-4-26B-A4B-it` para medir degradación de calidad tras la compresión de parámetros residentes.
- Prototipado conversacional en local: con 2,41B de parámetros residentes en bfloat16 (unos 4,8 GB en peso plano) podría cargarse en una RTX 4090, aunque el tamaño real del repo (39,2 GB) complica el respaldo en memoria.
- Demostración de integración con Hugging Face Endpoints: el tag `endpoints_compatible` indica que el Hub reconoce la pipeline `text-generation`, útil para validar el flujo de despliegue gestionado.
- Generación de texto conversacional mediante el pipeline estándar de `transformers`, siempre que se instale la librería `nutoy` y se llame a `load_nutoy_model` en lugar de `AutoModelForCausalLM.from_pretrained`.
- Reproducibilidad de publicaciones: dado que el autor no publica benchmark ni configuración de calibración, el caso de uso realista es auditoría de formatos de cuantización en repositorios de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 2,41B de parámetros residentes en bfloat16 equivalen a unos 4,8 GB en pesos, pero el repositorio ocupa 39,2 GB en disco por los ficheros `operators.pages` y `basis.safetensors`, cuya carga en memoria y tiempo de cómputo no están documentados.
- GPU recomendadas: no disponible. Por tamaño de parámetros residentes, una RTX 4090 (24 GB) o A100/H100 serían candidatas para albergar los pesos en bf16, pero el formato Nutoy no documenta presupuesto de memoria completo.
- Cabida en GPU consumer: presumiblemente sí en RTX 4090 (24 GB) si el coste de `operators.pages` es bajo, aunque no está verificado.
- Opciones de despliegue: únicamente Transformers con la librería `nutoy` (`load_nutoy_model`, `set_nutoy_epsilon`, `dtype=torch.bfloat16`, `device_map="auto"`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un formato GGUF ni safetensors estándar completo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `deshihito/gemma-4-2.4B-Nutoy` | 2,41B residentes / 3,84B activos (base 26B-A4B) | no disponible | gemma | Hugging Face, 0 descargas, requiere `nutoy` |
| `google/gemma-4-26B-A4B-it` | 26B totales / 4B activos | no disponible | gemma | Modelo base oficial en Hugging Face |
| Otros derivados de Gemma 4 MoE | no disponible | no disponible | gemma | no disponible |

Solo se dispone de comparación con el modelo base oficial, del que este checkpoint hereda arquitectura, tokenizador y términos de licencia.

## Limitaciones y advertencias

- Licencia Gemma: el uso está sujeto a los Gemma Terms of Use y a la Prohibited Use Policy de Google; el uso comercial requiere cumplir esas condiciones.
- Dependencia de software no estándar: la carga exige el paquete `nutoy`, ausente de las distribuciones habituales; sin él el checkpoint no es utilizable con `AutoModelForCausalLM`.
- Sin documentación de benchmarks ni evaluación de calidad: no hay evidencia de que la compresión `nibble12_atom32` preserve el rendimiento del modelo base en tareas reales.
- Sesgos y alucinaciones: no documentados por el autor; deben asumirse los riesgos genéricos del modelo base Gemma 4 instruct.
- Idiomas y contexto: no disponibles; se desconoce el tamaño de ventana efectiva del checkpoint derivado.
- Repositorio de 39,2 GB para 2,41B de parámetros residentes: el ratio disco/parámetros (más de 16 veces) indica que la carga real y el pico de memoria pueden exceder el tamaño nominal de los pesos.
- Estado experimental: 0 descargas y 0 likes en el Hub, publicación del 1 de enero de 2027 y autor sin documentación adicional.
- No se describe el procedimiento de derivación ni la existencia de calibración, por lo que no puede verificarse la afirmación de cuantización "sin pérdida".

## Enlaces

- Hugging Face: https://huggingface.co/deshihito/gemma-4-2.4B-Nutoy
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Gemma Terms of Use y Prohibited Use Policy: referenciados en la model card del repositorio, sin URL explícita.
