# HLDKNotFound/SMART-Med-Qwen3-VL-4B-MedVR-Curriculum

## Resumen

SMART-Med-Qwen3-VL-4B-MedVR-Curriculum es un adaptador LoRA publicado por el usuario HLDKNotFound sobre el modelo base Qwen/Qwen3-VL-4B-Instruct. Se distribuye como un repositorio PEFT de aproximadamente 0,3 GB, lo que corresponde al peso de los adaptadores y no al modelo completo. El nombre sugiere un ajuste orientado a dominio medico (prefijo "Med") y a un regimen de entrenamiento por curriculo, aunque la model card no documenta ni el proceso ni los datos empleados.

El modelo hereda del base la arquitectura multimodal de Qwen3-VL (comprension de texto e imagen) con 4B parametros, pero al tratarse de un adaptador LoRA su comportamiento final depende de la combinacion con el checkpoint original. La relevancia practica es limitada por ahora: el repositorio acumula 12 descargas y 0 likes, la model card es la plantilla por defecto sin rellenar y no se declara licencia ni idiomas soportados.

Esta ficha se construye a partir de los metadatos del repositorio y de las caracteristicas conocidas del modelo base. Cualquier dato especifico del ajuste (datos de entrenamiento, hiperparametros, evaluacion, licencia) se marca como no disponible porque el autor no lo ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Qwen3-VL-4B-Instruct |
| Parametros totales | 4B en el modelo base; tamano del adaptador no disponible (repo de 0,3 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en el adaptador; la del base Qwen3-VL-4B-Instruct no se detalla en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |
| Libreria | peft 0.22.0, transformers |
| Modelo base | Qwen/Qwen3-VL-4B-Instruct |
| Pipeline | text-generation |
| Tamano del repositorio | 0,3 GB |
| Fecha de creacion | 2026-12-08 |
| Ultima actualizacion | 2026-12-10 |

## Arquitectura y entrenamiento

El artefacto publicado es un conjunto de adaptadores LoRA, no un modelo completo. La arquitectura efectiva es la del Qwen3-VL-4B-Instruct: un transformer multimodal con codificador visual y modulo de lenguaje de 4B parametros. El adaptador modifica un subconjunto de matrices del base mediante descomposicion de bajo rango, de modo que para inferir hay que cargar primero el modelo base y despues aplicar los pesos PEFT.

No hay informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de las muestras, el uso de RLHF/DPO ni los hiperparametros del ajuste. El nombre "MedVR-Curriculum" apunta a un entrenamiento por curriculo en el ambito medico con posible componente de razonamiento visual (VR podria referirse a visual reasoning), pero es una inferencia a partir del identificador y no un dato confirmado por el autor. La model card mantiene todos los campos en "[More Information Needed]", incluidos los de datos, procedimiento e impacto ambiental.

## Capacidades

- Generacion de texto condicionada por el ajuste LoRA sobre el base Qwen3-VL-4B-Instruct.
- Procesamiento multimodal heredado del base (texto e imagen), sujeto a que el adaptador no haya degradado esas capacidades.
- Razonamiento y respuesta a instrucciones, segun el comportamiento del checkpoint base.
- Posible especializacion en dominio medico derivada del nombre del adaptador, sin evidencia publicada que lo confirme.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio especificos del adaptador: no disponible.

## Casos de uso

- Prototipado de asistentes clinicos de triaje: el adaptador puede combinarse con el base para experimentar con respuestas a consultas medicas estructuradas, siempre con supervision humana y validacion contra guias clinicas.
- Extraccion de informacion de informes medicos: uso del componente de lenguaje para convertir texto clinico no estructurado en campos tabulares, con revision manual obligatoria por el riesgo de alucinacion.
- Investigacion sobre ajuste por curriculo: el repositorio sirve como punto de partida para reproducir o comparar estrategias de entrenamiento incremental en dominio sanitario.
- Educacion medica asistida: generacion de explicaciones y resumenes de conceptos a partir de material de estudio, con advertencia explicita de que no sustituye criterio profesional.
- Analisis de imagenes medicas en fase de prueba: si el adaptador preserva el codificador visual del base, puede emplearse para tareas exploratorias de descripcion de imagenes, nunca como herramienta diagnostica.
- Evaluacion comparativa de adaptadores LoRA: util para medir el impacto de un ajuste de dominio frente al base en tareas de comprension lectora biomedica.
- Integracion en pipelines de investigacion con transformers y PEFT: carga del adaptador sobre el base para experimentos controlados en entornos de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye seccion de evaluacion completada ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; el base de 4B en precision bf16 requiere aproximadamente 8-10 GB solo para pesos, mas memoria para el codificador visual y el contexto.
- GPU recomendadas: no disponible. Por tamano del base, una GPU con 16-24 GB (RTX 4090, A10, L4) seria suficiente en bf16; A100/H100 solo necesarias para lotes grandes o contexto muy largo.
- Cabe en GPU de consumo: probablemente si, en tarjetas de 12-16 GB con cuantizacion del base, aunque el adaptador no documenta recetas de cuantizacion.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; vLLM, llama.cpp, Ollama y TGI no estan documentados para este adaptador y su compatibilidad con LoRA multimodal no esta confirmada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SMART-Med-Qwen3-VL-4B-MedVR-Curriculum | 4B (base) + LoRA | no disponible | no disponible | 12 descargas, 0 likes | Adaptador de dominio sin documentacion |
| Qwen/Qwen3-VL-4B-Instruct | 4B | no disponible | no disponible en esta ficha | Modelo base publico | Referencia directa del adaptador |
| Otros adaptadores medicos sobre Qwen | variable | variable | variable | variable | No se dispone de datos comparables en la informacion proporcionada |

La comparativa con alternativas de la misma categoria no puede completarse con rigor porque no hay resultados de evaluacion publicados para este adaptador ni datos de rendimiento del base en la informacion disponible.

## Limitaciones y advertencias

- Model card sin completar: todos los campos de uso, sesgos, datos y evaluacion estan marcados como "[More Information Needed]".
- Licencia no declarada: no se puede confirmar si el uso comercial esta permitido; hay que verificar la licencia del modelo base Qwen3-VL-4B-Instruct antes de cualquier despliegue.
- Riesgo de alucinacion elevado en dominio medico: no hay evaluacion que cuantifique la fiabilidad de las respuestas.
- El adaptador no es un modelo autonomo: requiere cargar el base, lo que anade complejidad de despliegue y dependencia de versiones de PEFT y transformers.
- Sin datos de sesgo ni de cobertura idiomatica; el comportamiento en castellano no esta verificado.
- El nombre sugiere uso medico, pero no hay validacion clinica ni avales regulatorios; no debe usarse para diagnostico ni decision terapeutica.
- Repositorio con muy poca traccion (12 descargas, 0 likes) y sin mantenimiento documentado; el autor no ofrece contacto ni issues resueltas.
- Compatibilidad con herramientas de inferencia optimizada (vLLM, TGI) no confirmada para adaptadores multimodales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HLDKNotFound/SMART-Med-Qwen3-VL-4B-MedVR-Curriculum
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Paper de referencia sobre impacto ambiental citado en la model card: https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact
- Documentacion de PEFT: https://huggingface.co/docs/peft
- Documentacion de transformers: https://huggingface.co/docs/transformers
