# DavidAU/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo multimodal de tipo image-text-to-text publicado por el usuario DavidAU en Hugging Face, construido como un fine-tune del modelo base Qwen/Qwen4-35B-A3B. Por la nomenclatura del identificador (35B-A3B) se trata de una arquitectura de mezcla de expertos (MoE) con aproximadamente 35 mil millones de parametros totales y unos 3 mil millones de parametros activos por token, aunque el autor no detalla estos datos en la model card. El repositorio se creo el 4 de diciembre de 2026 y, en el momento de la consulta, registra 0 descargas y 1 like, con un tamano de repositorio de 0.0 GB, lo que indica que los pesos aun no se han subido o el repo esta vacio.

La model card se presenta como una "vitrina rapida" de las capacidades del modelo y anuncia que el repositorio se actualizara mas adelante con cuantizaciones especializadas bajo la etiqueta "Turbo Brilliance 2.0 50X, AGI". El autor muestra un ejemplo de generacion en el que el modelo, a partir de un prompt sobre el diseno de un reactor de fusion, produce de forma autonoma graficos PNG, HTML y PDF mediante multiples llamadas a herramientas sin intervencion del usuario, ejecutandose con una cuantizacion Q4_K_M en una GPU RTX 5090 con 70k de contexto y mas de 190 tokens por segundo.

La relevancia de esta ficha es limitada por la escasez de informacion tecnica verificable: no hay datos de entrenamiento, benchmarks, idiomas ni especificaciones formales en la model card. Se trata, por tanto, de una publicacion preliminar de un fine-tune comunitario sobre un modelo base de Qwen, y cualquier evaluacion en produccion deberia hacerse contra el modelo base original y no contra este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) inferida del identificador 35B-A3B; no confirmada en la model card |
| Parametros totales | 35B (inferido del nombre; no confirmado) |
| Parametros activos | 3B (inferido del nombre; no confirmado) |
| Longitud de contexto | 70k tokens en el ejemplo de la model card; maximo oficial no disponible |
| Tipos de cuantizacion | Q4_K_M mencionada en el ejemplo; el autor anuncia futuras cuantizaciones "Turbo Brilliance 2.0 50X, AGI" |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 0.0 GB; se mencionan builds GGUF de Q4_K_M generados localmente) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Por el identificador "35B-A3B" y la practica habitual de la familia Qwen, cabe inferir una arquitectura transformer con mezcla de expertos (MoE) de aproximadamente 35B parametros totales y 3B activos, pero esta informacion no esta confirmada en la documentacion proporcionada. El pipeline declarado es image-text-to-text, lo que implica capacidades multimodales de entrada (imagenes y texto), aunque no se detalla el codificador visual ni la estrategia de fusion de modalidades.

Respecto al entrenamiento, no se especifican el numero de tokens, la composicion del dataset, ni si hubo fases de RLHF, DPO o fine-tuning supervisado. El autor indica que el modelo es un fine-tune del base Qwen/Qwen4-35B-A3B, pero no documenta el proceso de ajuste. La unica innovacion tecnica mencionada de forma explicita es el uso de multiples llamadas a herramientas de forma autonoma para generar artefactos (PNG, HTML, PDF) durante la inferencia, lo que sugiere un soporte robusto de tool calling y razonamiento multi-paso, aunque no se aportan detalles de como se entreno esa capacidad.

## Capacidades

- Generacion de texto y razonamiento multi-paso, segun el ejemplo de la model card.
- Capacidades multimodales de entrada image-text-to-text (pipeline declarado).
- Tool calling / function calling: el ejemplo muestra multiples llamadas a herramientas sin intervencion del usuario.
- Generacion autonoma de artefactos: imagenes PNG, documentos HTML autocontenidos y PDF.
- Razonamiento agentico de extremo a extremo para tareas complejas de planificacion y produccion de documentos.
- Capacidades multilingues: no disponibles.
- Modo thinking explicito: no disponible (la model card no menciona etiquetas think).

## Casos de uso

- Generacion automatizada de informes tecnicos: el modelo puede producir documentos estructurados con tablas, graficos y secciones de pros/contras a partir de un prompt unico, como demuestra el ejemplo del reactor de fusion, lo que lo hace adecuado para informes de I+D y documentacion de ingenieria.
- Creacion de artefactos web autocontenidos: genera HTML con imagenes embebidas y lo exporta a PDF, util para prototipos de dashboards, propuestas comerciales o material formativo sin intervencion manual.
- Agentes autonomos con tool calling: su capacidad de encadenar llamadas a herramientas permite construir pipelines de automatizacion documental (por ejemplo, recopilar datos, generar graficos y ensamblar un PDF final) en entornos de investigacion.
- Asistencia multimodal en analisis de documentos: al aceptar entradas image-text, puede emplearse para extraer informacion de capturas, diagramas o figuras y combinarla con texto para generar resumenes tecnicos.
- Generacion de contenido educativo con soporte visual: util para producir explicaciones con tablas y diagramas generados, orientado a plataformas de e-learning que necesiten material grafico bajo demanda.
- Prototipado rapido de soluciones de ingenieria: el ejemplo de diseno de un reactor de fusion sugiere su uso en fases exploratorias de diseno conceptual, donde se requiere cubrir alternativas tecnologicas, ventajas y desventajas de forma estructurada.
- Despliegue en hardware de consumo: segun el autor, corre en una RTX 5090 con cuantizacion Q4_K_M y 70k de contexto a mas de 190 t/s, lo que lo hace viable para estaciones de trabajo individuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento aportado por el autor es cualitativo: mas de 190 tokens por segundo con cuantizacion Q4_K_M en una RTX 5090 con 70k de contexto, medido en una unica generacion de demostracion. No se comparan resultados con MMLU, HumanEval, GSM8K ni otros conjuntos estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo MoE de 35B totales en Q4_K_M requiere del orden de 20-24 GB de VRAM para los pesos, mas el overhead de contexto (70k tokens anadidos elevan sustancialmente el consumo de KV cache).
- GPU recomendadas: el autor reporta ejecucion en una RTX 5090; para el modelo completo en precision alta se requeririan GPUs de datacenter como A100 80GB o H100.
- Cabe en GPU de consumo: si, segun el autor, en una RTX 5090 con Q4_K_M. En GPUs con menos VRAM (por ejemplo, RTX 4090 de 24 GB) el margen seria muy ajustado y probablemente requiera cuantizaciones mas agresivas u offloading.
- Opciones de despliegue: Unsloth Studio (mencionado por el autor), llama.cpp/Ollama para GGUF, y previsiblemente vLLM o TGI para pesos completos, aunque no se confirman en la model card.
- Latencia y throughput: mas de 190 t/s con Q4_K_M en RTX 5090 a 70k de contexto, segun el ejemplo del autor.

## Comparativa con modelos similares

No disponible. La model card no proporciona comparaciones con otros modelos, y la informacion publica sobre el modelo base Qwen/Qwen4-35B-A3B no se incluye en los datos proporcionados. Como referencia estructural, cabria compararlo con otros MoE de la familia Qwen y con alternativas abiertas de tamano similar, pero no se dispone de datos verificables para construir la tabla.

## Limitaciones y advertencias

- El repositorio tiene 0.0 GB y 0 descargas: los pesos pueden no estar disponibles o el repo estar incompleto, lo que impide su uso directo.
- La model card es una vitrina promocional sin documentacion tecnica: no hay datos de entrenamiento, evaluacion ni limitaciones declaradas.
- Riesgo de alucinacion no evaluado: el ejemplo de generacion de un reactor de fusion no garantiza correccion tecnica de los contenidos producidos.
- Idiomas soportados no especificados: no se puede asegurar un rendimiento adecuado en castellano.
- Licencia Apache 2.0 declarada, lo que permite uso comercial, pero al ser un fine-tune comunitario conviene verificar la licencia del modelo base Qwen subyacente antes de desplegarlo en produccion.
- El autor anuncia cuantizaciones "Turbo Brilliance 2.0 50X, AGI" sin especificar metodologia; no hay garantia de que mantengan la calidad del modelo original.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- El rendimiento reportado (190+ t/s, 70k contexto) proviene de una unica prueba no reproducible con hardware especifico.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DavidAU/Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfil del autor: https://huggingface.co/DavidAU
- Ejemplo PDF generado: https://huggingface.co/DavidAU/Qwen4-35B-A3B/blob/main/HELIOS_Fusion_Reactor.pdf
- Ejemplo HTML generado: https://huggingface.co/DavidAU/Qwen4-35B-A3B/blob/main/HELIOS_Fusion_Reactor.html
