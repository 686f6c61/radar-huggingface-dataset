# easyminnn/univtac-put-bottle-in-shelf-roi-crop-v2-preserve-s4-bs256-5k

## Resumen

`univtac-put-bottle-in-shelf-roi-crop-v2-preserve-s4-bs256-5k` es un checkpoint de política robótica entrenado con el framework Cosmos (repositorio `cosmos-framework`, rama `alin-dev`) para una tarea concreta de manipulación: introducir una botella en una estantería (`put-bottle-in-shelf`). El autor (`easyminnn`) publica únicamente los pesos finales de la política con pesos EMA en precisión bf16 y formato de checkpoint distribuido de PyTorch (torch DCP), sin estado del optimizador.

Por el nombre del identificador y la ruta de entrenamiento (`cosmos3-tactile-wam/univtac/...`) se trata de un modelo de tipo *world-action model* táctil (`tactile-wam`) del proyecto UnivTAC, orientado a control robótico a partir de observaciones multimodales con énfasis en señal táctil. El sufijo `roi-crop-v2` sugiere un preprocesado basado en recorte de región de interés, `s4` un factor de muestreo o submuestreo temporal y `bs256-5k` un entrenamiento de 5.000 iteraciones con tamaño de lote 256.

El modelo es relevante únicamente en el contexto de investigación en robótica: no es un modelo de lenguaje ni un modelo de propósito general, no tiene model card descriptiva de capacidades, licencia ni idiomas, y el repositorio ocupa 32,0 GB, lo que indica que los pesos van acompañados de artefactos de entrenamiento voluminosos. No se dispone de información pública sobre su arquitectura interna, rendimiento o condiciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política robótica de tipo world-action model táctil, según la ruta `cosmos3-tactile-wam/univtac`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | torch DCP (checkpoint distribuido de PyTorch), bf16, pesos EMA de política |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo. La model card indica que el checkpoint corresponde a los pesos finales de EMA (`FinalEMAWeights`) de la iteración 5.000 de un entrenamiento realizado con el framework Cosmos (`github.com/jiminlx/cosmos-framework`, commit `b903e790b5e76ecc11e06003b60994137860e930`, rama `alin-dev`). El nombre del identificador codifica la tarea (`put-bottle-in-shelf`), una variante de preprocesado (`roi-crop-v2`), un parámetro `preserve-s4`, un tamaño de lote de 256 (`bs256`) y 5.000 iteraciones (`5k`).

El directorio de entrenamiento original se denomina `cosmos3-tactile-wam/univtac/univtac_put_bottle_in_shelf_roi_crop_v2_preserve_s4_bs256_5k`, lo que apunta a un modelo de acción condicionado por observaciones (posiblemente imagen y señal táctil) del proyecto UnivTAC. No se especifican el número de tokens, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas concretas como decodificación especulativa o atención lineal. Tampoco se detalla si el entrenamiento empleó datos simulados, teleoperados o una mezcla.

## Capacidades

- Control robótico para una tarea específica de manipulación: introducir una botella en una estantería.
- Generación de acciones de política a partir de observaciones, presumiblemente con señal táctil (según la ruta `tactile-wam`).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas ni visión general.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües.
- No se documentan capacidades especiales como modo de pensamiento, visión o audio.

## Casos de uso

- Investigación en manipulación robótica: el checkpoint sirve como política entrenada para la tarea concreta de colocar una botella en una estantería en un entorno controlado, útil para reproducir experimentos del framework Cosmos.
- Evaluación de preprocesado por región de interés: al tratarse de la variante `roi-crop-v2`, permite comparar frente a otras variantes del mismo experimento el efecto del recorte de ROI en el éxito de la tarea.
- Integración táctil en políticas de control: la ruta `tactile-wam` sugiere que el modelo consume señal táctil, por lo que puede emplearse en estudios sobre el uso de sensores táctiles en manipulación fina.
- Reproducción de experimentos de entrenamiento: el checkpoint y la configuración (`config.yaml`, `launch_info.yaml`) permiten reanudar o comparar resultados de un entrenamiento de 5.000 iteraciones con lote 256.
- Punto de partida para *fine-tuning* en tareas similares: los pesos EMA en bf16 pueden servir como inicialización para variantes de la misma tarea o de tareas de inserción en estanterías.
- Referencia para pipelines de robótica en simulación: puede cargarse en el framework Cosmos para evaluar la política en entornos simulados antes de transferirla a hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 32,0 GB, pero ese tamaño incluye artefactos de entrenamiento y no permite inferir la VRAM necesaria para cargar la política en bf16.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; el formato torch DCP requiere cargarse con el código del framework Cosmos (commit indicado en la model card). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se dispone de información sobre modelos comparables de la misma categoría (políticas robóticas táctiles del proyecto UnivTAC u otras variantes del mismo framework Cosmos) con parámetros, contexto, rendimiento o licencia verificables.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al ser una política entrenada para una tarea y un entorno concretos, es esperable que no generalice fuera de la distribución de entrenamiento, aunque no hay documentación que lo cuantifique.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos de lenguaje; en robótica el riesgo equivalente es la ejecución de acciones erróneas o inseguras, no evaluado en la información disponible.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia para uso comercial: la licencia no está indicada, por lo que no puede asumirse ningún permiso de uso comercial. Debe contactarse con el autor antes de cualquier uso en producción.
- Caveats para producción: el checkpoint es un artefacto de investigación (pesos EMA de una única iteración, sin estado del optimizador), sin model card descriptiva, sin métricas de éxito, sin documentación de seguridad y con dependencia de un commit concreto de un repositorio externo. No se recomienda su uso en sistemas reales sin evaluación previa.
- El tamaño del repositorio (32,0 GB) implica requisitos de almacenamiento y descarga considerables.

## Enlaces

- Hugging Face: https://huggingface.co/easyminnn/univtac-put-bottle-in-shelf-roi-crop-v2-preserve-s4-bs256-5k
- Repositorio de código: https://github.com/jiminlx/cosmos-framework (commit `b903e790b5e76ecc11e06003b60994137860e930`, rama `alin-dev`)
- No se han encontrado otros enlaces (papers, blogs, demos) en la información disponible.
