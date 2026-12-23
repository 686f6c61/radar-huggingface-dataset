# LOGOS-Hub/LOGOSv1.5-pretrain

## Resumen

LOGOSv1.5-pretrain es un checkpoint de preentrenamiento continuado (continued pretraining) publicado por LOGOS-Hub en diciembre de 2026, derivado del modelo Qwen3.5-35B-A3B. Se distribuye como un modelo multimodal de tipo image-text-to-text, con pesos completos en BF16 tanto para el componente de lenguaje como para el de visión. El repositorio ocupa 51,8 GB y se carga con la librería transformers.

El modelo parte de la arquitectura MoE de Qwen3.5-35B-A3B (35.000 millones de parámetros totales, aproximadamente 3.000 millones activos según la nomenclatura A3B) y aplica un entrenamiento adicional que incluye un tokenizador ampliado: 248.133 IDs de token que caben en las 248.320 filas de embedding originales, más 56 tokens de dominio que siguen el mapeo de IDs de los datos de entrenamiento. El checkpoint corresponde al paso 20.755 de ese proceso.

Es relevante porque muestra un caso de especialización de dominio sobre un modelo MoE multimodal grande, con instrucciones explícitas sobre el uso del tokenizador incluido y la necesidad de mantener el tamaño de embedding sin cambios. La model card no documenta el dominio concreto ni los datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (derivado de Qwen3.5-35B-A3B), multimodal texto-imagen-video |
| Parametros totales | 35B (según nomenclatura Qwen3.5-35B-A3B) |
| Parametros activos | ~3B (según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible en la ficha de HF; la model card remite a LICENSE.base con la licencia upstream de Qwen |
| Formato de pesos | safetensors (BF16) |
| Vocabulario | 248.133 tokens (248.320 filas de embedding, 56 tokens de dominio) |
| Pipeline | image-text-to-text |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo es un derivado de Qwen3.5-35B-A3B, un transformer de mezcla de expertos (MoE) con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token. Incluye pesos completos en BF16 tanto del componente de lenguaje como del de visión, lo que lo habilita para tareas image-text-to-text con soporte de imágenes y vídeo mediante `AutoProcessor`.

El entrenamiento corresponde a un proceso de continued pretraining que alcanza el paso 20.755. Durante ese proceso se amplió el tokenizador: los 248.133 IDs de token encajan en las 248.320 filas de embedding del modelo base, y se añadieron 56 tokens de dominio que siguen el mapeo de IDs de los datos de entrenamiento. La model card advierte de que no se debe modificar el tamaño de embedding y de que hay que usar el tokenizador incluido en el repositorio. No se documentan el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en formato chat, con parada en `<|im_end|>` y `<|endoftext|>`.
- Procesamiento multimodal de imágenes y vídeo (pipeline image-text-to-text, `AutoProcessor`).
- Razonamiento y generación de código heredados del modelo base Qwen3.5-35B-A3B (no verificados específicamente en este checkpoint).
- Soporte de tokens de dominio propios (56 tokens) para marcar contenido específico del dominio de entrenamiento.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no documentado en la model card.
- Modo thinking: no documentado en la model card.

## Casos de uso

- Especialización de dominio con tokens propios: el modelo incorpora 56 tokens de dominio que siguen el mapeo de IDs de los datos de entrenamiento, lo que permite usarlo en pipelines que necesiten marcar entidades o estructuras específicas del dominio sin colisiones con el vocabulario base.
- Procesamiento de documentos con imágenes: al ser un modelo image-text-to-text con pesos de visión completos, puede extraer información de capturas, escaneos o figuras combinadas con texto en un único flujo de inferencia.
- Análisis de vídeo con descripción textual: el soporte de vídeo vía `AutoProcessor` lo hace adecuado para tareas de resumen o etiquetado de clips cortos, siempre que se disponga de memoria suficiente para entradas largas.
- Base para fine-tuning posterior: al ser un checkpoint de preentrenamiento (paso 20.755) con pesos BF16 completos, sirve como punto de partida para SFT o DPO en tareas específicas antes de desplegar.
- Investigación en continued pretraining de MoE multimodales: permite reproducir o comparar el efecto de ampliar el tokenizador y continuar el entrenamiento sobre un Qwen3.5-35B-A3B.
- Evaluación comparativa de modelos derivados: útil para medir cómo el preentrenamiento adicional afecta a benchmarks de lenguaje y visión frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 66 GiB de memoria de dispositivo para pruebas cortas, según la model card; las entradas largas requieren más.
- GPU recomendadas: aceleradores con soporte BF16 y al menos ~70-80 GB de memoria (A100 80GB, H100 80GB, H200). No cabe en GPUs de consumo en BF16.
- Cuantización: no se publican pesos cuantizados; habría que generarlos (por ejemplo GGUF o AWQ) para reducir requisitos, con el riesgo de degradar el comportamiento de los tokens de dominio.
- Opciones de despliegue: transformers 5.18.0 con PyTorch 2.9.0, torchvision compatible y Accelerate 1.12.0, según el ejemplo de la model card. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LOGOSv1.5-pretrain | 35B totales / ~3B activos (MoE) | no disponible | no disponible (remite a LICENSE.base de Qwen) | Hugging Face, repo de 51,8 GB |
| Qwen3.5-35B-A3B (base) | 35B totales / ~3B activos (MoE) | no disponible en la información | licencia Qwen (upstream) | Hugging Face |
| Qwen2.5-VL-32B | 32B denso | 128K (según documentación pública de Qwen) | licencia Qwen | Hugging Face |

La comparación con el modelo base es la más directa: LOGOSv1.5-pretrain añade continued pretraining y un tokenizador ampliado con 56 tokens de dominio, pero no publica benchmarks que permitan cuantificar la mejora. Frente a alternativas densas como Qwen2.5-VL-32B, la ventaja del MoE es el menor número de parámetros activos por token, a costa de un checkpoint total igualmente grande en disco y en memoria.

## Limitaciones y advertencias

- Es un checkpoint de preentrenamiento (paso 20.755), no un modelo ajustado para instrucciones ni para chat seguro; el comportamiento conversacional puede ser limitado.
- La model card exige usar el tokenizador incluido y no modificar el tamaño de embedding (248.320 filas); hacerlo rompe el mapeo de los 56 tokens de dominio.
- Los tokens de dominio siguen el mapeo de IDs de los datos de entrenamiento; si se usan fuera de ese contexto, su significado puede no ser el esperado.
- Licencia no indicada en la ficha de HF; la model card remite a LICENSE.base con la licencia upstream de Qwen. Es imprescindible revisar ese archivo antes de cualquier uso comercial.
- No se documentan idiomas soportados ni composición del dataset de entrenamiento, por lo que el sesgo y la cobertura lingüística son desconocidos.
- Riesgo de alucinación no evaluado: no hay benchmarks publicados.
- Requiere ~66 GiB de VRAM en BF16 para pruebas cortas, lo que excluye GPUs de consumo sin cuantización adicional.
- No se documentan recetas de despliegue en motores de inferencia habituales (vLLM, TGI, llama.cpp), solo el ejemplo con transformers.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria conocida.

## Enlaces

- Hugging Face: https://huggingface.co/LOGOS-Hub/LOGOSv1.5-pretrain
- Licencia base citada en la model card: LICENSE.base (dentro del repositorio de Hugging Face)
- Repositorio del modelo base Qwen3.5-35B-A3B: no disponible en la información proporcionada
