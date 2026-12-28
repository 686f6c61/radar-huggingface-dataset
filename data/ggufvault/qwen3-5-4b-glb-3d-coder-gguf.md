# ggufvault/Qwen3.5-4B-GLB-3D-Coder-GGUF

## Resumen

Qwen3.5-4B-GLB-3D-Coder-GGUF es la version cuantizada en formato GGUF del modelo ccore/Qwen3.5-4B-GLB-3D-Coder, un ajuste fino de Qwen/Qwen3.5-4B orientado a generacion de codigo para 3D, concretamente scripts de Three.js, activos GLB y codigo para Godot. La cuantizacion la publica el usuario ggufvault bajo licencia Apache 2.0 y esta pensada para ejecucion local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo conserva la naturaleza multimodal del Qwen3.5-4B original (pipeline image-text-to-text, con vision y proyector mmproj), de modo que acepta imagenes y texto como entrada ademas de generar texto. Con 4,54 mil millones de parametros (4.205.751.296 en los metadatos del Hub para los pesos del transformador), se situa en la franja de modelos pequenos ejecutables en GPU de consumo.

Su relevancia actual radica en que permite generar y depurar codigo de graficos 3D, pipelines de activos GLB y scripts de motor de juego sin salir del equipo local, con las ventajas de privacidad y coste cero de inferencia que aporta el formato GGUF. El repositorio ocupa 6,5 GB e incluye cuantizaciones estaticas K-Quant Q5_K_M y Q4_K_M, con plantilla de chat ChatML embebida en cada archivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (multimodal, vision-lenguaje) |
| Parametros totales | 4,54B (4.205.751.296 en metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K_M, Q4_K_M (metodo estatico K-Quant via llama.cpp; el autor menciona tambien Q8_0 y Q6_K como referencia del metodo) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con proyector multimodal mmproj) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen3.5-4B, un modelo multimodal de tipo vision-lenguaje cuyo identificador de arquitectura en Transformers es Qwen3_5ForConditionalGeneration. Acepta entradas de texto e imagen (y video segun la plantilla de chat embebida, que contempla marcadores de imagen y video) y genera texto. La plantilla de chat es ChatML en formato Qwen, con etiquetas speciales `<|im_start|>`, `<|im_end|>`, `<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`, `<|video_pad|>` y soporte de llamadas a herramientas mediante `<tool_call>`.

El ajuste fino de ccore/Qwen3.5-4B-GLB-3D-Coder se realizo sobre el dataset ccore/ThreeJS-3D-GLB-Assets, segun los metadatos de la model card. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF, DPO u otras tecnicas de alineacion. La cuantizacion se realizo con llama.cpp mediante conversiones estaticas K-Quant y la plantilla de chat va embebida en cada GGUF (7.756 caracteres, copiada del modelo base).

## Capacidades

- Generacion de texto en ingles con modo conversacional (etiqueta `conversational`).
- Generacion y explicacion de codigo, con especializacion en Three.js, activos GLB/GLTF y Godot.
- Capacidad multimodal de entrada: imagenes y texto (pipeline image-text-to-text), con proyector mmproj distribuido aparte en el repositorio.
- Soporte de llamadas a herramientas (tool calling) segun la plantilla ChatML con `<tool_call>`, aunque el formato de parametros puede variar entre plantillas.
- Modo de razonamiento tipo "thinking" (plantilla ChatML descrita como thinking-ready).
- Ejecucion local compatible con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Multilingue limitado al ingles en los metadatos del modelo.

## Casos de uso

- Generacion de escenas Three.js: el modelo puede producir codigo de inicializacion de escena, camaras, luces y carga de activos GLB, reduciendo el tiempo de prototipado de visores 3D web.
- Conversion y manipulacion de activos GLB: asistencia para escribir scripts de procesado (gltf-transform, gltfjsx, optimizadores de mallas) y corregir problemas frecuentes de importacion de GLB.
- Desarrollo de proyectos Godot: generacion de GDScript para controladores de personajes, shaders sencillos y carga de recursos 3D dentro de un proyecto Godot, con el modelo ejecutandose en local.
- Asistente de codigo offline en el editor: integrado via LM Studio o Ollama como backend de autocompletado y chat en el IDE, sin enviar codigo propietario a un servicio externo.
- Revisión de capturas y maquetas 3D: aprovechando la capacidad multimodal, el modelo puede recibir capturas de un viewport o una escena y sugerir cambios en el codigo o senalar problemas de composicion.
- Educacion y documentacion: generacion de tutoriales y ejemplos en ingles sobre Three.js, GLB y Godot, utiles para formacion de desarrolladores junior en entornos sin conexion.
- Integracion en pipelines de previsualizacion: como herramienta local en un flujo CI/CD o de automatizacion de activos que valide y transforme ficheros GLB mediante scripts generados por el modelo (siempre con revision humana).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks especificos del ajuste fino de ccore/Qwen3.5-4B-GLB-3D-Coder en la informacion disponible. La model card remite a las figuras de Qwen/Qwen3.5-4B como referencia previa a la cuantizacion, pero no se incluyen numeros concretos en el texto proporcionado.

| Modelo | MMLU | HumanEval | GSM8K | Contexto | Licencia |
|---|---|---|---|---|---|
| Qwen3.5-4B-GLB-3D-Coder (GGUF) | no disponible | no disponible | no disponible | no disponible | apache-2.0 |
| Qwen/Qwen3.5-4B (referencia) | no disponible en texto | no disponible en texto | no disponible en texto | no disponible | apache-2.0 |
| Alternativas locales 3B-4B | no disponible | no disponible | no disponible | no disponible | variable |

## Requisitos de hardware

- VRAM estimada en inferencia (solo pesos, sin KV cache ni proyector): en torno a 3,0 GB para Q4_K_M y 3,4 GB para Q5_K_M; con el proyector mmproj y el KV cache en contexto largo suele necesitarse entre 4 y 6 GB segun configuracion.
- GPU recomendadas: NVIDIA RTX 3060 6GB, RTX 4060 8GB, RTX 4070 12GB o superiores para uso comodo; A100, H100 o L40S para despliegue de alto rendimiento y contexto amplio.
- Compatibilidad con GPU de consumo: si, es viable a partir de 6GB de VRAM con Q4_K_M y de 8GB si se usa Q5_K_M junto con el proyector de vision.
- Opciones de despliegue: llama.cpp, Ollama (con Modelfile o importacion directa), LM Studio, Jan, Open WebUI y otros frontales que consuman GGUF; para servidor escalable puede envolverse a traves de llama-server.
- Latencia y throughput: no disponibles en la informacion proporcionada; en hardware de consumo conviene esperar velocidades de decodificacion del orden de decenas de tokens por segundo con Q4_K_M y GPU de 8-12GB, pero no se confirma cifra oficial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-GLB-3D-Coder-GGUF | 4,54B | no disponible | si (vision) | apache-2.0 | GGUF para llama.cpp/Ollama/LM Studio |
| ccore/Qwen3.5-4B-GLB-3D-Coder (base) | 4,54B | no disponible | si (vision) | apache-2.0 | Transformers safetensors |
| Qwen/Qwen3.5-4B | ~4B | no disponible | si (vision) | apache-2.0 | safetensors, ecosistema amplio |
| Otros GGUF coder 3B-4B (Qwen2.5-Coder, Llama 3.2 3B) | 3-4B | hasta 32k-128k en variantes conocidas | solo texto | variable (Apache/MIT/otras) | amplia en Hugging Face |

La ventaja diferencial frente a coder GGUF de texto es el ajuste especifico en Three.js, GLB y Godot y la capacidad multimodal; la desventaja es un ecosistema mucho mas pequeno (repositorio nuevo con 0 descargas y 0 likes en el momento de la consulta) y documentacion reducida.

## Limitaciones y advertencias

- Idioma: los metadatos indican solo ingles; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion en codigo de APIs concretas (Three.js, Godot) por ser un ajuste fino pequeno; conviene validar siempre la salida ejecutandola.
- El modelo hereda sesgos de Qwen3.5-4B y del dataset ThreeJS-3D-GLB-Assets, que no esta detallado.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion, pero requiere atribucion y mantenimiento del aviso de licencia.
- La cuantizacion GGUF introduce degradacion respecto al modelo en safetensors, especialmente en Q4_K_M; para tareas con precision alta conviene Q5_K_M o superior.
- La plantilla de chat embebida contempla imagenes y videos, pero la calidad real de la vision en esta cuantizacion pequena puede ser limitada y no esta evaluada.
- El repositorio es reciente (2026-12-28) y presenta 0 descargas y 0 likes; no existe comunidad activa ni validacion independiente.
- No se dispone de informacion publicada sobre longitud de contexto, temperatura recomendada mas alla de la generation_config del modelo base (temperature=0.8, top_p=0.95, top_k=40) ni sobre latencias en hardware concreto.
- Uso en produccion: al ser un ajuste fino pequeno, la fiabilidad en tareas complejas puede requerir sistemas de verificacion (tests, linters, compilacion de escenas) alrededor del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-4B-GLB-3D-Coder-GGUF
- Modelo base: https://huggingface.co/ccore/Qwen3.5-4B-GLB-3D-Coder
- Upstream: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset: https://huggingface.co/datasets/ccore/ThreeJS-3D-GLB-Assets
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del cuantizador: https://huggingface.co/ggufvault
