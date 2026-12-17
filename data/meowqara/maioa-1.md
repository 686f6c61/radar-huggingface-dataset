# Meowqara/maioa-1

## Resumen

MAIOA 1 (MNAI All In One AI) es un modelo experimental de aproximadamente 0,1 mil millones de parámetros desarrollado por MeowSamOPDZN Studio (bajo el usuario Meowqara) y entrenado desde cero. Se presenta como un modelo multimodal "any-to-any" con pipeline de generación de texto, aunque su columna vertebral es un transformer tipo Llama con arquitectura de mezcla de expertos (MoE): 48 expertos por capa, 2 expertos enrutados activos por token y 1 experto compartido.

El modelo está orientado a chat básico, matemáticas sencillas y explicación de ciencia escolar en inglés, con algo de hinglish. Su relevancia es limitada pero ilustrativa: sirve como caso de estudio de entrenamiento desde cero con FSDP y de arquitecturas MoE de muy bajo presupuesto computacional (unos 500 millones de tokens de preentrenamiento). No es un modelo de producción, sino una prueba de concepto publicada bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama con mezcla de expertos (MoE): 48 expertos por capa, 2 enrutados activos por token + 1 compartido |
| Parametros totales | ~0,1B (según model card; recuento de parámetros sin verificar en Hugging Face) |
| Parametros activos | 2 expertos enrutados + 1 compartido por token (número exacto de parámetros activos no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (formato propietario `.maio` descrito como "MoGS: Mixture of GGUF and SafeTensor") |
| Idiomas soportados | Inglés; algo de hinglish según la model card |
| Licencia | MIT |
| Formato de pesos | Safetensors y formato propietario `.maio` (MoGS); también script `maioa-1-chat.py` |
| Tamano del repo | 0,7 GB |
| Libreria | transformers |
| Pipeline | text-generation (etiquetado también como multimodal, any-to-any, image-to-text, text-to-image) |

## Arquitectura y entrenamiento

La columna vertebral de texto es un transformer tipo Llama de ~0,1B parámetros con capas MoE de 48 expertos, 2 expertos enrutados activos por token y 1 experto compartido. El entrenamiento se realizó desde cero con FSDP (Fully Sharded Data Parallel). Aunque las etiquetas del repositorio incluyen multimodal, any-to-any, image-to-text y text-to-image, la model card no detalla la arquitectura de los componentes de visión ni de generación de imagen, por lo que esos extremos deben considerarse no documentados.

El preentrenamiento de la etapa 1 utilizó FineWeb, FineWeb-Edu y MeowWeb-0.2, con aproximadamente 500 millones de tokens. Después se aplicó un ajuste fino de matemáticas y ciencia (datasets MeowMath-0.1/0.2/0.3, MeowSci-0.1, MeowReas-0.1/0.2, coder-sft) y finalmente un pequeño ajuste fino de identidad y chat para que el modelo conozca su nombre y su creador. No se documenta el uso de RLHF, DPO ni ninguna innovación técnica de inferencia (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto conversacional en inglés.
- Chat multi-turno básico, aunque la model card indica que cada mensaje se responde de forma independiente en el script de ejemplo.
- Matemáticas sencillas y explicación de ciencia escolar en palabras simples.
- Comprensión limitada de hinglish.
- Etiquetado como multimodal y any-to-any (image-to-text, text-to-image), aunque sin documentación técnica de esos módulos.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso para agentes.
- No se documenta modo de pensamiento (thinking mode) ni capacidades de audio.

## Casos de uso

- Chat educativo de ciencia escolar: el modelo puede explicar conceptos de ciencias en inglés con lenguaje sencillo, aprovechando su ajuste fino sobre MeowSci-0.1 y MeowReas.
- Asistente de matemáticas básicas: adecuado para operaciones aritméticas simples y problemas de nivel escolar, aunque la model card advierte de errores en matemáticas más difíciles.
- Prueba de concepto de arquitecturas MoE pequeñas: útil para investigadores que quieran experimentar con enrutamiento de 48 expertos y 2 activos por token en un modelo de ~0,1B.
- Prototipado de pipelines `transformers`: al cargarse con la librería estándar, sirve para validar integraciones de inferencia en entornos de desarrollo.
- Evaluación de formatos de pesos propietarios: el formato `.maio` (MoGS) permite estudiar esquemas híbridos entre GGUF y safetensors.
- Demostración de entrenamiento desde cero con FSDP: el modelo documenta un flujo completo de preentrenamiento con FineWeb y ajustes finos posteriores, replicable a pequeña escala.
- Bot de identidad y chat simple: el ajuste fino de identidad permite usarlo como ejemplo de personalización de un modelo base con nombre y creador propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con ~0,1B parámetros y un repo de 0,7 GB, es razonable esperar que quepa en GPU de consumo, pero el dato no está confirmado en la información proporcionada.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño, pero sin confirmación oficial.
- Opciones de despliegue: librería `maioai` con el formato `.maio`, o `transformers` + `torch` + `tokenizers` + `safetensors` ejecutando `maioa-1-chat.py`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MAIOA 1 | ~0,1B (MoE, 48 expertos) | No disponible | MIT | Hugging Face (63 descargas, 1 like) | Experimental, entrenado desde cero |
| Modelos comparables | No disponible | No disponible | No disponible | No disponible | No se identifican alternativas equivalentes en la información proporcionada |

No se dispone de datos suficientes para establecer una comparativa rigurosa con modelos de la misma categoría.

## Limitaciones y advertencias

- Modelo experimental: la propia model card lo describe como "small experimental model".
- Riesgo de alucinación y errores, especialmente en matemáticas más complejas; se recomienda verificar las respuestas.
- Contexto: la longitud de contexto no está documentada, lo que impide planificar usos con ventanas largas.
- Idiomas: soporte principal en inglés, con hinglish limitado; no hay evidencia de buen rendimiento en castellano.
- Multimodalidad no documentada: las etiquetas any-to-any, image-to-text y text-to-image no van acompañadas de especificaciones técnicas, por lo que no deben asumirse capacidades de visión o generación de imagen en producción.
- Recuento de parámetros sin verificar en Hugging Face; el tamaño real de pesos y la VRAM necesaria no deben inferirse del recuento.
- Licencia MIT: permisiva para uso comercial, pero sin garantías ni soporte del autor.
- Formato de pesos propietario `.maio`: requiere la librería `maioai`, lo que añade dependencia de un ecosistema poco extendido.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.
- Cada mensaje se responde de forma independiente en el script de chat, lo que limita conversaciones con memoria de contexto.

## Enlaces

- Hugging Face: https://huggingface.co/Meowqara/maioa-1
- Librería `maioai`: no se proporciona URL en la información disponible.
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.
