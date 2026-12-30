# GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-Archive

## Resumen

Spark-X2.5-4B-Abliterixed-MLX-Archive es un archivo publico que agrupa tres cuantizaciones (4, 6 y 8 bits) en formato MLX de un derivado comunitario no oficial del modelo XHToken/Spark-X2.5-4B, publicado por GCSA-AiLab. El modelo base es un transformer denso de unos 4,11B de parametros en BF16, con 36 capas (27 de atencion de ventana deslizante y 9 de atencion completa) y una ventana de contexto nativa de hasta 1.048.576 tokens.

La modificacion principal respecto al original es la aplicacion de "abliterix", una tecnica de ablacion de direcciones de rechazo en los pesos que reduce la tendencia del modelo a negarse a responder. Esto lo convierte en una variante experimental orientada a investigacion sobre comportamiento de rechazo y alineacion, no a un modelo listo para produccion.

Es relevante para desarrolladores que trabajan en Apple Silicon (unico entorno donde se ejecuta MLX) y necesitan ejecutar localmente un modelo de 4B con contexto muy largo y cuantizacion agresiva, pero tambien como caso de estudio de los riesgos de publicar derivados sin las salvaguardas del modelo original. El repositorio ocupa 22,4 GB e incluye instrucciones para descargar solo una de las tres variantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso; 36 capas (27 de atencion de ventana deslizante + 9 de atencion global) |
| Parametros totales | Aproximadamente 4,11B (BF16, segun el modelo original) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1.048.576 tokens nativos (upstream); el contexto usable depende de la variante, el runtime y la memoria |
| Tipos de cuantizacion | 8 bits, 6 bits y 4 bits (MLX) |
| Idiomas soportados | No disponible en esta ficha; el modelo original declara mas de 200 idiomas |
| Licencia | Apache-2.0 (heredada del modelo original) |
| Formato de pesos | safetensors en formato MLX |
| Pipeline | text-generation |
| Tamano del repositorio | 22,4 GB (coleccion completa) |
| Modelo base | XHToken/Spark-X2.5-4B |

## Arquitectura y entrenamiento

El modelo subyacente emplea un transformer denso de 36 capas con un patron hibrido de atencion: una capa de atencion global tras cada tres capas de atencion de ventana deslizante. Este diseno reduce el coste computacional del procesamiento de documentos largos manteniendo acceso global periodico al contexto, lo que hace viable la ventana declarada de 1.048.576 tokens en un modelo de 4,11B de parametros.

Segun la model card upstream, el entrenamiento del modelo original uso aproximadamente 20 billones de tokens de preentrenamiento, seguido de aprendizaje por refuerzo y destilacion multi-profesor enfocada en razonamiento, programacion, seguimiento de instrucciones y uso de herramientas. No se detallan en la informacion disponible la composicion del dataset, ni si se aplicaron tecnicas concretas como RLHF o DPO, ni los detalles del proceso de destilacion.

La modificacion "abliterix" realizada por GCSA-AiLab no esta documentada en detalle: no se especifican que direcciones se abliteraron, con que metodo de extraccion ni con que hiperparametros. La model card solo indica que se trata de un derivado de la familia "Abliterix v24 trial 3" y advierte de que los cambios en el comportamiento de rechazo pueden alterar las salvaguardas.

## Capacidades

- Generacion de texto en formato texto a texto.
- Razonamiento, programacion y matematicas, segun las capacidades declaradas del modelo original.
- Seguimiento de instrucciones y soporte de tool calling / function calling.
- Capacidad declarada de manejar contexto de hasta 1.048.576 tokens en el modelo original.
- Multilingue: el modelo base declara cobertura de mas de 200 idiomas; la model card de este derivado no especifica si se preservan todos.
- Comportamiento de rechazo reducido respecto al modelo original por la ablacion aplicada.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo sirve para estudiar como cambia el comportamiento de rechazo tras una ablacion de direcciones, comparando respuestas con y sin la modificacion en un entorno controlado.
- Experimentacion en Apple Silicon: las variantes MLX de 4, 6 y 8 bits permiten probar un modelo de 4B con contexto largo en portatiles y equipos Mac equipados con memoria unificada, sin GPU dedicada.
- Analisis de documentos extensos: la ventana nativa de hasta 1.048.576 tokens (sujeta a memoria y runtime) permite resumir, extraer entidades y responder preguntas sobre corpus largos en una sola pasada.
- Generacion de codigo en entornos locales de desarrollo: el soporte de tool calling y las capacidades de programacion del modelo original lo hacen adecuado para autocompletado y explicacion de codigo en un editor local.
- Prototipado de agentes multi-paso: las capacidades de function calling y seguimiento de instrucciones permiten experimentar con flujos de agente en un equipo de escritorio, siempre con revision humana de las salidas.
- Evaluaciones controladas de jerarquia de pesos en LLM: como estudio de caso, permite medir el impacto de la ablacion en calidad, utilidad y sesgo frente a la version original sin modificar.
- Benchmarking de cuantizacion MLX: comparar las versiones 4, 6 y 8 bits en la misma tarea para cuantificar la perdida de calidad por bit reducido en Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni otras evaluaciones, ni comparativas cuantitativas entre las variantes de 4, 6 y 8 bits o frente al modelo original.

## Requisitos de hardware

- Runtime: MLX, orientado a Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No es compatible con CUDA ni con llama.cpp en su formato actual.
- VRAM/memoria unificada estimada para inferencia (pesos, sin contar KV cache):
  - 4 bits: aproximadamente 2-2,5 GB.
  - 6 bits: aproximadamente 3-3,5 GB.
  - 8 bits: aproximadamente 4-4,5 GB.
  - El KV cache para contexto de 1M tokens anade una cantidad no determinada en la documentacion; con contexto muy largo la memoria requerida crece de forma considerable.
- Cabe en consumer hardware Apple: si, en cualquier Mac con Apple Silicon y 8 GB o mas de memoria unificada para las variantes cuantizadas con contexto moderado. Con contexto cercano al maximo se necesita un equipo con 32-64 GB o superior.
- No hay opciones documentadas de despliegue en vLLM, TGI, Ollama o llama.cpp para esta variante MLX; los frameworks aplicables son MLX y, experimentalmente, mlx_lm.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| Spark-X2.5-4B-Abliterixed-MLX-Archive | ~4,11B | 1.048.576 tokens (upstream) | MLX, 4/6/8 bits | Apache-2.0 | Derivado no oficial, archivo comunitario |
| XHToken/Spark-X2.5-4B | ~4,11B | 1.048.576 tokens | BF16 (upstream) | Apache-2.0 | Modelo oficial de referencia |
| GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-4bit | ~4,11B | Segun runtime | MLX 4 bits | Apache-2.0 | Variante individual de esta coleccion |
| GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-6bit | ~4,11B | Segun runtime | MLX 6 bits | Apache-2.0 | Variante individual de esta coleccion |
| GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-8bit | ~4,11B | Segun runtime | MLX 8 bits | Apache-2.0 | Variante individual de esta coleccion |

Comparativa de rendimiento: no disponible. No se han publicado metricas que permitan contrastar este derivado con el modelo original ni con otras alternativas de tamano similar.

## Limitaciones y advertencias

- Seguridad reducida por diseno: la ablacion de direcciones de rechazo disminuye de forma deliberada las salvaguardas del modelo original. La model card advierte de que puede generar contenido sensible, controvertido o inapropiado.
- No apto para todos los publicos ni para entornos publicos o con menores; la model card recomienda uso en investigacion, pruebas o entornos controlados.
- No tiene garantias de seguridad por defecto: es un derivado no oficial sin optimizacion de seguridad adicional.
- Riesgo de alucinacion: no se documentan estudios de fidelidad; al tratarse de un modelo denso de 4B con ajustes por RL, se debe validar cualquier salida factual.
- La cuantizacion (4, 6 y 8 bits) introduce perdida de calidad no cuantificada; la variante de 4 bits es la mas expuesta.
- El contexto efectivo puede ser muy inferior a los 1.048.576 tokens declarados en el modelo original, en funcion de la memoria disponible, la variante y el runtime.
- Restricciones de licencia: hereda Apache-2.0, que permite uso comercial del codigo y de los pesos, pero el propio autor desaconseja el despliegue directo en produccion o en aplicaciones publicas de cara al usuario.
- Dependencia de plataforma: MLX solo se ejecuta en Apple Silicon; no hay pesos GGUF ni safetensors estandar para CUDA.
- El repositorio es un archivo de 22,4 GB; descargar la coleccion completa es innecesario y se recomienda elegir una de las variantes individuales.
- No se documentan el metodo de ablacion, los datos usados ni las versiones del entrenador, lo que limita la reproducibilidad.
- Responsabilidad legal y etica: el usuario asume las consecuencias del uso, segun la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-Archive
- Variante 4 bits MLX: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-4bit
- Variante 6 bits MLX: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-6bit
- Variante 8 bits MLX: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-8bit
- Modelo original: https://huggingface.co/XHToken/Spark-X2.5-4B
- Configuracion oficial del modelo original: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/config.json
- Licencia upstream: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/LICENSE
- Guia de uso (ingles): https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-Archive/blob/main/docs/en.md
- Guia de uso (chino simplificado): https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-Archive/blob/main/docs/zh-CN.md
- Guia de uso (chino tradicional): https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-Archive/blob/main/docs/zh-TW.md
- Guia de uso (japones): https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-Archive/blob/main/docs/ja.md
- Guia de uso (coreano): https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-Archive/blob/main/docs/ko.md
- Guia de uso (frances): https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-Archive/blob/main/docs/fr.md
- Guia de uso (portugues): https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-Archive/blob/main/docs/pt.md
- Detalles tecnicos (ingles): https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-Archive/blob/main/docs/technical-en.md
- Detalles tecnicos (chino simplificado): https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-Archive/blob/main/docs/technical-zh-CN.md
