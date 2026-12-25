# Daddygee420/Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen

`Daddygee420/Qwen4-35B-A3B-abliterated-UD-GGUF` es una cuantizacion GGUF de la variante "abliterated" de Qwen4-35B-A3B, un modelo MoE (mixture of experts) de la familia Qwen4. El repositorio lo publica el usuario Daddygee420 y deriva de `unsloth/Qwen4-35B-A3B-GGUF`, segun los metadatos de relacion de modelo base. La nomenclatura "35B-A3B" indica un modelo de aproximadamente 35.000 millones de parametros totales con unos 3.000 millones activos por token, aunque el recuento de parametros del repo no esta verificado.

El modelo esta orientado a casos de uso sin censura ("uncensored") y red-teaming: la etiqueta "abliterated" indica que se ha aplicado una tecnica de ablacion de direcciones de rechazo en los pesos para reducir las negativas del modelo a peticiones sensibles. El pipeline declarado es `image-text-to-text`, lo que sugiere soporte multimodal de entrada imagen y texto, y los idiomas declarados son ingles y chino.

Su relevancia practica radica en que ofrece un MoE grande de contexto largo en formato GGUF con cuantizacion dinamica (UD, Unsloth Dynamic), distribuido en 9 niveles de cuantizacion y con LoRA P3 publicado, lo que permite ejecutarlo con llama.cpp en hardware local. No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo es de 272,4 GB, por lo que conviene tratarlo como una publicacion reciente y poco validada por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts); detalles finos no disponibles |
| Parametros totales | No disponible (el nombre sugiere ~35B; recuento no verificado) |
| Parametros activos | No disponible (el nombre sugiere ~3B) |
| Longitud de contexto | No disponible (etiqueta "long-context"; cifra exacta no disponible) |
| Tipos de cuantizacion | GGUF con cuantizacion dinamica UD; 9 niveles publicados (nombres y bits exactos no disponibles) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria `gguf`, compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un MoE de la familia Qwen4 con aproximadamente 35B de parametros totales y 3B activos segun la nomenclatura, lo que implica que cada token activa una fraccion pequena de los expertos y reduce el coste de inferencia frente a un denso de tamano equivalente. La model card no detalla el numero de expertos, la granularidad del enrutado ni la arquitectura de atencion, por lo que esos datos figuran como no disponibles.

Sobre el modelo base se aplico un proceso de "abliteration" (ablacion de direcciones de rechazo) para eliminar el comportamiento de negativa ante peticiones sensibles, y posteriormente una cuantizacion GGUF dinamica de Unsloth (UD). La card menciona tambien "tensor-transplant" y un LoRA P3, lo que apunta a una mezcla de tecnicas de edicion de pesos y ajuste fino ligero. La model card no aporta datos de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento, con etiquetas think segun las etiquetas del repositorio ("reasoning").
- Capacidad multimodal de entrada imagen y texto (pipeline `image-text-to-text`), aunque el alcance exacto no esta detallado.
- Generacion de codigo y matematicas: no disponible de forma explicita en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Capacidades multilingues limitadas a ingles y chino.
- Modo sin censura ("uncensored"/"abliterated"), orientado a red-teaming y evaluacion de seguridad.
- Contexto largo segun la etiqueta "long-context", sin cifra concreta.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo, al haber sido abliterado, permite generar respuestas que un modelo alineado rechazaria, lo que resulta util para construir suites de pruebas de robustez y analizar comportamientos no deseados antes de desplegar sistemas en produccion.
- Investigacion sobre alineacion y censura: permite estudiar como cambia el comportamiento del modelo tras la ablacion de direcciones de rechazo, comparando respuestas frente al modelo base `unsloth/Qwen4-35B-A3B-GGUF`.
- Generacion multimodal local: al declarar el pipeline `image-text-to-text`, puede usarse en llama.cpp para tareas de descripcion o analisis de imagenes en entornos sin conexion a servicios en la nube.
- Procesamiento de documentos largos en ingles y chino: la etiqueta de contexto largo y el MoE con ~3B activos lo hacen adecuado para resumir o consultar documentos extensos con coste de computo reducido.
- Despliegue en estaciones de trabajo con GPU consumer: los 9 niveles de cuantizacion GGUF UD permiten elegir el equilibrio entre calidad y VRAM, algo relevante para equipos con 24 GB o menos.
- Experimentacion con LoRA y ajuste fino ligero: la card menciona un LoRA P3 publicado, lo que facilita adaptar el modelo a dominios concretos sin reentrenar el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma concreta. El tamano del repositorio es de 272,4 GB e incluye los 9 niveles de cuantizacion junto con el LoRA P3; el tamano por archivo individual no se detalla en la informacion proporcionada.
- GPU recomendadas: no disponibles. Por la nomenclatura ~35B totales y ~3B activos, un MoE de este perfil suele ejecutarse en GPU con 24 GB o mas segun cuantizacion, pero no hay datos verificados en la ficha.
- Cabe en GPU consumer: no confirmado; depende del nivel de cuantizacion GGUF UD elegido, cuyo tamano por archivo no esta indicado.
- Opciones de despliegue: llama.cpp (libreria `gguf` declarada); otras como vLLM, Ollama o TGI no estan confirmadas en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Daddygee420/Qwen4-35B-A3B-abliterated-UD-GGUF | No verificado (~35B/A3B segun nombre) | No disponible | Sin benchmarks publicados | Apache-2.0 | Hugging Face (0 descargas) |
| unsloth/Qwen4-35B-A3B-GGUF (base) | No disponible | No disponible | No disponible | No disponible en esta ficha | Hugging Face |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | No disponible | No disponible | No disponible | No disponible en esta ficha | Hugging Face (enlazado en la card) |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La abliteracion reduce las negativas de seguridad del modelo; no debe usarse en produccion orientada al publico sin filtros y politicas de contenido adicionales.
- Riesgo de alucinacion propio de los modelos de lenguaje; no hay evaluaciones publicadas que lo cuantifiquen.
- Idiomas soportados limitados a ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- La licencia declarada es Apache-2.0, pero el modelo deriva de un base cuyos terminos no se detallan en la informacion proporcionada; conviene verificar la licencia del modelo base antes de uso comercial.
- El repositorio es muy reciente (creado el 2026-12-25), con 0 descargas y 0 likes; no hay validacion de la comunidad ni resultados reproducibles.
- El tamano del repo (272,4 GB) implica descargas muy pesadas; no se especifica el tamano de cada archivo GGUF.
- La etiqueta `image-text-to-text` sugiere multimodalidad, pero no se detalla que componentes de vision incluye el GGUF ni si llama.cpp los soporta en todos los niveles.
- El contexto largo esta declarado como etiqueta pero sin cifra verificable; no asumir ventanas concretas.
- El recuento de parametros no esta verificado por la plataforma: no inferir VRAM a partir de "35B-A3B" sin comprobar los tamanos reales de los archivos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Daddygee420/Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio relacionado en la card (SC117 UD-GGUF): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Variante GSQ-RCO-GGUF: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Strata: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Basalt: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- Variante Swift: https://huggingface.co/SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- README en chino: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/blob/main/README.zh-CN.md
- Arbol de archivos: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/tree/main
