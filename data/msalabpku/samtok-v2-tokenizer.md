# MSALabPKU/SAMTok-v2-Tokenizer

## Resumen

SAMTok-v2-Tokenizer es el componente de tokenización visual de la familia SAMTok-v2, desarrollada por el Multimedia Semantic Analytics Lab de la Universidad de Pekín (MSALabPKU). Se trata de un tokenizador de objetos basado en un ajuste fino de SAM 2.1 Hiera-Large (facebook/sam2.1-hiera-large) que codifica indicaciones visuales flexibles (puntos, cajas delimitadoras, máscaras o combinaciones de ellas) en un código discreto fijo de dos tokens, y decodifica esos tokens de vuelta a máscaras a nivel de píxel.

El modelo resuelve el problema de unificar la segmentación a nivel de píxel con el razonamiento vision-lenguaje dentro de un backbone de lenguaje sin cabezas de segmentación externas. Al representar cualquier objeto de la imagen como dos tokens del vocabulario, permite que un transformer causal estándar realice grounding a nivel de píxel mediante predicción del siguiente token. Este tokenizador es la pieza que habilita a los modelos de la familia SAMTok-v2 (de 0,8B a 27B parámetros, construidos sobre Qwen3.5) para tareas de segmentación referida, captioning denso con grounding y comprensión de regiones con indicaciones flexibles.

Es relevante ahora porque propone una alternativa a las arquitecturas que acoplan cabezas de segmentación externas (como Sa2VA) o que dependen de tokens especializados adicionales, manteniendo intacto el backbone del modelo de lenguaje y habilitando RL multi-experto y destilación sobre una única interfaz autorregresiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador de objetos basado en SAM 2.1 Hiera-Large, con cuantización residual vectorial (RVQ) de 2 x 2.048 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el tokenizador produce un código discreto de 2 tokens con RVQ de 2.048 entradas) |
| Idiomas soportados | no disponible (componente visual, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible |
| Modelo base | facebook/sam2.1-hiera-large (fine-tune) |
| Libreria | sam2 |
| Pipeline | image-segmentation |

## Arquitectura y entrenamiento

El tokenizador se construye mediante ajuste fino sobre SAM 2.1 Hiera-Large, el encoder de segmentación jerárquica de Meta. Sobre esta base se añade un mecanismo de cuantización residual vectorial (RVQ) que comprime la representación de la región indicada en un código discreto de exactamente dos tokens, cada uno con un vocabulario de 2.048 entradas. Acepta indicaciones de punto, caja, máscara o cualquier combinación de ellas, y dispone de un decodificador que reconstruye máscaras a nivel de píxel a partir de esos dos tokens. El objetivo es que un backbone de lenguaje sin modificar pueda emitir y consumir estos tokens como parte de su vocabulario estándar.

El entrenamiento de la familia completa se apoya en DenseWorld-v2, un corpus de 11,2 millones de imágenes de SA-1B con 1.010 millones de máscaras y captions densos con frases enlazadas a máscaras (phrase-to-mask). El proceso incluye mid-training de alineación visual-lenguaje densa y una fase de RL multi-experto con destilación (MOPD) que consolida expertos especializados por tarea en un único checkpoint preservando el rendimiento general de VQA. No se detalla en la información disponible el número exacto de tokens de entrenamiento ni la composición completa del dataset para el tokenizador específico.

## Capacidades

- Codificación de indicaciones visuales flexibles: acepta puntos, cajas delimitadoras, máscaras o combinaciones de ellas y las convierte en un código discreto fijo de dos tokens.
- Decodificación de tokens a máscaras a nivel de píxel.
- Segmentación referida (RES) y segmentación multi-ronda (MRRS) cuando se integra en los modelos SAMTok-v2.
- Segmentación de múltiples objetivos o ausencia de objetivo a partir de expresiones en lenguaje natural.
- Captioning denso con grounding (DGC): descripciones de escena con máscaras enlazadas a cada frase mencionada, incluyendo relaciones uno-a-muchos.
- Comprensión de regiones con indicaciones flexibles (REGC): descripción de regiones especificadas por el usuario mediante puntos, cajas o máscaras.
- Integración en una interfaz autorregresiva estándar de predicción del siguiente token, sin cabezas de segmentación externas.
- Soporte de conversaciones multi-turno en las tareas de segmentación (a través de los modelos completos de la familia).

## Casos de uso

- Anotación automática de datasets de segmentación: el tokenizador permite generar máscaras a nivel de píxel a partir de indicaciones de punto o caja, lo que acelera la creación de corpus anotados como DenseWorld-v2 o Re-RES en pipelines de etiquetado semiautomático.
- Edición de imágenes asistida por lenguaje: al convertir regiones en tokens discretos, un modelo de la familia puede referirse a objetos concretos y manipularlos, habilitando herramientas de edición selectiva guiada por instrucciones textuales.
- Segmentación interactiva en aplicaciones médicas o de teledetección: la aceptación de indicaciones flexibles (punto, caja, máscara) permite a un especialista señalar una región de interés y obtener una máscara precisa sin reentrenar el modelo.
- Grounding denso para sistemas de accesibilidad: la generación de captions con máscaras enlazadas a cada frase permite describir escenas detallando la posición y extensión de cada objeto, útil en aplicaciones de descripción de imágenes para personas con discapacidad visual.
- Análisis de vídeo o imagen con seguimiento de objetos: al integrarse en la familia SAMTok-v2, el tokenizador habilita la segmentación multi-ronda y el seguimiento de objetivos a lo largo de conversaciones, aplicable a vigilancia, deportes o robótica.
- Preprocesamiento para pipelines de visión por computador: la representación compacta de dos tokens por objeto reduce el coste computacional frente a máscaras densas, lo que facilita el entrenamiento de modelos downstream que consumen representaciones discretas de regiones.
- Investigación en modelos multimodales unificados: sirve como componente reutilizable para estudiar la integración de percepción a nivel de píxel en backbones de lenguaje sin modificar la arquitectura del transformer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks específicos del tokenizador en la información disponible. Los datos de rendimiento publicados corresponden a los modelos completos de la familia SAMTok-v2, que integran este tokenizador:

| Metodo | Escala | RES | Re-RES | GRES | MRRS | DGC | REGC | VQA |
|---|---|---|---|---|---|---|---|---|
| SAMTok-v2 | 0,8B | 75,2 | 82,2 | 74,4 | 78,2 | 59,7 | 59,2 | 63,9 |
| SAMTok-v2 | 2B | 77,1 | 83,9 | 79,3 | 80,4 | 62,2 | 60,8 | 73,0 |
| SAMTok-v2 | 4B | 78,4 | 85,0 | 79,5 | 81,7 | 65,5 | 68,6 | 79,1 |
| SAMTok-v2 | 9B | 79,2 | 85,8 | 80,5 | 82,3 | 64,8 | 64,9 | 80,7 |
| Sa2VA | 8B | 80,9 | 86,6 | 39,0 | 76,5 | 26,5 | 42,6 | 71,9 |
| SAMTok^o | 8B | 79,5 | 86,1 | 72,0 | 81,3 | 31,7 | 63,2 | 76,6 |
| HiMTok | 8B | 76,5 | 80,2 | 58,9 | 11,7 | — | 35,3 | 36,4 |
| STAMP | 2B | 80,3 | 87,5 | 36,3 | 11,8 | — | 38,9 | 64,5 |

Los resultados muestran que SAMTok-v2 supera de forma notable a Sa2VA, SAMTok^o, HiMTok y STAMP en GRES, DGC y MRRS, con un rendimiento competitivo en RES y Re-RES.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el tokenizador de forma aislada; al estar basado en SAM 2.1 Hiera-Large, requiere una GPU con al menos 8-16 GB de VRAM en función de la resolución de imagen y el tamaño de lote.
- GPU recomendadas: no disponible de forma específica; por el tamaño del encoder base, se recomiendan GPU con 16 GB o más (RTX 4090, A100, H100) para procesar imágenes a resolución completa.
- Cabe en GPU de consumo: probablemente sí en RTX 4090 y modelos con 16 GB o más, aunque no se confirma en la información disponible.
- Opciones de despliegue: la librería indicada es sam2; no se detallan integraciones con vLLM, llama.cpp, Ollama o TGI para este componente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAMTok-v2-Tokenizer | no disponible (base SAM 2.1 Hiera-Large) | no disponible | Tokenizador de objetos con RVQ de 2 x 2.048, indicaciones flexibles | Apache 2.0 | Hugging Face |
| Sa2VA-4B / 8B | 4B / 8B | no disponible | MLLM con cabeza de segmentación externa sobre SAM 2 | no disponible | Hugging Face |
| SAMTok^o (Qwen3-VL-SAMTok) | 4B / 8B | no disponible | Tokenizador de objetos sobre Qwen3-VL | no disponible | Hugging Face |
| HiMTok (InternVL2.5-HiMTok-8B) | 8B | no disponible | Tokens de máscara sobre InternVL2.5 | no disponible | Hugging Face |
| STAMP-2B-uni | 2B | no disponible | Segmentación unificada con tokens | no disponible | Hugging Face |

## Limitaciones y advertencias

- El tokenizador es un componente visual, no un modelo de lenguaje: no procesa texto ni mantiene conversaciones por sí mismo; debe integrarse en los modelos completos de la familia SAMTok-v2.
- La información disponible no detalla sesgos conocidos del tokenizador; al heredar de SAM 2.1 y entrenarse sobre SA-1B, puede presentar sesgos de dominio y de composición del dataset.
- Riesgo de alucinación: en las tareas de captioning denso y comprensión de regiones, los modelos que lo integran pueden generar descripciones o máscaras no fieles a la imagen, especialmente en escenas complejas o con objetos poco representados.
- Limitaciones de contexto e idioma: no se especifican; al ser un componente visual, el soporte multilingüe depende del backbone de lenguaje asociado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base SAM 2.1 Hiera-Large de Meta, que puede imponer condiciones adicionales.
- En producción, la calidad de la máscara depende de la precisión de las indicaciones de entrada y de la resolución de la imagen; no se han publicado métricas de robustez ante indicaciones ambiguas.
- El modelo se publicó con fecha de creación en diciembre de 2026 y cero descargas en el momento de la consulta, por lo que la validación comunitaria es aún inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/MSALabPKU/SAMTok-v2-Tokenizer
- Página del proyecto: https://samtok-v2.harboryuan.workers.dev/
- Repositorio GitHub: https://github.com/Multimedia-Semantic-Analytics-Lab/SAMTok-v2
- Paper (enlace placeholder en la model card): https://arxiv.org/abs/XXXX.XXXXX
- Colección Hugging Face: https://huggingface.co/collections/MSALabPKU/samtok-v2-6b1752ff172c86ff9f674555
- Modelo base: https://huggingface.co/facebook/sam2.1-hiera-large
- Dataset DenseWorld-v2: https://huggingface.co/datasets/MSALabPKU/DenseWorld-v2
- Dataset Re-RES: https://huggingface.co/datasets/MSALabPKU/Re-RES
- Dataset DGC-Bench: https://huggingface.co/datasets/MSALabPKU/DGC-Bench
- Modelos de la familia: https://huggingface.co/MSALabPKU/SAMTok-v2-0.8B, https://huggingface.co/MSALabPKU/SAMTok-v2-2B, https://huggingface.co/MSALabPKU/SAMTok-v2-4B, https://huggingface.co/MSALabPKU/SAMTok-v2-9B, https://huggingface.co/MSALabPKU/SAMTok-v2-27B
