# elrashid/sae-qwen2.5-1.5b-instruct-topk-l14

## Resumen

`elrashid/sae-qwen2.5-1.5b-instruct-topk-l14` es un autoencoder disperso (sparse autoencoder, SAE) de tipo TopK entrenado sobre la capa 14 del modelo `Qwen/Qwen2.5-1.5B-Instruct`. Lo publica el usuario `elrashid` en Hugging Face y su finalidad no es la generacion de texto, sino la interpretabilidad mecanistica: descomponer las activaciones internas del transformer base en caracteristicas dispersas y monosemanticas que puedan analizarse, auditarse y cuantificarse.

El artefacto se enmarca en la linea de trabajo de interpretabilidad y seguridad en IA (ai-safety), con tags que lo vinculan a mechanistic-interpretability y quantization. El dataset de entrenamiento declarado es `monology/pile-uncopyrighted`. El repositorio ocupa 0,3 GB y se distribuye en formato PyTorch, con acceso restringido mediante aceptacion de condiciones (research-use-access-agreement).

Su relevancia actual radica en que los SAE se han convertido en una herramienta estandar para extraer caracteristicas interpretables de modelos abiertos de tamano pequeno y medio, y este checkpoint concreto permite reproducir analisis de activaciones sobre Qwen2.5-1.5B-Instruct sin necesidad de reentrenar el SAE desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse autoencoder (TopK SAE) sobre activaciones de la capa 14 de Qwen2.5-1.5B-Instruct |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el SAE opera sobre activaciones por token, no sobre secuencias) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | research-use-access-agreement (acceso restringido, gated) |
| Formato de pesos | PyTorch (repo de 0,3 GB) |

## Arquitectura y entrenamiento

El modelo es un autoencoder disperso con activacion TopK, una variante en la que se fuerza que solo las K caracteristicas de mayor magnitud permanezcan activas en cada representacion latente. Este diseno sustituye a las funciones de perdida basadas en L1 de los SAE clasicos y produce codificaciones mas limpias y con menor ambiguedad en el numero de caracteristicas activas por token. El SAE se entrena para reconstruir las activaciones de la capa 14 del modelo base `Qwen/Qwen2.5-1.5B-Instruct`, de modo que el espacio latente del SAE actua como un diccionario de caracteristicas interpretables de esa capa.

El dataset declarado para el entrenamiento es `monology/pile-uncopyrighted`, una version filtrada del corpus The Pile sin material sujeto a derechos de autor. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, el presupuesto de computo, la tasa de dispersion objetivo, el valor de K, el tamano del diccionario latente ni si se aplicaron tecnicas adicionales como dead-feature resampling o normalizacion de activaciones. Tampoco se especifica si el entrenamiento se realizo con RLHF, DPO o supervision humana, algo por otra parte ajeno a este tipo de artefacto.

## Capacidades

- Extraccion de caracteristicas interpretables de las activaciones de la capa 14 de Qwen2.5-1.5B-Instruct.
- Analisis de activaciones por token con codificacion dispersa TopK.
- Soporte para estudios de interpretabilidad mecanistica: identificacion de caracteristicas, analisis de circuitos y atribucion de comportamiento.
- Base para tecnicas de steering o edicion de activaciones, si el formato del checkpoint lo permite (no confirmado en la informacion disponible).
- No es un modelo generativo: no produce texto, codigo, matematicas ni vision.
- No dispone de soporte de tool calling, function calling ni comportamiento de agente.
- No se declaran capacidades multilingues del artefacto; dependen del modelo base sobre el que se entrena.

## Casos de uso

- Auditoria de seguridad de modelos abiertos: analizar que caracteristicas se activan ante prompts sensibles en Qwen2.5-1.5B-Instruct para detectar representaciones asociadas a contenido danino o sesgado.
- Investigacion en interpretabilidad mecanistica: usar el diccionario de caracteristicas para estudiar como la capa 14 codifica conceptos concretos y comparar con SAE de otras capas o de otros modelos.
- Deteccion de caracteristicas de dominio: identificar neuronas o direcciones latentes asociadas a codigo, matematicas o entidades concretas, util para diagnostico de capacidades del modelo base.
- Steering y edicion de activaciones en experimentos de control: si el checkpoint expone los pesos del encoder y decoder, puede usarse para modificar activaciones en inferencia y medir el efecto en la salida del modelo.
- Formacion y docencia: material reproducible para ensenar tecnicas de SAE con un modelo base pequeno (1,5B) que cabe en GPU de consumo.
- Comparacion metodologica: servir de referencia TopK frente a SAE con perdida L1 u otras variantes, evaluando reconstruccion y monosemanticidad de caracteristicas.
- Analisis de sesgos: estudiar representaciones latentes asociadas a atributos demograficos en el corpus Pile y su presencia en el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de reconstruccion (MSE, varianza explicada), numero de caracteristicas vivas, tasa de dispersion efectiva ni evaluaciones de interpretabilidad.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 0,3 GB, por lo que la carga del SAE en si requiere menos de 1 GB en fp32; la inferencia completa necesita cargar tambien Qwen2.5-1.5B-Instruct en paralelo, lo que anade aproximadamente 3 GB en fp16 y alrededor de 1 GB en cuantizacion de 4 bits.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para el par modelo base + SAE en fp16. RTX 3060, RTX 4060 Ti, RTX 4090, A100 y H100 son opciones validas; el cuello de botella es el modelo base, no el SAE.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas en fp16, y en 4 GB o mas si el modelo base se cuantiza a 4 bits.
- Opciones de despliegue: al ser un checkpoint PyTorch de SAE, no aplica vLLM, llama.cpp ni Ollama para el SAE en si. El modelo base puede servirse con vLLM o TGI, y el SAE cargarse con PyTorch o TransformerLens/nnsight para extraer activaciones.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Capa / base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| elrashid/sae-qwen2.5-1.5b-instruct-topk-l14 | SAE TopK | Capa 14 de Qwen2.5-1.5B-Instruct | no disponible | no aplica | research-use-access-agreement | Gated en Hugging Face |
| SAE de Qwen2.5-1.5B (otras capas o autores) | SAE | Distintas capas del mismo base | no disponible | no aplica | variable | no disponible en la informacion |
| SAE publicos sobre Pythia / GPT-2 small | SAE | Capas de modelos mas pequenos | no disponible | no aplica | variable (MIT, Apache, research) | Publicos en Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa numerica rigurosa con alternativas concretas.

## Limitaciones y advertencias

- Licencia `research-use-access-agreement` con acceso restringido: no se permite uso comercial sin aceptar y cumplir las condiciones del acuerdo; el acceso requiere solicitud en Hugging Face.
- El SAE solo cubre la capa 14 del modelo base: no representa el comportamiento completo de Qwen2.5-1.5B-Instruct y sus caracteristicas no son extrapolables a otras capas sin entrenamiento adicional.
- Entrenado sobre `monology/pile-uncopyrighted`: los sesgos y la distribucion del corpus Pile condicionan las caracteristicas aprendidas.
- Riesgo de caracteristicas muertas o redundantes, habitual en SAE TopK; no se reporta el numero de caracteristicas vivas.
- No se documentan hiperparametros clave (K, tamano del diccionario, tasa de dispersion), lo que dificulta la reproducibilidad.
- Al no ser un modelo generativo, no puede usarse para tareas de texto, codigo o razonamiento; cualquier evaluacion de rendimiento debe hacerse sobre el modelo base.
- Acceso gated: la descarga automatizada requiere token de Hugging Face y aceptacion previa de condiciones, lo que complica pipelines de CI/CD.
- No hay informacion sobre idiomas, cuantizacion ni formatos alternativos (GGUF, safetensors); el repo se distribuye como PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/elrashid/sae-qwen2.5-1.5b-instruct-topk-l14
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/monology/pile-uncopyrighted
- DOI: 10.57967/hf/9449
