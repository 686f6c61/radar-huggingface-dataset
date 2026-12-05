# 3MPER0RR/gemma-4-31b-it-3MPER0RR-abliterated

## Resumen

Gemma 4 31B IT abliterated es una variante experimental del modelo multimodal Gemma 4 31B instruct de Google, publicada por el usuario 3MPER0RR en Hugging Face. Se trata de un fine-tune derivado del checkpoint oficial `google/gemma-4-31B-it`, sometido a un proceso de "abliteration": una tecnica de edicion de pesos que busca eliminar o atenuar la direccion de rechazo aprendida durante el alineamiento, de modo que el modelo responda a peticiones que el modelo base tenderia a declinar.

El modelo conserva la arquitectura y el tamano del original, con 31.273.086.512 parametros segun los pesos en safetensors, y mantiene la pipeline `image-text-to-text`, por lo que sigue siendo un modelo capaz de procesar imagenes y texto. El repositorio ocupa 62,6 GB, lo que corresponde a los pesos en precision completa o semiprecision junto con los ficheros auxiliares.

Su relevancia es acotada y de caracter investigador: la model card se limita a indicar "Experimental modified / abliterated versions", con 200 intentos de prueba y estado "tested and saved", sin documentar metodologia, dataset de calibracion ni evaluaciones. Con 157 descargas y ningun "like" en el momento de la consulta, es un artefacto de experimentacion mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Gemma 4 (detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 31.273.086.512 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de su pertenencia a la familia Gemma 4 y su caracter multimodal (`image-text-to-text`). No se especifican el numero de capas, la dimension oculta, el tipo de atencion ni la ventana de contexto. Tampoco se documenta si el modelo base emplea mezcla de expertos; el recuento de parametros totales coincide con un modelo denso de 31B, pero esto no se confirma en la model card.

Respecto al entrenamiento, la unica informacion es que se trata de una version "abliterated" obtenida tras 200 intentos ("Trials: [200]") sobre el checkpoint instruct oficial. No se indica que tecnica concreta se aplico (por ejemplo, proyeccion ortogonal sobre la direccion de rechazo, edicion de capas especificas o ajuste con datos contrastivos), ni que datos se usaron, ni si hubo una fase posterior de recuperacion de capacidades. Tampoco se aportan datos sobre el entrenamiento original de Gemma 4 31B IT (numero de tokens, composicion del corpus, RLHF/DPO), por lo que esa parte queda como no disponible.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo instruct base.
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`), incluyendo descripcion de imagenes y respuesta a preguntas visuales.
- Respuesta a instrucciones con un filtro de rechazo presuntamente atenuado, que es el objetivo declarado de la abliteration.
- Compatibilidad con la libreria `transformers` y con endpoints compatibles (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion proporcionada.
- Modo "thinking" explicito: no disponible.
- Cobertura multilingue: no disponible.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo sirve como objeto de estudio para medir cuanto rechazo se elimina con la abliteration y que capacidades se degradan en el proceso, comparandolo con el checkpoint oficial de Google.
- Analisis de robustez de filtros: util para equipos que evaluan si sus capas de moderacion externas (clasificadores, reglas, prompts de sistema) resisten ante un modelo con el rechazo atenuado, en lugar de depender solo del alineamiento del modelo.
- Red teaming controlado: empleo en entornos aislados para generar respuestas que un modelo alineado bloquearia y estudiar patrones de fallo, siempre con supervision humana y sin exposicion a usuarios finales.
- Experimentacion multimodal: probar tareas de imagen-texto (captioning, VQA) para comprobar si la edicion de pesos afecta a la rama visual, dado que la abliteration suele aplicarse sobre capas de texto.
- Evaluacion de degradacion cognitiva: comparar el modelo con `google/gemma-4-31B-it` en pruebas de razonamiento, matematicas y codigo para cuantificar el coste de la abliteration, un fenomeno documentado en la literatura.
- Docencia y divulgacion: ilustrar en cursos o articulos como se modifica un checkpoint abierto y que implicaciones tiene para la licencia y el uso responsable, usando un modelo de 31B con licencia Apache 2.0.
- Fine-tuning posterior: servir como punto de partida para experimentos que requieran un modelo base con menos sesgo de rechazo, aceptando el riesgo de calidad y asumiendo validacion propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 31,27 mil millones de parametros, en FP16 se requieren aproximadamente 62,5 GB solo para pesos, mas cache KV y activaciones; en BF16 el calculo es analogo. En cuantizacion de 8 bits, alrededor de 31-35 GB; en 4 bits, alrededor de 16-20 GB, sin contar overhead.
- GPU recomendadas: para FP16/BF16, multiples A100 80 GB o H100 80 GB (dos GPUs como minimo, o una H200 de 141 GB); para 8 bits, una A100 80 GB o H100 80 GB con margen; para 4 bits, una RTX 4090 de 24 GB o una L40S de 48 GB.
- Cabe en GPU de consumo: si, en cuantizaciones de 4 bits y con contexto moderado, en RTX 4090 (24 GB), RTX 3090 (24 GB) o RTX 5090 (32 GB). En 8 bits no cabe en GPUs de 24 GB.
- Opciones de despliegue: `transformers` con `accelerate` o `device_map` para reparto multi-GPU; vLLM y TGI para serving de alto throughput si se generan pesos compatibles; llama.cpp u Ollama solo si se publican conversiones GGUF, que no constan en el repositorio. El tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados.
- Latencia y throughput: no disponibles. Como referencia estructural, un modelo denso de 31B en FP16 requiere del orden de 62 GB de ancho de banda por token generado, por lo que el throughput dependera criticamente del numero de GPUs y del grado de tensor parallelism.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Estado |
|---|---|---|---|---|---|
| 3MPER0RR/gemma-4-31b-it-3MPER0RR-abliterated | 31,27B | no disponible | imagen-texto | apache-2.0 | Fine-tune experimental, 157 descargas |
| google/gemma-4-31B-it (modelo base) | 31,27B | no disponible | imagen-texto | apache-2.0 (segun este repo) | Checkpoint oficial de Google |
| Otras variantes abliterated de la familia Gemma | no disponible | no disponible | texto o multimodal | variable | No verificadas en la informacion proporcionada |

La comparacion relevante es contra el modelo base: misma arquitectura y mismo numero de parametros, pero con pesos editados y sin evaluaciones publicadas. Cualquier otra alternativa de la misma categoria (abliterated de 30B) no se ha podido verificar con los datos disponibles.

## Limitaciones y advertencias

- La model card no documenta la metodologia de abliteration, los datos de calibracion ni las pruebas realizadas mas alla de "Trials: [200]", lo que impide reproducir el proceso.
- No hay benchmarks: se desconoce la degradacion en razonamiento, codigo, matematicas y capacidad multimodal respecto al modelo base.
- La abliteration puede aumentar la probabilidad de contenido danino, sesgado o factualmente incorrecto, y reducir la utilidad del filtro de seguridad interno.
- Riesgo de alucinacion no cuantificado; al ser un fine-tune no verificado, no hay garantia de que el comportamiento instruct original se mantenga.
- Idiomas soportados y longitud de contexto no disponibles, lo que complica planificar despliegues multilingues o con documentos largos.
- Licencia Apache 2.0 declarada en el repositorio, pero conviene verificar los terminos aplicables al modelo base de Google, ya que la licencia del derivado no puede ampliar los derechos del original.
- Autor unico sin historial verificable en la informacion proporcionada; 157 descargas y 0 likes indican escasa validacion por la comunidad.
- No apto para produccion sin una evaluacion propia exhaustiva y sin capas de moderacion externas.
- El uso de un modelo abliterated puede contravenir politicas de plataformas de despliegue y acarrear responsabilidad legal segun la jurisdiccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/3MPER0RR/gemma-4-31b-it-3MPER0RR-abliterated
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Aviso de investigacion del autor: https://huggingface.co/3MPER0RR/gemma-4-31b-it-3MPER0RR-abliterated/blob/main/Disclaimer.md
- Perfil del autor: https://huggingface.co/3MPER0RR
