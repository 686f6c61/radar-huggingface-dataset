# divinetribe/AesCode-32B-MLX-bf16

## Resumen

AesCode-32B-MLX-bf16 es la conversion a formato MLX, en precision completa bfloat16, del modelo multimodal microsoft/AesCode-32B, un ajuste fino de Qwen3-VL-32B-Instruct orientado a la generacion de artefactos visuales ricos en informacion (presentaciones, posters, dashboards, paginas de producto) a partir de una instruccion de texto y una imagen de referencia. El modelo lee una captura de pantalla o un diseno y escribe el HTML y CSS correspondiente. La conversion la mantiene el usuario divinetribe y preserva intacta la torre de vision, algo que no siempre ocurre en las conversiones MLX de modelos vision-lenguaje.

El modelo resuelve un problema concreto: la traduccion de diseno visual a codigo de maquetacion con fidelidad estetica, una tarea en la que los modelos de proposito general suelen fallar en la fidelidad de detalle. Con 33.357.390.064 parametros (aproximadamente 33,4 mil millones), hereda la arquitectura transformer densa multimodal de Qwen3-VL, con torre de vision y proyector hacia el decodificador de lenguaje. La ventana de contexto, el numero de tokens de entrenamiento y la composicion exacta del dataset no se detallan en la informacion disponible.

La relevancia actual del artefacto reside en su ejecucion local sobre Apple Silicon: al estar reempaquetado en MLX y en bf16, permite inferencia sin PyTorch, sin claves de API y sin telemetria en un Mac de la serie M, lo que facilita flujos de trabajo privados de generacion de codigo visual. El repositorio ocupa 66,7 GB y acumula 543 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal denso (Qwen3VLForConditionalGeneration), con torre de vision y decodificador de lenguaje |
| Parametros totales | 33.357.390.064 (aproximadamente 33,4 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (esta build); la familia incluye variantes 8-bit y 4-bit en repositorios separados |
| Idiomas soportados | Ingles (segun la model card y los metadatos) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX; tamano del repositorio 66,7 GB (aproximadamente 62 GB en disco) |

## Arquitectura y entrenamiento

El modelo base microsoft/AesCode-32B es un ajuste fino de Qwen/Qwen3-VL-32B-Instruct, un transformer multimodal denso con torre de vision que procesa imagenes y las proyecta al espacio del decodificador de lenguaje. La build aqui descrita conserva los 351 tensores `vision_tower.*` junto con `vision_config` y los configuradores del procesador, de modo que la ruta de vision queda operativa. La conversion a MLX no altera el comportamiento del modelo: son los mismos pesos bf16 reempaquetados y re-fragmentados para cargarse nativamente en Apple Silicon mediante `mlx-vlm`.

El entrenamiento especifico de AesCode combina la generacion de codigo con una senal de recompensa estetica; el paper asociado, "AesCode: Aesthetic Code Generation with Decoupled Cross-Modal Rewards" (arXiv:2610.18860), describe un esquema de recompensas desacopladas entre modalidades. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni de si se aplicaron fases de RLHF o DPO mas alla de lo que implica dicho esquema de recompensas. La unica innovacion tecnica documentada con detalle es el pipeline de conversion MLX con verificacion de la torre de vision mediante una prueba real sobre una captura de una pagina de producto.

## Capacidades

- Generacion de codigo HTML y CSS a partir de una imagen de referencia: reconstruye capturas de pantalla como maquetacion funcional.
- Generacion de artefactos visuales ricos: presentaciones, posters, dashboards y paginas de producto.
- Comprension de imagenes (image-text-to-text): audita capturas de pagina y produce analisis de SEO, marketing y accesibilidad, ademas de textos alternativos para imagenes.
- Razonamiento multimodal: combina la lectura de la imagen con instrucciones textuales para producir codigo coherente con el diseno.
- Generacion de texto conversacional en ingles.
- Capacidad de seguir reglas de formato y restricciones de estilo en la salida de codigo.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Modo thinking, audio u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Reconstruccion de interfaces a partir de capturas: se introduce un screenshot de una web o aplicacion y el modelo devuelve un unico archivo HTML con CSS en linea, util para prototipado rapido y migraciones de diseno a codigo.
- Generacion de paginas de producto para comercio electronico: dada una imagen de referencia de una ficha de producto, produce la maquetacion con precios, valoraciones y llamadas a la accion, como demuestra la prueba documentada sobre una pagina real.
- Creacion de dashboards y paneles de datos: convierte bocetos o referencias visuales en maquetacion HTML lista para integrar en herramientas de visualizacion.
- Generacion de presentaciones y posters: transforma una referencia visual en una composicion HTML/CSS apta para exportacion o publicacion web.
- Auditoria de accesibilidad y SEO asistida por vision: el modelo lee una captura de pagina y redacta recomendaciones de metadatos, estructura de encabezados y textos alternativos para imagenes.
- Desarrollo local y privado en Mac: al ejecutarse con `mlx-vlm` sobre Apple Silicon sin nube ni telemetria, encaja en flujos de trabajo con requisitos de confidencialidad, como la generacion de codigo sobre capturas de sistemas internos.
- Integracion en asistentes de codigo locales: la model card menciona su uso dentro de Claude Code Local, lo que permite generar maquetacion desde imagenes en un entorno de desarrollo completamente offline.

## Benchmarks y rendimiento

Los datos disponibles proceden del benchmark de los autores sobre 300 muestras de estilo infografia, con puntuacion de correccion en el seguimiento de reglas y calidad visual, tal como se citan en la model card del modelo base.

| Modelo (con imagen de referencia) | Overall | Visual |
|---|---|---|
| AesCode-32B | 85,89 | 77,44 |
| Claude Opus 4.8 (sin referencia) | 76,78 | No disponible |
| GPT-5.5 (sin referencia) | 76,31 | No disponible |
| Qwen3-VL-32B base (con referencia) | 61,10 | No disponible |

Segun la model card, AesCode-32B supera en 22,4 puntos la calidad visual del Qwen3-VL-32B de la misma escala. No existe un leaderboard publico independiente que liste AesCode; para metricas generales de vision del backbone conviene consultar las evaluaciones oficiales de Qwen3-VL. No se han publicado resultados de benchmarks especificos de la conversion MLX en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: en bf16 los pesos ocupan aproximadamente 62 GB en disco, por lo que la inferencia requiere del orden de 62 GB o mas de memoria unificada; las variantes 8-bit y 4-bit reducen el requisito a la mitad y a un cuarto respectivamente.
- GPU recomendadas: el modelo esta empaquetado para Apple Silicon (serie M) y se ejecuta con `mlx-vlm`; no esta pensado para GPU NVIDIA en este formato. Para el modelo base en PyTorch serian necesarias GPU de centro de datos como A100 o H100 de 80 GB.
- Cabe en GPU de consumo: en formato MLX, solo en Mac con memoria unificada suficiente (configuraciones de gama alta de la serie M); en GPU de consumo NVIDIA no es viable en bf16.
- Opciones de despliegue: `mlx-vlm` mediante `python -m mlx_vlm.generate`; el modelo base puede servirse con vLLM, TGI o llama.cpp segun el formato, aunque esos caminos no se documentan para esta build.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (benchmark AesCode) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-32B-MLX-bf16 | 33,4 mil millones | No disponible | 85,89 overall / 77,44 visual | Apache-2.0 | Hugging Face, formato MLX |
| microsoft/AesCode-32B | 33,4 mil millones | No disponible | 85,89 overall / 77,44 visual | Apache-2.0 | Hugging Face, pesos originales |
| Qwen3-VL-32B-Instruct | 32 mil millones (aproximado) | No disponible | 61,10 overall con referencia | Apache-2.0 | Hugging Face |
| Claude Opus 4.8 | No disponible | No disponible | 76,78 overall sin referencia | Propietaria | API de Anthropic |
| GPT-5.5 | No disponible | No disponible | 76,31 overall sin referencia | Propietaria | API de OpenAI |

La comparacion con los modelos propietarios debe leerse con cautela: sus resultados se obtuvieron sin imagen de referencia, mientras que AesCode y Qwen3-VL se evaluaron con referencia, por lo que las condiciones no son identicas.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles, lo que limita su uso en castellano u otros idiomas sin degradacion de calidad.
- Riesgo de alucinacion en la generacion de codigo: puede producir maquetacion que no corresponde fielmente a la imagen de referencia o inventar elementos ausentes.
- La ventana de contexto no esta documentada, por lo que no puede garantizarse el manejo de imagenes de alta resolucion o conversaciones largas.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-VL y del ajuste fino de Microsoft antes de desplegarlo en produccion.
- Esta build esta atada al ecosistema MLX y Apple Silicon; no es directamente utilizable en infraestructura NVIDIA sin reconvertir los pesos al formato original.
- El repositorio tiene un volumen de descargas bajo (543) y ningun like, lo que reduce la validacion comunitaria de la conversion.
- La model card incluye afirmaciones de marketing (estrellas de GitHub, descargas agregadas) que no constituyen evidencia tecnica del rendimiento del modelo.
- No se documentan resultados de benchmarks propios de la conversion MLX; las cifras citadas corresponden al modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/divinetribe/AesCode-32B-MLX-bf16
- Variante 8-bit: https://huggingface.co/divinetribe/AesCode-32B-MLX-8bit
- Variante 4-bit: https://huggingface.co/divinetribe/AesCode-32B-MLX-4bit
- Variante abliterated: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-bf16
- Modelo base: https://huggingface.co/microsoft/AesCode-32B
- Modelo Qwen3-VL-32B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Paper: https://arxiv.org/abs/2610.18860
- Herramienta Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
