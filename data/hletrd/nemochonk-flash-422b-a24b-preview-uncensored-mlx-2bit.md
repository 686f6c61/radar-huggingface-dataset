# hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-2bit

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-2bit es una cuantizacion a 2 bits en formato MLX del modelo NemoChonk-Flash-422B-A24B-Preview-Uncensored, una variante "uncensored" (abliterated) de arquitectura mistral_large5 publicada por el usuario hletrd en Hugging Face. El modelo esta pensado para ejecutarse en hardware Apple Silicon mediante el framework MLX, que es el unico runtime soportado por esta version cuantizada. El pipeline declarado es image-text-to-text, lo que indica que el modelo base acepta entradas multimodales de imagen y texto.

El nombre indica una arquitectura de mezcla de expertos (MoE) con 422B parametros totales y 24B parametros activos por token, aunque esta informacion procede unicamente de la nomenclatura del repositorio y no de una model card verificada. El modelo cubre un rango muy amplio de idiomas (mas de 40 codigos ISO listados en los metadatos) y se distribuye bajo la licencia mistral-5-ecosystem-open-weight-license con acceso restringido (gated).

Su relevancia practica reside en que permite probar localmente en Mac un modelo de escala frontier con cuantizacion agresiva de 2 bits (repo de 125,4 GB), algo inviable en precision completa para equipos de consumo. La etiqueta "abliterated" indica que se han eliminado o reducido los mecanismos de rechazo del modelo original, lo que tiene implicaciones importantes de uso y responsabilidad que se detallan en las limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mistral_large5 (MoE segun la nomenclatura del modelo; no confirmada en model card) |
| Parametros totales | 422B (segun nomenclatura; no verificado) |
| Parametros activos | 24B (segun nomenclatura; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2-bit (MLX) |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license (acceso restringido) |
| Formato de pesos | safetensors (MLX) |
| Tamano del repositorio | 125,4 GB |
| Pipeline | image-text-to-text |
| Biblioteca | mlx |

## Arquitectura y entrenamiento

La arquitectura declarada en los metadatos es mistral_large5, lo que sugiere una familia de modelos transformer de tipo Mixture of Experts de Mistral. La nomenclatura 422B-A24B indica 422 mil millones de parametros totales con 24 mil millones activos por token, un patron habitual en MoE dispersos donde solo una fraccion de los expertos se activa en cada paso. Esta ficha no dispone de model card detallada, por lo que no se pueden confirmar detalles como el numero de expertos, la estrategia de enrutamiento, la longitud de contexto nativa ni la composicion del dataset de entrenamiento.

La variante es "uncensored/abliterated", lo que implica una modificacion post-entrenamiento orientada a suprimir los comportamientos de rechazo del modelo base. Se desconoce el metodo exacto empleado (abliteration por proyeccion de direcciones de rechazo, fine-tuning con datos sin filtro o una combinacion). Tampoco hay informacion sobre si el modelo base NemoChonk-Flash-422B-A24B-Preview-Uncensored incorpora RLHF, DPO o tecnicas de decodificacion especulativa. La cuantizacion a 2 bits en MLX es una transformacion de pesos realizada por el autor del repositorio, no un entrenamiento.

## Capacidades

- Generacion de texto y conversacion multi-turno en mas de 40 idiomas.
- Procesamiento de entradas de imagen y texto (pipeline image-text-to-text), lo que permite tareas de vision-lenguaje como descripcion de imagenes o preguntas sobre imagenes.
- Razonamiento y generacion de codigo previsiblemente heredados del modelo base, aunque no hay evaluaciones publicadas en la informacion disponible.
- Capacidad de function calling y uso como agente: no confirmada en los metadatos.
- Comportamiento "uncensored": el modelo ha sido modificado para reducir rechazos ante solicitudes que el modelo original filtraria.
- No se dispone de informacion sobre modo de razonamiento explicito (etiquetas think), soporte de audio ni otras capacidades especiales.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sirve para estudiar como la eliminacion de mecanismos de rechazo afecta a la utilidad, la toxicidad y la fidelidad en tareas controladas en laboratorio.
- Evaluacion de cuantizacion extrema en Apple Silicon: permite medir la degradacion de calidad de un modelo de 422B al comprimirlo a 2 bits en MLX frente a versiones de mayor precision en el mismo hardware.
- Prototipado local en Mac: desarrolladores con Mac Studio o MacBook Pro de gama alta pueden experimentar con un modelo de escala frontier sin depender de la nube, sujeto a los requisitos de memoria.
- Procesamiento multimodal experimental: el pipeline image-text-to-text permite probar descripcion de imagenes y preguntas visuales en entornos offline, siempre que se valide la calidad frente a modelos mas pequenos y especializados.
- Generacion multilingue: con mas de 40 idiomas soportados, puede usarse para pruebas de traduccion, redaccion o clasificacion en lenguas de baja disponibilidad en modelos abiertos, como ga, mt o ne.
- Red teaming y evaluacion de riesgos: util para generar respuestas adversarias que ayuden a calibrar filtros y clasificadores de seguridad en sistemas de moderacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 125,4 GB en disco; los pesos a 2 bits deben cargarse en memoria unificada, por lo que se recomienda al menos 128 GB de RAM unificada en Apple Silicon para inferencia comoda, y mas si se necesita cache KV para contextos largos.
- Hardware objetivo: Apple Silicon de gama alta (M2 Ultra, M3 Ultra o M4 Max con 128 GB o mas). No es ejecutable en GPU NVIDIA mediante MLX.
- No cabe en GPU de consumo con VRAM convencional (24 GB o 48 GB) en esta configuracion; en teoria una carga parcial o swap muy agresivo seria inviable por latencia.
- Opciones de despliegue: MLX y el ecosistema mlx-lm; no hay versiones GGUF, vLLM, TGI ni Ollama publicadas para esta cuantizacion concreta.
- Latencia y throughput: no disponibles; con 24B parametros activos y ancho de banda de memoria de Apple Silicon se esperan velocidades de decodificacion de orden interactivo en Ultra, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-2bit | 422B totales / 24B activos (segun nomenclatura) | no disponible | MLX safetensors 2-bit | mistral-5-ecosystem-open-weight-license | Hugging Face, gated |
| NemoChonk-Flash-422B-A24B-Preview-Uncensored (base) | 422B / 24B | no disponible | safetensors | mistral-5-ecosystem-open-weight-license | Hugging Face (base_model) |
| Otros modelos Mistral Large abiertos | no disponible | no disponible | safetensors, GGUF | licencia Mistral | Hugging Face |

No se dispone de informacion suficiente en la consulta para trazar una comparativa de rendimiento fiable frente a alternativas como Mistral Large, DeepSeek MoE o Llama 4; los datos de parametros y contexto de los modelos comparables no estan en la informacion proporcionada.

## Limitaciones y advertencias

- El acceso esta restringido (gated): es necesario aceptar las condiciones de la licencia mistral-5-ecosystem-open-weight-license en Hugging Face antes de descargar el modelo.
- La condicion "uncensored/abliterated" implica que el modelo puede producir contenido que el modelo original rechazaria; para uso en produccion exige filtros y politicas de moderacion externos.
- La cuantizacion a 2 bits degrada la calidad respecto al modelo base; los resultados pueden ser notoriamente peores en tareas de razonamiento, codigo y matematicas, y no hay evaluaciones publicadas que cuantifiquen esa perdida.
- No hay model card detallada: se desconocen la longitud de contexto, la composicion del dataset, la existencia de RLHF/DPO y las capacidades exactas de tool calling.
- El modelo solo es ejecutable con MLX en Apple Silicon; no es portable a CUDA, ROCm ni a runtimes de servidor estandar.
- El nombre y los parametros no estan verificados por el autor del repositorio; las cifras de 422B y 24B proceden unicamente de la nomenclatura.
- Riesgo de alucinacion y sesgos propios de un modelo abliterated sin evaluaciones de seguridad publicadas.
- Uso comercial sujeto a los terminos de la licencia Mistral correspondiente; conviene revisar las clausulas de redistribucion y atribucion.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-2bit
- Modelo base: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored
- Perfil del autor: https://huggingface.co/hletrd
- MLX (framework de Apple): https://github.com/ml-explore/mlx
