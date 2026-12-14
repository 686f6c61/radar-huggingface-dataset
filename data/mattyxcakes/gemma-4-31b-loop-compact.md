# mattyxcakes/Gemma-4-31B-Loop-Compact

## Resumen

Gemma-4-31B-Loop-Compact es un paquete de adaptadores y compresión desarrollado por Matt West que se aplica sobre el modelo denso google/gemma-4-31B-it. No se trata de un modelo entrenado desde cero, sino de un retrofit que convierte parte del transformer original en un bucle recurrente en profundidad, comprime los pesos a INT4/INT8 con un esquema de poda en forma de reloj de arena y añade adaptadores LoRA indexados por número de pasada. El objetivo es habilitar razonamiento multi-paso silencioso, sin tokens de cadena de pensamiento, manteniendo el 100 % de los pesos base congelados.

El problema técnico que aborda es doble. Por un lado, al reutilizar las capas L24 a L42 de Gemma 4 31B (d_model = 5376) como bucle recurrente, los estados residuales de entrada y salida del bucle presentan una rotación de coordenadas de unos 87,1 grados (coseno = +0,0514), lo que hace que la realimentación ingenua desalinee la señal. Por otro, Gemma 4 atenúa la salida de cada bloque con un layer_scalar aprendido (mediana 0,824), lo que degrada los estados no anclados a lo largo de las pasadas. La solución propuesta es una rotación ortogonal de Procrustes por SVD en forma cerrada, sin pasos de gradiente, que realinea las representaciones y reduce la deriva KL en dos pasadas un 84 %.

La relevancia actual del paquete es que consigue meter el modelo comprimido en 23,08 GB, lo que permite ejecutarlo en una única GPU de 24 GB, y que con dos o cuatro pasadas recurrentes mejora de forma notable tareas de razonamiento multi-salto en modo zero-CoT. El repositorio de Hugging Face ocupa 0,4 GB porque solo contiene el puente de Procrustes (416 MB), los adaptadores Loop-LoRA, la cabeza de parada adaptativa y las máscaras de importancia de neuronas; los pesos base se descargan aparte desde el repositorio oficial de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con retrofit de recurrencia en profundidad (looped transformer) sobre capas L24-L42; puente ortogonal de Procrustes; compresion Hourglass INT4/INT8 con poda del 25 % del ancho MLP externo |
| Parametros totales | 31B (heredados del modelo base google/gemma-4-31B-it); el paquete de adaptadores ocupa 0,4 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 e INT8 (esquema Hourglass con mascaras de importancia de neuronas); pesos base en BF16 antes de la compresion en carga |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | MIT (el paquete); el modelo base requiere aceptar la licencia de Gemma 4 de Google en Hugging Face |
| Formato de pesos | Paquete PyTorch (adaptadores, puente Procrustes y mascaras); el base se descarga en su formato original desde google/gemma-4-31B-it |

## Arquitectura y entrenamiento

El paquete convierte las capas L24 a L42 del transformer denso de Gemma 4 31B en un bucle recurrente de profundidad, con un número de pasadas K configurable entre 1 y 4. Para que la realimentación funcione, se calcula una matriz de rotación ortogonal R0 = U V^T mediante SVD en forma cerrada sobre los estados residuales de entrada y salida del bucle, sin ningún paso de gradiente. Esta rotación eleva la alineación coseno entre capas de +0,0514 a +0,8326 (unas 16 veces) y reduce la deriva KL en dos pasadas de 0,3626 a 0,0581 nats (un 84 % menos). Además se aplica un anclaje de los estados skip de la primera pasada para contrarrestar la atenuación del layer_scalar de Gemma 4.

La compresión se realiza en tiempo de carga: el modelo base de 62,55 GB se reduce a 23,08 GB mediante un esquema Hourglass que combina cuantización INT4/INT8 selectiva con una poda del 25 % del ancho de las MLP externas, preservando la estructura de embudo. El entrenamiento se limita a 12,5 minutos de autodestilización de etiquetas think hacia razonamiento latente, mediante Loop-LoRA indexados por pasada para K = 1 a 4, manteniendo el 100 % de los pesos base congelados. Se incluye una cabeza de parada adaptativa en L42 y una base moral tridimensional Q42 que permite plegar una proyección ortogonal de seguridad en el puente sin coste adicional de FLOPs en tiempo de ejecución.

## Capacidades

- Generación de texto en inglés con el modelo base Gemma 4 31B.
- Razonamiento multi-paso silencioso (zero-CoT): resuelve tareas de varios saltos sin emitir tokens de cadena de pensamiento, gracias a las pasadas recurrentes K = 1 a 4.
- Razonamiento aritmético y de seguimiento de estado: la model card reporta mejoras notables en tareas de saldo bancario al 0 % de interés y en problemas de seguimiento de enteros a lo largo de saltos.
- Control configurable de recurrencia: el usuario puede fijar el número de pasadas (n_loops) y activar o desactivar la parada adaptativa.
- Plegado de seguridad opcional: apply_safety_fold(active=True) proyecta el puente sobre el subespacio ortogonal a una base moral tridimensional, sin pérdida de precisión multi-salto reportada.
- Compatibilidad con el tokenizador y el harness de generación del modelo base de Google.
- No se documentan capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- Razonamiento multi-salto en producción sin coste de tokens de pensamiento: el modelo resuelve problemas de tres a siete saltos en modo zero-CoT, lo que reduce la latencia y el consumo de tokens frente a alternativas que emiten cadenas de pensamiento largas.
- Despliegue en una única GPU de 24 GB: al comprimirse a 23,08 GB en carga, permite servir un modelo de 31B en hardware de gama alta de consumo o en una instancia cloud con una sola GPU de 24 GB, algo inviable con el base en BF16 (62,55 GB).
- Seguimiento de estado en dominios financieros o de simulación: la mejora reportada en la tarea de saldo al 0 % de interés (91,7 % con K = 1, 93,8 % con K = 4) lo hace adecuado para tareas de contabilidad o seguimiento de variables a lo largo de pasos.
- Investigación en interpretabilidad mecánica: el paquete incluye máscaras de importancia de neuronas, cabeza de parada adaptativa y puente Procrustes inspeccionable, útiles para estudiar cómo se distribuye el razonamiento en profundidad recurrente.
- Experimentos de alineación y seguridad: la base moral Q42 y el plegado ortogonal sin FLOPs extra permiten probar proyecciones de subespacios de seguridad sobre el bucle recurrente con coste computacional nulo.
- Evaluación comparativa de esquemas de compresión: sirve como referencia para comparar poda uniforme, poda protegida en reloj de arena y recurrencia con puente ortogonal sobre el mismo modelo base.
- Prototipado de arquitecturas recurrentes en profundidad: los adaptadores Loop-LoRA y el controlador permiten variar K y la parada adaptativa sin reentrenar los pesos base, útil para estudiar el equilibrio entre precisión y coste de inferencia.

## Benchmarks y rendimiento

Resultados reportados en la model card, todos con cero tokens de cadena de pensamiento y sobre conjuntos held-out sin solapamiento con los datos de destilación:

| Condicion (0 CoT) | VRAM / Tamano | Loops K | KL held-out (nats) | 3-Hop | 5-Hop | 7-Hop (no visto) | Multi-Hop total (n=128) | Saldo 0 % (n=48) | Prob. palabra (n=48) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| google/gemma-4-31B-it (BF16, 1 pasada) | 62,55 GB | 1 | 0,0000 | 3,1 % | 0,0 % | 0,0 % | 0,8 % | 0,0 % | 0,0 % |
| Uniform-Compact (poda plana, 0-shot) | 22,18 GB | 1 | 0,5320 | 3,1 % | 0,0 % | 0,0 % | 0,8 % | 0,0 % | 0,0 % |
| Hourglass-Compact (embudo protegido, 0-shot) | 22,77 GB | 1 | 0,5075 | 3,1 % | 0,0 % | 0,0 % | 0,8 % | 0,0 % | 0,0 % |
| Gemma-4-Loop-Compact (K = 1) | 23,08 GB | 1 | 0,4565 | 43,8 % | 3,1 % | 3,1 % | 12,5 % | 91,7 % | 14,6 % |
| Gemma-4-Loop-Compact (K = 2) | 23,08 GB | 2 | 0,5274 | 71,9 % | 18,8 % | 9,4 % | 25,8 % (32x) | 83,3 % | 6,2 % |
| Gemma-4-Loop-Compact (K = 4) | 23,08 GB | 4 | 0,5423 | 68,8 % | 15,6 % | 12,5 % | 24,2 % | 93,8 % | 22,9 % |

No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 23,3 GB en el arranque, según la model card; el paquete comprimido ocupa 23,08 GB.
- GPU recomendadas: una única GPU de 24 GB es suficiente; encajan tarjetas como RTX 4090 (24 GB) o A10G (24 GB). Para mayor margen de contexto o lotes mayores se recomienda A100 40/80 GB o H100.
- Cabe en GPU de consumo: sí, en modelos con 24 GB de VRAM, siempre que se acepte el límite de memoria ajustado.
- Opciones de despliegue: el paquete usa un cargador propio (load_gemma4_loop_compact) del repositorio afriat, con device_map="cuda". No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles; el coste de inferencia escala con el número de pasadas K, y la cabeza de parada adaptativa puede reducir pasadas innecesarias.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento multi-hop (zero-CoT) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-Loop-Compact (K = 2) | 31B (comprimido a 23,08 GB) | No disponible | 25,8 % en multi-hop total (n=128) | MIT (paquete); base con licencia Gemma 4 | Hugging Face (adaptadores) + base de Google |
| google/gemma-4-31B-it (BF16) | 31B | No disponible | 0,8 % en multi-hop total (n=128) | Licencia Gemma 4 | Hugging Face |
| Uniform-Compact (poda plana) | 31B (comprimido a 22,18 GB) | No disponible | 0,8 % en multi-hop total (n=128) | No disponible | Referencia interna del estudio |
| Hourglass-Compact (embudo protegido) | 31B (comprimido a 22,77 GB) | No disponible | 0,8 % en multi-hop total (n=128) | No disponible | Referencia interna del estudio |

Las alternativas comparables en el mismo rango de tamaño y tarea no están documentadas fuera de las variantes internas del propio estudio; no se dispone de datos de otros modelos de 31B con recurrencia en profundidad en la información proporcionada.

## Limitaciones y advertencias

- El paquete solo soporta inglés según la model card; no se documenta cobertura multilingüe.
- El modelo base Gemma 4 requiere aceptar la licencia de Google en Hugging Face antes de la descarga; la licencia MIT se aplica solo al paquete de adaptadores y compresión.
- La compresión a 23,08 GB deja un margen muy estrecho en GPUs de 24 GB; contextos largos o lotes mayores pueden provocar errores de memoria.
- Los benchmarks reportados usan conjuntos held-out pequeños (n=128 y n=48), por lo que la varianza estadística es alta y las cifras deben interpretarse con cautela.
- El rendimiento en 7-Hop no visto es bajo (12,5 % en el mejor caso), lo que indica poca generalización a profundidades de razonamiento superiores a las entrenadas.
- El proceso de autodestilización dura solo 12,5 minutos, lo que sugiere un ajuste ligero; no se documentan evaluaciones de robustez frente a entradas adversarias.
- El cargador es específico del repositorio afriat y no se ha validado con frameworks de serving estándar como vLLM o TGI, lo que limita su integración en producción.
- No se documentan sesgos conocidos ni tasas de alucinación específicas para este paquete; al heredar los pesos de Gemma 4, arrastra los sesgos del modelo base.
- El plegado de seguridad (apply_safety_fold) se basa en una base moral tridimensional Q42 derivada de un estudio previo; no se documenta su validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mattyxcakes/Gemma-4-31B-Loop-Compact
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Repositorio afriat (GitHub): https://github.com/xmattwest/afriat
- Resultados en la rama de publicación: https://github.com/xmattwest/afriat/tree/pubs/rotating-the-bottleneck/results/phase9_loop_compact
- Monografía Rotating the Bottleneck: https://shelltoho.me/pubs/rotating-the-bottleneck/
- Estudio previo Money is Moral (Part 1): https://shelltoho.me/pubs/money-is-moral/
- Web del autor: https://shelltoho.me/
- Google Scholar del autor: https://scholar.google.com/citations?user=khPjLQcAAAAJ&hl=en
- GitHub del autor: https://github.com/xmattwest
- Hugging Face del autor: https://huggingface.co/xmattwest
- ORCID: https://orcid.org/0009-0008-5557-9394
- DOI del paquete: https://doi.org/10.5281/zenodo.24419425
- Dataset afriat-bench: https://huggingface.co/datasets/xmattwest/afriat-bench
