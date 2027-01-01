# GeneralReasoning/Relic-Y2K-20B-Pheno

## Resumen

Relic-Y2K-20B-Pheno es un modelo de lenguaje de 20.356 millones de parametros (arquitectura transformer densa, 50 capas) desarrollado por General Reasoning, con un corte de conocimiento fijado el 31 de diciembre de 1999. Es la version intermedia de la familia Relic-Y2K-20B: parte de Relic-Y2K-20B-Base (pre-entrenado exclusivamente con texto anterior al ano 2000) y se somete a una fase de "pheno-training" o mid-training de 28.200 millones de tokens adicionales para dotarlo de capacidades de razonamiento, codigo, uso de herramientas y contexto extendido sin introducir conocimiento posterior a 1999.

La propuesta es inusual: separa el "genotipo" (el texto historico disponible antes de 2000) del "fenotipo" (la habilidad de programar o razonar, que en 1999 existia aunque el corpus abierto fuera escaso). Para ello, el autor genera trazas agénticas con modelos modernos sobre problemas pre-2000, filtradas contra anacronismos y conocimiento post-2000. El resultado es un modelo que razona como uno moderno pero cuya base factual termina en 1999, relevante para investigacion sobre leakage temporal, evaluacion de modelos sin contaminacion y experimentos de alineacion sobre bases controladas.

Pheno no ha recibido post-training con RL, por lo que esta pensado como base fuerte o punto de partida para fine-tuning, no como modelo de conversacion. Publicado bajo licencia Apache 2.0 en Hugging Face, con 0 descargas y 4 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (estilo Qwen3) |
| Parametros totales | 20.356.438.400 (20B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en bfloat16; el repo usa safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, custom_code) |
| Capas | 50; cada quinta capa con atencion global y las otras cuatro con ventana deslizante de 1.024 tokens |
| Atencion | 64 cabezas de consulta, 8 cabezas clave-valor (GQA), dimension de cabeza 128, RMSNorm en q/k |
| RoPE base | 1.000.000 en capas globales, 10.000 en capas de ventana deslizante |
| Vocabulario | 131.072 tokens |
| Precision | bfloat16 |
| Corte de conocimiento | 31 de diciembre de 1999 |
| Etapa de entrenamiento | Pre-entrenamiento y mid-training (checkpoint final de mid-training) |
| Tamano del repo | 40,7 GB |
| Modelo base | GeneralReasoning/Relic-Y2K-20B-Base |

## Arquitectura y entrenamiento

El modelo sigue un diseno transformer decoder-only denso de 50 capas con atencion hibrida: cada quinta capa atiende de forma global y las cuatro intermedias utilizan una ventana deslizante de 1.024 tokens. La atencion emplea GQA con 64 cabezas de consulta y 8 de clave-valor (dimension 128) y RMSNorm aplicado a q y k. Las bases de RoPE difieren segun el tipo de capa (1.000.000 en las globales, 10.000 en las de ventana deslizante), y el vocabulario es de 131.072 tokens. Los pesos se distribuyen en bfloat16.

El entrenamiento se estructuro en dos fases. La primera (pre-entrenamiento, que da lugar a Relic-Y2K-20B-Base) usa un billon de tokens de texto filtrado por calidad escrito antes de 2000: libros de dominio publico, contenido web temprano, documentos gubernamentales, literatura cientifica de acceso abierto y codigo fuente, con mayor muestreo de material mas reciente para enfatizar el lenguaje de los noventa. La segunda (mid-training, que produce este modelo) anade 28.200 millones de tokens: 6.200 millones de trazas agénticas, 7.600 millones de replay del pre-entrenamiento y el resto corpus de alta calidad no visto. La longitud de contexto crece en tres pasos: 4.096, 36.864, 69.632 y 131.072 tokens.

Las trazas agénticas provienen de modelos modernos resolviendo problemas de matematicas y tareas de codigo pre-2000 construidas a partir de commits reales de codigo abierto, ejecutadas en sandboxes configurados como en 1999. Se filtraron anacronismos y conocimiento post-2000 (examenes posteriores, caracteristicas de versiones futuras, estilo de codigo moderno). Se permitio deliberadamente una unica excepcion: el formato Markdown, inexistente en 1999, para que las respuestas se rendericen bien en interfaces de chat. El autor reporta defensas contra leakage en el pre-entrenamiento (fechas de registros fuente, clasificador de texto post-1999, busqueda de terminos inexistentes antes de 2000 y auditorias manuales) y tras el mid-training: las generaciones con terminos post-1999 bajaron del 1,5% al 0,5% y el recuerdo de hechos posteriores a 2000 del 7,9% al 2,8%.

## Capacidades

- Generacion de texto en ingles con corte de conocimiento estricto en 1999.
- Razonamiento matematico y resolucion de problemas, entrenado con trazas agénticas sobre problemas pre-2000.
- Generacion de codigo en estilos y versiones de lenguaje compatibles con 1999, con sandboxes emulados de esa epoca.
- Uso de herramientas (tool calling) y formato de chat: el modelo ha visto el formato de chat y de herramientas durante el mid-training.
- Razonamiento multi-paso y trazas agénticas (sin RL posterior).
- Contexto largo de 131.072 tokens, ampliado en tres etapas durante el mid-training.
- Formato Markdown en las respuestas (excepcion deliberada al filtro de anacronismos).
- Capacidades multilingues: solo ingles declarado.
- Sin capacidades de vision ni audio mencionadas en la informacion disponible.

## Casos de uso

- Investigacion sobre leakage temporal: sirve como base controlada con corte en 1999 para medir cuanto conocimiento posterior se filtra en modelos modernos o en pipelines de evaluacion; el autor ya reporta metricas de leakage antes y despues del mid-training.
- Punto de partida para post-training propio: al haber visto formato de chat y herramientas pero no RL, es adecuado para experimentos de SFT, DPO o RL sobre una base con distribucion de datos historica conocida.
- Evaluacion de contaminacion en benchmarks: al no haber visto datos posteriores a 1999, permite comprobar que preguntas de benchmarks modernos no estaban en el corpus de entrenamiento.
- Generacion de codigo retrocompatible: para tareas que requieren sintaxis y practicas de lenguajes tal como existian antes de 2000 (por ejemplo, mantenimiento de sistemas legacy o simulacion de entornos historicos).
- Razonamiento matematico sobre problemas pre-2000: util en estudios comparativos entre modelos con distinto corte temporal usando el mismo conjunto de problemas.
- Estudio de alineacion y comportamiento agéntico: las trazas de mid-training permiten analizar como se transfieren habilidades agénticas sin conocimiento contemporaneo, y como afecta el filtrado de anacronismos al estilo de respuesta.
- Base para modelos "point-in-time" personalizados: replicar la receta pheno-training con otros cortes temporales o dominios, partiendo de este checkpoint como referencia de arquitectura y configuracion.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluacion propia del autor salvo los de Llama 2 13B, cuyas cifras de GSM8K, MATH, HumanEval y MBPP son publicadas; la puntuacion de MATH de Relic es sobre el subconjunto MATH-500):

| Benchmark | Relic-Y2K-20B-Pheno | Talkie 13B | Llama 2 13B | Llama 3 8B | Qwen3.5 9B | Gemma 4 12B |
|---|---:|---:|---:|---:|---:|---:|
| Texto de entrenamiento | pre-2000 | pre-1931 | moderno | moderno | moderno | moderno |
| MMLU | 54,5 | 27,6 | 55,3 | 65,5 | 72,1 | 74,1 |
| ARC-Easy | 81,4 | 66,1 | 85,4 | 85,4 | 89,9 | 89,6 |
| ARC-Challenge | 55,0 | 41,0 | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye el resto de filas de la tabla de evaluacion (GSM8K, MATH, HumanEval, MBPP y otros). No se han publicado mas resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia por tamano, en bfloat16 los 20.356 millones de parametros ocupan aproximadamente 40,7 GB de pesos (coincide con el tamano del repo), por lo que se necesita al menos una GPU de 48 GB o repartir el modelo entre varias GPUs.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para bfloat16 a contexto largo (131.072 tokens incrementan notablemente el consumo de KV cache).
- GPU de consumo: en bfloat16 no cabe en una RTX 4090 (24 GB); seria necesaria cuantizacion a 8 o 4 bits, cuyos formatos exactos no estan detallados en la informacion disponible.
- Opciones de despliegue: la model card solo indica libreria transformers con custom_code; los tags del Hub incluyen text-generation-inference y endpoints_compatible. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Corte temporal | MMLU | Licencia | Disponibilidad |
|---|---:|---:|---|---:|---|---|
| Relic-Y2K-20B-Pheno | 20B (denso) | 131.072 | 1999 | 54,5 | Apache 2.0 | Hugging Face (GeneralReasoning) |
| Relic-Y2K-20B-Base | 20B (denso) | 4.096 | 1999 (solo pre-2000) | no disponible | Apache 2.0 | Hugging Face |
| Relic-Y2K-20B-Chat | 20B (denso) | 131.072 | 1999 | no disponible | Apache 2.0 (no confirmado en la informacion) | Hugging Face |
| Talkie 13B | 13B | no disponible | 1931 | 27,6 | no disponible | no disponible |
| Llama 3 8B | 8B | no disponible | moderno | 65,5 | no disponible | no disponible |

Dentro de la propia familia, Base prioriza un corte estricto (solo texto pre-2000) para investigacion, Pheno anade habilidades (codigo, matematicas, herramientas, contexto largo) para ser punto de partida de fine-tuning, y Chat anade RL en 74 entornos para conversacion y uso agéntico. Frente a Talkie 13B, el otro modelo historico de la comparativa, Relic-Y2K-20B-Pheno obtiene 54,5 en MMLU frente a 27,6, aunque con un corte temporal mas reciente (1999 frente a 1931) y el doble de parametros.

## Limitaciones y advertencias

- No es un modelo "vintage" estricto: parte de sus datos de mid-training fueron generados por modelos modernos (filtrados contra anacronismos), por lo que puede contener sesgos o estilos modernos residuales. Solo Relic-Y2K-20B-Base se entrena exclusivamente con texto pre-2000.
- Sin post-training con RL: no esta optimizado para conversacion; el propio autor recomienda Relic-Y2K-20B-Chat para chat y tareas agénticas.
- Corte de conocimiento en 1999: cualquier pregunta sobre hechos posteriores dependera de conjeturas; el autor reporta un 2,8% de recuerdo de hechos post-2000 (algunos adivinables sin conocerlos).
- Leakage residual medido: un 0,5% de generaciones usa terminos post-1999 segun las pruebas del autor, lo que puede ser critico en estudios que exijan un corte absoluto.
- Markdown como anacronismo deliberado: Pheno (y presumiblemente Chat) escribe Markdown, inexistente en 1999; no debe usarse como referencia historica de estilo de texto de la epoca.
- Solo ingles declarado; no hay soporte multilingue documentado.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar la procedencia de los datos de trazas generadas con modelos modernos si se integra en productos regulados.
- Contexto de 131.072 tokens: el coste de KV cache a esa longitud es elevado y puede limitar el despliegue en hardware de consumo.
- Modelo recien publicado (creado el 31 de diciembre de 2026, 0 descargas): sin validacion independiente de terceros en la informacion disponible.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad ni de tasas de alucinacion en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Pheno
- Modelo base: https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Base
- Modelo Chat: https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Chat
- Anuncio de la familia Relic: https://gr.inc/releases/relic
- Web del desarrollador: https://gr.inc
