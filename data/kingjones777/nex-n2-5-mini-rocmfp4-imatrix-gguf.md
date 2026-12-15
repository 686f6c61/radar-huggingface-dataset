# kingjones777/Nex-N2.5-mini-ROCmFP4-imatrix-GGUF

## Resumen

Nex-N2.5-mini-ROCmFP4-imatrix-GGUF es una cuantización en formato GGUF de 4 bits del modelo multimodal Nex-N2.5-mini (nex-agi/Nex-N2.5-mini), publicada por el usuario kingjones777 y optimizada específicamente para el hardware AMD Strix Halo (gfx1151, Ryzen AI Max+ 395, Radeon 8060S). El modelo base es un transformer MoE de 35.107.181.936 parámetros con 40 capas (30 de atención lineal Gated DeltaNet y 10 de atención completa), 256 expertos enrutados con 8 activos por token y una ventana de contexto de 262.144 tokens, que procesa texto e imágenes.

La particularidad de esta publicación es el uso de una matriz de importancia (imatrix) para calibrar la elección de escalas en cada bloque de 4 bits, lo que reduce la divergencia KL respecto al modelo BF16 de referencia entre un 18 % y un 21 % sin cambiar el tamaño ni el coste computacional por token. Se distribuye en tres niveles (STRIX_LEAN, COHERENT y FAST) de entre 17,37 y 18,48 GiB, pensados para ejecutarse en un equipo con 128 GB de memoria unificada mediante el motor Super Roc o llama.cpp con soporte ROCm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (30 capas Gated DeltaNet de atención lineal + 10 capas de atención completa), 40 capas en total |
| Parametros totales | 35.107.181.936 |
| Parametros activos | 8 de 256 expertos enrutados activos (el número exacto de parámetros activos no está disponible) |
| Longitud de contexto | 262.144 tokens (en la medición de Super Roc se cargaron 131.072 tokens) |
| Tipos de cuantizacion | ROCmFP4 en tres niveles: STRIX_LEAN (17,46 GiB), COHERENT (18,48 GiB) y FAST (17,37 GiB); proyector de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con archivo imatrix separado en formato GGUF |

## Arquitectura y entrenamiento

El modelo base Nex-N2.5-mini emplea una arquitectura MoE de Qwen3.5 con 40 capas, de las cuales 30 usan Gated DeltaNet (atención lineal) y 10 usan atención completa, combinando 256 expertos enrutados con 8 activos por token. El pipeline declarado es image-text-to-text, por lo que el modelo incorpora un proyector de visión (en esta publicación, en BF16). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación de esta publicación concreta es la calibración mediante matriz de importancia: el cuantizador ROCmFP4 con la opción `--imatrix` elige la escala de cada bloque de 4 bits mediante una búsqueda exhaustiva que minimiza el error ponderado por la activación de calibración, en lugar de usar el criterio sin ponderar por defecto. La matriz se calculó sobre el GGUF BF16 con 129 fragmentos de 512 tokens en CPU, usando el conjunto de calibración bartowski calibration_datav3.txt, y se cargaron 510 entradas. El resultado es una mejora medible de calidad (KLD entre un 18,2 % y un 20,7 % menor según el nivel) con idéntico tamaño y coste por token. No hay cabecera MTP en ninguno de los repositorios.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento activable por petición mediante `chat_template_kwargs.enable_thinking` (etiquetas think).
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text, proyector de visión BF16 verificado como "pass" en las mediciones).
- Generación de código: medido a 73,6 tok/s de media en dos prompts de código.
- Tool calling / function calling: medido en 7/8 en modo required y 7/8 en modo auto.
- Razonamiento multi-paso y uso en agentes, gracias a la ventana de contexto de 262.144 tokens.
- Caché de prompt: en la segunda vuelta se reutilizaron 6.962 de 6.986 tokens de prompt.
- Capacidades multilingües: no disponible (los idiomas no están declarados en la ficha).

## Casos de uso

- Asistente local multimodal en escritorio: el modelo procesa imágenes y texto con un proyector de visión BF16 y cabe en la memoria unificada de un Ryzen AI Max+ 395 con 128 GB, lo que permite describir capturas, diagramas o documentos escaneados sin salir del equipo.
- Generación de código en un flujo de desarrollo local: con 73,6 tok/s en prompts de código y soporte de tool calling (7/8 en las pruebas), puede integrarse en un asistente de edición que invoque herramientas del sistema o del repositorio.
- Agentes con contexto largo: la ventana de 262.144 tokens y la caché de prompt (6.962 de 6.986 tokens reutilizados en la segunda vuelta) lo hacen adecuado para agentes que mantienen conversaciones largas o analizan repositorios y documentos extensos.
- Atención al cliente o asistencia técnica multi-turno: el modo de pensamiento activable por petición permite respuestas rápidas por defecto y razonamiento profundo cuando la consulta lo requiere, con un throughput de 67-73 tok/s.
- Procesamiento de documentos con imágenes: al combinar visión y contexto largo, puede extraer información de informes, facturas o capturas y razonar sobre varias páginas en una sola ventana.
- Evaluación e investigación de cuantizaciones: los tres niveles con métricas KLD frente a BF16 permiten estudiar el compromiso calidad/tamaño en hardware AMD, con datos reproducibles sobre wikitext-2 test.
- Despliegue en servidor local compatible con OpenAI: el motor Super Roc expone un servidor en 127.0.0.1:8080 con nombre de modelo servido, lo que facilita integrarlo en aplicaciones existentes mediante la API estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se publican métricas de calidad de cuantización frente al GGUF BF16 de referencia sobre wikitext-2 test (40 fragmentos de 1.023 tokens puntuados, 40.920 tokens en total):

| Nivel | Build | Tamano | KLD vs BF16 | Top-1 igual | PPL (x BF16) | KLD percentil 99 |
|---|---|---:|---:|---:|---:|---:|
| STRIX_LEAN | estándar | 17,46 GiB | 0,1044 ± 0,0014 | 86,66 % | 6,4740 ± 0,0798 (x1,0393) | 0,9267 |
| STRIX_LEAN | imatrix | 17,46 GiB | 0,0852 ± 0,0013 | 87,85 % | 6,3536 ± 0,0770 (x1,0200) | 0,7372 |
| COHERENT | estándar | 18,48 GiB | 0,0971 ± 0,0013 | 87,29 % | 6,5617 ± 0,0812 (x1,0534) | 0,8745 |
| COHERENT | imatrix | 18,48 GiB | 0,0769 ± 0,0012 | 88,46 % | 6,3601 ± 0,0770 (x1,0210) | 0,6852 |
| FAST | estándar | 17,37 GiB | 0,1088 ± 0,0014 | 86,41 % | 6,5498 ± 0,0809 (x1,0515) | 0,9568 |
| FAST | imatrix | 17,37 GiB | 0,0890 ± 0,0013 | 87,45 % | 6,3681 ± 0,0773 (x1,0223) | 0,7847 |

La mejora de imatrix frente al build estándar es de -18,5 % de KLD en STRIX_LEAN (10,0 sigma), -20,7 % en COHERENT (11,3 sigma) y -18,2 % en FAST (10,2 sigma).

Rendimiento medido en Ryzen AI Max+ 395 con 128 GB, Super Roc 0.20.0, una petición a la vez (23-11-2026):

| Metrica | Valor |
|---|---|
| Tiempo de carga | 20 s |
| Prompt tok/s (p1k) | 1750,2 |
| Prompt tok/s (p8k) | 1863,7 |
| Generación tok/s (p1k) | 73,19 |
| Generación tok/s (p8k) | 67,18 |
| Generación de código tok/s | 73,6 (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Caché de prompt vuelta 2 | 6962 / 6986 tokens |
| Contexto cargado | 131.072 tokens |
| Visión | pass |
| Drafter | off |

## Requisitos de hardware

- VRAM estimada: entre 17,37 y 18,48 GiB para los pesos cuantizados según el nivel, más el proyector de visión BF16 y la memoria de contexto; el contexto cargado de 131.072 tokens se midió en un equipo con 128 GB de memoria unificada.
- GPU recomendadas: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151, Strix Halo) es el objetivo declarado y el único hardware con mediciones publicadas.
- Cabe en GPU de consumo: sí, en equipos con memoria unificada de 128 GB como el Ryzen AI Max+ 395; no hay datos para GPUs NVIDIA de consumo.
- Opciones de despliegue: Super Roc 0.20.0 (servidor local con API compatible), Lemonade (configurando `llamacpp.rocm_bin`), y llama.cpp con soporte ROCm y los formatos ROCmFP4 de ROCmFPX.
- Latencia y throughput: 1750,2 tok/s de prompt (p1k) y 1863,7 tok/s (p8k); generación de 73,19 tok/s (p1k) y 67,18 tok/s (p8k); carga en 20 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nex-N2.5-mini-ROCmFP4-imatrix-GGUF (esta ficha) | 35,1 B totales, MoE 8/256 activos | 262.144 | KLD 0,0769-0,0890 vs BF16; 73,19 tok/s en Strix Halo | Apache 2.0 | GGUF, ROCmFP4, tres niveles |
| Nex-N2.5-mini-ROCmFP4-GGUF (build estándar) | 35,1 B totales, MoE 8/256 activos | 262.144 | KLD 0,0971-0,1088 vs BF16 | Apache 2.0 | GGUF, ROCmFP4, tres niveles |
| nex-agi/Nex-N2.5-mini (modelo base) | 35,1 B totales, MoE 8/256 activos | 262.144 | Referencia BF16 | Apache 2.0 | Pesos del modelo base |

No se dispone de datos de benchmarks de tareas para comparar con otros modelos de la misma categoría; la comparativa se limita a las variantes del mismo modelo base publicadas en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la ficha no documenta sesgos del modelo base ni de la cuantización.
- Riesgo de alucinación: no se han publicado evaluaciones específicas; como modelo de razonamiento con modo de pensamiento, conviene validar las salidas en tareas críticas.
- Limitaciones de contexto o idioma: la ventana es de 262.144 tokens, pero las mediciones de rendimiento se hicieron con 131.072 tokens cargados; los idiomas soportados no están declarados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base nex-agi/Nex-N2.5-mini y de las herramientas de cuantización (ROCmFPX y llama.cpp/ggml, MIT).
- La cuantización a 4 bits introduce una divergencia respecto al BF16 (KLD de 0,0769-0,0890); en tareas sensibles a la precisión conviene usar el nivel COHERENT o el modelo base.
- El rendimiento medido corresponde a una sola petición a la vez en Strix Halo con Super Roc 0.20.0; no hay datos de concurrencia ni de otros motores.
- No hay cabecera MTP, por lo que no se dispone de decodificación especulativa con drafter en estos repositorios.
- El modelo está optimizado para ROCmFP4 en gfx1151; en otras GPUs el formato puede no ser compatible o requerir conversión.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos o VRAM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kingjones777/Nex-N2.5-mini-ROCmFP4-imatrix-GGUF
- Modelo base: https://huggingface.co/nex-agi/Nex-N2.5-mini
- Build estándar companion: https://huggingface.co/kingjones777/Nex-N2.5-mini-ROCmFP4-GGUF
- Motor Super Roc: https://github.com/kingjones30/superroc
- Documentación de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
- Perfil de Carlo Pasquale: https://github.com/charlie12345
- Perfil de Donato Capitella: https://github.com/kyuz0
