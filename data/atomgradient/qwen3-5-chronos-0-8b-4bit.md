# AtomGradient/Qwen3.5-Chronos-0.8B-4bit

## Resumen

Qwen3.5-Chronos-0.8B-4bit es un paquete de modelo `llm` en cuantizacion de 4 bits publicado por AtomGradient, construido sobre la familia Qwen3.5 y distribuido como "lockless model package" para el runtime Chronos v0.7.0. Segun la model card, incluye un puente continuo de roles denominado `256d` role-manifold bridge, orientado a ejecucion on-device con enrutado `AUTO` inferior a 2 ms entre backends `APPLE_METAL`, `CUDA`, `OPENVINO`, `VULKAN` y `CPU_SIMD`, ademas de arbitraje Tier-2 `VSP1` sin texto y relay Path B.

El modelo se presenta como una pieza de un stack de inferencia y aprendizaje continuo (paquetes `chronos-learn==0.7.0` y `chronos-infer==0.7.0`), no como un checkpoint convencional autocontenido. El repositorio ocupa 0,5 GB y se distribuye en formato safetensors con licencia Apache 2.0. La informacion publica disponible es muy escasa: no se detallan datos de entrenamiento, benchmarks ni composicion del dataset, y la model card remite a `NOTICE.md` y `LICENSE-weights.txt` para atribucion y licencia de los pesos subyacentes.

Su relevancia actual es limitada pero especifica: interesa a quien evalue despliegues on-device de modelos pequenos con enrutado multi-backend y mecanismos de aprendizaje continuo, no a quien busque un modelo generalista con documentacion exhaustiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer) segun tags; detalles internos no disponibles |
| Parametros totales | 0.8B segun el nombre del repositorio; alcance del recuento sin verificar |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (unica variante publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card identifica el modelo como miembro de la familia Qwen3.5, con etiquetas `qwen3_5`, `chronos`, `on-device`, `continual-learning` y `llm`. No se documenta la arquitectura interna mas alla de esa pertenencia: no hay informacion sobre numero de capas, dimension de atencion, tipo de atencion (estandar o lineal), ni sobre si emplea mezcla de expertos. El nombre del repositorio sugiere 0.8B de parametros, pero la propia ficha de Hugging Face advierte que el alcance del recuento de parametros no esta verificado.

El componente diferencial declarado es el "signed `256d` continuous role-manifold bridge" para Chronos v0.7.0, junto con un mecanismo de enrutado `AUTO` entre cinco backends (`APPLE_METAL`, `CUDA`, `OPENVINO`, `VULKAN`, `CPU_SIMD`) con latencia declarada inferior a 2 ms, arbitraje Tier-2 `VSP1` sin texto y relay Path B. No se aportan datos sobre tokens de entrenamiento, composicion del dataset, ni sobre si hubo RLHF, DPO o ajuste por instrucciones. Tampoco se describe ninguna innovacion de decodificacion especulativa ni de atencion lineal.

## Capacidades

- Generacion de texto como capacidad base derivada de la familia Qwen3.5; el alcance concreto no esta documentado en la model card.
- Ejecucion on-device con enrutado automatico entre backends de aceleracion por hardware (`APPLE_METAL`, `CUDA`, `OPENVINO`, `VULKAN`, `CPU_SIMD`).
- Aprendizaje continuo, segun la etiqueta `continual-learning` y el ecosistema `chronos-learn`.
- Arbitraje Tier-2 `VSP1` sin texto y relay Path B, mecanismos propios del runtime Chronos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo pensamiento, vision, audio): no disponible.

## Casos de uso

- Inferencia on-device en portatiles y equipos de sobremesa: el modelo se distribuye en 4 bits con un repositorio de 0,5 GB y un runtime que selecciona backend automaticamente entre Metal, CUDA, OpenVINO, Vulkan y CPU SIMD, lo que permite desplegarlo en equipos sin GPU dedicada o con GPU integrada.
- Prototipado de pipelines de aprendizaje continuo: la etiqueta `continual-learning` y el paquete `chronos-learn` apuntan a escenarios de actualizacion incremental del modelo en local, utiles para experimentacion academica con modelos pequenos.
- Evaluacion de enrutado multi-backend: el enrutado `AUTO` con latencia declarada inferior a 2 ms permite comparar el rendimiento de Metal, CUDA, OpenVINO, Vulkan y CPU SIMD sobre la misma carga de trabajo.
- Aplicaciones de texto de baja latencia en local: un modelo de 0.8B en 4 bits es adecuado para tareas de clasificacion, resumen corto o generacion asistida donde la privacidad de los datos exige no salir del dispositivo.
- Integracion en entornos Apple Silicon: el soporte explicito de `APPLE_METAL` lo hace candidato para aplicaciones de escritorio en macOS que necesiten un LLM embebido.
- Arbitraje de decisiones sin texto: el mecanismo Tier-2 `VSP1` descrito en la model card sugiere uso en sistemas de seleccion de ruta o de rol dentro de un runtime mayor, aunque la documentacion publica no detalla su interfaz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repositorio ocupa 0,5 GB en disco en cuantizacion de 4 bits, pero la ficha advierte que no debe inferirse el tamano de pesos ni la VRAM a partir del recuento de parametros.
- GPU recomendadas: no disponibles. Los backends declarados son `APPLE_METAL`, `CUDA`, `OPENVINO`, `VULKAN` y `CPU_SIMD`, lo que cubre GPU Apple, NVIDIA, Intel y cualquier GPU con Vulkan.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del repositorio (0,5 GB), aunque no hay confirmacion oficial en la informacion disponible.
- Opciones de despliegue: paquetes `chronos-learn==0.7.0` y `chronos-infer==0.7.0`, con descarga mediante `hf download`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: solo se declara una latencia de enrutado `AUTO` inferior a 2 ms; no hay datos de latencia de generacion ni de tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de este modelo, por lo que la comparativa cuantitativa no es posible. A modo de referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-Chronos-0.8B-4bit | 0.8B (sin verificar) | no disponible | apache-2.0 | safetensors (4-bit) | Runtime Chronos, on-device, continual-learning |
| Alternativas de la familia Qwen3.5 | no disponible | no disponible | no disponible | no disponible | No se aportan datos en la informacion disponible |
| Otros modelos on-device de ~0.8B | no disponible | no disponible | no disponible | no disponible | No se aportan datos en la informacion disponible |

## Limitaciones y advertencias

- Documentacion muy escasa: la model card no describe arquitectura interna, datos de entrenamiento, idiomas ni capacidades concretas, lo que dificulta evaluar su idoneidad en produccion.
- El recuento de parametros (0.8B) procede del nombre del repositorio y no esta verificado, segun la propia ficha de Hugging Face.
- No hay benchmarks publicados, por lo que no existe evidencia cuantitativa de calidad frente a alternativas.
- Dependencia de un runtime propietario del ecosistema Chronos (`chronos-learn`, `chronos-infer` en version 0.7.0): el modelo no se presenta como checkpoint estandar cargable en vLLM, llama.cpp u Ollama.
- La licencia del repositorio es Apache 2.0, pero la model card remite a `LICENSE-weights.txt` y `NOTICE.md` para la licencia y atribucion de los pesos subyacentes; conviene revisarlos antes de un uso comercial.
- Riesgo de alucinacion y sesgos: no disponible, al no haber evaluaciones publicadas.
- Idiomas soportados: no disponible.
- El mecanismo de arbitraje `VSP1` y el relay Path B no estan documentados publicamente en la informacion disponible, lo que limita la reproducibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AtomGradient/Qwen3.5-Chronos-0.8B-4bit
- NOTICE.md (referenciado en la model card): https://huggingface.co/AtomGradient/Qwen3.5-Chronos-0.8B-4bit/blob/main/NOTICE.md
- LICENSE-weights.txt (referenciado en la model card): https://huggingface.co/AtomGradient/Qwen3.5-Chronos-0.8B-4bit/blob/main/LICENSE-weights.txt
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada.
