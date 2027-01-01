# divinetribe/AesCode-32B-abliterated-MLX-4bit

## Resumen

AesCode-32B-abliterated-MLX-4bit es una cuantizacion a 4 bits en formato MLX del modelo microsoft/AesCode-32B, un finetune de Qwen3-VL-32B-Instruct (arquitectura Qwen3VLForConditionalGeneration) especializado en generacion de codigo estetico: recibe una captura de pantalla y produce el HTML y CSS necesarios para recrearla (diapositivas, carteles, paneles de control, paginas de producto). Lo publica el usuario divinetribe (github.com/nicedreamzapp) para ejecucion local en Apple Silicon mediante mlx-vlm.

La particularidad de esta build es que aplica abliteracion por direccion de rechazo (Arditi et al. 2024, arXiv:2406.11717) unicamente sobre la torre de lenguaje, tomando la direccion de la capa 44 de 64, mientras que la torre de vision queda intacta. Solo la torre de lenguaje se cuantiza a 4 bits; los 351 tensores `vision_tower.*` se mantienen en bfloat16 para preservar la calidad de la ruta de imagen.

Es relevante porque permite ejecutar un modelo multimodal de generacion de interfaz completamente offline en un Mac de la serie M, con un tamano en disco de unos 18 GB (19,6 GB de repositorio) y licencia apache-2.0, sin dependencia de APIs en la nube. El modelo base procede de un paper de Microsoft (arXiv:2610.18860) que reporta resultados de 85,89 en su benchmark propio de 300 muestras de tipo infografia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal tipo Qwen3VLForConditionalGeneration (torre de lenguaje + torre de vision) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado y la model card no lo declara) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits en la torre de lenguaje; bfloat16 en la torre de vision (351 tensores `vision_tower.*` sin cuantizar) |
| Idiomas soportados | Ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion, no un entrenamiento nuevo. Parte de microsoft/AesCode-32B, que a su vez es un finetune de Qwen/Qwen3-VL-32B-Instruct, un modelo multimodal con torre de lenguaje y torre de vision que acepta imagen y texto y genera texto. Sobre la torre de lenguaje se aplica ablacion direccional de la direccion de rechazo (Arditi et al. 2024) usando la direccion extraida de la capa 44 de 64; la torre de vision no se modifica. Despues, solo la torre de lenguaje se cuantiza a 4 bits, manteniendo la torre de vision completa en bfloat16.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el proceso original de AesCode-32B. El paper citado por el autor, "AesCode: Aesthetic Code Generation with Decoupled Cross-Modal Rewards" (arXiv:2610.18860), describe el metodo de generacion de codigo estetico con recompensas cross-modales desacopladas, pero los detalles de entrenamiento no se incluyen en la informacion disponible.

## Capacidades

- Generacion de codigo HTML y CSS a partir de una captura de pantalla: recrea diapositivas, carteles, paneles de control y paginas de producto.
- Vision multimodal: lectura e interpretacion de imagenes de interfaz, incluidos elementos de interfaz como botones, menus, iconos, precios y etiquetas.
- Generacion de texto conversacional en ingles.
- Generacion de texto alternativo (alt-text) y auditorias de SEO, marketing y accesibilidad sobre capturas de paginas reales.
- Capacidad de "abliterated": eliminacion de la direccion de rechazo en la torre de lenguaje, lo que reduce las negativas del modelo ante solicitudes.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso en la informacion disponible.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Recreacion de interfaces desde capturas: el modelo recibe una imagen de una pagina o panel y devuelve un HTML con CSS en linea. Adecuado para prototipado rapido de front-end y para convertir capturas de referencia en plantillas funcionales.
- Auditoria de accesibilidad y SEO sobre paginas reales: a partir de una captura, el modelo identifica elementos de interfaz y propone alt-text y recomendaciones de accesibilidad, como se demuestra en la model card con la auditoria de una pagina de producto real.
- Prototipado de presentaciones y poster: dado un fotograma de diseno, se genera el HTML/CSS que lo reproduce, acelerando la iteracion visual sin maquetacion manual.
- Asistencia de codigo integrada en editor local: la build esta pensada para ejecutarse dentro de Claude Code Local en un Mac, lo que permite usarla como asistente de codigo offline sin claves de API ni telemetria.
- Generacion de plantillas de paginas de producto: el modelo reconoce la estructura de una ficha de producto (imagen principal, miniaturas, precio, boton de compra, insignias) y genera el marcado correspondiente, reutilizable como plantilla en comercio electronico.
- Procesamiento por lotes offline de capturas de interfaz: al ejecutarse en local con mlx-vlm, se pueden procesar lotes de capturas sin enviar datos a la nube, util para entornos con requisitos de privacidad.

## Benchmarks y rendimiento

Los unicos datos disponibles proceden del benchmark propio de los autores de AesCode (300 muestras de tipo infografia, puntuadas por correctitud en seguimiento de reglas y calidad visual), citados en la model card de microsoft/AesCode-32B. No hay una evaluacion independiente que liste esta cuantizacion MLX 4-bit concreta.

| Modelo (con imagen de referencia) | Overall | Visual |
|---|---|---|
| AesCode-32B | 85,89 | 77,44 |
| Claude Opus 4.8 (sin referencia) | 76,78 | no disponible |
| GPT-5.5 (sin referencia) | 76,31 | no disponible |
| Qwen3-VL-32B base (con referencia) | 61,10 | no disponible |

Estos numeros corresponden al modelo original, no a la cuantizacion a 4 bits. El autor indica que la build 4-bit paso el mismo control de calidad de vision que el modelo a precision completa, pero no publica metricas numericas de esa build.

## Requisitos de hardware

- Tamano en disco: unos 18 GB segun la model card (repositorio de 19,6 GB). La VRAM/unified memory estimada es del orden del tamano de los pesos mas la cache, no disponible de forma explicita.
- Compatible con Apple Silicon (Mac de la serie M); se ejecuta con `mlx-vlm`. No es compatible con CUDA directamente, al estar en formato MLX.
- No cabe en GPUs de consumo convencionales de NVIDIA sin conversion de formato; para uso en Mac, el requisito es memoria unificada suficiente para ~18 GB de pesos mas contexto.
- Opciones de despliegue: mlx-vlm (`python -m mlx_vlm.generate`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput: no disponibles.
- Variantes del mismo autor en la familia: bf16 (calidad completa), 8-bit (mitad de tamano) y 4-bit (un cuarto de tamano).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (benchmark AesCode, Overall) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-32B-abliterated-MLX-4bit | No disponible | No disponible | 85,89 (modelo original) | apache-2.0 | Hugging Face, formato MLX |
| microsoft/AesCode-32B | 32B (indicado en el nombre) | No disponible | 85,89 | apache-2.0 | Hugging Face |
| Qwen/Qwen3-VL-32B-Instruct (base) | 32B (indicado en el nombre) | No disponible | 61,10 (con referencia) | No disponible en la informacion | Hugging Face |
| AesCode-32B-abliterated-MLX-bf16 | No disponible | No disponible | No disponible | apache-2.0 | Hugging Face |
| AesCode-32B-abliterated-MLX-8bit | No disponible | No disponible | No disponible | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Riesgo de alucinacion: el propio autor advierte que la cuantizacion no anade conocimiento y que la abliteracion no hace que la salida sea correcta.
- Abliteration: elimina la direccion de rechazo del modelo, por lo que el filtrado de contenido potencialmente danino es menor. El responsable del uso debe aplicar sus propias salvaguardas.
- Cuantizacion a 4 bits: reduce precision; el autor solo indica que la ruta de vision se mantiene en bf16 y que la build paso un control cualitativo, pero no hay metricas numericas de esta cuantizacion.
- Idioma: solo se declara soporte de ingles.
- Contexto y parametros: no disponibles; no debe inferirse el tamano de pesos ni la VRAM a partir del recuento no verificado de parametros.
- Uso comercial: licencia apache-2.0 permitida; no obstante, deben revisarse tambien las condiciones del modelo base (Qwen3-VL-32B-Instruct) y del finetune (microsoft/AesCode-32B), cuyos terminos no se detallan en la informacion disponible.
- Dependencia de ecosistema: solo ejecutable nativamente en Apple Silicon via MLX; no hay ruta CUDA documentada en esta build.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/AesCode-32B
- Modelo base del backbone: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Paper AesCode: https://arxiv.org/abs/2610.18860
- Paper de abliteration (Arditi et al.): https://arxiv.org/abs/2406.11717
- Variante bf16: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-bf16
- Variante 8-bit: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-8bit
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
