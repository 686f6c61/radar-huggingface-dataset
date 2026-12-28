# ggufvault/Uni-Merge-Qwen3.5-2B-General-10in1-GGUF

## Resumen

Uni-Merge-Qwen3.5-2B-General-10in1-GGUF es la version cuantizada en formato GGUF del modelo multimodal inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1, un merge de diez modelos derivado de la linea Qwen3.5-2B. Lo publica el usuario ggufvault y esta pensado para despliegue local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con soporte de entrada imagen-texto (pipeline image-text-to-text) mediante proyector mmproj.

El modelo resuelve el problema de ejecutar un modelo multimodal de ~2,27 B de parametros en hardware de consumo, ofreciendo cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) calibradas con un corpus hibrido multidisciplinar (chat, tool calling, codigo y chain-of-thought). Su relevancia radica en el salto de calidad declarado por el autor frente al modelo base en tareas muy dispares: MMMU pasa de 36,00 a 48,56, GSM8K de 20,70 a 79,76 y MMLU de 33,47 a 69,82.

Se distribuye bajo licencia Apache 2.0, con idiomas declarados ingles y chino, y plantilla de chat ChatML compatible con modo think de Qwen. No consta informacion sobre descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con proyector de vision mmproj) |
| Parametros totales | 1.942.653.248 segun metadatos del Hub; 2,27 B segun la model card |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card menciona evaluacion de razonamiento a 16K, sin especificar ventana maxima) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M en este repo; IQ4_NL, IQ4_XS, IQ3_M en el repo hermano i1-GGUF |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (destinado a llama.cpp, Ollama, LM Studio, Jan, Open WebUI); el repo base usa safetensors/transformers |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de tipo conditional generation: un backbone de lenguaje Qwen3.5-2B combinado con un modulo de vision exportado como mmproj, lo que permite pasar imagenes junto con texto mediante marcadores de vision en la plantilla ChatML. La plantilla Jinja embebida en los GGUF gestiona imagenes y videos, con contadores de imagen y video y etiquetas de identificacion visual.

El modelo original se obtuvo combinando diez modelos ("10in1") mediante la tecnica UniMerge / CADS-Flow, que el autor etiqueta con los terminos uni-merge y cads-flow. No se detallan en la informacion disponible los tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. La cuantizacion se realizo con conversion estatica K-Quant de llama.cpp usando el corpus bartowski_v6 (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k y iamtarun/python_code_instructions_18k_alpaca.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Comprension de imagenes y video mediante entrada image-text-to-text y proyector mmproj.
- Razonamiento en modo think, con plantilla "Thinking-Ready" compatible con etiquetas think de Qwen.
- Tool calling y function calling, con formato de herramientas integrado en la plantilla y bloque tool_call en la respuesta.
- Razonamiento matematico y de codigo, reforzado por el merge y apreciable en las cifras de GSM8K, MATH-500 y LiveCodeBench.
- OCR multilingue segun los benchmarks especializados declarados (ThaiOCRBench, TurkishOCR-Bench, olmOCR-Bench), aunque los idiomas oficialmente soportados son en y zh.
- Capacidades multilingues limitadas a ingles y chino.
- Uso mediante runtimes compatibles: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Extraccion de informacion de documentos escaneados: el modelo acepta imagen y texto, y su rendimiento en tareas OCR (49,15 en olmOCR-Bench) permite pipelines de digitalizacion de facturas o formularios sin salir de la maquina local.
- Asistentes de escritorio offline con tool calling: la plantilla incluye bloque de herramientas, de modo que un agente local puede invocar funciones del sistema o APIs mediante function calling en Ollama o LM Studio.
- Tutoria y resolucion de problemas matematicos paso a paso: el modo think y el salto en GSM8K (de 20,70 a 79,76) lo hacen adecuado para explicaciones graduadas en aplicaciones educativas con CPU/GPU modesta.
- Autocompletado y asistencia de codigo en editores integrados con llama.cpp: el modelo se sirve en GGUF de bajo peso, encaja en un plugin de IDE y las cuantizaciones Q4_K_M reducen la huella en equipos portatiles.
- Analisis de imagenes en aplicaciones locales de accesibilidad: describir escenas o leer carteles en tiempo real desde una webcam empleando el proyector mmproj y una GPU de consumo.
- Prototipado rapido de productos conversacionales en ingles y chino: la licencia Apache 2.0 permite desplegar sin restricciones comerciales y comparar variantes Q4_K_M frente a Q6_K en pruebas A/B de calidad y latencia.
- Procesamiento en lote de imagenes y texto en estaciones sin conexion: al no requerir servicios en la nube, es util en entornos sanitarios, legales o industriales con requisitos de confidencialidad.

## Benchmarks y rendimiento

Los datos proceden de la model card, que copia las cifras del modelo base sin cuantizar. No se publican resultados medidos sobre los GGUF cuantizados.

| Benchmark | Base | UniMerge | Delta vs Base |
|---|---:|---:|---:|
| MMMU | 36,00 | 48,56 | +12,56 |
| BBH | 37,78 | 42,96 | +5,18 |
| MMBench-EN | 82,30 | 85,80 | +3,50 |
| C-Eval | 54,09 | 57,21 | +3,12 |
| HallusionBench | 68,03 | 69,72 | +1,69 |
| ARC-Challenge | 80,46 | 81,57 | +1,11 |
| Media comun-8 (6 benchmarks) | 59,78 | 64,30 | +4,53 |

| Categoria | Benchmark | Base | UniMerge | Delta vs Base |
|---|---|---:|---:|---:|
| LLM general | GSM8K | 20,70 | 79,76 | +59,06 |
| LLM general | MMLU | 33,47 | 69,82 | +36,35 |
| MLLM general | ThaiOCRBench | 28,33 | 49,73 | +21,40 |
| MLLM general | TurkishOCR-Bench | 79,37 | 93,37 | +14,00 |
| MLLM general | olmOCR-Bench | 46,96 | 49,15 | +2,19 |
| 16K thinking | MATH-500 | 12,00 | 65,80 | +53,80 |
| 16K thinking | GPQA-Diamond | 4,55 | 38,89 | +34,34 |
| 16K thinking | LiveCodeBench | 1,71 | 15,43 | +13,72 |
| Media especialistas (8 benchmarks) | - | 28,39 | 57,74 | +29,36 |

No se han publicado resultados de benchmarks propios ya cuantizados (Q4_K_M, Q5_K_M, Q6_K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion elegida; el repo ocupa 5,1 GB en total al incluir varias variantes, lo que sitúa cada archivo entre aproximadamente 1,4 GB y 2,5 GB segun nivel de cuantizacion.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM es suficiente para Q4_K_M; con 6-8 GB se puede usar Q6_K sin esfuerzo. GPU de datacenter como A100 o H100 no son necesarias, aunque funcionarian.
- Cabe en GPU de consumo: si, en modelos como RTX 3060 6 GB, RTX 4060 8 GB, RTX 4070 y similares; tambien en Apple Silicon con Metal.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y servidores compatibles con la API de endpoints. Para el modo multimodal se requiere cargar tambien el proyector mmproj.
- Latencia y throughput estimados: no disponible; no se han publicado mediciones especificas para esta cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-2B-General-10in1 (base) | ~2,27 B | no disponible | apache-2.0 | Hugging Face (safetensors) | Referencia sin cuantizar y con las cifras de benchmark |
| Uni-Merge-Qwen3.5-2B-General-10in1-i1-GGUF | ~2,27 B | no disponible | apache-2.0 | Hugging Face (GGUF iMatrix) | Variante con cuantizaciones IQ4_NL, IQ4_XS, IQ3_M del mismo autor |
| Qwen/Qwen3.5-2B | 2 B | no disponible | no disponible en la informacion | Hugging Face | Linea upstream declarada del modelo |
| Modelos multimodales GGUF de ~2 B (p. ej. familias VLM de 2B) | 2 B | no disponible | variable | Hugging Face | Categoria comparable, datos concretos no disponibles |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada; al entrenarse con corpus mayoritariamente en ingles y chino, es esperable un sesgo linguistico hacia esos idiomas.
- Riesgo de alucinacion: como todo modelo multimodal, puede inventar contenido en tareas OCR o descripcion de imagenes; las cifras de HallusionBench (69,72) indican que aun queda margen.
- Limitaciones de contexto o idioma: los idiomas oficiales son en y zh; el resto dependera de la capacidad transferida por el merge. No se especifica la ventana de contexto maxima, aunque el autor evalua razonamiento a 16K.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones relevantes, pero se debe respetar la atribucion al modelo original y su lineage Qwen.
- Caveats para produccion: los benchmarks son pre-cuantizacion y no hay mediciones de precision tras la conversion a GGUF; para uso multimodal hay que servir tambien el proyector mmproj; el repo no tiene descargas ni likes, por lo que conviene validar el modelo antes de adoptarlo.
- El modelo es un merge manual de diez pesos; aunque las cifras son buenas, el autor no documenta pruebas de estabilidad a largo plazo ni comportamiento en dominios fuera de los evaluados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Uni-Merge-Qwen3.5-2B-General-10in1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1
- Linea upstream: https://huggingface.co/Qwen/Qwen3.5-2B
- Variante i1-GGUF: https://huggingface.co/ggufvault/Uni-Merge-Qwen3.5-2B-General-10in1-i1-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Recursos de marca: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
