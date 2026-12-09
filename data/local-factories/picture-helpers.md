# local-factories/picture-helpers

## Resumen

`local-factories/picture-helpers` no es un modelo de lenguaje entrenado, sino un repositorio espejo de descarga que aloja copias byte a byte de dos artefactos publicados por terceros: un modelo de segmentación de imagen (BiRefNet) y el autoencoder VAE del modelo generativo FLUX.2 [klein] 4B. El autor del repositorio, local-factories, declara explícitamente que no ha reentrenado, convertido ni editado ningún fichero, y que cada uno conserva el mismo SHA-256 que el original del fabricante.

El propósito es puramente logístico: servir como mirror estable para pipelines que necesitan descargar estos componentes auxiliares (eliminación de fondo y decodificación latente de imágenes) sin depender de la disponibilidad de los repositorios originales. No hay pesos de un transformer de lenguaje, ni tokenizador, ni configuración de inferencia propia del repositorio.

Por tanto, esta ficha documenta el contenido del mirror y sus implicaciones técnicas, pero no puede presentar una arquitectura unificada, parámetros totales ni benchmarks del conjunto, ya que agrupa artefactos heterogéneos de dos proyectos distintos. La licencia es "other" con nombre "per-folder": cada carpeta lleva su propio `LICENSE`, con MIT para BiRefNet y Apache-2.0 para el VAE de FLUX.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica como modelo unico: contiene un modelo de segmentacion (BiRefNet) y un VAE (FLUX.2 klein 4B) |
| Parametros totales | No disponible (depende del artefacto; el VAE pertenece a un modelo de 4B, pero el mirror no publica conteos) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible (ficheros `.safetensors` en precision original) |
| Idiomas soportados | No disponible (no procesa texto) |
| Licencia | Other, nombre "per-folder": MIT (BiRefNet) y Apache-2.0 (VAE FLUX.2) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El repositorio no entrena nada. Agrupa dos artefactos con arquitecturas independientes. El primero, `background_removal/birefnet.safetensors`, es el modelo BiRefNet de ZhengPeng, una red de segmentación de imagen de alta resolución orientada a matting y eliminación de fondo, empaquetada por Comfy-Org. El segundo, `vae/flux2-vae.safetensors`, es el autoencoder del modelo generativo FLUX.2 [klein] 4B de Black Forest Labs, repackaged por Comfy-Org, que se usa para codificar y decodificar latentes en pipelines de difusión.

No hay datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF/DPO asociados a este repositorio, porque el autor no ha realizado entrenamiento alguno. La única garantía técnica declarada es la integridad byte a byte: cada fichero es idéntico al original y conserva su SHA-256. Cualquier innovación técnica (attention, decodificación especulativa, etc.) correspondería a los modelos originales, no a este mirror, y no se documenta aquí.

## Capacidades

- Segmentación de imagen y eliminación de fondo mediante BiRefNet (matting de alta resolución).
- Codificación y decodificación latente de imágenes mediante el VAE de FLUX.2 [klein] 4B, para su uso en pipelines de difusión.
- Distribución como mirror de descarga con integridad verificable (SHA-256 idéntico al original).
- No incluye generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No incluye modo thinking, visión general, audio ni ninguna capacidad de modelo de lenguaje.

## Casos de uso

- Eliminación de fondo en pipelines de edición de imagen: cargar `background_removal/birefnet.safetensors` con el runtime de Comfy-Org y aplicar matting sobre recortes de producto o retratos, aprovechando que el fichero es idéntico al original y por tanto reproducible.
- Preprocesado para generación con difusión: usar `vae/flux2-vae.safetensors` para codificar imágenes de referencia a latentes y alimentar un pipeline FLUX.2 [klein] 4B, manteniendo la compatibilidad exacta con el VAE oficial.
- Mirror de respaldo en CI/CD: configurar el repositorio como fuente secundaria de descarga para builds que dependen de BiRefNet o del VAE, con verificación de SHA-256 para detectar corrupción o sustitución.
- Reproducibilidad de experimentos: fijar las rutas de este mirror en entornos de investigación para garantizar que los pesos usados son byte a byte los publicados por el fabricante.
- Despliegue en entornos con acceso restringido a Hugging Face: servir los ficheros desde una copia local del mirror y evitar dependencias de red hacia los repositorios originales.
- Auditoría de licencias: inspeccionar los `LICENSE` por carpeta (MIT y Apache-2.0) antes de incorporar los artefactos a un producto comercial, dado que la licencia del repositorio es "per-folder".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del artefacto y del runtime (BiRefNet y un VAE de un modelo de 4B tienen perfiles distintos).
- GPU recomendadas: no disponible; no se documentan requisitos en la model card.
- Compatibilidad con GPU de consumo: no disponible; no se confirma ni se descarta.
- Opciones de despliegue: los ficheros son `.safetensors` y están empaquetados por Comfy-Org, por lo que el entorno natural es ComfyUI y runtimes compatibles con safetensors; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a estos artefactos).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| local-factories/picture-helpers | Mirror de artefactos (BiRefNet + VAE FLUX.2) | No disponible | No aplica | Other, per-folder (MIT / Apache-2.0) | Hugging Face, 0 descargas |
| Comfy-Org/BiRefNet | Modelo de segmentacion original | No disponible | No aplica | MIT | Hugging Face |
| Comfy-Org/Flux-2-Klein-4B | Modelo generativo original (incluye VAE) | 4B (segun nombre del repo) | No disponible | Apache-2.0 (segun model card del mirror) | Hugging Face |

La comparativa relevante es de procedencia, no de rendimiento: este repositorio no aporta mejoras sobre los originales, solo una copia idéntica. No se dispone de datos de benchmarks para comparar capacidades.

## Limitaciones y advertencias

- No es un modelo entrenado ni afinado: no debe evaluarse como si fuera un LLM o un modelo generativo unificado.
- La licencia es "other" con esquema "per-folder"; el uso comercial exige revisar el `LICENSE` de cada carpeta (MIT para BiRefNet, Apache-2.0 para el VAE) y no la licencia global del repositorio.
- El repositorio declara no estar afiliado, patrocinado ni respaldado por los fabricantes originales; los ficheros se ofrecen "AS IS" sin garantía.
- Riesgo de desactualización: al ser un mirror, no incorpora necesariamente mejoras o correcciones posteriores de los repositorios originales.
- Sin datos de sesgos, alucinación o limitaciones de contexto/idioma porque no procesa texto; cualquier limitación de ese tipo correspondería a los modelos originales y no se documenta aquí.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en producción ni validación comunitaria.
- No se publican hashes ni firmas en la información disponible más allá de la afirmación de identidad SHA-256; conviene verificarlos de forma independiente antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/local-factories/picture-helpers
- Licencias por carpeta: https://huggingface.co/local-factories/picture-helpers/blob/main/LICENSES.md
- BiRefNet original (Comfy-Org): https://huggingface.co/Comfy-Org/BiRefNet
- BiRefNet (codigo, ZhengPeng): https://github.com/ZhengPeng7/BiRefNet
- FLUX.2 [klein] 4B (Comfy-Org): https://huggingface.co/Comfy-Org/Flux-2-Klein-4B
