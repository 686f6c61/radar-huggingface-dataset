# hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-4bit

## Resumen

Qwen4-35B-A3B-Uncensored-Aggressive-MLX-4bit es una cuantizacion en 4 bits en formato MLX del modelo Qwen4-35B-A3B, un modelo de arquitectura MoE de aproximadamente 35.000 millones de parametros totales con unos 3.000 millones activos segun el identificador. La publica el usuario hletrd en Hugging Face como derivado del checkpoint oficial Qwen/Qwen4-35B-A3B, y su rasgo distintivo es la eliminacion de las capas de rechazo (uncensored / abliterated) junto con un ajuste de estilo "agresivo" en las respuestas.

El modelo esta empaquetado especificamente para la libreria MLX de Apple, lo que lo orienta a la ejecucion local en Macs con Apple Silicon (M1/M2/M3/M4) mediante memoria unificada, no a GPUs NVIDIA. Al estar cuantizado a 4 bits, reduce el peso del repositorio a 35,3 GB frente al tamano del checkpoint original en precision completa. Su interes actual para desarrolladores e investigadores radica en disponer de un modelo de razonamiento y generacion de texto de gama media-alta sin filtros de contenido, ejecutable en hardware de consumo de Apple, aunque con advertencias serias sobre sesgos, alineacion y licencia del modelo derivado.

La ficha se ha redactado con la informacion disponible en Hugging Face; el modelo base Qwen4-35B-A3B no aporta aqui datos detallados de entrenamiento, benchmarks ni contexto, que se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (mixture of experts, segun el tag del repositorio) |
| Parametros totales | aproximadamente 35.000 millones (segun el identificador Qwen4-35B-A3B) |
| Parametros activos | aproximadamente 3.000 millones (segun el identificador A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (formato MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX) |

Nota: Hugging Face indica que el recuento de parametros no esta verificado y que no debe inferirse el tamano de los pesos ni la VRAM a partir del mismo.

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE (tag qwen4_moe) con unos 35.000 millones de parametros totales y unos 3.000 millones activos por token, lo que permite un costo de inferencia cercano al de un modelo de 3B manteniendo la capacidad de uno de 35B. El checkpoint original es Qwen/Qwen4-35B-A3B; este repositorio es una conversion realizada con MLX y cuantizada a 4 bits, con una variante "uncensored" y de estilo "agresivo".

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF, DPO u otras etapas de alineacion del modelo base. El proceso de "abliteration" o "uncensoring" consiste habitualmente en identificar y modificar la direccion de las activaciones asociadas a los rechazos en los pesos; en este caso no se detalla la tecnica exacta, la magnitud del ajuste ni si se ha aplicado sobre el modelo base o tras la cuantizacion. El modelo base no aporta detalles sobre innovaciones tecnicas adicionales (decodificacion especulativa, attention lineal, etc.).

## Capacidades

- Generacion de texto en espanol e ingles: tarea principal declarada por el pipeline text-generation.
- Razonamiento y conversacion multi-turno: el tag conversational indica soporte de dialogo.
- Razonamiento con mezcla de expertos: la arquitectura A3B permite activar solo ~3B parametros por token, lo que favorece la eficiencia de inferencia.
- Sin filtros de contenido: el ajuste uncensored elimina los rechazos habituales del modelo base.
- Estilo de respuesta "agresivo": segun el identificador, el modelo tiende a respuestas directas, secas o cortantes.
- Capacidad de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteracion comparando sus respuestas con el modelo base Qwen4-35B-A3B, y medir la degradacion de calidad y el aumento de contenido sensible.
- Generacion creativa sin censura: guiones, ficcion, dialogos o contenido editorial donde los filtros del modelo base resultan excesivos. El estilo "agresivo" encaja en personajes directos o fragiles.
- Desarrollo de red teaming y evaluacion de riesgos: generar prompts y respuestas para tests de seguridad de aplicaciones y pipelines propios.
- Prototipado local en Mac con Apple Silicon: al estar en formato MLX y 4 bits, permite ejecutar un MoE de 35B en una Mac con memoria unificada de 36-64 GB sin GPU dedicada.
- Generacion de codigo en local: como modelo general de 35B-A3B, puede usarse para completar y explicar codigo en entornos de desarrollo personales; conviene validar la calidad, no disponible en este repositorio.
- Asistentes internos con control total de datos: al ejecutarse localmente via MLX, los datos no salen de la maquina, adecuado para entornos con requisitos de privacidad estrictos.
- Fine-tuning y experimentacion sobre MoE cuantizado: la licencia Apache 2.0 permite derivar y publicar versiones propias, aunque la cuantizacion 4-bit limita el ajuste fino posterior.
- Analisis de sesgos y toxicidad en modelos derivados: comparar tasas de respuestas toxicas frente al modelo base para justificar politicas de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de MMLU, HumanEval, GSM8K, MMPLU, MT-Bench ni comparativas con el modelo base Qwen/Qwen4-35B-A3B.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: el repositorio ocupa 35,3 GB en disco en 4-bit; para inferencia hace falta ese espacio mas la memoria de trabajo del contexto (aprox. 40-45 GB en total en una estimacion orientativa).
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 con 36-64 GB de memoria unificada). Al ser formato MLX, no funciona en CUDA (NVIDIA) sin conversion previa.
- Cabe en consumer GPU: si, en Apple Silicon de gama alta; no en GPUs NVIDIA de consumo de 24 GB sin cuantizacion adicional o conversion a GGUF.
- Opciones de despliegue: MLX (mlx-lm, mlx_lm.server), integracion con LM Studio / mlx-engine; no se ha validado para vLLM, llama.cpp, Ollama o TGI porque el formato es MLX safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Acceso |
|---|---|---|---|---|---|
| hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-4bit | ~35B MoE (~3B activos) | no disponible | Apache 2.0 | MLX safetensors 4-bit | Restringido (gated) |
| Qwen/Qwen4-35B-A3B (modelo base) | ~35B MoE (~3B activos) | no disponible | no disponible | no disponible | Abierto (segun disponible) |
| Otros MoE 30-40B de la familia Qwen | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables cuantizados en MLX con el mismo ajuste uncensored.

## Limitaciones y advertencias

- El ajuste uncensored puede facilitar contenido dañino, ilegal o desinformativo; no debe desplegarse en produccion sin filtros adicionales.
- La abliteracion suele degradar la calidad del modelo base y su adherencia a instrucciones; el grado de degradacion no esta medido.
- Riesgo de alucinacion presente como en cualquier LLM; no hay benchmark de fiabilidad.
- El tag "agresivo" implica un estilo de respuesta no adecuado para atencion al cliente o aplicaciones sensibles.
- La licencia Apache 2.0 del repositorio se hereda del modelo base; conviene verificar la licencia del checkpoint original Qwen/Qwen4-35B-A3B antes de uso comercial.
- El acceso esta restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar.
- Idiomas y contexto no disponibles; no se puede garantizar soporte de espanol de calidad sin evaluarlo.
- La cuantizacion 4-bit en MLX limita la precision numerica y puede empeorar el razonamiento sobre cuantizaciones de mayor precision.
- Solo funciona en Apple Silicon con MLX; no hay binarios CUDA/ROCm en este repositorio.
- Hugging Face advierte que el recuento de parametros no esta verificado; no fiarse de las cifras 35B/A3B como oficiales.
- El modelo reporta solo 982 descargas y 0 likes, senal de un derivado poco validado por la comunidad.

## Enlaces

- Recursos de Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio MLX: no disponible (no se han encontrado enlaces adicionales en la busqueda web)
- Paper, blog o demo: no disponible
