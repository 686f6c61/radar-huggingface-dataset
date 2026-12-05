# aakashdandekar2006/Qwen-Coli-1.5B

## Resumen

Qwen-Coli-1.5B es un modelo de lenguaje especializado en optimización de codones para *Escherichia coli*, desarrollado por el usuario aakashdandekar2006. Se trata de un fine-tuning mediante LoRA sobre Qwen/Qwen2.5-Coder-1.5B-Instruct, cuyos pesos han sido fusionados completamente en los pesos base de 16 bits (bfloat16), de modo que el repositorio contiene el modelo completo y no requiere PEFT ni el modelo base por separado.

El modelo aborda un problema concreto de biología sintética: la traducción inversa de secuencias proteicas a ADN optimizado para expresión heteróloga en *E. coli*. Frente a las heurísticas clásicas basadas en maximizar el índice de adaptación de codones (CAI) mediante tablas de consulta estáticas, Qwen-Coli pretende generar secuencias que eviten el agotamiento de pools de tRNA, preserven la cinética de plegamiento co-traduccional, relajen la estructura secundaria del 5' TIR y eviten motivos deletéreos como sitios Shine-Dalgarno internos o promotores crípticos.

Con 1.543.714.304 parámetros reales (aproximadamente 1,54 mil millones) y un tamaño de repositorio de 3,1 GB, es un modelo compacto orientado a inferencia local. La licencia es Apache 2.0 y el idioma declarado es inglés. No se han publicado resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2), fine-tuning con LoRA fusionado en pesos bfloat16 |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; al ser safetensors en bfloat16, es compatible con cuantizaciones estándar de la librería transformers (no confirmado por el autor) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, bfloat16) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-Coder-1.5B-Instruct, un transformer causal decoder-only con aproximadamente 1,54 mil millones de parámetros. Sobre esta base se aplicó un fine-tuning con LoRA orientado a la tarea de optimización de codones para *E. coli*, y posteriormente los adaptadores se fusionaron en los pesos del transformer en precisión bfloat16, dando lugar a un checkpoint monolítico listo para inferencia estándar con transformers.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO adicionales. El autor describe la motivación biológica del entrenamiento: corregir las deficiencias de las heurísticas clásicas de optimización de codones, incluyendo el agotamiento de pools de aminoacil-tRNA, la pérdida de checkpoints cinéticos de plegamiento en fronteras de dominio, la estabilidad termodinámica del 5' TIR (región -30 a +30 nt respecto al codón de inicio) y la introducción inadvertida de sitios Shine-Dalgarno internos o promotores crípticos. No se documentan innovaciones de decodificación especulativa ni mecanismos de atención lineal.

## Capacidades

- Traducción inversa de secuencias de aminoácidos a secuencias de nucleótidos optimizadas para *E. coli*.
- Optimización de codones sensible al contexto, orientada a expresión heteróloga y cinética equilibrada de tRNA.
- Preservación de la cinética de plegamiento co-traduccional mediante el uso estratégico de codones lentos en fronteras de dominio, bisagras y uniones de bucle.
- Relajación de la estructura secundaria del 5' TIR para favorecer la iniciación de la traducción.
- Evitación de motivos deletéreos: sitios Shine-Dalgarno internos y promotores crípticos.
- Conciencia de exclusión de sitios de clonaje y compatibilidad con cepas de expresión estándar (*BL21(DE3)*, *K-12*, *Rosetta*, *DH5α*).
- Generación de texto conversacional e inferencia mediante pipelines estándar de transformers.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Diseño de construcciones para expresión heteróloga en *E. coli*: el modelo recibe una secuencia proteica y devuelve una secuencia nucleotídica optimizada, pensada para cepas como *BL21(DE3)* o *K-12*, reduciendo el trabajo de diseño manual previo a la síntesis.
- Sustitución de pipelines basados en tablas de CAI: en flujos bioinformáticos existentes, Qwen-Coli puede integrarse como paso de optimización que evita el agotamiento de tRNA y los artefactos de motivos que las tablas estáticas introducen.
- Ingeniería de proteínas recombinantes: para proteínas propensas a formar cuerpos de inclusión, el modelo puede generar secuencias con codones lentos posicionados en fronteras de dominio para favorecer el plegamiento nativo.
- Ajuste de la región de iniciación de la traducción: en construcciones con baja expresión pese a alto CAI, el modelo permite relajar la estructura secundaria del 5' TIR y preservar el sitio de unión al ribosoma.
- Prototipado rápido en laboratorio seco: con un modelo de 1,5B parámetros y pesos safetensors, se puede ejecutar localmente para generar y comparar candidatos antes de validación húmeda.
- Docencia y formación en biología sintética: la interfaz Gradio asociada permite experimentar con traducción inversa y optimización de codones en un entorno interactivo de streaming.
- Integración en asistentes conversacionales de biología computacional: al conservar la base instruct de Qwen2.5-Coder, puede mantener diálogos multi-turno sobre secuencias y decisiones de diseño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 3,1 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, en torno a 4-6 GB según longitud de contexto y lote.
- VRAM estimada en cuantización de 8 bits: aproximadamente 1,6-2 GB para pesos.
- VRAM estimada en cuantización de 4 bits: aproximadamente 0,8-1,2 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bfloat16; A100, H100 o L40S para despliegues con concurrencia; RTX 4090, RTX 3090, RTX 4070 Ti o superiores para uso local.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4070, RTX 4080 y RTX 4090, así como en GPUs de 8 GB con cuantización.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag endpoints_compatible), llama.cpp y Ollama si se generan pesos GGUF (no confirmado por el autor), vLLM para servir con throughput alto (no confirmado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Coli-1.5B | 1,54B | No disponible | Optimización de codones para *E. coli* | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct | 1,54B | No disponible en la información proporcionada | Código y propósito general | Apache 2.0 | Hugging Face |
| Herramientas clásicas de optimización de codones (p. ej., tablas CAI) | No aplica | No aplica | Optimización basada en heurísticas estáticas | Variable | Diversas |

La comparación con alternativas especializadas en optimización de codones basadas en modelos de lenguaje no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta evaluación experimental en laboratorio húmedo; las afirmaciones sobre mejora de expresión, plegamiento o cinética de tRNA son motivaciones de diseño, no resultados validados publicados.
- Riesgo de alucinación: como modelo generativo, puede producir secuencias plausibles pero biológicamente inválidas o no óptimas; se requiere validación computacional (verificación de marco abierto, motivos prohibidos, estructura secundaria) antes de cualquier síntesis.
- Sesgos conocidos: no documentados en la información disponible.
- Limitaciones de contexto: la longitud de contexto no está especificada; secuencias proteicas largas podrían exceder la ventana efectiva.
- Idioma: el modelo está declarado únicamente para inglés, lo que limita su uso en interacción en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre idoneidad para producción biotecnológica regulada.
- El modelo está especializado en *E. coli*; su uso con otros organismos anfitrión no está respaldado por la documentación.
- La fecha de creación del repositorio (2026-11-10) y el escaso número de descargas (183) y likes (0) sugieren un modelo reciente y con poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aakashdandekar2006/Qwen-Coli-1.5B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Interfaz Gradio local: https://github.com/aakashdandekar/Qwen-Coli-1.5B-Gradio/tree/main
- Librería transformers: https://github.com/huggingface/transformers
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
