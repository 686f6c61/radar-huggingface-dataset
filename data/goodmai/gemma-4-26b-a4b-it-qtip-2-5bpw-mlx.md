# goodmai/gemma-4-26B-A4B-it-QTIP-2.5bpw-MLX

## Resumen

`goodmai/gemma-4-26B-A4B-it-QTIP-2.5bpw-MLX` es una cuantizacion experimental del modelo Gemma 4 26B-A4B de Google, publicada por el desarrollador independiente goodmai. Se trata de un checkpoint en formato MLX pensado para inferencia en Apple Silicon, generado mediante la tecnica QTIP (Quantization with Trellis and Incoherent Processing) a 2,5 bits por peso (bpw) sobre las proyecciones densas, manteniendo los expertos enrutados en 4 bits. El modelo base es un transformer con arquitectura Mixture-of-Experts (MoE) de aproximadamente 24.290 millones de parametros totales, con 4B de parametros activos por token segun el sufijo A4B del nombre.

La relevancia de esta ficha radica en que demuestra la viabilidad de comprimir un MoE de ~24B en menos de 15 GB de pesos manteniendo una calidad util, lo que permite ejecutarlo en equipos Apple Silicon de gama alta como un M4 Pro de 24 GB de RAM unificada. El autor reporta una perplejidad de 348,23 en WikiText-2 (16k tokens, ventana 4×4096) y una precision del 98,0% en una prueba interna de 300 preguntas de "System One Accuracy". Es un checkpoint experimental, no una version oficial de Google, y su uso en produccion debe evaluarse con cautela.

El repositorio tiene 109 descargas y 0 likes en el momento de la consulta, fue creado el 15 de noviembre de 2026 y actualizado el 17 de noviembre de 2026. La licencia heredada es la Gemma License de Google, lo que impone restricciones de uso comercial que deben revisarse antes de cualquier despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) del modelo base Gemma 4 26B-A4B; cuantizacion QTIP con trellis bitshift |
| Parametros totales | 24.290.569.981 (~24,3B) |
| Parametros activos | 4B (segun denominacion A4B del modelo base; no verificado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QTIP 2,5 bpw en 205 proyecciones densas (trellis L=16, V=2, HYB Q=9) con Kronecker RHT y BlockLDLQ; expertos enrutados en 4 bits |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma License de Google) |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |
| Tamano del repositorio | 15,0 GB |
| Huella de pesos medida | 14,94 GB |
| Modelo base | google/gemma-4-26B-A4B-it |
| Hardware de referencia del autor | Apple M4 Pro, 24 GB de memoria unificada |

## Arquitectura y entrenamiento

El modelo base Gemma 4 26B-A4B es un transformer con mezcla de expertos (MoE) de aproximadamente 24,3 mil millones de parametros totales, de los cuales se activan unos 4 mil millones por token, segun la nomenclatura A4B. Esta ficha no dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni las fases de alineacion (RLHF/DPO) del modelo original de Google; esos datos deben consultarse en la model card oficial de `google/gemma-4-26B-A4B-it`.

La innovacion principal de este checkpoint es la cuantizacion QTIP (Quantization with Trellis and Incoherent Processing) aplicada a 2,5 bits por peso sobre 205 proyecciones lineales densas, combinando una rejilla trellis bitshift con parametros L=16, V=2 y Q=9 hibrido, una transformada de Hadamard aleatoria de Kronecker (Kronecker RHT) para incoherencia y retroalimentacion Hessiana BlockLDLQ (referencia interna #409). Los expertos enrutados se mantienen en 4 bits, lo que preserva la calidad de las rutas de computo mas sensibles. El autor reporta que en el paso 0 la divergencia KL frente a una cuantizacion RTN de 2 bits es de 0,399 frente a 27.082,19, lo que evidencia que el esquema QTIP reduce drasticamente el error de cuantizacion en comparacion con el redondeo ingenuo.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo instruct (`-it`) de Gemma 4.
- Razonamiento y respuesta a preguntas, con un rendimiento reportado del 98,0% en la prueba interna "System One Accuracy" (294/300) del autor.
- Capacidades multilingues: no disponibles en la informacion proporcionada; deben consultarse en la model card del modelo base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.
- Inferencia nativa en Apple Silicon mediante MLX y la aplicacion Basalt (macOS 27+, Swift 6.4, sin Python).

## Casos de uso

- Prototipado local en Mac: investigadores que quieran probar un MoE de ~24B en un M4 Pro de 24 GB pueden cargar este checkpoint con Basalt o MLX y conversar sin depender de la nube, gracias a la huella de 14,94 GB.
- Evaluacion de tecnicas de cuantizacion extrema: el checkpoint sirve como referencia practica para comparar QTIP 2,5 bpw frente a QAT 4-bit u otras variantes, usando la perplejidad de WikiText-2 y la prueba System One como metricas reproducibles.
- Desarrollo de asistentes de escritorio sin conexion: al ejecutarse en Apple Silicon con MLX, encaja en aplicaciones macOS que requieran privacidad de datos y baja latencia local, siempre que se acepten las limitaciones de calidad de la cuantizacion.
- Generacion de codigo y texto tecnico en entornos de investigacion: el modelo base es instruct, por lo que puede usarse para borradores de codigo y documentacion en flujos de trabajo individuales, con validacion humana posterior.
- Educacion y demostraciones: util para talleres sobre cuantizacion, MoE e inferencia en hardware de consumo, ya que el comando de reproduccion (`basalt models convert mlx-community/gemma-4-26B-A4B-it-qat-4bit --experimental-qtip 2.5 --out ./out`) permite regenerar el checkpoint.
- Pruebas de regresion de pipelines MLX: equipos que mantengan herramientas propias sobre MLX pueden usar este modelo como caso de prueba de carga, memoria y velocidad en hardware Apple de gama alta.

## Benchmarks y rendimiento

| Metrica | Valor medido | Contexto |
|---|---|---|
| Perplejidad WikiText-2 (16k, 4×4096) | 348,23 | Reportado por el autor |
| KL en paso 0 frente a RTN 2-bit | 0,399 (frente a 27.082,19) | Reportado por el autor |
| System One Accuracy (N=300) | 294/300 (98,0%) | Prueba interna del autor |
| Huella de pesos | 14,94 GB | Medido en Apple M4 Pro 24 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores son mediciones del autor y no deben compararse directamente con resultados de modelos sin cuantizar.

## Requisitos de hardware

- VRAM/RAM unificada estimada: al menos 16 GB para cargar los 14,94 GB de pesos mas overhead de contexto y KV cache; el autor valida 24 GB en un M4 Pro.
- GPU recomendadas: Apple Silicon de gama alta (M4 Pro, M4 Max, M3 Max o superiores con 24 GB o mas de memoria unificada). No esta pensado para GPUs NVIDIA ni CUDA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con 24 GB o mas de memoria unificada; en Mac de 16 GB el margen es muy ajustado y probablemente insuficiente para contextos largos.
- Opciones de despliegue: MLX (libreria nativa), Basalt v0.11.0 (macOS 27+, Swift 6.4, CLI y app), y el comando `basalt serve --model goodmai/gemma-4-26B-A4B-it-QTIP-2.5bpw-MLX --rest`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| goodmai/gemma-4-26B-A4B-it-QTIP-2.5bpw-MLX | 24,3B totales / 4B activos | no disponible | QTIP 2,5 bpw + expertos 4-bit | gemma | MLX, Apple Silicon |
| google/gemma-4-26B-A4B-it (base) | 24,3B totales / 4B activos | no disponible | sin cuantizar | gemma | multiple |
| mlx-community/gemma-4-26B-A4B-it-qat-4bit | 24,3B totales / 4B activos | no disponible | QAT 4-bit | gemma | MLX, Apple Silicon |

La comparativa se limita a variantes del mismo modelo base porque no se dispone de datos de benchmarks estandar que permitan contrastar con otras familias. El checkpoint QTIP ofrece una huella menor (14,94 GB) que la variante QAT 4-bit, a costa de una perplejidad de 348,23 en WikiText-2 que debe evaluarse frente a la version de 4 bits en cada caso de uso.

## Limitaciones y advertencias

- Checkpoint experimental: el propio autor lo etiqueta como experimental y la cuantizacion a 2,5 bpw introduce perdida de calidad medible (perplejidad de 348,23 en WikiText-2).
- Sesgos conocidos: no disponibles en la informacion proporcionada; deben evaluarse en la model card del modelo base de Google.
- Riesgo de alucinacion: no cuantificado para este checkpoint; la cuantizacion agresiva puede incrementarlo respecto al modelo original.
- Limitaciones de contexto e idioma: no disponibles; la longitud de contexto y los idiomas soportados no se documentan en esta ficha.
- Restricciones de licencia: hereda la Gemma License, que impone terminos de uso, obligaciones de atribucion y restricciones de uso comercial que deben revisarse antes de desplegar el modelo en produccion.
- Dependencia de hardware: solo funciona en Apple Silicon con MLX; no es portable a CUDA ni a otros backends sin conversion.
- Soporte limitado: 109 descargas y 0 likes, mantenido por un autor individual, sin garantias de mantenimiento ni soporte.
- No se recomienda su uso en produccion sin una evaluacion propia de calidad, latencia y robustez frente al modelo base sin cuantizar.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/gemma-4-26B-A4B-it-QTIP-2.5bpw-MLX
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio del modelo base QAT 4-bit usado en la reproduccion: https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-4bit
- Basalt (repositorio): https://github.com/goodmai/basalt
- Basalt v0.11.0 (release): https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Basalt (sitio web): https://bas-alt.vercel.app
- Lanzador Basalt en Hugging Face Spaces: https://goodmai-run-with-basalt.static.hf.space/?model=goodmai%2Fgemma-4-26B-A4B-it-QTIP-2.5bpw-MLX&role=chat
