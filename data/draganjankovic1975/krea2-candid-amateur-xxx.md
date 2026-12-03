# draganjankovic1975/Krea2-Candid-Amateur-XXX

## Resumen

Krea2 Candid Amateur XXX es un checkpoint de generación de imágenes texto-a-imagen derivado de krea/Krea-2-Turbo, publicado por el usuario draganjankovic1975 en Hugging Face. Se trata de un ajuste fino orientado a fotografía realista de estilo amateur y candid, con capacidad tanto para contenido SFW como NSFW, y constituye la tercera iteración de la familia "Candid" del mismo autor (tras Candid Nude v1 y v2). El modelo se distribuye principalmente para su uso en ComfyUI y en formato GGUF cuantizado.

El modelo hereda la arquitectura de difusión de Krea 2 Turbo, un modelo de la familia Krea 2 con aproximadamente 12.820 millones de parámetros en sus pesos safetensors. Emplea el text encoder Qwen3-VL-4B (tipo `krea2`) y el VAE `qwen_image_vae.safetensors`, y está diseñado para inferencia en muy pocos pasos (8 pasos, CFG 1), lo que lo hace adecuado para flujos de trabajo rápidos en hardware de consumo.

Su relevancia radica en la especialización: frente al modelo base, este checkpoint mejora la anatomía, las manos y las extremidades en escenas complejas, así como la corrección de poses en escenas con múltiples sujetos. La licencia es la Krea 2 Community License Agreement, que impone restricciones de uso que deben revisarse antes de cualquier despliegue comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión texto-a-imagen (base Krea-2-Turbo); detalles internos no disponibles |
| Parametros totales | 12.820.073.036 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen; no aplica ventana de texto) |
| Tipos de cuantizacion | bf16, fp8, GGUF Q8_0, Q5_0, Q4_0 |
| Idiomas soportados | No disponible (prompts en lenguaje natural; el text encoder es Qwen3-VL-4B) |
| Licencia | Krea 2 Community License Agreement |
| Formato de pesos | safetensors (bf16, fp8), GGUF (Q8_0, Q5_0, Q4_0) |

## Arquitectura y entrenamiento

El modelo es un checkpoint de difusión derivado de krea/Krea-2-Turbo mediante ajuste fino (fine-tuning) por parte del autor. No se dispone de información detallada sobre la arquitectura interna (tipo de transformer de difusión, mecanismo de atención, etc.) ni sobre el proceso de entrenamiento: número de tokens, composición del dataset, uso de RLHF/DPO o técnicas de alineación. La model card únicamente describe el resultado cualitativo del ajuste: mejoras en anatomía, manos y extremidades en escenas NSFW, corrección de poses en escenas de pareja y grupo (missionary, cowgirl, reverse cowgirl, doggy, spooning, standing, oral), mayor variedad corporal natural (slim, curvy, older) y mantenimiento de la coherencia al vestir a los sujetos cuando el prompt describe ropa.

La innovación técnica destacable es la integración con el ecosistema ComfyUI y el soporte de cuantización GGUF mediante el fork `molbal/ComfyUI-GGUF`, ya que el repositorio original city96 no carga Krea 2. El modelo está optimizado para inferencia en 8 pasos con CFG 1 y sampler euler/simple, lo que reduce drásticamente el coste computacional frente a modelos de difusión tradicionales de 20-50 pasos.

## Capacidades

- Generación de imágenes texto-a-imagen fotorrealistas en resolución 1024x1280, 1024x1536 (retrato), 1536x1024 (paisaje) y 1024x1024.
- Generación de contenido SFW y NSFW, incluyendo escenas de pareja, tríos y grupos con poses específicas.
- Representación de variedad corporal realista (slim, curvy, older) con estética amateur/candid.
- Coherencia en la descripción de vestimenta cuando el prompt lo especifica.
- Inferencia rápida en 8 pasos con CFG 1 (el negative prompt se ignora, por lo que todo debe describirse en el prompt positivo).
- Compatibilidad con ComfyUI mediante el nodo Load Diffusion Model (bf16/fp8) o Unet Loader (GGUF).
- Soporte de text encoder Qwen3-VL-4B en versión estándar o abliterated.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multimodalidad de entrada.

## Casos de uso

- **Generación de fotografía amateur realista para stock o ilustración**: el modelo produce imágenes con estética de foto cotidiana, útil para bancos de imágenes que requieran escenas naturales y no excesivamente producidas, gracias a su ajuste específico hacia el look candid.
- **Prototipado rápido de conceptos visuales en estudio de diseño**: con 8 pasos y CFG 1, un equipo puede iterar decenas de variaciones en pocos minutos en una GPU de 16-24 GB usando el checkpoint fp8, evaluando composición, luz y pose antes de pasar a un modelo de mayor calidad.
- **Creación de contenido para narrativa visual o cómic adulto**: las mejoras en anatomía, manos y poses de pareja permiten generar viñetas consistentes en escenas íntimas, reduciendo el número de regeneraciones por errores anatómicos.
- **Pruebas de concepto para moda y figura humana**: la variedad corporal (slim, curvy, older) y la capacidad de vestir a los sujetos según el prompt lo hacen útil para explorar siluetas y estilismos en fase de ideación.
- **Investigación en sesgos y representación corporal**: al permitir control explícito de tipo corporal y edad aparente, sirve para estudiar cómo los modelos de difusión representan la diversidad corporal y qué sesgos persisten.
- **Generación de datasets sintéticos controlados**: investigadores que necesiten imágenes de personas ficticias en poses y contextos específicos pueden usar el modelo para aumentar datasets, siempre que se respeten las restricciones legales y de licencia sobre contenido de personas reales o menores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**:
  - bf16 (~26 GB): 24-32 GB o más de VRAM.
  - fp8 (~13 GB): 16-24 GB de VRAM.
  - GGUF Q8_0 (~13,5 GB): calidad cercana a bf16, requiere ~14-16 GB.
  - GGUF Q5_0 (~9 GB): 10-12 GB de VRAM.
  - GGUF Q4_0 (~7,7 GB): 8 GB de VRAM.
- **GPU recomendadas**: para bf16, A100, H100 o RTX 4090 (24 GB); para fp8, RTX 4090, RTX 4080, A6000; para GGUF Q5_0/Q4_0, RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 3070 8 GB (Q4_0).
- **Cabe en GPU de consumo**: sí, en RTX 4090 (bf16/fp8), RTX 4080/4070 Ti (fp8), y RTX 3060 12 GB o RTX 4060 Ti 16 GB (GGUF Q5_0/Q4_0).
- **Opciones de despliegue**: ComfyUI con nodo Load Diffusion Model (safetensors) o Unet Loader (GGUF) mediante `molbal/ComfyUI-GGUF`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a modelos de difusión en este formato).
- **Latencia y throughput estimados**: no disponibles; la model card solo indica 8 pasos con sampler euler/simple y CFG 1, lo que reduce el coste frente a configuraciones de 20-50 pasos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|
| Krea2 Candid Amateur XXX | 12.820.073.036 | 1024x1280, 1024x1536, 1536x1024, 1024x1024 | Krea 2 Community License | Hugging Face, ComfyUI, GGUF |
| krea/Krea-2-Turbo (base) | No disponible | No disponible | Krea 2 Community License | Hugging Face |
| Krea2 Candid Nude v1/v2 (mismo autor) | No disponible | No disponible | Krea 2 Community License | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparación se limita a linaje, licencia y formatos de distribución.

## Limitaciones y advertencias

- **Contenido NSFW**: el modelo está diseñado para generar contenido para adultos; su uso requiere verificación de edad y cumplimiento de la legislación aplicable en la jurisdicción del usuario.
- **Riesgo de alucinación visual**: como todo modelo de difusión, puede generar anatomías incorrectas, manos deformes o incoherencias en escenas complejas, aunque el autor afirma mejoras sustanciales en estos aspectos.
- **CFG 1 ignora el negative prompt**: no es posible excluir elementos mediante prompt negativo; todo debe describirse en el prompt positivo, lo que limita el control fino.
- **Sesgos conocidos**: no documentados explícitamente; la estética "amateur" y la variedad corporal prometida pueden no cubrir toda la diversidad real, y el modelo puede reproducir sesgos de los datos de entrenamiento del modelo base.
- **Restricciones de licencia**: la Krea 2 Community License Agreement puede imponer limitaciones al uso comercial; es obligatorio revisar `LICENSE` y `NOTICE` antes de cualquier despliegue productivo.
- **Prohibición de contenido ilegal**: el autor prohíbe explícitamente generar contenido de personas reales sin consentimiento, de menores o cualquier material ilegal; el usuario es responsable de las imágenes generadas.
- **Dependencia de fork de ComfyUI-GGUF**: los archivos GGUF requieren `molbal/ComfyUI-GGUF`, no el repositorio original city96, lo que añade una dependencia externa y posible fragmentación del ecosistema.
- **Idiomas no documentados**: no se especifica qué idiomas maneja el text encoder Qwen3-VL-4B para los prompts; se recomienda probar en el idioma de destino.
- **Fecha de creación futura**: el repositorio figura creado el 2026-11-30, dato que conviene verificar en la fuente original.

## Enlaces

- Hugging Face: https://huggingface.co/draganjankovic1975/Krea2-Candid-Amateur-XXX
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Fork ComfyUI-GGUF con soporte Krea 2: https://github.com/molbal/ComfyUI-GGUF
- ComfyUI-GGUF original (sin soporte Krea 2): https://github.com/city96/ComfyUI-GGUF
