# Edge0/Edge0-8B-A1B-preview

## Resumen

Edge0-8B-A1B-preview es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) disperso desarrollado por Edge0, derivado del modelo base inclusionAI Ling 3.0 tiny (arquitectura híbrida bailing con MLA y MoE, aproximadamente 7,9B de parámetros totales y 1,2B activos). Su propuesta principal es ejecutar un modelo de clase 8B en memoria de gama smartphone: los pesos en 4 bits permanecen en almacenamiento y los expertos se transmiten bajo demanda, de modo que solo los pesos activos residen en RAM (menos de 1 GiB).

El modelo se distribuye junto con adaptadores LoRA y un prerouter entrenados para el framework de inferencia edge0 (backend MLX), con motores nativos en código abierto para iOS, macOS, Android y Windows. La cuantización a 4 bits se compensa mediante destilación Recover-LoRA desde el profesor en FP16, que según el autor mantiene la calidad dentro de 2,8 puntos del modelo base.

Es relevante ahora porque combina tres mecanismos poco habituales en modelos abiertos de este tamaño: offload de expertos desde SSD, un prerouter que anticipa el enrutamiento un paso por delante para solapar las cargas con el forward pass (hasta +59 % de throughput de decodificación) y adaptadores LoRA sin fusionar. La versión es un preview temprano del pipeline edge0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido bailing con MLA (Multi-head Latent Attention) y MoE disperso |
| Parametros totales | ≈7,9B (etiqueta 8B; recuento sin verificar) |
| Parametros activos | ≈1,2B (etiqueta A1B); 8 de 128 expertos activos por token (K=8) |
| Longitud de contexto | 128k tokens |
| Tipos de cuantizacion | 4 bits (int4) en el checkpoint; base congelada más adaptadores LoRA y prerouter |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería MLX), con código personalizado (`custom_code`) |

Otros datos de la model card: 24 capas, hidden size 1536, modo thinking activable mediante plantilla de chat, framework edge0 con backend MLX, tamaño del repositorio 4,6 GB.

## Arquitectura y entrenamiento

El modelo parte de inclusionAI Ling 3.0 tiny, una arquitectura híbrida bailing que combina Multi-head Latent Attention (MLA) con capas MoE de 128 expertos y enrutamiento top-8 (K=8) por token. El checkpoint publicado es una cuantización int4 de ese base, sobre la que se entrenan adaptadores LoRA mediante destilación Recover-LoRA desde el profesor en FP16: la base int4 permanece congelada y los adaptadores se mantienen sin fusionar, de forma que una única base de solo lectura puede servir a varios conjuntos de adaptadores. Según el autor, esta destilación recupera la mayor parte de la pérdida de cuantización y sitúa al modelo int4 dentro de 2,8 puntos de su base FP16, por encima incluso en MMLU-Pro.

La innovación principal no está en el entrenamiento del base, sino en el pipeline de inferencia edge0: offload de expertos desde SSD (los pesos de expertos se transmiten solo cuando el router los selecciona, de modo que la memoria pico queda acotada por el conjunto activo y no por el número de parámetros), un prerouter entrenado que predice el enrutamiento de expertos un paso por delante para solapar las cargas con el forward pass (hasta +59 % de throughput de decodificación, con ganancia creciente según latencia de almacenamiento, tamaño del modelo y ancho enrutado K) y decodificación a 25 tok/s con llenado de prompts largos a 1400 tok/s. Existe un artículo asociado en arXiv (2609.18063). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en modo chat, con plantilla de chat incluida.
- Modo thinking activable mediante la plantilla de chat (razonamiento explícito antes de la respuesta).
- Razonamiento de múltiples pasos y uso como agente conversacional multi-turno, apoyado en el contexto de 128k tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión, audio o multimodalidad: no disponibles.
- Ejecución en dispositivo con memoria activa inferior a 1 GiB, sin sharding ni descarga previa de pesos a memoria.
- Un mismo directorio de modelo funciona sin cambios en iOS, macOS, Android y Windows mediante motores nativos de código abierto.

## Casos de uso

- Asistentes conversacionales en smartphone: el modelo cabe en memoria de gama teléfono (menos de 1 GiB activos) y decodifica a 25 tok/s, suficiente para chat interactivo local en iOS y Android sin conexión a la nube.
- Copilotos de escritorio en macOS y Windows: con motores nativos y backend MLX, se integra en aplicaciones de escritorio que necesitan generación de texto local con contexto de 128k para documentos largos.
- Procesamiento de documentos extensos en dispositivo: la ventana de 128k permite resumir, buscar y responder preguntas sobre contratos, informes o expedientes sin enviar datos a servidores externos.
- Modo razonamiento para tareas de análisis: la plantilla de chat con thinking mode permite activar cadenas de razonamiento en consultas complejas, útil en herramientas de apoyo a la decisión en entornos con requisitos de privacidad.
- Despliegue en entornos con memoria muy restringida: el offload de expertos desde SSD hace viable instalar el modelo en dispositivos con poca RAM, acotando la memoria pico al conjunto activo de expertos.
- Experimentación con adaptadores LoRA: al mantener la base congelada y los adaptadores sin fusionar, un mismo checkpoint sirve para múltiples adaptadores (por ejemplo, dominios distintos) en investigación y prototipado.
- Evaluación de pipelines de inferencia en el borde: el prerouter y el streaming de expertos son mecanismos reutilizables para estudiar el compromiso entre latencia de almacenamiento, ancho enrutado K y throughput en despliegues edge.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son los del propio pipeline de inferencia y la afirmación de calidad de la cuantización:

| Metrica | Valor |
|---|---|
| Throughput de decodificacion | 25 tok/s |
| Llenado de prompts largos | 1400 tok/s |
| Memoria activa | < 1 GiB (4 bits, offload de expertos) |
| Brecha frente a FP16 | dentro de 2,8 puntos (y por encima en MMLU-Pro) |
| Ganancia del prerouter | hasta +59 % de throughput de decodificacion |

No se han publicado resultados numéricos de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: menos de 1 GiB de memoria activa con el checkpoint int4 y streaming de expertos desde almacenamiento; el repositorio completo ocupa 4,6 GB en disco.
- Almacenamiento: SSD recomendado para el offload de expertos; la ganancia del prerouter crece con la latencia de almacenamiento.
- GPU recomendadas: no se especifican modelos concretos; el framework usa backend MLX, orientado a Apple Silicon (macOS/iOS). En Android y Windows se usan los motores nativos del repositorio edge0.
- Cabe en hardware de consumo: sí, el objetivo declarado es memoria de gama smartphone, sin necesidad de GPU dedicada de gran VRAM.
- Opciones de despliegue: motores nativos edge0 para iOS, macOS, Android y Windows (código abierto en el repositorio Edge0-AI/edge0); backend MLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 25 tok/s de decodificación y 1400 tok/s de llenado de prompt, según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Edge0-8B-A1B-preview | ≈7,9B totales / ≈1,2B activos (MoE) | 128k | Apache 2.0 | Diseñado para inferencia edge con offload de expertos |
| inclusionAI Ling 3.0 tiny (base) | ≈7,9B totales / ≈1,2B activos (MoE) | no disponible | no disponible | Modelo base del que deriva; sin cuantización edge0 |
| Edge0-35B-A3B-preview | 35B clase A3B (MoE) | no disponible | no disponible | Hermano mayor de la misma familia, referenciado en la model card |

No se dispone de datos de benchmarks comparativos con modelos de terceros en la información proporcionada.

## Limitaciones y advertencias

- Estado preview: es una versión temprana del pipeline edge0; el checkpoint depende de código personalizado y de adaptadores LoRA/prerouter entrenados específicamente para este framework.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad; como todo LLM de este tamaño, puede generar contenido incorrecto con apariencia de certeza.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingüe ni calidad fuera del idioma de entrenamiento.
- Tool calling y capacidades multimodales no confirmadas en la información disponible.
- Rendimiento dependiente del almacenamiento: el offload de expertos desde SSD hace que la latencia y el throughput varíen con la velocidad del almacenamiento del dispositivo.
- Recuento de parámetros sin verificar: la model card advierte que el recuento no está verificado; no deben inferirse tamaños de pesos ni VRAM a partir de él.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base (inclusionAI Ling 3.0 tiny) y del código del framework edge0.
- El checkpoint int4 tiene una brecha declarada de hasta 2,8 puntos frente a FP16; en tareas sensibles a precisión numérica debe tenerse en cuenta.
- No se detallan sesgos conocidos ni datos de entrenamiento en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Edge0/Edge0-8B-A1B-preview
- Repositorio GitHub del framework edge0: https://github.com/Edge0-AI/edge0
- Motor iOS: https://github.com/Edge0-AI/edge0/tree/main/ios
- Motor macOS: https://github.com/Edge0-AI/edge0/tree/main/macos
- Motor Android: https://github.com/Edge0-AI/edge0/tree/main/android
- Motor Windows: https://github.com/Edge0-AI/edge0/tree/main/windows
- Licencia: https://github.com/Edge0-AI/edge0/blob/main/LICENSE
- Artículo arXiv: https://arxiv.org/abs/2609.18063
- Web del proyecto: https://edge0.ai/
- Modelo hermano en Hugging Face: https://huggingface.co/Edge0/Edge0-35b-a3b-preview
- ModelScope (8B-A1B): https://www.modelscope.cn/models/Edge0/Edge0-8B-A1B-preview
- ModelScope (35B-A3B): https://www.modelscope.cn/models/Edge0/Edge0-35B-A3B-preview
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny-base
