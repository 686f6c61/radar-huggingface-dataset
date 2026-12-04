# nanxfu/lustify-endgame-gguf

## Resumen

Lustify SDXL Endgame GGUF es una conversión a formato GGUF del checkpoint de difusión Lustify SDXL Endgame, un modelo de generación de imágenes texto-a-imagen derivado de Stable Diffusion XL (SDXL). El trabajo de conversión lo publica el usuario nanxfu en Hugging Face, partiendo del checkpoint original de John6666 (lustify-sdxl-nsfwsfw-endgame-sdxl). El propósito de esta versión GGUF es permitir la inferencia del modelo con la herramienta stable-diffusion.cpp, que ofrece una alternativa ligera en C/C++ frente a los stacks habituales de PyTorch y Diffusers, y que puede ejecutarse en CPU o en GPU con requisitos de memoria reducidos.

El modelo subyacente es un checkpoint SDXL completo, no destilado, pensado para un muestreo de aproximadamente 25 pasos. Con 3.468.838.945 parámetros (unos 3,47 mil millones), se enmarca en la familia SDXL y mantiene el pipeline text-to-image estándar con un UNet, un text encoder doble (CLIP ViT-L y OpenCLIP ViT-bigG) y un VAE. La conversión a GGUF no altera la arquitectura, sino que empaqueta los pesos en cuantizaciones Q8_0 y Q4_K para reducir el tamaño en disco y el consumo de memoria.

La relevancia de esta ficha es doble: por un lado, documenta una variante de despliegue específica (GGUF para stable-diffusion.cpp) de un modelo SDXL; por otro, advierte de que se trata de un checkpoint de temática NSFW y con licencia CreativeML OpenRAIL-M, lo que condiciona su uso comercial y ético. La información pública disponible es escasa: no hay datos de benchmarks, idiomas ni evaluación de calidad en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion XL (SDXL): UNet de difusión latente, text encoder doble CLIP y VAE |
| Parametros totales | 3.468.838.945 (dato real de safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusión, no de lenguaje; sin ventana de contexto textual) |
| Tipos de cuantizacion | Q8_0 (3,89 GiB), Q4_K (2,61 GiB) |
| Idiomas soportados | no disponible (los prompts se procesan vía CLIP, predominantemente inglés) |
| Licencia | CreativeML OpenRAIL-M |
| Formato de pesos | GGUF (convertido desde safetensors con stable-diffusion.cpp) |

## Arquitectura y entrenamiento

El modelo es un SDXL estándar: un UNet de difusión latente que opera sobre el espacio latente del VAE, con un text encoder doble compuesto por CLIP ViT-L y OpenCLIP ViT-bigG, y un VAE para decodificar las imágenes. La model card indica que se trata de un checkpoint completo no destilado, configurado para un muestreo de unos 25 pasos, lo que lo diferencia de variantes destiladas tipo LCM o Turbo que requieren menos pasos. No se proporcionan detalles sobre el dataset de entrenamiento, el número de tokens de imagen-texto, ni si hubo etapas de fine-tuning con RLHF o preferencias.

La innovación técnica de esta publicación no está en el modelo en sí, sino en el proceso de conversión: los pesos se han transformado a GGUF mediante `sd-cli -M convert` de stable-diffusion.cpp, generando dos cuantizaciones (Q8_0 y Q4_K) con hashes SHA-256 verificables. El checkpoint fuente es `lustifySDXLNSFW_endgame.safetensors`, con hash SHA-256 `8c7b3ca29623c55c876fea72723ab5d464d8606c60056caae40cfbc173beb1f1`. No hay información sobre el proceso de entrenamiento del checkpoint original más allá de su naturaleza SDXL.

## Capacidades

- Generación de imágenes texto-a-imagen mediante difusión latente, con resolución nativa asociada a SDXL (habitualmente 1024x1024, aunque no se especifica en la model card).
- Muestreo de aproximadamente 25 pasos, al tratarse de un checkpoint no destilado.
- Compatibilidad con stable-diffusion.cpp, lo que permite inferencia en C/C++ sin depender de PyTorch.
- Cuantizaciones Q8_0 y Q4_K para reducir el uso de memoria y el tamaño en disco.
- Soporte de prompts textuales procesados por el text encoder doble de SDXL.
- Temática NSFW/SFW según el nombre del checkpoint fuente (lustify-sdxl-nsfwsfw-endgame-sdxl).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni visión; es un modelo puramente generativo de imágenes.

## Casos de uso

- Generación de ilustraciones y arte digital: el modelo puede producir imágenes a partir de prompts descriptivos con el pipeline SDXL estándar, adecuado para prototipado visual y creación de conceptos.
- Despliegue en entornos sin PyTorch: gracias al formato GGUF y a stable-diffusion.cpp, puede ejecutarse en sistemas donde instalar el stack de Diffusers no es viable, como contenedores mínimos o máquinas con recursos limitados.
- Inferencia en CPU o GPU de gama baja: la cuantización Q4_K (2,61 GiB) reduce el requisito de memoria, lo que permite probar el modelo en hardware modesto antes de escalar.
- Pruebas de concepto de generación de imágenes en local: útil para desarrolladores que quieren evaluar un checkpoint SDXL sin montar un entorno Python completo.
- Integración en pipelines de herramientas C/C++: al ser un GGUF compatible con stable-diffusion.cpp, puede incrustarse en aplicaciones nativas que ya usan esta librería.
- Investigación sobre cuantización de modelos de difusión: comparar la calidad de Q8_0 frente a Q4_K en un mismo checkpoint permite estudiar el impacto de la cuantización en la fidelidad de la imagen.
- Generación de contenido para adultos con control local: dado el carácter NSFW del checkpoint, puede usarse en entornos privados, siempre respetando la licencia y la legislación aplicable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; como referencia orientativa, un SDXL en precisión completa ronda los 6-7 GB de VRAM, y las cuantizaciones GGUF reducen el peso en disco a 3,89 GiB (Q8_0) y 2,61 GiB (Q4_K), aunque el consumo real en ejecución depende del backend y de la resolución.
- GPU recomendadas: no disponible en la model card; por la familia SDXL, cabría esperar GPUs con al menos 8 GB de VRAM para resolución completa, aunque no se confirma.
- ¿Cabe en GPU de consumo? Probablemente sí en GPUs consumer con 8 GB o más, especialmente con Q4_K, pero no hay datos oficiales que lo confirmen.
- Opciones de despliegue: stable-diffusion.cpp (herramienta de conversión e inferencia citada en la model card); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lustify SDXL Endgame GGUF (este) | 3.468.838.945 | no aplica (difusión) | GGUF (Q8_0, Q4_K) | CreativeML OpenRAIL-M | Hugging Face, 14 descargas |
| Stable Diffusion XL base | ~3,5 mil millones | no aplica (difusión) | safetensors, Diffusers | CreativeML OpenRAIL-M | Amplia, ecosistema maduro |
| SDXL Turbo / LCM | ~3,5 mil millones | no aplica (difusión) | safetensors | CreativeML OpenRAIL-M (según variante) | Amplia |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada; la comparación se limita a parámetros, formato y licencia.

## Limitaciones y advertencias

- Contenido NSFW: el checkpoint fuente está etiquetado como nsfwsfw, por lo que puede generar contenido para adultos; requiere filtrado y control de acceso en producción.
- Licencia CreativeML OpenRAIL-M: permite uso comercial con restricciones de uso (cláusulas de uso aceptable), pero no es una licencia de código abierto permisiva; hay que revisar las restricciones antes de desplegar.
- Riesgo de alucinación visual: como todo modelo de difusión, puede generar imágenes incoherentes, anatómicamente incorrectas o no fieles al prompt.
- Idiomas: no hay información sobre soporte multilingüe; los prompts en español pueden funcionar peor que en inglés, dado el entrenamiento típico de CLIP.
- Datos de entrenamiento y sesgos: no disponibles; se desconocen los sesgos demográficos y estilísticos del checkpoint original.
- Escasa validación comunitaria: 14 descargas y 0 likes en el momento de la consulta, sin evaluaciones independientes publicadas.
- Compatibilidad limitada: el formato GGUF para difusión solo es utilizable con stable-diffusion.cpp y herramientas compatibles; no funciona directamente con Diffusers sin conversión.
- Fecha de creación futura en los metadatos (2026-12-03): conviene verificar la autenticidad y procedencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/nanxfu/lustify-endgame-gguf
- Modelo base: https://huggingface.co/John6666/lustify-sdxl-nsfwsfw-endgame-sdxl
- stable-diffusion.cpp (herramienta de conversión e inferencia): no se proporciona enlace en la información disponible.
