# AveroLabs/Verl-Image

## Resumen
Verl Image es un modelo de generacion de imagenes a partir de texto (text-to-image) desarrollado por AveroLabs / RunTheCompute, orientado a resultados fotorrealistas en retratos, paisajes, escenas nocturnas, animales, producto y manos. El modelo declara evitar artefactos de textura tipo plastico o arcilla, uno de los fallos mas habituales en modelos generativos de este tipo.

El repositorio de Hugging Face ocupa 0,2 GB y el archivo de pesos principal pesa 93 MB, lo que lo situa en la categoria de modelos muy ligeros, desplegables en hardware de consumo. La generacion nativa se situa en torno a 1 MP (clase 720p); las salidas a 1080p, 2K y 4K que ofrece la plataforma RunTheCompute estan etiquetadas como reescalados, no como renderizado nativo.

El modelo se publica bajo licencia OpenRAIL++ y esta disponible como `verl/verl-image` en runthecompute.com. No se ha publicado informacion sobre arquitectura interna, numero de parametros ni idiomas soportados en la documentacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (peso del archivo principal: 93 MB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el prompt de ejemplo esta en ingles) |
| Licencia | OpenRAIL++ |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
La model card no detalla la arquitectura interna del modelo (tipo de backbone, difusion o transformer, parametros, VAE o text encoder asociado). La unica informacion tecnica publicada se refiere al entrenamiento y a los ajustes de inferencia.

El entrenamiento se realizo sobre 16.000 fotografias reales con licencia CC0-1.0, sin datos sinteticos (0 %), con lado corto nativo de al menos 2048 px y filtradas por criterios esteticos. Se ejecuto 1 epoca durante 4.000 pasos, con batch efectivo 4 y learning rate 1e-4 con scheduler coseno. La curva de perdida descendio de aproximadamente 0,18 a 0,13. No se menciona uso de RLHF, DPO ni tecnicas de alineacion adicionales. Los ajustes de generacion recomendados son strength 0,55, 36 pasos y CFG 5; el autor advierte que valores superiores de strength producen sobresaturacion.

## Capacidades
- Generacion de imagenes fotorrealistas a partir de texto (pipeline `text-to-image`).
- Rendimiento declarado en retratos con detalle de piel, cabello y manos.
- Paisajes, escenas nocturnas, animales y fotografia de producto.
- Control mediante prompt negativo recomendado (`blurry, deformed hands, extra fingers, plastic skin, clay texture, cartoon, low quality, watermark, text`).
- Salida nativa en torno a 1 MP / clase 720p; reescalado a 1080p, 2K y 4K en la plataforma RunTheCompute.
- No se documenta soporte de tool calling, agentes, vision de entrada, audio ni modo de razonamiento.

## Casos de uso
- Retratos editoriales y avatares: con prompts que especifican iluminacion y textura de piel (por ejemplo, luz de ventana en hora dorada), el modelo esta orientado a renderizar piel y cabello sin el aspecto plastico habitual; adecuado para bancos de imagenes de prueba y prototipos de producto.
- Fotografia de producto para comercio electronico: genera imagenes de catalogo con fondos limpios a partir de descripciones textuales; su tamano reducido (93 MB de pesos) permite ejecutarlo en local sin infraestructura dedicada.
- Escenas nocturnas y paisajes para fondos y material editorial: el modelo declara cobertura especifica de escenas nocturnas y paisajes, util para ilustrar articulos, presentaciones o prototipos de interfaz.
- Generacion de imagenes de animales para proyectos creativos: catalogado explicitamente entre sus casos soportados; util en demos, mockups y contenido divulgativo.
- Prototipado rapido en aplicaciones de diseno: la integracion via API en runthecompute.com (`verl/verl-image`) permite iterar prompts con 36 pasos y CFG 5 para explorar variaciones antes de pasar a un modelo de mayor coste.
- Evaluacion comparativa de modelos ligeros: por su huella de 93 MB y su licencia OpenRAIL++, sirve como referencia en estudios de calidad fotorrealista frente a modelos mas pesados en entornos con GPU de consumo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la evolucion de la perdida de entrenamiento (aproximadamente 0,18 a 0,13) y muestras cualitativas (retrato, paisaje, animal, noche, producto y manos) sin metricas cuantitativas (FID, CLIP score u otras).

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita. Con un archivo de pesos de 93 MB, la huella del modelo es muy reducida; la VRAM final dependera del text encoder, el VAE y la resolucion de salida, que no se documentan.
- GPU recomendadas: no disponibles en la documentacion; por tamano, el modelo es compatible con GPU de consumo.
- Cabe en GPU de consumo: si, por el tamano de los pesos (93 MB); no se especifican modelos concretos (RTX 4090, etc.).
- Opciones de despliegue: servicio gestionado en runthecompute.com (`verl/verl-image`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a LLM y no aplicables directamente a text-to-image).
- Latencia y throughput estimados: no disponibles. Los ajustes recomendados son 36 pasos de muestreo con CFG 5 y strength 0,55.

## Comparativa con modelos similares
No se dispone de datos suficientes para una comparativa cuantitativa: la model card no publica arquitectura, parametros ni benchmarks, y no se han proporcionado resultados de modelos alternativos. A continuacion se recogen solo los datos verificables de Verl Image frente a alternativas conocidas de generacion de imagenes, marcando como no disponible todo lo que no consta.

| Modelo | Parametros | Contexto / resolucion nativa | Benchmarks publicados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Verl Image | no disponible (pesos: 93 MB) | ~1 MP / clase 720p | no disponible | OpenRAIL++ | Hugging Face y runthecompute.com |
| Alternativas de text-to-image fotorrealista | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Texto en imagenes: el autor advierte que el texto renderizado puede ser ilegible; no es apto para tipografia, carteles ni rotulacion.
- Adherencia al prompt: la fidelidad a instrucciones de arquitectura es mas debil que en retratos y paisajes.
- Artefactos: las salidas pueden contener artefactos; se recomienda revision antes de publicar.
- Resolucion: la generacion nativa es de aproximadamente 1 MP; las salidas a 1080p, 2K y 4K son reescalados etiquetados como tales, no renders nativos.
- Ajustes sensibles: strength por encima de 0,55 provoca sobresaturacion segun el autor.
- Licencia OpenRAIL++: incluye restricciones de uso (uso responsable) que deben revisarse antes de un despliegue comercial; no se detallan en la informacion disponible.
- Sesgos conocidos y riesgo de alucinacion: no documentados de forma especifica; al entrenarse con 16.000 fotografias reales CC0, los sesgos del dataset de origen son posibles pero no se detallan.
- Idiomas: no se especifican; el unico prompt de ejemplo esta en ingles.
- Metadatos: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y la informacion tecnica publicada es escasa.

## Enlaces
- Hugging Face: https://huggingface.co/AveroLabs/Verl-Image
- Plataforma RunTheCompute: https://runthecompute.com
- Identificador en la plataforma: `verl/verl-image`
- Archivo de pesos: `verl-image.safetensors` (93 MB, sha256 `24e4947d20c0280c94d0564dfd3bb7e0bde8e40118e548952ae5aae7d315c28c`)
- Checkpoint intermedio: `checkpoints/verl-image-step2000.safetensors` (sha256 `6e74ed8719dfa25cecc781b52aea5f57c699034cced362432512648d97119e0d`)
- Muestras: carpeta `samples/` del repositorio (retrato, paisaje, animal, noche, producto, manos)
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
