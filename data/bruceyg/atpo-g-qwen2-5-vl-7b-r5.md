# BruceYg/ATPO-G-Qwen2.5-VL-7B-r5

## Resumen

ATPO-G-Qwen2.5-VL-7B-r5 es un ajuste fino de Qwen2.5-VL-7B-Instruct orientado a la deteccion multi-etiqueta de seguridad en video. Lo desarrolla Guangyu Yang y colaboradores (repositorio publicado bajo el usuario BruceYg) y aplica Adaptive Tversky Policy Optimization (ATPO), una tecnica de aprendizaje por refuerzo que adapta dinamicamente las penalizaciones por falsos positivos y falsos negativos para controlar el equilibrio precision-recall durante el entrenamiento.

El sufijo `r5` indica un objetivo global de ratio FN/FP de 5.0, es decir, se prioriza la precision global para reducir falsos positivos a costa de una cierta perdida de recall. La variante G (Global Adaptive Tversky Reward) agrega los errores de todas las categorias antes de aplicar el objetivo, segun se describe en la seccion 4.4.1 del articulo asociado.

El modelo parte de la arquitectura Qwen2.5-VL de 7B parametros (8.292 millones reales en los pesos safetensors) y conserva sus capacidades multimodales de imagen, texto y video. Es relevante porque demuestra como el RL con recompensas configurables permite ajustar el comportamiento de un detector de seguridad hacia distintos regimenes de precision/recall sin reentrenar desde cero, algo util en moderacion de contenido donde el coste de un falso positivo difiere del de un falso negativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen2.5-VL (vision-language), ajustado con RL (ATPO) |
| Parametros totales | 8.292.166.656 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16, pesos fusionados) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2.5-VL-7B-Instruct, un transformer multimodal que procesa imagen, texto y video. Sobre esa base se aplica un ajuste fino mediante Adaptive Tversky Policy Optimization (ATPO), un esquema de aprendizaje por refuerzo en el que la recompensa se construye a partir del indice de Tversky, lo que permite ponderar de forma asimetrica falsos positivos y falsos negativos. En la variante G-ATR, esa ponderacion se calcula sobre los errores agregados de todas las categorias, y el objetivo de ratio FN/FP se fija en 5.0 para esta version concreta.

La innovacion principal es la controlabilidad del trade-off precision-recall: en lugar de entrenar un detector con un umbral fijo, el RL empuja al modelo hacia un regimen de errores determinado por el ratio objetivo. El repositorio contiene unicamente los pesos fusionados en BF16, tokenizer y configuraciones de processor; no se detalla en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset de video ni si hubo etapas adicionales de SFT o DPO.

## Capacidades

- Deteccion multi-etiqueta de seguridad en video: clasifica contenido de video frente a multiples categorias de riesgo simultaneamente.
- Generacion de texto e interaccion multimodal imagen-texto heredadas de Qwen2.5-VL-7B-Instruct.
- Procesamiento de video como entrada, con soporte de razonamiento sobre secuencias temporales.
- Ajuste controlado de precision/recall mediante el ratio objetivo FN/FP (5.0 en esta version).
- Capacidades multilingues: no disponibles de forma explicita en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada para este ajuste.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Moderacion de contenido en plataformas de video: el modelo etiqueta clips frente a multiples categorias de riesgo en una sola pasada, y el regimen de alta precision de la variante r5 reduce las retiradas erroneas de contenido legitimo.
- Revision previa a publicacion en redes sociales: se usa como filtro de primera linea para marcar videos sospechosos antes de la revision humana, priorizando no bloquear contenido valido.
- Monitorizacion de emisiones en directo: el modelo puede analizar fotogramas o segmentos de stream y emitir etiquetas de seguridad multi-etiqueta para alertar a operadores.
- Auditoria de bibliotecas de video corporativas: clasificacion por lotes de archivos archivados para detectar material que incumpla politicas internas, con trazabilidad por categoria.
- Investigacion en seguridad multimodal: sirve como linea base reproducible para estudiar el efecto del ratio FN/FP en el rendimiento de deteccion, gracias a la formulacion ATPO del articulo.
- Generacion de datasets etiquetados: el modelo puede pre-etiquetar grandes volumenes de video para construir conjuntos de entrenamiento, con la ventaja de poder elegir el punto de operacion precision-recall segun la fase del pipeline.
- Filtrado en pipelines de curacion de datos: descartar clips no aptos antes de alimentar otros modelos multimodales, reduciendo coste computacional aguas abajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al articulo (arXiv:2610.02019) para la evaluacion, pero no incluye tablas de metricas en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16,6 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 24 GB o mas para video con varios fotogramas.
- VRAM estimada en cuantizacion de 8 bits: en torno a 9-10 GB de pesos; en 4 bits, en torno a 5-6 GB, aunque no se publican pesos cuantizados oficiales.
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en produccion; RTX 4090 (24 GB) viable en BF16 para secuencias cortas.
- GPU de consumo: cabe en RTX 4090 y potencialmente en RTX 3090 (24 GB) en BF16 con cuidado en la longitud de contexto; en GPUs de 16 GB requeriria cuantizacion.
- Opciones de despliegue: transformers, text-generation-inference (el repo declara compatibilidad con endpoints), vLLM y llama.cpp/Ollama si se generan pesos GGUF (no publicados).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ATPO-G-Qwen2.5-VL-7B-r5 | 8,29 B | no disponible | Deteccion multi-etiqueta de seguridad en video con RL (ATPO) | apache-2.0 | Hugging Face (13 descargas) |
| Qwen2.5-VL-7B-Instruct (base) | 7 B aprox. | no disponible | VLM generalista imagen/video/texto | apache-2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-VL-3B-Instruct | 3 B aprox. | no disponible | VLM generalista de menor tamano | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El objetivo r5 prioriza precision sobre recall: puede dejar pasar contenido inseguro (falsos negativos) para evitar falsos positivos, algo inadecuado en escenarios donde el coste del FN es alto.
- Es un ajuste fino especializado; su rendimiento fuera del dominio de seguridad en video puede degradarse respecto al modelo base.
- Riesgo de alucinacion inherente a los modelos generativos multimodales, especialmente en descripciones de contenido ambiguo o de baja calidad.
- No se documentan sesgos conocidos ni la composicion del dataset de entrenamiento, lo que dificulta evaluar sesgos de categoria, idioma o demografia.
- Idiomas soportados no declarados; el comportamiento multilingue no esta garantizado.
- Longitud de contexto y soporte de tool calling no documentados para este ajuste.
- Licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion ni sobre el cumplimiento normativo de las decisiones de moderacion.
- El repositorio tiene muy pocas descargas y likes (13 y 0 respectivamente), por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/BruceYg/ATPO-G-Qwen2.5-VL-7B-r5
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Articulo: https://arxiv.org/abs/2610.02019
- Version HTML del articulo: https://arxiv.org/html/2610.02019v1
- Codigo: https://github.com/BruceYg/ATPO
- Pagina del proyecto: https://bruceyg.github.io/ATPO-project-page/
