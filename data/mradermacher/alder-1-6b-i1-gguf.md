# mradermacher/alder-1.6b-i1-GGUF

## Resumen

Alder 1.6b es un modelo de lenguaje de 1.590.731.520 parámetros (aproximadamente 1,6 mil millones) desarrollado por Udgam Labs y distribuido bajo licencia Apache 2.0. Se trata de un modelo entrenado desde cero (etiqueta "from-scratch") que incorpora capacidades de razonamiento, tool calling y contexto largo, y que según sus etiquetas está inspirado o relacionado con la familia Qwen3. La ficha que nos ocupa corresponde a la versión cuantizada en formato GGUF publicada por mradermacher, no al modelo original en safetensors.

El modelo resuelve el problema de disponer de un LLM compacto, ejecutable en hardware de consumo, que mantenga rasgos propios de modelos mayores como el razonamiento explícito y la llamada a herramientas. Su tamaño de 1,6 B de parámetros lo sitúa en la franja de modelos pequeños que pueden correr en GPU de gama media o incluso en CPU con cuantizaciones agresivas.

La relevancia actual de esta publicación radica en que mradermacher ofrece un conjunto amplio de cuantizaciones (desde IQ1_S de 0,5 GB hasta Q6_K de 1,4 GB), incluyendo variantes con imatrix, lo que permite desplegar el modelo en escenarios con restricciones severas de memoria. El repo ocupa 18,7 GB en total por acumulación de todas las variantes, pero cada fichero individual es muy ligero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetas: qwen3, from-scratch; presumiblemente transformer decoder-only) |
| Parametros totales | 1.590.731.520 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (etiqueta "long-context" sin cifra) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (con imatrix) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (modelo base en safetensors) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo. Las etiquetas de la model card indican "qwen3" y "from-scratch", lo que sugiere que Udgam Labs entrenó el modelo desde cero siguiendo un diseño inspirado en Qwen3, pero no se confirma si se trata de un transformer decoder-only estándar, ni se especifican detalles como número de capas, dimensión oculta, cabezas de atención o uso de atención lineal. Tampoco se documenta el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF, DPO u otras técnicas de alineación.

La model card de esta versión GGUF es exclusivamente la generada por mradermacher para describir el proceso de cuantización: no aporta información sobre el entrenamiento del modelo base. Sí se indica que las cuantizaciones son de tipo "weighted/imatrix", lo que implica que se calculó una matriz de importancia (imatrix) para preservar mejor la calidad en los cuantizados de baja precisión. No se documentan innovaciones técnicas como decodificación especulativa o modos de pensamiento más allá de la etiqueta "reasoning".

## Capacidades

- Generación de texto conversacional en inglés, según la etiqueta "conversational".
- Razonamiento explícito (etiqueta "reasoning"), presumiblemente con etiquetas think, aunque la model card no lo detalla.
- Tool calling / function calling, según la etiqueta "tool-calling".
- Soporte de contexto largo, según la etiqueta "long-context", sin cifra concreta disponible.
- Capacidades multilingües limitadas al inglés (idioma declarado: en).
- No se documentan capacidades de visión, audio ni otras modalidades.
- No se detalla soporte explícito para agentes multi-paso más allá de lo que implica el tool calling.

## Casos de uso

- Asistente conversacional ligero en inglés: el modelo puede gestionar diálogos multi-turno en entornos con recursos limitados, gracias a su tamaño de 1,6 B y a cuantizaciones de 1 GB o menos que caben en cualquier GPU de consumo.
- Automatización de tareas con tool calling: al soportar function calling, puede integrarse en flujos donde el modelo decide qué herramienta invocar (APIs, consultas a bases de datos) en lugar de generar la respuesta directamente.
- Razonamiento encadenado en dispositivos edge: la etiqueta "reasoning" sugiere que puede emplearse para tareas que requieren pasos intermedios de pensamiento en entornos sin acceso a la nube.
- Prototipado rápido y experimentación: al estar disponible en GGUF con 24 variantes de cuantización, es adecuado para probar pipelines de inferencia local con llama.cpp u Ollama antes de escalar a modelos mayores.
- Procesamiento de documentos largos en inglés: la etiqueta "long-context" indica que puede emplearse para resumir o extraer información de textos extensos, aunque la longitud exacta no está documentada.
- Evaluación comparativa de cuantizaciones: el conjunto de cuantizados con imatrix permite estudiar el impacto de la precisión en la calidad de salida para un modelo pequeño, útil en investigación sobre compresión de modelos.
- Despliegue en CPU: las variantes IQ1_S e IQ2 caben en menos de 1 GB y pueden ejecutarse en CPU con llama.cpp, lo que habilita su uso en servidores sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,5 GB (IQ1_S) y 1,4 GB (Q6_K) para los pesos; hay que sumar el espacio para el contexto KV, que depende de la longitud de contexto real (no documentada).
- GPU recomendadas: cualquier GPU de consumo con al menos 2 GB de VRAM puede alojar las cuantizaciones bajas; una RTX 3060, RTX 4060 o superior permite usar Q5_K_M o Q6_K con contexto amplio. Para despliegues en servidor, A100 o H100 no son necesarias dado el tamaño, pero pueden usarse para servir muchas instancias en paralelo.
- Cabe en GPU de consumo: sí, en todas las cuantizaciones, incluidas tarjetas de gama baja (GTX 1650, RTX 3050) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; también es posible usar transformers con el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles. Dado el tamaño, se espera un throughput alto en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Alder 1.6b (esta ficha) | 1,59 B | no disponible | Apache 2.0 | GGUF / safetensors | Etiquetas: reasoning, tool-calling, long-context |
| Qwen2.5-1.5B | 1,5 B | 32 768 | Apache 2.0 | safetensors, GGUF | Modelo consolidado con benchmarks publicados |
| Llama 3.2 1B | 1,24 B | 128 000 | Llama 3.2 Community License | safetensors, GGUF | Requiere aceptar licencia; multilingüe |
| SmolLM2-1.7B | 1,7 B | 8 192 | Apache 2.0 | safetensors, GGUF | Enfocado en eficiencia y entrenamiento abierto |

La comparación con Qwen2.5-1.5B, Llama 3.2 1B y SmolLM2-1.7B es pertinente por tamaño, pero no se dispone de datos de rendimiento de Alder 1.6b para establecer una comparación cuantitativa. La ventaja principal de Alder es su licencia Apache 2.0 y la disponibilidad de cuantizaciones con imatrix; su desventaja es la ausencia de benchmarks públicos y la limitación al inglés.

## Limitaciones y advertencias

- Solo soporta inglés según la model card; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- No hay benchmarks publicados, por lo que no es posible evaluar su calidad frente a alternativas consolidadas.
- La arquitectura y el proceso de entrenamiento no están documentados en la información disponible, lo que dificulta evaluar riesgos de sesgo o alucinación.
- El modelo es de tamaño reducido (1,6 B), por lo que es esperable una mayor tasa de alucinación y menor precisión en tareas complejas que modelos mayores.
- Las cuantizaciones IQ1 e IQ2 pueden degradar notablemente la calidad; la propia model card advierte que IQ1_S es "for the desperate" y Q2_K_S es "very low quality".
- La licencia Apache 2.0 permite uso comercial, pero al no conocerse la procedencia de los datos de entrenamiento no se puede descartar la presencia de contenido con derechos de autor en el corpus.
- La longitud de contexto real no está documentada, por lo que no se debe asumir que soporta ventanas largas sin verificación empírica.
- El repo acumula 18,7 GB por incluir todas las variantes; conviene descargar solo el fichero GGUF necesario.

## Enlaces

- Repositorio GGUF (esta ficha): https://huggingface.co/mradermacher/alder-1.6b-i1-GGUF
- Modelo base: https://huggingface.co/udgamlabs/alder-1.6b
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/alder-1.6b-GGUF
- Página de resumen de mradermacher para este modelo: https://hf.tst.eu/model#alder-1.6b-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
