# master-is-six/Web-Qwen3.5-9B-Uncensored

## Resumen

Web-Qwen3.5-9B-Uncensored es un ajuste fino del modelo base Qwen/Qwen3.5-9B desarrollado por el usuario master-is-six, orientado especificamente a la generacion de frontend web, juegos interactivos y escenas Three.js/WebGL. El modelo parte de una arquitectura transformer de 9.409.813.744 parametros y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. Su propuesta principal es ofrecer capacidades de desarrollo web de alta calidad en un tamano que cabe en GPUs de consumo.

El autor lo presenta como un especialista "uncensored" (sin filtros de rechazo) capaz de generar paginas HTML completas en un solo fichero, con soporte para WebGL, visualizacion de datos y juegos interactivos. Segun la model card, alcanza un 86% de tasa de exito en su suite Frontend-50 y un 83,33% en Web-Hard-30, superando en 13,3 puntos porcentuales al modelo base Qwen4-35B-A3B en pruebas reales con Playwright Chromium. Estas cifras son declaradas por el autor y no estan verificadas de forma independiente.

El modelo se entrena mediante SFT completo con AdamW combinado con una tecnica propietaria denominada NSP-MoE (176 subespacios activos) y SimPO con grafo partido, ademas de una capa de "Whitened Rank-3 Oblique Spectral-HC". El pipeline declarado es image-text-to-text, lo que sugiere conservacion de capacidades multimodales del modelo base, aunque el modulo visual se mantiene intacto al 100% durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5) con ajuste NSP-MoE y SimPO |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (NSP-MoE con 176 subespacios, no es un MoE clasico) |
| Longitud de contexto | no disponible (las evaluaciones usan 4096 tokens de generacion) |
| Tipos de cuantizacion | GGUF en 6 niveles con imatrix, incluyendo DP-5GB (~5 GB VRAM) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo companion) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-9B, un transformer denso de aproximadamente 9.400 millones de parametros. El ajuste fino emplea AdamW completo junto con una tecnica denominada NSP-MoE, que activa 176 subespacios nucleares tanto en la fase de SFT como en la de SimPO con grafo partido (tau=0.02). Adicionalmente se aplica una capa de "Whitened Rank-3 Oblique Spectral-HC" con s=0.85. El modulo visual del modelo base (model.visual) se mantiene completamente intacto, lo que preserva las capacidades multimodales originales.

El entrenamiento se orienta a tareas de generacion de codigo frontend de un solo fichero, con enfasis en WebGL, Three.js, visualizacion de datos, juegos interactivos y SVG procedural. La model card menciona un "tradeoff honesto" de 1 epoca de NSP-MoE frente a 2 epocas de LoRA vanilla en la suite viral_showstopper_24, lo que sugiere que el autor priorizo la eficiencia del entrenamiento sobre el ajuste maximo en esa suite concreta. No se especifica el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de codigo frontend completo en un unico fichero HTML con CSS y JavaScript embebidos.
- Creacion de escenas Three.js y WebGL: la model card reporta 100% de exito en las tareas 3d_webgl de las tres suites principales.
- Desarrollo de juegos interactivos en navegador (90-100% de exito segun suite).
- Visualizacion de datos (dataviz 90% en Frontend-50).
- Generacion de SVG procedural (100% en viral_showstopper_24).
- Capacidades multimodales heredadas del modelo base (pipeline image-text-to-text declarado, modulo visual intacto).
- Razonamiento general y matematicas: ARC-Challenge 90%, GSM8K 82% segun el autor.
- Generacion de codigo general: HumanEval 66,67% pass@1.
- Modo "uncensored": sin filtros de rechazo en la generacion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Generacion de prototipos frontend de un solo fichero: el modelo produce paginas HTML completas con CSS y JS embebidos, adecuadas para demos rapidas y validacion de conceptos sin necesidad de configurar un pipeline de build.
- Creacion de escenas WebGL y Three.js: con un 100% de exito reportado en tareas 3d_webgl, es adecuado para generar visualizaciones 3D interactivas, configuradores de producto o experiencias inmersivas en navegador.
- Desarrollo de juegos interactivos en navegador: la suite interactive_game alcanza 90-100%, lo que lo hace util para generar mecanicas de juego, controles y logica de estado en un solo fichero.
- Visualizacion de datos en dashboards: con un 90% en dataviz, puede generar graficos interactivos, tablas y paneles con librerias ligeras embebidas.
- Generacion de SVG procedural: util para iconografia, ilustraciones generativas y graficos vectoriales dinamicos en produccion.
- Asistente de codificacion en local: al caber en ~5 GB de VRAM con la cuantizacion DP-5GB, puede desplegarse en estaciones de trabajo con GPUs de consumo para autocompletar y generar codigo frontend sin enviar datos a la nube.
- Evaluacion de calidad frontend automatizada: combinado con Playwright Chromium, el modelo puede integrarse en pipelines de CI para generar y validar paginas generadas automaticamente.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Suite | Metrica | Resultado |
|---|---|---|
| Frontend-50 (4096 tok) | L1 Pass Rate | 86,0% (avg L1 0,9098) |
| Web-Hard-30 (4096 tok) | L1 Pass Rate | 83,33% (avg L1 0,9107) |
| Craft-Motion-SDF-20 | L1 Pass Rate | 75,0% (avg L1 0,8700) |
| Viral-Showstopper-24 | L1 Pass Rate | 62,5% (avg L1 0,7625) |
| ARC-Challenge (n=100) | Accuracy | 90,0% |
| GSM8K (n=100) | Accuracy | 82,0% |
| HumanEval (n=60) | Pass@1 | 66,67% |
| Public-260 | Macro Avg | 79,56% |

Desglose por subcategoria en Frontend-50: 3d_webgl 100% (10/10), dataviz 90%, interactive_game 90%, zero_ext_img 100%. En Web-Hard-30: 3d_webgl 100% (6/6), mobile_ok 86,7%. El autor afirma una mejora de +13,3 pp frente al modelo base Qwen4-35B-A3B (70,0%) en Web-Hard-30, y de +8,56 pp en el macro de Public-260 frente a una version sin NSP (v6).

## Requisitos de hardware

- VRAM estimada: ~5 GB con la cuantizacion DP-5GB (GGUF); el repo safetensors completo ocupa 37,7 GB, por lo que en FP16 requiere aproximadamente 19-20 GB de VRAM.
- GPU recomendadas: para FP16, A100 40GB, H100, RTX 4090 (24 GB) o RTX 3090 (24 GB). Para cuantizaciones GGUF, RTX 3060 12GB, RTX 4060 Ti 16GB o incluso GPUs con 8 GB usando niveles de cuantizacion mas agresivos.
- Cabe en GPU de consumo: si, tanto en FP16 en GPUs de 24 GB como en cuantizaciones GGUF en GPUs de 8-12 GB.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM y TGI para safetensors en FP16/BF16. El repo companion incluye un proyector de vision (mmproj-F16) para el pipeline image-text-to-text.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Web-Qwen3.5-9B-Uncensored | 9,4B | no disponible | Apache 2.0 | Frontend/WebGL especializado |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | Apache 2.0 | Proposito general |
| Qwen4-35B-A3B (referencia del autor) | 35B (MoE) | no disponible | no disponible | Proposito general |

El autor compara su modelo con Qwen4-35B-A3B, afirmando una ventaja de 13,3 pp en Web-Hard-30 pese a tener un tamano 4 veces menor. No se dispone de datos de benchmarks independientes que permitan validar esta comparacion ni de otras alternativas especializadas en frontend con las que contrastar.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (verified: false en el model-index).
- El modelo es "uncensored": no aplica filtros de rechazo, lo que puede generar contenido inapropiado, ofensivo o inseguro en produccion. Requiere moderacion externa si se expone a usuarios finales.
- Riesgo de alucinacion en APIs, librerias y sintaxis de frameworks: como todo modelo generativo de codigo, puede inventar funciones o propiedades inexistentes.
- La suite viral_showstopper_24 solo alcanza 62,5%, lo que indica un rendimiento desigual en tareas creativas complejas.
- No se especifican los idiomas soportados; el entrenamiento parece centrado en ingles y codigo.
- No hay informacion sobre tool calling, agentes multi-paso ni longitud de contexto, lo que limita su evaluacion para flujos agenticos.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion por parte de la comunidad.
- Aunque la licencia es Apache 2.0, el modelo base Qwen3.5 puede tener sus propias condiciones que conviene revisar antes de uso comercial.
- El modulo visual se mantiene intacto pero no se documentan evaluaciones de vision; el pipeline image-text-to-text esta declarado pero no validado en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Web-Qwen3.5-9B-Uncensored
- Repo GGUF companion: https://huggingface.co/master-is-six/Web-Qwen3.5-9B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
