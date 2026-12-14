# Cianidos/Darwin-760B-RSI-Sushi-STQ-K1.875-pair1

## Resumen

Darwin-760B-RSI es un modelo de lenguaje y vision de tipo mezcla de expertos (MoE) con 763 205 315 794 parametros, desarrollado por Cianidos dentro de la familia Darwin y publicado bajo licencia MIT. Se construye como una evolucion por capas del checkpoint DeepSeek-V4.1-Flash-1017: conserva intactas 33 de las 40 capas del decodificador, el router, las tablas engram, los embeddings, el tokenizador y la plantilla de chat, y sustituye unicamente 7 capas (23, 26, 27, 28, 30, 31 y 32) por copias de pesos de otros checkpoints de la misma arquitectura. El resultado mantiene exactamente el mismo numero de parametros y la misma forma de tensores que el modelo padre.

El modelo esta orientado al razonamiento eficiente: el autor declara la misma precision que el padre con un 26 % menos de tokens de salida, lo que reduce coste de inferencia en tareas de cadena de pensamiento larga. Es multimodal (image-text-to-text) y esta especializado en razonamiento cientifico de posgrado, razonamiento juridico y razonamiento multimodal, con resultados destacados en GPQA Diamond (92,93), MMMU-Pro (86,71 con 4 opciones) y LEXam (71,84).

Los idiomas declarados son ingles, coreano y chino, con soporte multilingue adicional. El repositorio ocupa 340,6 GB y el formato de pesos es safetensors con expertos enrutados en MXFP4 (4,25 bits) y capas densas en FP8. Es relevante ahora porque demuestra una estrategia de evolucion quirurgica sobre un modelo abierto fuerte en lugar de un reentrenamiento completo, y porque ofrece cifras de razonamiento de primer nivel con un coste de generacion reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (deepseek_v41), 40 capas de decodificador, 384 expertos, vision-language |
| Parametros totales | 763 205 315 794 (763B) |
| Parametros activos | no disponible |
| Longitud de contexto | 65 536 tokens (segun la configuracion de evaluacion declarada) |
| Tipos de cuantizacion | MXFP4 (4,25 bits) para expertos enrutados; FP8 para capas densas; sin re-cuantizacion adicional |
| Idiomas soportados | en, ko, zh, multilingual (incluye ar) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE disperso de la familia deepseek_v41 con 40 capas de decodificador y 384 expertos, y mantiene la misma arquitectura que su padre DeepSeek-V4.1-Flash-1017 (revision 08c8657f0229). La innovacion central no es un reentrenamiento: Darwin parte de un mapa de debilidades medido del padre y sustituye solo 7 capas (23, 26, 27, 28, 30, 31 y 32), seleccionadas mediante una busqueda sobre las capas 23-36. Cada capa nueva es una copia sin modificar de pesos de un checkpoint con licencia MIT de la misma arquitectura, con la atribucion correspondiente en el fichero NOTICE. No hay aritmetica de tensores ni re-cuantizacion.

El resto de componentes (33 capas, router, tablas engram, embeddings, tokenizador y plantilla de chat) es identico byte a byte al padre. El modelo incorpora capacidades multimodales (procesamiento de imagen y texto) heredadas de la linea DeepSeek-V4.1-Flash y un modo de razonamiento con etiquetas think y un parametro `reasoning_effort` que controla la profundidad del razonamiento. El autor declara que cada candidato se midio contra el padre con los mismos elementos y ajustes, y solo se publico un hijo que mantuviera la precision del padre. No se detalla el volumen de tokens de entrenamiento ni la composicion del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos con cadena de pensamiento (etiquetas think).
- Razonamiento cientifico y de posgrado (GPQA Diamond) y matematicas y STEM.
- Razonamiento juridico, incluyendo preguntas de opcion multiple (LEXam) y preguntas abiertas (LEXam-hard).
- Razonamiento multimodal sobre imagenes (MMMU-Pro), con pipeline image-text-to-text.
- Control de esfuerzo de razonamiento mediante `reasoning_effort`, con generacion mas corta que el padre (26 % menos tokens de salida).
- Soporte multilingue en ingles, coreano y chino, con cobertura multilingue adicional.
- Compatibilidad con vLLM y API compatible con OpenAI, segun las etiquetas del autor.
- No se documenta explicitamente soporte de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Razonamiento cientifico asistido: el modelo puede resolver preguntas de nivel de posgrado en fisica, quimica y biologia con una sola muestra, gracias a su 92,93 en GPQA Diamond, adecuado para herramientas de investigacion y tutoria avanzada.
- Analisis juridico: con 71,84 en LEXam y 45,28 en LEXam-hard, puede emplearse para clasificar y razonar sobre preguntas de opcion multiple y preguntas abiertas en entornos de formacion legal o revision documental.
- Interpretacion de documentos tecnicos con imagenes: al ser image-text-to-text, permite extraer y razonar sobre diagramas, graficos y figuras en informes cientificos o manuales, con 86,71 en MMMU-Pro (4 opciones).
- Generacion de codigo y matematicas en pipelines de CI/CD: su capacidad STEM y su razonamiento eficiente (26 % menos tokens) lo hacen adecuado para revision automatizada y generacion de parches, aunque el soporte de tool calling no esta documentado.
- Atencion al cliente multilingue: cubre conversaciones multi-turno en ingles, coreano y chino con una ventana de 65 536 tokens, util para soporte tecnico de productos con documentacion extensa.
- Despliegue en infraestructura H200 con vLLM: las etiquetas del autor indican compatibilidad con vLLM y API compatible con OpenAI, lo que facilita integrarlo como backend de un servicio de inferencia multimodal.
- Evaluacion comparativa de modelos: sirve como referencia de razonamiento de alto rendimiento para benchmarking interno, dado que publica resultados reproducibles con ajustes concretos.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Benchmark | Resultado | Ajuste |
|---|---|---|
| GPQA Diamond | 92,93 | Muestra unica, temperatura 1.0, reasoning_effort 100, contexto 65 536 |
| MMMU-Pro (estandar, 4 opciones) | 86,71 | Muestra unica, prompt oficial de cadena de pensamiento, temperatura 1.0 |
| MMMU-Pro (estandar, 10 opciones) | 80,52 | Muestra unica |
| LEXam (opcion multiple, 4 opciones) | 71,84 | Voto mayoritario, 4 a 8 muestras |
| LEXam-hard (preguntas abiertas) | 45,28 | Muestra unica, juez DeepSeek-R1-0528 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable; el autor no publica cifras y el recuento de parametros no debe usarse para inferir tamano de pesos ni VRAM. El repositorio ocupa 340,6 GB en safetensors.
- GPU recomendadas: H200 segun las etiquetas del autor; no se documentan otras GPU compatibles.
- Cabe en GPU de consumo: no disponible; por el tamano del repositorio y la arquitectura MoE de 763B, no es esperable que quepa en GPU de consumo sin cuantizacion adicional no documentada.
- Opciones de despliegue: vLLM y API compatible con OpenAI, segun las etiquetas; transformers como libreria base.
- Latencia y throughput: no disponibles. El autor declara un 26 % menos de tokens de salida frente al padre, lo que reduce coste de generacion, pero no publica cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultados clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Darwin-760B-RSI | 763B (MoE) | 65 536 | GPQA 92,93; MMMU-Pro 86,71; LEXam 71,84 | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1017 (padre) | 763B (MoE) | no disponible | no disponible | MIT | Hugging Face |
| Darwin-180B-RSI (hermano) | 180B | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks del padre ni del hermano en la informacion proporcionada, por lo que la comparacion cuantitativa no es posible.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no estan verificados; deben tratarse como indicativos.
- El modelo se construye sustituyendo 7 capas del padre por pesos de otros checkpoints de la misma arquitectura; la procedencia exacta de cada capa se documenta en NOTICE, pero conviene revisarla antes de uso en produccion.
- No se documentan sesgos conocidos ni evaluaciones de seguridad o alineacion.
- Riesgo de alucinacion inherente a los modelos de razonamiento generativo, especialmente en preguntas abiertas (LEXam-hard obtiene 45,28, muy por debajo de la opcion multiple).
- Cobertura de idiomas limitada a ingles, coreano y chino; el castellano no figura entre los idiomas declarados.
- El contexto maximo documentado es de 65 536 tokens; no se garantiza un contexto mayor.
- No se documenta soporte de tool calling ni de function calling, lo que limita su uso en pipelines de agentes.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias ni soporte; el despliegue requiere infraestructura de gran escala (H200) y no hay cifras de latencia publicadas.
- El recuento de parametros figura como no verificado en el alcance del repositorio; no debe usarse para estimar VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Cianidos/Darwin-760B-RSI-Sushi-STQ-K1.875-pair1
- Modelo padre DeepSeek-V4.1-Flash-1017: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Hermano Darwin-180B-RSI: https://huggingface.co/FINAL-Bench/Darwin-180B-RSI
- Paper Darwin Family (arXiv 2605.14386): https://huggingface.co/papers/2605.14386
- Coleccion Darwin Family: https://huggingface.co/collections/FINAL-Bench/darwin-family
- Dataset GPQA: https://huggingface.co/datasets/Idavidrein/gpqa
- Dataset MMMU-Pro: https://huggingface.co/datasets/MMMU/MMMU_Pro
- Dataset LEXam: https://huggingface.co/datasets/LEXam-Benchmark/LEXam
- Dataset LEXam-hard: https://huggingface.co/datasets/joelniklaus/LEXam-hard
- Sitio del autor (VIDRAFT): https://vidraft.net
