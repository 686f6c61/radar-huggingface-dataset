# jiuhao/LumiOmini

## Resumen

LumiOmini es un método de edición de iluminación interactiva para imágenes de interiores desarrollado por Jiahao Niu y Xuankai Zhang, de la Universidad Sun Yat-sen. Se distribuye como un adaptador LoRA de rango 64 (~499 MB) sobre FLUX.2-klein-base-4B, junto con un codificador/condicionador compartido de campos Multi-Plane Light Irradiance (MPLI) de cuatro planos. El problema que resuelve es el reelighting espacialmente localizado: permite al usuario recolocar, encender, apagar o redirigir fuentes de luz en una escena interior sin regenerar la imagen completa.

El modelo se publica bajo licencia Apache 2.0 y el repositorio ocupa 0,5 GB, lo que lo hace muy ligero frente a los checkpoints completos de difusión. Su relevancia radica en el uso de MPLI como representación explícita de la irradiancia luminosa en varios planos de profundidad, lo que aporta control geométrico sobre la iluminación en lugar de depender únicamente de prompts de texto. El modelo acompaña al artículo arXiv:2612.43471 y al repositorio de código abierto GrumpySloths/LumiOmini.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango 64 sobre FLUX.2-klein-base-4B (difusión basada en transformer) con codificador/condicionador compartido de campos MPLI de 4 planos |
| Parametros totales | LoRA de rango 64 sobre un modelo base de 4B; el checkpoint publicado pesa ~499 MB (no se indica el número exacto de parámetros entrenados) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión estándar del checkpoint) |
| Idiomas soportados | no disponible (condicionamiento por embeddings de prompt en inglés según los prompts cacheados) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`lumiomini_g2_ft.safetensors`) más `stats.json` (estadísticas de normalización logarítmica de los campos MPLI), `prompts.pth` (embeddings de prompt positivos, 15 MB) y `negative_prompt.pth` (embeddings negativos, 7,5 MB) |

## Arquitectura y entrenamiento

LumiOmini se construye como un LoRA de rango 64 aplicado sobre FLUX.2-klein-base-4B, un modelo de difusión basado en transformer. Sobre esa base, el método añade un codificador y condicionador de campos MPLI: una representación de irradiancia luminosa repartida en cuatro planos de profundidad, normalizada mediante estadísticas logarítmicas almacenadas en `stats.json`. Esta representación actúa como condición espacial que indica al modelo dónde hay luz y cómo se proyecta en la escena, permitiendo ediciones de iluminación localizadas.

El entrenamiento se centra en reelighting de interiores con control interactivo, según los tags del repositorio (relighting, interactive-lighting-editing, mpli, indoor-relighting, image-editing). No se dispone en la información proporcionada del número de tokens, tamaño del dataset, composición ni de si se emplearon técnicas como RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal; la innovación declarada es el condicionamiento MPLI de cuatro planos. Los embeddings de prompt positivos y negativos están precacheados en `prompts.pth` y `negative_prompt.pth`.

## Capacidades

- Edición de iluminación de interiores con control espacial mediante campos MPLI de cuatro planos.
- Trayectorias de doble luz en edición interactiva (caso del experimento teaser).
- Seis controles versátiles de MPLI, según la galería de la Figura 4 del artículo.
- Edición condicionada por prompt textual mediante embeddings precacheados (positivo y negativo).
- Integración con el modelo base FLUX.2-klein-base-4B para generación de imagen a partir de la escena fuente.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni multilingüismo.
- No se documentan capacidades de visión, audio o thinking mode más allá de la edición de imagen descrita.

## Casos de uso

- **Reelighting de escenas de interior en arquitectura y diseño**: dado un render o fotografía de una habitación, el modelo permite encender, apagar o mover una o varias fuentes de luz y ver el resultado con sombras e iluminación coherentes, usando los seis controles MPLI. Es adecuado porque el condicionamiento por planos de irradiancia respeta la geometría de la escena.
- **Edición fotográfica interactiva para portales inmobiliarios**: se pueden corregir fotografías de interior con iluminación deficiente o añadir luz de ventana sin regenerar la imagen completa, usando el modelo con FLUX.2-klein-base-4B como base.
- **Producción virtual y previsualización de iluminación para cine o videojuegos**: los artistas pueden experimentar con trayectorias de luz dual (caso teaser) sobre la imagen fuente para validar atmósferas antes de un render final.
- **Herramientas de edición para consumidor**: el tamaño reducido del LoRA (~499 MB) permite embarcar el adaptador en pipelines de aplicación de escritorio o web que ya dispongan del modelo base de 4B.
- **Investigación en condicionamiento espacial de modelos de difusión**: el repositorio proporciona scripts de inferencia reproducibles (`infer_teaser.py`, `infer_figure4.py`) y estadísticas de normalización, lo que facilita evaluar MPLI como mecanismo de control frente a prompts puros.
- **Aumento de datos para vision por computador en interiores**: el modelo puede generar variantes de iluminación de una misma escena, útiles para entrenar detectores o estimadores de iluminación con datos aumentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta. El checkpoint LoRA pesa ~499 MB y requiere cargar el modelo base FLUX.2-klein-base-4B (4B parámetros), por lo que el pico de memoria vendrá dominado por el base más los embeddings de prompt (15 + 7,5 MB).
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del modelo base (4B) y el uso estándar de FLUX.2, se espera que sea viable en GPU de gama alta con suficiente VRAM, pero no se especifican modelos concretos.
- Si cabe en consumer GPU: no disponible.
- Opciones de despliegue: el repositorio de GitHub GrumpySloths/LumiOmini incluye scripts de inferencia propios (`infer_teaser.py`, `infer_figure4.py`) con `requirements.txt`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (el modelo es de difusión de imagen, no un LLM).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye modelos comparables en la misma categoría de reelighting interactivo condicionado por campos de irradiancia.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible.
- Riesgo de alucinación: no se documenta; al ser un modelo de difusión, se aplican limitaciones generales de fidelidad en ediciones condicionadas, pero no hay datos específicos.
- Limitaciones de contexto o idioma: los embeddings de prompt están precacheados (`prompts.pth`, `negative_prompt.pth`), lo que limita el uso a los prompts sobre los que se construyeron; no se documentan capacidades multilingües.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución, siempre que se conserve la atribución y el aviso de licencia. Debe verificarse el cumplimiento de la licencia del modelo base FLUX.2-klein-base-4B, que no se detalla en la información proporcionada.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica madurez temprana. El flujo de uso depende de scripts externos del repositorio de GitHub y de pesos auxiliares (`stats.json`, embeddings) que deben descargarse y emparejarse correctamente. No se documentan pipelines estándar de despliegue ni métricas de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/jiuhao/LumiOmini
- Artículo arXiv: https://arxiv.org/abs/2612.43471
- Página del proyecto: https://grumpysloths.github.io/LumiOmini/
- Código en GitHub: https://github.com/GrumpySloths/LumiOmini
- Contacto: niujh@mail2.sysu.edu.cn, zhangxk53@mail2.sysu.edu.cn
