# abbuibuibui/MakoKawai-Lora

## Resumen

MakoKawai-Lora es un LoRA de personaje no oficial para Mako Kawai, personaje de la obra *Hibi wa Sugiredo Meshi Umashi*, entrenado sobre el modelo base AutismMix Pony (una variante de Stable Diffusion XL orientada a estética anime). Lo publica el usuario abbuibuibui en Hugging Face bajo la licencia CreativeML OpenRAIL-M y la librería diffusers, con pesos en formato safetensors.

El repositorio contiene exclusivamente la variante AutismMix Pony (carpeta `autism_pony/`), con siete checkpoints de época (E1 a E7); el autor recomienda E6 a fuerza 1.0. El LoRA tiene rango 64 y alpha 32, se entrenó con 61 imágenes fijas durante 7 épocas (unos 214 pasos de optimizador) y el repositorio ocupa 3,2 GB.

Su relevancia es limitada: se trata de un LoRA de personaje de nicho, sin descargas ni valoraciones en el momento de la consulta, destinado a la generación de imágenes de fan art, no a tareas de texto o razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Stable Diffusion XL (lineage AutismMix Pony) |
| Parametros totales | no disponible (LoRA con rango 64 y alpha 32; el archivo E6 pesa 456 518 700 bytes) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de difusion texto-a-imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (prompts en ingles y chino) |
| Licencia | CreativeML OpenRAIL-M |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA (Low-Rank Adaptation) de rango 64 y alpha 32 aplicado sobre AutismMix Pony, un checkpoint derivado de SDXL especializado en estética anime. El entrenamiento se realizó con 61 imágenes fijas, 2 repeticiones por imagen y 7 épocas, lo que supone aproximadamente 214 pasos de optimizador. Las leyendas (captions) están redactadas en prosa en lenguaje natural y describen la ropa dentro del prompt, sin token de activación separado para el vestuario.

El repositorio incluye siete checkpoints numerados de época (E1 a E6) más un archivo sin numerar (`autism_pony/mako_kawai.safetensors`) que corresponde a E7 y que el autor no recomienda. El archivo recomendado es E6 (`autism_pony/mako_kawai-000006.safetensors`), con hash SHA-256 `7b87f3c355b5b034a960197d8714c627e6729691b266c7b7aad2907621e206fa`. La receta de generación verificada es 832×1216, sampler Euler a, 24 pasos, CFG 6 y CLIP skip 2.

## Capacidades

- Generación de imágenes de fan art del personaje Mako Kawai con rasgos verificados: pelo castaño oscuro medio, ojos marrones y clips de pelo.
- Control de vestuario y escena mediante prompt en lenguaje natural (por ejemplo, cardigan rosa, bufanda de invierno, aula).
- Prompt negativo específico para evitar rasgos de otros personajes y estilos no deseados (Pony, furry, monocromo, etc.).
- Compatible con el ecosistema diffusers y con interfaces de generación que carguen LoRA sobre SDXL/Pony.
- Soporte de prompts en inglés y chino.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de texto: es exclusivamente un modelo de difusión.

## Casos de uso

- Generación de fan art del personaje: aplicar el LoRA E6 a fuerza 1.0 sobre AutismMix Pony con el trigger `mako_kawai` y los descriptores de rasgos para obtener retratos e ilustraciones consistentes del personaje.
- Ilustración de escenas cotidianas: el prompt en prosa permite describir vestuario y entorno (aula, bufanda de invierno) sin tokens adicionales de vestuario.
- Creación de material para comunidades de fans: retratos en primer plano con expresión calmada, mirada al espectador, para avatares o cabeceras.
- Prototipado de personajes derivados: usar el LoRA como base para experimentar con variaciones de vestuario o pose manteniendo la identidad facial.
- Integración en pipelines de diffusers: cargar el adaptador mediante la librería diffusers en scripts de generación por lotes con parámetros fijos (Euler a, 24 pasos, CFG 6, CLIP skip 2).
- Documentación de recetas reproducibles: el repositorio incluye prompt positivo, negativo y parámetros verificados, útil como referencia para otros entrenamientos de LoRA de personaje sobre Pony.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta tres imágenes de muestra seleccionadas de E6, que no constituyen una matriz de evaluación completa.

## Requisitos de hardware

- El LoRA en sí pesa unos 456 MB (archivo E6); el requisito real lo marca el modelo base AutismMix Pony (SDXL), que necesita del orden de 8-12 GB de VRAM en fp16 para inferencia.
- GPU recomendadas: RTX 3090/4090 (24 GB) para comodidad; tarjetas de 8-12 GB pueden ejecutar SDXL con optimizaciones o cuantización.
- Cabe en GPU de consumo (RTX 3060 12 GB, RTX 4070, etc.) con el modelo base cargado en precisión reducida.
- Opciones de despliegue: diffusers (librería declarada), así como interfaces compatibles con SDXL/Pony que soporten LoRA (por ejemplo, Automatic1111, ComfyUI); no se indica soporte de llama.cpp, vLLM u Ollama por tratarse de un modelo de difusión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Licencia | Disponibilidad |
|---|---|---|---|---|
| MakoKawai-Lora (este) | LoRA de personaje | AutismMix Pony (SDXL) | CreativeML OpenRAIL-M | Hugging Face, 0 descargas |
| LoRA de personaje Pony genérico | LoRA de personaje | Pony Diffusion / AutismMix | variable (a menudo CreativeML OpenRAIL-M) | Hugging Face / Civitai |
| LoRA de personaje SDXL estándar | LoRA de personaje | SDXL base | CreativeML OpenRAIL-M | Hugging Face / Civitai |

No se dispone de datos de rendimiento comparativo ni de métricas objetivas para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Es un derivado hecho por fans, no un producto oficial; los derechos del personaje y de la obra original pertenecen a sus titulares.
- Los pesos solo son válidos para el lineage AutismMix Pony; el autor advierte explícitamente de que no se carguen en Illustrious ni en MOSS.
- El archivo sin numerar (`autism_pony/mako_kawai.safetensors`) corresponde a E7 y no es el recomendado; usar E6 a fuerza 1.0.
- Riesgo de deriva de identidad si se cambia el modelo base, la fuerza del LoRA o los parámetros de muestreo respecto a la receta verificada.
- Las capacidades multilingües se limitan a prompts en inglés y chino; no hay evaluación de otros idiomas.
- La licencia CreativeML OpenRAIL-M impone restricciones de uso (cláusulas de uso responsable) que deben revisarse antes de un uso comercial.
- Sin descargas ni valoraciones en el momento de la consulta: no hay evidencia comunitaria de calidad o estabilidad.
- No hay benchmarks ni matriz de evaluación; las tres imágenes de muestra no permiten generalizar el rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/abbuibuibui/MakoKawai-Lora
- README en chino: ./README_zh.md (referenciado en la model card)
- Carpeta de pesos AutismMix Pony: `autism_pony/` dentro del repositorio
