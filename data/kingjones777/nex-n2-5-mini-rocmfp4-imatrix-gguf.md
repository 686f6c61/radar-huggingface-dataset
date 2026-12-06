# kingjones777/Nex-N2.5-mini-ROCmFP4-imatrix-GGUF

## Resumen

Nex-N2.5-mini-ROCmFP4-imatrix-GGUF es una cuantización de 4 bits del modelo multimodal nex-agi/Nex-N2.5-mini, publicada por el usuario kingjones777 y orientada específicamente al hardware AMD Strix Halo (gfx1151, Ryzen AI Max / Ryzen AI Max 395, Radeon 8060S). El modelo base es un transformer MoE de tipo Qwen3.5 con 35.107.181.936 parámetros totales, 40 capas (30 de atención lineal Gated DeltaNet y 10 de atención completa), 256 expertos enrutados con 8 activos por token y una ventana de contexto de 262.144 tokens, con entrada de texto e imagen.

El interés de esta publicación no reside en el modelo en sí, sino en el proceso de cuantización: emplea la ruta de cuantizador ponderado por importancia de ROCmFP4 con una importance matrix (imatrix) calibrada sobre bartowski calibration_datav3.txt, de modo que la escala de cada bloque de 4 bits se elige minimizando el error ponderado por la activación, no de forma no ponderada. El resultado es que, con el mismo ancho de bits y los mismos tipos de tensor, mejora la fidelidad respecto a BF16 sin cambiar el tamaño ni el coste computacional por token.

Se publican tres niveles (STRIX_LEAN, COHERENT y FAST) de aproximadamente 17-18 GiB, con métricas de divergencia KL medidas contra logits BF16 sobre wikitext-2 test. La recomendación del autor es empezar por COHERENT, que ofrece la mejor fidelidad con un coste de espacio y velocidad muy contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE tipo Qwen3.5: 40 capas (30 Gated DeltaNet de atención lineal + 10 de atención completa), 256 expertos enrutados / 8 activos |
| Parametros totales | 35.107.181.936 (modelo base); 446.571.248 (dato reportado en safetensors del repo) |
| Parametros activos | 8 de 256 expertos enrutados por token (número absoluto de parámetros activos no disponible) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | ROCmFP4 de 4 bits con imatrix; tres niveles: STRIX_LEAN, COHERENT, FAST |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con proyector de visión incluido |

## Arquitectura y entrenamiento

El modelo base es un MoE híbrido de 40 capas que combina 30 capas de atención lineal Gated DeltaNet con 10 capas de atención completa, 256 expertos enrutados de los que se activan 8 por token, y una ventana de contexto de 262.144 tokens. Es multimodal texto-imagen (pipeline image-text-to-text) e incorpora capacidades de razonamiento. No hay cabeza MTP en ninguno de los repositorios. Los detalles de composición del dataset de entrenamiento, número de tokens y si hubo RLHF/DPO no están disponibles en la información proporcionada.

La innovación técnica de esta publicación es la calibración con importance matrix: se computó sobre el GGUF BF16 en CPU, con 129 fragmentos de 512 tokens (510 entradas cargadas de los logs de cuantización de N3), y se aplicó mediante búsqueda exhaustiva de escala por bloque ponderada por activaciones. El fichero de imatrix es `Nex-N2.5-mini.imatrix` en formato GGUF, con sha256 `7e5afffc822c64a7b43a1223d0094fb60895a521f6c89b912409d25091bd17f8`. La evaluación se hizo sobre un corpus distinto al de calibración (wikitext-2 test, `-c 2048`, 40 fragmentos de 1.023 tokens puntuados = 40.920 tokens), comparando la distribución del siguiente token contra BF16 mediante divergencia KL.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento (etiquetas think) según los tags del repositorio.
- Procesamiento de imagen y texto de forma conjunta (pipeline image-text-to-text), con proyector de visión incluido en los GGUF.
- Mezcla de expertos con 8 expertos activos por token, lo que permite un cómputo por token muy inferior al de un modelo denso del mismo tamaño total.
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos y conversaciones de muchos turnos.
- Capacidades multilingües: no disponible (no se especifican idiomas).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible explícitamente; el modo de razonamiento y el contexto largo son compatibles con flujos agénticos, pero no se documenta integración específica.
- Ejecución en llama.cpp sobre backend ROCm (ROCm0) y Vulkan (Vulkan0) en hardware AMD Strix Halo.

## Casos de uso

- Asistente local en un Ryzen AI Max 395: con 17-18 GiB de pesos en los tres niveles y memoria unificada del Strix Halo, el modelo cabe en un equipo de escritorio sin GPU discreta, permitiendo un asistente privado con visión y contexto largo.
- Análisis de documentos extensos: la ventana de 262.144 tokens permite cargar informes, contratos o expedientes completos y hacer preguntas sobre ellos sin trocear el contenido en un pipeline RAG.
- Procesamiento de capturas y documentos escaneados: al ser image-text-to-text, puede extraer y razonar sobre contenido de imágenes dentro de un flujo de digitalización o revisión documental.
- Razonamiento asistido en desarrollo: el modo de razonamiento y el contexto largo permiten analizar repositorios o trazas de error extensas y proponer correcciones paso a paso.
- Despliegue en entornos con requisitos de soberanía del dato: al ejecutarse en llama.cpp sobre hardware de consumo AMD con licencia Apache 2.0, es viable en escenarios donde no se permite enviar datos a la nube.
- Evaluación de cuantizaciones en producción: los tres niveles con métricas KLD publicadas permiten elegir el compromiso fidelidad/tamaño adecuado y comparar el comportamiento real en el backend ROCm0 o Vulkan0 antes de fijar una configuración.
- Prototipado de aplicaciones multimodales: sirve como banco de pruebas local para pipelines de imagen y texto antes de escalar a infraestructura mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos publicados son métricas de fidelidad de cuantización y velocidad medidas por el autor:

| Nivel | Build | Tamano | KLD vs BF16 | Top-1 igual | PPL (x BF16) | KLD percentil 99 |
|---|---|---:|---:|---:|---:|---:|
| STRIX_LEAN | estandar | 17,46 GiB | 0,1044 ± 0,0014 | 86,66 % | 6,4740 (x1,0393) | 0,9267 |
| STRIX_LEAN | imatrix | 17,46 GiB | 0,0852 ± 0,0013 | 87,85 % | 6,3536 (x1,0200) | 0,7372 |
| COHERENT | estandar | 18,48 GiB | 0,0971 ± 0,0013 | 87,29 % | 6,5617 (x1,0534) | 0,8745 |
| COHERENT | imatrix | 18,48 GiB | 0,0769 ± 0,0012 | 88,46 % | 6,3601 (x1,0210) | 0,6852 |
| FAST | estandar | 17,37 GiB | 0,1088 ± 0,0014 | 86,41 % | 6,5498 (x1,0515) | 0,9568 |
| FAST | imatrix | 17,37 GiB | 0,0890 ± 0,0013 | 87,45 % | 6,3681 (x1,0223) | 0,7847 |

Mejora de imatrix frente al build estándar: STRIX_LEAN -18,5 % de KLD (10,0σ), COHERENT -20,7 % (11,3σ), FAST -18,2 % (10,2σ). La perplejidad de referencia BF16 en la primera ventana fue 5,6964 (5,6953 en Vulkan0).

Rendimiento medido (llama.cpp):

| Nivel | Decodificacion ROCm0 | Decodificacion Vulkan0 | Prefill ROCm0 |
|---|---:|---:|---:|
| STRIX_LEAN | 63,29 tok/s | 67,77 tok/s | 1145 tok/s |
| COHERENT | 61,56 tok/s | 67,81 tok/s | 1184 tok/s |
| FAST | 63,03 tok/s | 68,44 tok/s | 1154 tok/s |

## Requisitos de hardware

- VRAM/memoria estimada: entre 17,37 GiB (FAST) y 18,48 GiB (COHERENT) solo para los pesos; hay que añadir el espacio de contexto KV y el proyector de visión.
- Hardware objetivo: AMD Strix Halo (gfx1151), Ryzen AI Max / Ryzen AI Max 395 con Radeon 8060S y memoria unificada. El tamaño encaja en configuraciones de 32 GB o más de memoria unificada.
- GPU discretas: no se documentan requisitos ni pruebas en A100, H100 o RTX 4090; el repositorio está optimizado para ROCm en AMD.
- Cabe en GPU de consumo: sí, en el sentido de que está pensado para el iGPU de Strix Halo; no se confirma compatibilidad con GPUs de consumo NVIDIA.
- Opciones de despliegue: llama.cpp con backend ROCm (ROCm0) o Vulkan (Vulkan0), sobre el servidor sin parchear `d3ca537`.
- Latencia y throughput: 61,56-63,29 tok/s de decodificación en ROCm0 y 67,77-68,44 tok/s en Vulkan0; prefill de 1145-1184 tok/s en ROCm0. Las diferencias de velocidad entre niveles son inferiores al 3 % y el autor las considera dentro del ruido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Nex-N2.5-mini ROCmFP4 imatrix (este repo) | 35,1 B totales, MoE 8/256 | 262.144 | GGUF 4 bits | Apache 2.0 | Optimizado para Strix Halo; métricas KLD publicadas |
| Nex-N2.5-mini ROCmFP4 estandar | 35,1 B totales, MoE 8/256 | 262.144 | GGUF 4 bits | Apache 2.0 | Mismo tamaño, peor KLD (-18 % a -21 % relativo) |
| nex-agi/Nex-N2.5-mini (BF16) | 35,1 B totales, MoE 8/256 | 262.144 | safetensors | Apache 2.0 | Referencia de calidad; requiere mucha más memoria |

No se dispone de datos de benchmarks estándar ni de comparaciones con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K); la evaluación disponible mide solo fidelidad de cuantización y velocidad.
- Los idiomas soportados no están documentados; no se puede garantizar un rendimiento adecuado en castellano sin pruebas propias.
- El modelo es una cuantización de 4 bits: la divergencia KL frente a BF16 es de 0,0769-0,0890 según nivel, con un 11,5-12,6 % de tokens en los que el top-1 difiere del modelo de referencia. En tareas sensibles a la precisión (código, matemáticas, extracción de datos) conviene validar.
- El hardware objetivo es muy específico (AMD Strix Halo, gfx1151); el rendimiento en otras GPUs o backends no está documentado y puede degradarse.
- Las métricas de calidad se midieron con la referencia BF16 calculada en CPU; el autor remite a la sección de problemas conocidos para el motivo de no usar la GPU como referencia.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; son heredados del modelo base nex-agi/Nex-N2.5-mini.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de calibración empleados.
- El repositorio tiene un volumen de descargas muy bajo (106) y ningún like, por lo que la validación por parte de la comunidad es escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Nex-N2.5-mini-ROCmFP4-imatrix-GGUF
- Modelo base: https://huggingface.co/nex-agi/Nex-N2.5-mini
- Build estándar companion: https://huggingface.co/kingjones777/Nex-N2.5-mini-ROCmFP4-GGUF
- Calibration set de referencia: bartowski calibration_datav3.txt (mencionado en la model card, sin URL en la información disponible)
- Paper, blog o demo adicionales: no disponibles
