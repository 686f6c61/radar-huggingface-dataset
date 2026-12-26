# divinetribe/AesCode-32B-MLX-8bit

## Resumen

AesCode-32B-MLX-8bit es una cuantizacion a 8 bits en formato MLX del modelo microsoft/AesCode-32B, una especializacion de Qwen3-VL-32B-Instruct orientada a generar codigo HTML y CSS a partir de capturas de pantalla (infografias, presentaciones, paneles, paginas de producto). La publica el usuario divinetribe y esta pensada para ejecutarse en local en Apple Silicon mediante `mlx-vlm`, sin inferencia en la nube ni claves de API.

El modelo base, desarrollado por el equipo AesCode de Microsoft, recibe una imagen de referencia y reconstruye la interfaz como codigo, evaluandose en el paper "AesCode: Aesthetic Code Generation with Decoupled Cross-Modal Rewards" (arXiv:2610.18860). Esta variante mantiene la torre de vision en bfloat16 (351 tensores `vision_tower.*`) y solo cuantiza la torre de lenguaje a 8 bits, de modo que el camino visual conserva calidad mientras el peso en disco baja a unos 34 GB (36,0 GB de repositorio).

Es relevante ahora porque permite flujos de desarrollo asistido por IA (incluido su uso dentro de Claude Code Local) de forma privada y offline en un Mac con chip de la serie M, con licencia Apache 2.0 y pesos en safetensors compatibles con MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (transformer multimodal vision-lenguaje, base Qwen3-VL-32B-Instruct) |
| Parametros totales | 32B (segun el identificador del modelo; recuento no verificado) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (torre de lenguaje); torre de vision en bf16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-VL-32B-Instruct, un transformer multimodal de tipo `Qwen3VLForConditionalGeneration` que procesa imagen y texto de forma conjunta (pipeline `image-text-to-text`). Sobre esa base, Microsoft realizo un ajuste fino especifico para generacion de codigo estetico a partir de imagenes de referencia, con la innovacion descrita en su paper como recompensas entre modalidades desacopladas (decoupled cross-modal rewards) para alinear la fidelidad visual y el cumplimiento de reglas.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el ajuste del modelo base. Esta variante de divinetribe no es un nuevo entrenamiento: es una cuantizacion MLX a 8 bits de la torre de lenguaje que preserva intacta la torre de vision en bf16 junto con `vision_config` y los procesadores. Antes de publicarla se aplico una comprobacion de vision consistente en auditar una captura real de una pagina de producto (SEO, marketing, accesibilidad y texto alternativo de imagenes); segun la model card, la version de 8 bits supero dicha prueba con resultados comparables a los de precision completa.

## Capacidades

- Generacion de codigo HTML y CSS a partir de una captura de pantalla, reconstruyendo la interfaz como un archivo unico con CSS en linea.
- Comprension de imagen y texto (multimodal, `image-text-to-text`): lectura de elementos de interfaz, titulares, botones, insignias de confianza y valoraciones.
- Generacion de texto conversacional en ingles.
- Revision de contenido web: auditoria SEO, de marketing y de accesibilidad, y redaccion de textos alternativos para imagenes.
- Generacion de codigo en general (etiqueta `code-generation`).
- Ejecucion local y privada en Apple Silicon mediante `mlx-vlm`, integrable en Claude Code Local.
- No se documenta soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Prototipado de interfaces a partir de mockups: se introduce una captura de una diapositiva, poster o panel y el modelo devuelve un HTML con CSS en linea, acelerando la conversion de disenos a codigo sin salir del Mac.
- Reconstruccion de paginas de producto: a partir de una captura, genera la maqueta HTML/CSS de la ficha de producto, util para pruebas de concepto en comercio electronico.
- Auditoria SEO y de accesibilidad de paginas: se le pasa una captura y produce observaciones sobre titular principal, llamadas a la accion, insignias de confianza y textos alternativos.
- Generacion de texto alternativo para imagenes: describe el contenido de la imagen en ingles de forma utilizable en atributos `alt`.
- Desarrollo asistido por IA offline en Mac: integrado en Claude Code Local para tareas de codigo de front-end sin enviar datos a la nube.
- Creacion de infografias y presentaciones reutilizables: dado un diseno de referencia, recompone el layout en HTML para su posterior edicion o impresion.
- Entornos con requisitos de privacidad: al ejecutarse localmente sin telemetria ni claves de API, encaja en flujos donde no se permite inferencia externa.

## Benchmarks y rendimiento

Los datos publicados corresponden al modelo original microsoft/AesCode-32B, no a esta cuantizacion, y provienen del benchmark de los autores sobre 300 muestras de estilo infografia con puntuacion de cumplimiento de reglas y calidad visual. No consta una evaluacion independiente especifica de la version MLX 8-bit.

| Modelo (con imagen de referencia) | Overall | Visual |
|---|---|---|
| AesCode-32B | 85.89 | 77.44 |
| Claude Opus 4.8 (sin referencia) | 76.78 | no disponible |
| GPT-5.5 (sin referencia) | 76.31 | no disponible |
| Qwen3-VL-32B base (con referencia) | 61.10 | no disponible |

Para metricas de vision general del backbone conviene consultar la evaluacion oficial de Qwen3-VL-32B-Instruct, que no corresponde a AesCode.

## Requisitos de hardware

- VRAM/almacenamiento: aproximadamente 34 GB en disco para esta compilacion de 8 bits (36,0 GB de repositorio).
- Se ejecuta nativamente en Apple Silicon (chips de la serie M) con `mlx-vlm`; el repo usa la libreria `mlx`.
- No se han publicado requisitos especificos de GPU CUDA, VRAM ni recomendaciones de tarjetas como RTX 4090, A100 o H100 para esta cuantizacion concreta; el objetivo declarado es Mac con chip M.
- No cabe en GPU de consumo convencionales de 16-24 GB por el tamano de pesos, salvo que se recurriera a versiones de 4 bits de la misma familia no cubiertas por esta ficha en detalle.
- Opciones de despliegue: `mlx-vlm` mediante `python -m mlx_vlm.generate`; integrable con Claude Code Local. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| divinetribe/AesCode-32B-MLX-8bit | 32B | no disponible | Vision-lenguaje, HTML/CSS desde captura, cuantizado 8-bit MLX | apache-2.0 | Hugging Face (MLX) |
| microsoft/AesCode-32B | 32B | no disponible | Vision-lenguaje, generacion de codigo estetico (full precision) | apache-2.0 | Hugging Face |
| Qwen/Qwen3-VL-32B-Instruct | 32B | no disponible | Vision-lenguaje general | no disponible en esta ficha | Hugging Face |
| Claude Opus 4.8 | no disponible | no disponible | Propietario, multimodal | propietaria | API |

Frente a microsoft/AesCode-32B, esta version reduce tamano a cambio de menor precision numerica en la torre de lenguaje, manteniendo la vision en bf16. Frente a Qwen3-VL-32B-Instruct, incorpora el ajuste especifico de AesCode, con 85.89 frente a 61.10 en el benchmark de los autores. Frente a un modelo cerrado como Claude Opus 4.8, la ventaja es ejecucion local y privacidad, aunque las cifras publicadas corresponden a configuraciones de referencia distintas (con y sin imagen de referencia), por lo que no son directamente comparables.

## Limitaciones y advertencias

- Sesgos: no se documentan; al estar solo en ingles, el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: la cuantizacion no anade conocimiento ni garantiza correccion; se desaconseja confiar ciegamente en el codigo generado sin revision humana.
- Limitaciones de idioma: la model card declara exclusivamente ingles (`language: en`).
- Limitaciones de contexto: la longitud de contexto no se indica en la informacion disponible, por lo que entradas muy largas o capturas muy complejas no estan cuantificadas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base (microsoft/AesCode-32B y Qwen3-VL-32B-Instruct) por si imponen requisitos adicionales.
- Caveat de produccion: la evaluacion de vision de esta cuantizacion se basa en una prueba manual de una sola pagina de producto, no en un benchmark amplio; la precision real en produccion puede variar.
- El recuento de parametros proviene del identificador y no esta verificado segun las notas del propio repositorio; no debe usarse para inferir tamano exacto de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/AesCode-32B-MLX-8bit
- Modelo base microsoft/AesCode-32B: https://huggingface.co/microsoft/AesCode-32B
- Backbone Qwen3-VL-32B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Paper arXiv:2610.18860: https://arxiv.org/abs/2610.18860
- Version bf16: https://huggingface.co/divinetribe/AesCode-32B-MLX-bf16
- Version 4 bits: https://huggingface.co/divinetribe/AesCode-32B-MLX-4bit
- Herramienta mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor: https://huggingface.co/divinetribe
- Sponsors GitHub: https://github.com/sponsors/nicedreamzapp
- Sitio del autor: https://nicedreamzwholesale.com/software/
