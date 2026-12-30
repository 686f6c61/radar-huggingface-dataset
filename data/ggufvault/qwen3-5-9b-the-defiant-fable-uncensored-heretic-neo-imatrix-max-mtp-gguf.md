# ggufvault/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF

## Resumen

Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF es la cuantizacion GGUF del modelo DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP, un derivado multimodal de Qwen3.5-9B con ajuste fino orientado a eliminar rechazos y sesgos de seguridad (fine tune de tipo heretic/abliterated, afinado en varias etapas). Lo publica el usuario ggufvault, que distribuye los pesos en formato llama.cpp con cuantizacion estatica K-quant y matriz de calibracion mixta (bartowski_v6: chat, tool calling, codigo y cadena de pensamiento).

El modelo resuelve un caso concreto: disponer de un modelo de 9.000 millones de parametros con vision, plantilla de chat lista para razonamiento y tool calling, ejecutable en local mediante Ollama, llama.cpp, LM Studio o Jan. Es relevante ahora porque combina capacidades multimodales (incluye mmproj) y formato GGUF en un unico repositorio de 18,5 GB, lo que simplifica su despliegue en equipos de consumo sin infraestructura de servidor.

Su licencia es Apache 2.0 y cubre ingles y chino. Es importante senalar que el modelo es personalizado y que el autor declara haber reducido los rechazos a 6 de 100 frente a 100 de 100 del Qwen3.5-9B original, lo que lo aleja del modelo oficial y conlleva implicaciones de seguridad relevantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal) |
| Parametros totales | 9,65B (segun la model card) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF estatico K-quant; versiones i1 (IQ4_NL, IQ4_XS, IQ3_M, etc.) en repositorio separado |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con fichero mmproj para la parte de vision) |

Otros datos: plantilla de chat ChatML (etiquetas think listas para razonamiento, 7.756 caracteres y compatible con `--jinja`), tokens de parada `<|im_end|>` y `<|im_start|>`, calibracion con corpus `bartowski_v6` combinando `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`.

## Arquitectura y entrenamiento

El repositorio es una cuantizacion GGUF, no un entrenamiento nuevo. El modelo base es un derivado de Qwen3.5-9B creado por DavidAU, con ajuste fino multi-etapa en la linea "The-Defiant-Fable-Uncensored-Heretic" y posterior calibracion IMATRIX MAX-MTP. La arquitectura es `Qwen3_5ForConditionalGeneration`: un transformer multimodal capaz de procesar texto e imagen, con proyeccion de vision separada (mmproj) y soporte de plantilla para contenido mixto imagen/video segun la plantilla Jinja incluida.

La cuantizacion se realizo con llama.cpp en esquema estatico (K-quants) empleando una matriz IMATRIX calibrada sobre un corpus estratificado de cuatro dominios: conversacion multiturno, function/tool calling, razonamiento matematico con cadena de pensamiento y codigo. La model card no detalla el numero de tokens de entrenamiento del modelo base ni la composicion detallada del dataset de ajuste fino. Si indica que el ajuste reduce los rechazos (6 de 100 frente a 100 de 100 del Qwen3.5-9B original) con una divergencia KL de 0,0793, lo que cuantifica la deriva respecto al modelo oficial.

## Capacidades

- Generacion de texto en ingles y chino, con capacidad de razonamiento mediante el modo thinking (etiquetas think en la plantilla).
- Procesamiento multimodal de imagen y texto (pipeline `image-text-to-text`), con soporte para imagenes y video a partir de la plantilla Jinja.
- Function calling y tool calling con formato `<tool_call>` y seccion `<tools>`.
- Conversaciones multiturno con plantilla ChatML.
- Generacion de codigo y resolucion de problemas matematicos (el corpus de calibracion incluye Python y GSM8K, aunque no garantiza calidad especifica).
- Comportamiento sin rechazos (abliterated), orientado a respuestas directas en temas filtrados por los modelos alineados.
- Compatible con el ecosistema llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Asistente local de texto con IA en escritorio: instalacion via Ollama o LM Studio con los ficheros GGUF, util porque el modelo de 9,65B cabe en equipos de consumo y ofrece una plantilla ChatML estandar.
- Aplicaciones de vision por computador con descripcion en lenguaje natural: analisis de imagenes con un fichero mmproj adicional, permitiendo integrar VQA o descripcion de capturas en un flujo local sin API externa.
- Prototipado de agentes con tool calling: el formato `<tool_call>` y el soporte Jinja permiten conectar el modelo con funciones externas (APIs, calculadoras, bases de datos) en pruebas de concepto.
- Generacion de codigo asistida offline: el modelo puede completar y explicar fragmentos de codigo en un IDE local con contexto de chat, adecuado cuando no se permite enviar codigo a servicios cloud.
- Investigacion sobre seguridad y alineacion: al ser un modelo abliterated con metricas de rechazo documentadas (6/100), resulta util como referencia para estudiar el impacto de los fine tunes sin filtro.
- Chatbot de dominio creativo o narrativo sin restricciones de contenido: el ajuste heretic permite generar ficcion, guiones o dialogos sin los bloqueos habituales.
- Razonamiento matematico asistido: el corpus de calibracion incluye GSM8K y la plantilla activa modo thinking, por lo que es util para ejercicios de matematicas con trazabilidad del razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta dos metricas de la cuantizacion/ajuste:

| Metrica | Este modelo | Qwen/Qwen3.5-9B |
|---|---|---|
| Divergencia KL | 0,0793 | 0 (por definicion) |
| Rechazos | 6/100 | 100/100 |

El resto de cifras aparecen solo en imagenes sin valores numericos extraidos.

## Requisitos de hardware

- El tamano del repositorio es de 18,5 GB, lo que corresponde a la suma de varias versiones GGUF del modelo y no al peso de una unica cuantizacion.
- Para inferencia con cuantizacion Q4, un modelo de 9,65B suele necesitar aproximadamente 5-6 GB de VRAM, aunque el dato exacto no esta publicado para este repositorio.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, modelos de 9B en Q4 son ejecutables en tarjetas consumer con 8 GB o mas de VRAM (por ejemplo RTX 4060/4070/4090), pero no hay confirmacion del autor.
- Opciones de despliegue: llama.cpp (runtime base), Ollama, LM Studio, Jan y Open WebUI, segun la model card.
- Latencia y throughput: no disponible.
- La parte de vision requiere cargar adicionalmente el fichero mmproj, con consumo extra de VRAM no detallado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (GGUF de DavidAU Qwen3.5-9B Heretic) | 9,65B | no disponible | apache-2.0 | GGUF + mmproj | Multimodal, sin rechazos |
| Qwen/Qwen3.5-9B | 9B | no disponible | apache-2.0 (del original Qwen) | safetensors / GGUF oficiales | Modelo oficial alineado, 100/100 rechazos segun la tabla |
| DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP | 9,65B | no disponible | apache-2.0 | safetensors | Modelo base pre-cuantizado del que deriva este GGUF |
| ggufvault/...-i1-GGUF | 9,65B | no disponible | apache-2.0 | GGUF i1 (IQ4_NL, IQ4_XS, IQ3_M) | Version alternativa con cuantizaciones iQuant ponderadas |

No se dispone de comparaciones de rendimiento numerico con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles de forma explicita, pero al ser un modelo abliterated se espera que reproduzca contenido sesgado o dañino filtrado en el modelo original.
- Riesgo de alucinacion: no se documenta; los modelos ajustados con reduccion de rechazos pueden mostrar una mayor tendencia a generar informacion incorrecta con apariencia de seguridad.
- El ajuste heretic/abliterated elimina las salvaguardas del Qwen3.5-9B oficial: no es apropiado para uso en produccion orientada a usuarios finales sin filtrado adicional.
- El modelo solo cubre ingles y chino; no hay soporte declarado para castellano.
- La longitud de contexto no esta publicada, lo que impide garantizar conversaciones largas.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad del contenido generado recae en el desplegador.
- La model card no incluye detalles sobre datasets de entrenamiento ni numero de tokens, lo que dificulta auditar el modelo.
- La cuantizacion GGUF introduce una divergencia KL de 0,0793 respecto al modelo base; el impacto en calidad no esta cuantificado con benchmarks.
- No se han publicado resultados de MMLU, HumanEval o GSM8K para esta cuantizacion concreta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP
- Version i1 (cuantizaciones iQuant): https://huggingface.co/ggufvault/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-i1-GGUF
- Modelo original Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Imagen de benchmarks: https://huggingface.co/DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP/resolve/main/defiant-fable-9b.png
- Imagen de benchmarks (Qwen oficial): https://qianwen-res.oss-accelerate-overseas.aliyuncs.com/Qwen3.5/Figures/qwen3.5_small_size_score.png
