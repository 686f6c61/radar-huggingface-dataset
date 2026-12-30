# abbuibuibui/Elletear-Lora

## Resumen

Elletear-Lora es un LoRA de personaje no oficial publicado por el usuario abbuibuibui en Hugging Face, entrenado sobre la familia AutismMix Pony (derivada de Stable Diffusion XL) para generar imágenes del personaje Elletear, de la serie *Our Last Crusade or the Rise of a New World*. El repositorio contiene pesos en formato safetensors listos para diffusers y ocupa 3,2 GB en total, con múltiples checkpoints intermedios de entrenamiento (E1–E7).

El modelo resuelve un caso de uso muy concreto: la generación fiable de un personaje secundario de anime con rasgos consistentes (pelo largo verde, ojos verde-amarillentos) y control de vestuario y escena mediante prompts en lenguaje natural, sin tokens de outfit independientes. Su relevancia para desarrolladores es limitada pero clara dentro del ecosistema de difusión: permite evaluar técnicas de fine-tuning LoRA con rank 64 y alpha 32 sobre un dataset pequeño (52 imágenes), así como integrar el LoRA en pipelines de generación de imágenes con SAIs personalizados.

Al tratarse de un diseño fan-made de un personaje con derechos de terceros y con cero descargas y cero likes en el momento de la ficha, debe tratarse como un artefacto experimental más que como un componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre modelo base SDXL derivado de la familia AutismMix Pony; red de difusion tipo U-Net/transformer de SDXL con cross-attention |
| Parametros totales | No disponible en números absolutos; el checkpoint recomendado (E6) pesa 456.495.508 bytes (unos 456 MB). El repo completo ocupa 3,2 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusion, no de lenguaje) |
| Tipos de cuantizacion | No disponible; pesos entregados en safetensors (presumiblemente fp16/bf16, no confirmado) |
| Idiomas soportados | en, zh (según metadatos; aplicable a prompts y a la documentación bilingüe) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (librería declarada: diffusers); archivos bajo `autism_pony/`, con planes futuros de ramas WAI/Illustrious y `moss/` no publicadas aún |

## Arquitectura y entrenamiento

El LoRA se inyecta sobre AutismMix Pony, un modelo derivado de SDXL orientado a estética anime. Según la model card, el rango de adaptación es rank 64 con alpha 32, lo que da una escala efectiva de 0,5 en la proyección de baja dimensión. El entrenamiento se realizó con 52 imágenes fijas, 3 repeticiones por imagen y 7 épocas, lo que resultó en 343 pasos de optimizador. Las captions están escritas en prosa en lenguaje natural y describen rasgos como pelo largo verde, ojos verde-amarillentos y ropa; no hay token de outfit separado, por lo que el atuendo se controla mediante el texto del prompt.

La identidad del personaje se asocia a las etiquetas `elletear`, `long green hair` y `yellow-green eyes`. El repositorio almacena checkpoints numerados E1 a E6 más un archivo sin numerar `autism_pony/elletear.safetensors` que corresponde a E7 y no se recomienda. El archivo recomendado es `autism_pony/elletear-000006.safetensors` (E6) con un SHA-256 publicado. Las imágenes de muestra se generaron con AutismMix Confetti como modelo base, a 832×1216, sampler Euler a, 24 pasos, CFG 6 y CLIP skip 2; no se han publicado métricas quantitativas de calidad ni comparativos numéricos.

## Capacidades

- Generación de imágenes de personaje con identidad consistente (pelo largo verde, ojos verde-amarillentos).
- Control textual de ropa, pose y escenario mediante prompts en lenguaje natural, sin token de vestuario.
- Soporte multilingüe de prompts (inglés y chino declarados; el modelo base SDXL suele aceptar principalmente inglés en prompts de la familia Pony).
- Compatible con el ecosistema diffusers y con pipelines SDXL que carguen LoRA.
- No incluye tool calling, función de razonamiento de lenguajes, ni capacidad de visión/audio; es un modelo de difusión puro.
- No dispone de modo de pensamiento ni de API de chat.

## Casos de uso

- Generación de ilustraciones de personaje para fan art: usar el LoRA con el trigger `elletear, long green hair, yellow-green eyes` sobre AutismMix Pony o Confetti para producir retratos consistentes, como demuestran las muestras a 832×1216.
- Experimentación con fine-tuning LoRA: el repo permite analizar cómo evoluciona la fidelidad del personaje entre checkpoints E1–E7 con 52 imágenes y 343 pasos, útil como referencia de hiperparámetros (rank 64, alpha 32).
- Creación de fondos y escenas ambientadas en el universo de la obra: el prompt de ejemplo con `night` y `fur coat` sugiere que el LoRA responde bien a composiciones nocturnas y escenarios de la serie.
- Integración en pipelines de difusión locales (ComfyUI, Auto1111, diffusers) para prototipar flujos de generación de personaje con controles de prompt negativos extensos.
- Pruebas de control de vestuario sin tokens de outfit: útil para evaluar técnicas de prompt engineering con captions en prose y validar consistencia entre cambios de ropa.
- Evaluación comparativa de linajes de SDXL (AutismMix Pony vs. futuras ramas WAI/Illustrious): la estructura del repo anticipa comparaciones de adaptación entre bases, aunque esas ramas no están publicadas todavía.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo aporta evidencia cualitativa (6 imágenes de muestra seleccionadas en E6) y datos de entrenamiento (52 imágenes, 343 pasos, rank 64/alpha 32), sin métricas objetivas como FID, CLIP-Score ni evaluaciones de identidad.

## Requisitos de hardware

- VRAM estimada: el LoRA E6 pesa unos 456 MB; el modelo base SDXL (AutismMix Pony) requiere aproximadamente 6–8 GB en fp16 para inferencia a 832×1216, y más si se acumulan varios LoRA cargados.
- GPU recomendadas: NVIDIA RTX 3060 12 GB o superiores para ejecución local; RTX 4090, A100 o H100 para lotes grandes o entrenamiento de LoRA adicional.
- ¿Cabe en consumer GPU? Sí, en GPUs con 8 GB o más en cuantización fp16 de SDXL; el LoRA en sí cabe en cualquier VRAM que soporte SDXL.
- Opciones de despliegue: diffusers (declarado en metadatos), ComfyUI, Automatic1111/Forge y otros frontends SDXL que admitan LoRA safetensors.
- Latencia y throughput: no disponibles; dependen del modelo base y de la GPU. Como referencia habitual de SDXL a 832×1216 y 24 pasos en RTX 4090, la generación por imagen suele medirse en segundos, pero no hay datos específicos del autor.

## Comparativa con modelos similares

| Modelo | Base | Tipo | Parámetros/Formato | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Elletear-Lora (este) | AutismMix Pony (SDXL) | LoRA de personaje | ~456 MB (E6), safetensors, rank 64/alpha 32 | no aplica (difusión) | creativeml-openrail-m | Público en Hugging Face; 0 descargas, 0 likes |
| AutismMix Pony (modelo base) | SDXL | Checkpoint completo | No disponible en esta ficha | no aplica | No disponible en esta ficha | Público en Civitai/Hugging Face (referencia) |
| Otros LoRA de personaje sobre Pony | SDXL/Pony | LoRA de personaje | Variable; típicamente cientos de MB | no aplica | Variable (a menudo prohibida la venta o requiere atribución) | Público en Civitai/Hugging Face |
| WAI/Illustrious LoRA del mismo autor | Illustrious (SDXL) | LoRA de personaje | No publicado todavía (`autism_pony/` solo en el repo) | no aplica | no disponible | Anunciado como futuro, no disponible |

La categoría comparable directa son los LoRA de personaje anclados a checkpoints SDXL/Pony; no hay métricas públicas que permitan afirmar superioridad frente a alternativas.

## Limitaciones y advertencias

- Artefacto fan-made no oficial: los derechos del personaje y de la obra pertenecen a sus titulares; el uso debe respetar tanto la licencia creativeml-openrail-m como los derechos de terceros.
- Solo existe la rama AutismMix Pony; los archivos del directorio `autism_pony/` no deben cargarse sobre Illustrious, MOSS-Image ni otros modelos base.
- El archivo sin numerar `autism_pony/elletear.safetensors` es E7 y no está recomendado; usar E6 (`autism_pony/elletear-000006.safetensors`) con SHA-256 verificado.
- Dataset muy pequeño (52 imágenes) y 343 pasos: alto riesgo de sobreajuste y de baja generalización a poses, iluminaciones o estilos no vistos.
- La identidad del personaje depende de un prompt negativo extenso (excluir `source_pony`, `source_furry`, pelo rubio corto, ojos rojos, pelo plateado corto, pelo rojo largo, pelo marrón, pelo rosa largo, etc.); sin ese negativo pueden aparecer rasgos no deseados.
- Con ojos cerrados debe omitirse el color de ojos en el prompt para no forzar incoherencias.
- No hay evaluación objetiva de calidad ni de identidad; las 6 muestras son una selección subjetiva, no una matriz completa de evaluación.
- Idiomas de prompt limitados a inglés y chino declarados; el modelo base SDXL tiene mejor comprensión de prompts en inglés que en otros idiomas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha: ausencia de validación por la comunidad.
- La licencia creativeml-openrail-m permite uso comercial con restricciones (no prohibida explícitamente, pero sujeta a las condiciones de OpenRAIL-M y a las restricciones de uso razonable); revisar antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/abbuibuibui/Elletear-Lora
- Documentación en inglés y chino embebida en la model card: `README.md` y `README_zh.md` dentro del repositorio.
- Directorio de pesos: `autism_pony/` (checkpoints `elletear-000001.safetensors` a `elletear-000006.safetensors`, más `elletear.safetensors` correspondiente a E7).
- Directorio de muestras: `showcase_autism_pony/` con seis PNG de ejemplo.
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
