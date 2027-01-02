# MouseWurX/Franken-Ergo-1.1T-A55B-GGUF

## Resumen
Franken-Ergo-1.1T-A55B-GGUF es una cuantización comunitaria del modelo original de Amazon, disponible en formato GGUF (una única pieza de 284,7 GB) para su uso con llama.cpp y otros motores compatibles. La ficha técnica oficial corresponde al modelo base Amazon-FMR/Ergo, un transformer de tipo Mixture of Experts con 1,7 billones de parámetros totales y aproximadamente 55 millardos de parámetros activos por token, lo que permite alcanzar latencia de inferencia cercana a la de un modelo de 55B pese a su enorme tamaño bruto. El contexto máximo declarado es de 32K tokens.

La variante GGUF, publicada por el usuario MouseWurX en diciembre de 2026, se ha generado mediante un proceso de mezcla comunitaria ("franken") de pesos cuantizados previamente por otros autores, combinando piezas de cuantizaciones IQ2_S de terceros en una sola carpeta repositorio. Está orientada a usuarios que quieren ejecutar Ergo en hardware de consumo de gama alta o en GPUs profesionales con suficiente memoria unificada, sin necesidad de descargar los pesos originales en FP16/BF16.

El interés de esta versión radica en su reducida huella de memoria (284,7 GB) y en la posibilidad de ejecutarla íntegramente con llama.cpp en un único nodo con ~300 GB de memoria total, a costa de una pérdida de precisión no cuantificada oficialmente en benchmarks estándar.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de tipo Mixture of Experts (MoE) |
| Parámetros totales | 1,7 B (aproximadamente, según metadatos de pesos del Hub) |
| Parámetros activos | ~55 B (nomenclatura A55B) |
| Longitud de contexto | 32K tokens (caché de contexto en configuración oficial) |
| Tipos de cuantización | GGUF mixta (mezcla de cuantizaciones IQ2_S de terceros empaquetadas como GGUF "franken"); tipo nominal IQ2_S |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas) |
| Licencia | amazon-ergo-open-weights-license |
| Formato de pesos | GGUF (safetensors disponibles en el modelo base Amazon-FMR/Ergo) |

## Arquitectura y entrenamiento
Ergo de Amazon-FMR es un modelo Mixture of Experts con una arquitectura de tipo transformer y enrutamiento disperso; la mayor parte de los parámetros reside en las capas de expertos, de modo que por cada token solo se activan alrededor de 55 millardos de parámetros, lo que mantiene el coste computacional dentro de un rango manejable. El modelo base fue entrenado por Amazon y distribuye sus pesos bajo la amazon-ergo-open-weights-license; la model card no detalla el tamaño exacto del corpus, la composición de los datos ni si se empleó RLHF o DPO, por lo que esos extremos deben considerarse no disponibles.

La versión GGUF de MouseWurX no añade entrenamiento ni fine-tuning: es un ensamblaje de piezas cuantizadas ya publicadas por terceros (HumanjavaEnterprises y Firworks) sobre la base del modelo original. Según la model card, el proceso consistió en emparejar cada bloque del modelo original con el fragmento correspondiente de las cuantizaciones disponibles, unirlos en un GGUF de 284,7 GB y verificar la integridad. El resultado es un modelo listo para llama.cpp (Lamplight), sin que se haya publicado una evaluación completa en benchmarks estándar que valide la pérdida de precisión frente al modelo original.

## Capacidades
- Generación de texto y conversación multi-turno en inglés (idiomas adicionales no declarados).
- Razonamiento de tipo "thinking" opcional, activable o desactivable mediante etiquetas think; errores por defecto en modo razonamiento.
- Mezcla de expertos con enrutamiento disperso (top-k), lo que permite un throughput alto en GPUs con memoria suficiente.
- Integración con llama.cpp mediante plantilla de chat jinja y parámetros estándar (temperatura, top-p, top-k, min-p).
- Soporte de contexto largo (32K tokens) para conversaciones y documentos extensos.
- Compatibilidad con endpoints de inferencia (tag endpoints_compatible).
- No se declaran capacidades de visión, audio ni tool calling en la información disponible.

## Casos de uso
- Investigación sobre MoE a gran escala: ejecutar el modelo cuantizado en un único servidor con 300 GB de memoria permite estudiar el comportamiento de Ergo sin necesidad de infraestructura multinodo.
- Pruebas de calidad de cuantización: comparar las respuestas de este GGUF IQ2_S frente al modelo base para medir la degradación introducida por la cuantización en tareas de razonamiento, matemáticas y redacción.
- Servicio de generación de texto en entornos con GPU profesional (por ejemplo, RTX PRO 6000 Blackwell de 95 GiB) y memoria RAM abundante, como demostración técnica o estación de trabajo de desarrollo.
- Benchmarking de motores de inferencia: calibrar llama.cpp/Lamplight con un MoE de 1,7T de parámetros y medir throughput, latencia y uso de memoria en configuraciones concretas.
- Generación de documentación y resúmenes de textos largos (hasta 32K tokens) en inglés, aprovechando el contexto amplio del modelo.
- Asistente conversacional técnico interno (inglés) para equipos de desarrollo que dispongan de hardware con suficiente memoria.
- Exploración de despliegue offline sin conexión a servicios en la nube, gracias a la licencia de pesos abiertos del modelo base.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

La model card del GGUF únicamente reporta una prueba cualitativa puntual (4 preguntas fáciles, 13 preguntas técnicas y algunas conversaciones cortas) para comprobar que el archivo carga y responde, sin cifras de MMLU, HumanEval, GSM8K ni comparaciones numéricas frente a otros modelos.

## Requisitos de hardware
- VRAM estimada: ~300 GB de memoria total (VRAM + RAM) según la model card; con offload parcial a disco el rendimiento cae drásticamente.
- GPU recomendadas: RTX PRO 6000 Blackwell (95 GiB) o superiores con varios nodos/unidades para cubrir los ~300 GB.
- No cabe en GPUs de consumo (RTX 4090, etc.) ni en configuraciones de 1–2 GPUs; requiere hardware profesional o memoria unificada muy grande.
- Opciones de despliegue: llama.cpp y Lamplight 59 (build propia del autor), con `llama-server -m ` y `--jinja -c 32768 --temp 1.0 --top-p 0.99 --top-k 0 --min-p 0`.
- Throughput estimado: 20,4 tokens/s en un único flujo de chat con una RTX PRO 6000 Blackwell (95 GiB) + 263 GiB de RAM, según la model card.
- Latencia: no disponible de forma específica; depende en gran medida de si los pesos caben en memoria.

## Comparativa con modelos similares
No disponible: la información proporcionada no incluye modelos comparables de la misma categoría con datos medidos. La única referencia vecina es el modelo base Amazon-FMR/Ergo (pesos originales, licencia idéntica) y las cuantizaciones intermedias de las que se han tomado las piezas (Ergo-IQ2_XXS-onecard de 285,0 GB de HumanjavaEnterprises y Ergo-IQ2_S de 361,2 GB de Firworks).

| Modelo | Parámetros totales | Activos | Contexto | Cuantización | Licencia |
|---|---|---|---|---|---|
| Franken-Ergo-1.1T-A55B-GGUF | 1,7 B | ~55 B | 32K | IQ2_S mixta | amazon-ergo-open-weights-license |
| Amazon-FMR/Ergo (base) | 1,7 B | ~55 B | 32K | FP16/BF16 (safetensors) | amazon-ergo-open-weights-license |
| HumanjavaEnterprises Ergo-IQ2_XXS-onecard | 1,7 B | ~55 B | 32K | IQ2_XXS (285,0 GB) | no disponible en esta ficha |
| Firworks Ergo-IQ2_S-GGUF | 1,7 B | ~55 B | 32K | IQ2_S (361,2 GB) | no disponible en esta ficha |

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la información proporcionada; se heredan los del modelo base Amazon-FMR/Ergo.
- Riesgo de alucinación: inherente a los LLM; no hay evaluación publicada de esta cuantización en ese aspecto.
- Capacidad multilingüe: no se declara lista de idiomas; se asume predominantemente inglés.
- Licencia: amazon-ergo-open-weights-license; revisar condiciones antes de uso comercial. El GGUF es una obra derivada comunitaria no oficial, no respaldada por Amazon ni por los autores de las cuantizaciones intermedias.
- Calidad de cuantizacion: la model card indica que no se ha completado la batería de evaluación estándar; las pruebas manuales muestran ligeras diferencias en tareas técnicas (6/13 vs 5/13 en matemáticas/ciencia/ingeniería).
- Proceso de mezcla de piezas: la ficha advierte de que el archivo se ensambló combinando fragmentos de cuantizaciones de terceros; la coherencia interna no está garantizada por evaluación exhaustiva.
- Rendimiento en disco: si no se mantiene el modelo en memoria, la lectura desde disco provoca una caída severa del throughput.
- No se declaran capacidades de visión, audio ni tool calling; no asumir su existencia.
- Requiere contexto de ejecución muy grande (~300 GB de memoria); no apto para estaciones de trabajo de gama media.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/MouseWurX/Franken-Ergo-1.1T-A55B-GGUF
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Licencia: https://huggingface.co/MouseWurX/Franken-Ergo-1.1T-A55B-GGUF/blob/main/LICENSE.md
- Paper Franken-Quanta: https://huggingface.co/spaces/MouseWurX/Franken-paper
- Build Lamplight de llama.cpp: https://github.com/MouseWurX/lamplight
- Cuantización IQ2_XXS de origen: https://huggingface.co/HumanjavaEnterprises/Ergo-IQ2_XXS-onecard
- Cuantización IQ2_S complementaria: https://huggingface.co/Firworks/Ergo-IQ2_S-GGUF
