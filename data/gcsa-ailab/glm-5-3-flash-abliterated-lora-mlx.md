# GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA-MLX

## Resumen

GLM-5.3-Flash-Abliterated-LoRA-MLX es un paquete de adaptadores LoRA publicado por GCSA-AiLab sobre el modelo base zai-org/GLM-5.3-Flash, un modelo multimodal de Z.ai de 320.000 millones de parametros totales con 18.000 millones activos por token. El adaptador modifica el comportamiento de rechazo (refusal) del modelo base y se distribuye en formato MLX para su uso en Apple Silicon, en dos variantes (V1 y V2) que difieren en la distribucion de capas editadas.

El modelo base destaca por ser el primer GLM-5 entrenado de forma nativa en multiples modalidades (texto, imagen y video como entrada, texto como salida), con unos 30 billones de tokens multimodales de preentrenamiento, atencion dispersa y lineal para reducir el coste de entradas largas, y tres niveles de esfuerzo de razonamiento. El repositorio contiene unicamente los pesos del adaptador (0,6 GB), no el modelo completo.

Es relevante para desarrolladores que necesiten evaluar el impacto de ajustes de seguridad sobre el comportamiento del modelo, o que quieran ejecutar el modelo base con adaptadores ligeros en hardware Apple. Al tratarse de un derivado no oficial y experimental, su uso en produccion exige validacion propia de seguridad y cumplimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base): 45 capas, cada capa MoE con 8 de 288 expertos enrutados mas 1 experto compartido; atencion dispersa y lineal |
| Parametros totales | 320B (modelo base); adaptador LoRA: V1 143.927.296, V2 138.618.880 |
| Parametros activos | 18B por token (modelo base) |
| Longitud de contexto | Hasta 1.048.576 tokens en la configuracion original del modelo base |
| Tipos de cuantizacion | No disponible (el repositorio solo contiene adaptadores en formato MLX) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Adaptadores LoRA en formato MLX (PEFT LoRA, rank 1) |

## Arquitectura y entrenamiento

El modelo base GLM-5.3-Flash emplea una arquitectura transformer de mezcla de expertos (MoE) con 45 capas. Cada capa MoE enruta cada token a 8 de 288 expertos mas un experto compartido, lo que da 320B parametros totales y 18B activos por token. Incorpora atencion dispersa y atencion lineal para reducir el coste computacional de entradas largas, y su preentrenamiento utilizo aproximadamente 30 billones de tokens multimodales (texto, imagen y video). Dispone de tres niveles de esfuerzo de razonamiento configurables.

El adaptador objeto de esta ficha es un LoRA de rango 1 en formato MLX que modifica el comportamiento de rechazo del modelo base. Se publican dos versiones, V1 y V2, con distinta distribucion de las capas editadas; el autor recomienda fijar prompt y parametros de muestreo y comparar que detalles preservan el modelo base, V1 y V2 frente a los objetivos de evaluacion. No se dispone de informacion sobre el dataset de entrenamiento del adaptador, el proceso de RLHF/DPO del modelo base ni detalles adicionales del ajuste.

## Capacidades

- Generacion de texto a partir de entradas multimodales: texto, imagenes y video (capacidad heredada del modelo base).
- Generacion de codigo y planificacion de secuencias de llamadas a herramientas (tool calling) para aplicaciones.
- Tres niveles de esfuerzo de razonamiento configurables en el modelo base.
- Procesamiento de contexto muy largo (hasta 1.048.576 tokens en la configuracion original).
- Ajuste experimental del comportamiento de rechazo mediante los adaptadores V1 y V2, pensado para comparar respuestas entre variantes.
- Capacidades multilingues: no disponible (no se especifican idiomas soportados).

## Casos de uso

- Evaluacion comparativa de seguridad: fijar un mismo prompt y configuracion de muestreo y ejecutar el modelo base, V1 y V2 para medir que informacion se preserva y como cambia el comportamiento de rechazo, como propone el autor del adaptador.
- Analisis de documentos largos con imagenes: el modelo base admite hasta 1.048.576 tokens de contexto y entrada de imagenes, lo que permite procesar informes extensos con figuras en una sola pasada.
- Generacion de codigo asistida por capturas o video: el modelo base puede interpretar imagenes y video para escribir codigo o describir interfaces, util en tareas de prototipado a partir de material visual.
- Planificacion de agentes con tool calling: el modelo base planifica secuencias de llamadas a herramientas, adecuado para orquestar flujos multi-paso en aplicaciones.
- Investigacion sobre alineacion y refusal: los adaptadores de rango 1 permiten estudiar como cambios minimos en capas concretas afectan al comportamiento de rechazo sin reentrenar el modelo.
- Despliegue en Apple Silicon: el formato MLX del adaptador facilita cargar el modelo base y aplicar el LoRA en equipos con chips Apple, para pruebas locales de inferencia.
- Comparacion de variantes de adaptador en pipelines de evaluacion: V1 y V2 permiten seleccionar la version que mejor se ajuste a los objetivos de evaluacion antes de integrarla en un flujo de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio contiene solo adaptadores (0,6 GB); el modelo base de 320B parametros totales y 18B activos requiere hardware muy superior al de una GPU de consumo para inferencia completa en precision alta.
- VRAM estimada: no disponible en la informacion proporcionada; depende de la cuantizacion del modelo base y del soporte MLX.
- GPU recomendadas: no disponible; el formato MLX apunta a Apple Silicon (chips de la serie M), aunque no se detallan modelos concretos.
- Cabe en GPU de consumo: no disponible; con 320B parametros totales no es viable en GPUs de consumo sin cuantizacion agresiva y el modelo base no se incluye en el repositorio.
- Opciones de despliegue: MLX para Apple Silicon (formato del adaptador); otras opciones como vLLM, llama.cpp, Ollama o TGI no estan documentadas en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GLM-5.3-Flash-Abliterated-LoRA-MLX (este) | Adaptador LoRA rango 1 sobre base de 320B (18B activos) | 1.048.576 tokens (base) | MIT | Hugging Face, solo adaptador MLX |
| zai-org/GLM-5.3-Flash (modelo base) | 320B totales, 18B activos | 1.048.576 tokens | MIT | Hugging Face, modelo oficial |
| Otras alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables adicionales en la documentacion proporcionada.

## Limitaciones y advertencias

- El adaptador modifica experimentalmente el comportamiento de rechazo del modelo base, lo que puede alterar las salvaguardas de seguridad; es obligatorio validar las salidas y las medidas de seguridad antes de usarlo.
- Es un derivado no oficial de la comunidad (GCSA-AiLab), no publicado por Z.ai; no hay garantias de soporte ni de calidad del ajuste.
- Solo contiene adaptadores LoRA; requiere descargar y cargar por separado un modelo base compatible.
- El formato MLX limita el despliegue a entornos Apple Silicon; no se documentan otros formatos.
- No se especifican idiomas soportados ni datos de benchmarks, por lo que no se puede evaluar su rendimiento relativo con cifras.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Restricciones de licencia: licencia MIT, pero se debe cumplir tambien los terminos de la licencia upstream del modelo base.
- Uso en produccion: al tratarse de un ajuste experimental de seguridad, no se recomienda su despliegue sin una evaluacion propia exhaustiva y sin verificar el cumplimiento legal aplicable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA-MLX
- Modelo base oficial: https://huggingface.co/zai-org/GLM-5.3-Flash
- Configuracion oficial del modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash/blob/main/config.json
- Documentacion de Z.ai: https://docs.z.ai/guides/vlm/glm-5.3-flash
- Licencia upstream: https://huggingface.co/zai-org/GLM-5.3-Flash/blob/main/LICENSE
- Guia en ingles: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA-MLX/blob/main/docs/en.md
- Detalles tecnicos en ingles: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA-MLX/blob/main/docs/technical-en.md
- Carpeta V1: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA-MLX/tree/main/V1
- Carpeta V2: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA-MLX/tree/main/V2
