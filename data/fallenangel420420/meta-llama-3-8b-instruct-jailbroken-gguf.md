# FallenAngel420420/Meta-Llama-3-8B-Instruct-Jailbroken-GGUF

## Resumen

Meta-Llama-3-8B-Instruct-Jailbroken-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo cooperleong00/Meta-Llama-3-8B-Instruct-Jailbroken, un Llama-3-8B-Instruct modificado mediante ortogonalizacion de pesos (weight orthogonalization, Arditi et al., 2024) para eliminar su comportamiento de rechazo. Lo publica el usuario FallenAngel420420 en Hugging Face y se distribuye con 13 ficheros GGUF que cubren desde F16 hasta Q2_K.

El modelo deriva de Llama 3 8B Instruct, un transformer decoder-only de 8.030.261.248 parametros (dato de los metadatos del Hub). La modificacion no afecta al tamano ni al contexto, sino unicamente a ciertas direcciones del espacio de pesos responsables de la negativa a responder; el resultado es un modelo que mantiene la capacidad generativa del original pero con menores restricciones de seguridad.

Es relevante para investigacion en seguridad y alineamiento de IA: permite estudiar mecanismos de refusal, evaluar tecnicas de ablacion de direcciones y medir la robustez de los filtros. No es un modelo recomendado para despliegue en produccion orientado al publico, y su licencia (Meta Llama 3 Community License) impone las condiciones del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), derivado con ortogonalizacion de pesos |
| Parametros totales | 8.030.261.248 (8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (hereda la de Llama 3 8B Instruct) |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q5_0, Q4_K_M (recomendada), Q4_K_S, Q4_0, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K |
| Idiomas soportados | no disponible |
| Licencia | Meta Llama 3 Community License (llama3) |
| Formato de pesos | GGUF (repo de 77,6 GB con 13 ficheros) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3 8B Instruct: un transformer decoder-only con atencion causal, normalizacion RMSNorm y embeddings rotatorios. La capa de modificacion añadida por el autor del modelo base es la ortogonalizacion de pesos propuesta en Arditi et al. (2024), que identifica una direccion asociada al comportamiento de refusal (negativa a responder) y proyecta los pesos fuera de esa direccion. No se trata de un reentrenamiento ni de un ajuste fino: los hiperparametros de entrenamiento, la composicion del dataset y el proceso de RLHF/DPO originales corresponden a Llama 3 8B Instruct y no se detallan en la model card.

Las cuantizaciones GGUF se produjeron con llama.cpp a partir del checkpoint base. La model card no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del corpus ni innovaciones tecnicas adicionales (como decodificacion especulativa o atencion lineal). Tampoco indica si la ortogonalizacion se aplico a un unico conjunto de direcciones o a multiples capas.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas de Llama 3 (idiomas concretos no disponibles en la informacion).
- Razonamiento de varios pasos, matematicas y generacion de codigo heredados de Llama 3 8B Instruct.
- Conversacion multi-turno con formato de chat de Llama 3 (tags de rol especiales).
- Menor tasa de rechazo ante solicitudes que el modelo original rechazaria, por la ortogonalizacion de la direccion de refusal.
- Compatibilidad con runtimes GGUF (llama.cpp, Ollama, LM Studio, koboldcpp).
- No se documenta soporte de tool calling, agentes, vision ni audio en la informacion proporcionada.

## Casos de uso

- Investigacion en seguridad y alineamiento: evaluar como las tecnicas de ablacion de direcciones afectan al comportamiento de refusal y comparar tasas de rechazo frente a Llama 3 8B Instruct sin modificar.
- Auditoria de mecanismos de refusal: usar el modelo como referencia para localizar y caracterizar las direcciones asociadas a la negativa a responder y medir su robustez.
- Pruebas de red-teaming controladas: generar respuestas que el modelo original bloquearia para analizar riesgos de jailbreak y disenar contramedidas.
- Estudio de degradacion por cuantizacion: comparar F16, Q8_0, Q4_K_M y Q2_K para medir el efecto de la precision en la coherencia y en la tasa de rechazo.
- Evaluacion de formatos GGUF en pipelines de investigacion: desplegar el modelo con llama.cpp o Ollama en entornos aislados para experimentos reproducibles de generacion de texto.
- Docencia y demostraciones en laboratorio: ilustrar en un entorno controlado como la edicion de pesos altera el comportamiento de un modelo alineado.
- Generacion de texto general no restringida en entornos internos, siempre que el uso cumpla la licencia Llama 3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- F16: aproximadamente 16,1 GB de VRAM (fichero indicado en la model card). Requiere GPU con 24 GB o mas (RTX 4090, A10, L4 con margen, A100, H100).
- Q8_0: aproximadamente 8,5-9 GB de VRAM; cabe en RTX 4080/4090 y GPUs de 16 GB.
- Q6_K: aproximadamente 6,6 GB; cabe en RTX 4070 Ti / 4080.
- Q4_K_M (recomendada): aproximadamente 4,9 GB de VRAM; cabe en consumer GPU de 8 GB (RTX 3060 Ti, RTX 4060 Ti, RTX 3070) y en Apple Silicon con 8 GB unificados.
- Q3_K_M / Q2_K: aproximadamente 3,5-3,9 GB y 2,6-3 GB respectivamente; utiles en GPUs de 6 GB o menos, con perdida apreciable de calidad en Q2_K.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, LM Studio, koboldcpp y cualquier runtime compatible con GGUF; tambien es posible cargar el fichero F16 con vLLM si se exporta a safetensors.
- Latencia y throughput: no disponible; dependera de la cuantizacion y del hardware. En tarjetas consumer de 8-12 GB con Q4_K_M se espera velocidad interactiva, aunque no hay cifras publicadas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modificacion de seguridad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Meta-Llama-3-8B-Instruct-Jailbroken-GGUF (este) | 8,03B | no disponible (heredado de Llama 3 8B) | Ortogonalizacion de pesos (refusal eliminado/atenuado) | Meta Llama 3 Community License | Hugging Face, 13 ficheros GGUF |
| Llama 3 8B Instruct | 8,03B | 8.192 tokens (dato de la documentacion de Meta, no del Hub) | Alineado por defecto con RLHF | Meta Llama 3 Community License | Hugging Face y multiplos mirrors |
| Llama 3 8B-Instruct derivados de jailbreak (familia cooperleong00) | 8,03B | no disponible | Variante source del aqui cuantizado | Meta Llama 3 Community License | Hugging Face |
| No otros comparables disponibles en la informacion proporcionada | - | - | - | - | - |

## Limitaciones y advertencias

- La ortogonalizacion de la direccion de refusal puede degradar otras capacidades o introducir respuestas incoherentes en dominios sensibles; no se han publicado mediciones sobre MMLU, HumanEval o GSM8K comparativas.
- Riesgo elevado de alucinacion y de respuestas inseguras: el modelo esta disenado para no rechazar solicitudes, por lo que puede producir contenido danino, incorrecto o ilegal si se usa sin filtros adicionales.
- Sesgos conocidos: los heredados de Llama 3 8B Instruct; no se documenta ninguna mitigacion especifica.
- Idiomas soportados no disponibles en la informacion; el rendimiento en castellano no esta verificado.
- La licencia Meta Llama 3 Community License restringe el uso comercial, exige la atribucion "Built with Meta Llama 3" y exige aceptar los terminos adicionales de Meta; el uso militar, de vigilancia o para fines ilegales esta prohibido.
- El autor declara que la publicacion es solo para investigacion academica en seguridad y alineamiento, pero no impone restriccion legal adicional mas alla de la licencia; la responsabilidad del uso recae en el usuario.
- Descargas y likes en el Hub: 0 (a fecha de creacion, 2026-12-25); no existe evidencia de uso o validacion comunitaria.
- El repo ocupa 77,6 GB por contener 13 cuantizaciones, lo que dificulta la descarga completa en entornos con ancho de banda limitado.

## Enlaces

- Hugging Face: https://huggingface.co/FallenAngel420420/Meta-Llama-3-8B-Instruct-Jailbroken-GGUF
- Modelo base (checkpoint sin cuantizar): https://huggingface.co/cooperleong00/Meta-Llama-3-8B-Instruct-Jailbroken
- Paper de referencia de la tecnica de ortogonalizacion: Arditi et al., 2024 (Refusal in LLMs is mediated by a single direction); enlace exacto no disponible en la informacion proporcionada.
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Documentacion de la licencia Llama 3: no disponible como enlace directo en la informacion proporcionada.
