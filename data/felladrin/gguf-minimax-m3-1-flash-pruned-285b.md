# Felladrin/gguf-MiniMax-M3.1-Flash-pruned-285B

## Resumen

MiniMax-M3.1-Flash-pruned-285B GGUF es una reconstrucción en formato GGUF del modelo pruneado `primitive-ai/MiniMax-M3.1-Flash-pruned-285B-NVFP4`, que a su vez deriva de `MiniMaxAI/MiniMax-M3.1-Flash`. En lugar de cuantizar de nuevo el checkpoint pruneado, el autor parte de la cuantización `UD-IQ2_XXS` publicada por unsloth y elimina, tensor a tensor y byte a byte, los expertos enrutados que el build pruneado descarta. El resultado mantiene 84 de los 128 expertos enrutados por capa MoE en las 57 capas MoE del modelo.

La relevancia es doble: por un lado, ofrece una variante más ligera (85,57 GiB frente a los 125,7 GiB del `UD-IQ2_XXS` completo) pensada para hardware con memoria de sistema limitada, en concreto una máquina Strix Halo de 128 GB donde los expertos se transmiten desde NVMe mediante una caché en VRAM. Por otro, es un caso de estudio de cómo trasplantar podas de expertos sobre cuantizaciones ya existentes sin volver a cuantizar, algo útil para quien necesite servir modelos MoE grandes en equipos de consumo.

El repositorio lo publica el usuario Felladrin el 29 de diciembre de 2026, no tiene descargas ni likes en el momento de la consulta, y no declara pipeline ni idiomas soportados en los metadatos de Hugging Face. La licencia es la MiniMax Community License, de uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con expertos enrutados (84 de 128 por capa MoE, 57 capas MoE) y un indexer en la atencion |
| Parametros totales | 285B (segun el nombre del modelo; no hay desglose de parametros en la ficha) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-IQ2_XXS (unsloth) con poda de expertos; sin recuantizacion de los tensores conservados |
| Idiomas soportados | no disponible (la evaluacion del autor cubre ingles, portugues y chino) |
| Licencia | Minimax Community License (no comercial) |
| Formato de pesos | GGUF, repartido en 4 shards (85,57 GiB) |
| Metadatos relevantes | `minimax-m3.expert_count = 84`; `minimax-m3.attention.indexer.types` (todos true) en el primer shard |
| Compatibilidad de vision | Requiere `mmproj-BF16.gguf` de unsloth para imagenes |

## Arquitectura y entrenamiento

Se trata de un modelo de tipo Mixture of Experts: cada capa MoE dispone de un router que selecciona expertos enrutados, y una capa de atencion con un mecanismo de indexer (`attention.indexer.types`, con todos sus tipos marcados como `true`). El modelo original的资源 proviene de `MiniMaxAI/MiniMax-M3.1-Flash`; los datos de entrenamiento, el numero de tokens y si hubo fases de RLHF o DPO no se detallan en la informacion disponible.

La innovacion tecnica de este repo no esta en el entrenamiento, sino en el proceso de reconstruccion: el autor identifico, emparejando fila a fila las filas del router del build pruneado con las del original, que 84 de los 128 expertos se conservan en cada capa MoE. Sobre la cuantizacion `UD-IQ2_XXS` de unsloth (revision `b17b7f5`), se recortan los tensores de expertos, las filas del router y el sesgo de correccion de puntuaciones (`score-correction bias`) para quedarse solo con esos 84 expertos, copiados byte a byte sin recuantizar. La lista completa por capa se encuentra en `kept84.json`. El autor no probo el modelo con llama.cpp: lo uso con su extension de Gufo, que transmite los expertos enrutados desde NVMe a traves de una cache en VRAM en un Strix Halo de 128 GB.

## Capacidades

- Generacion de texto y razonamiento: el autor indica que, en 9 prompts con decodificacion voraz y mode de pensamiento desactivado, el modelo igualo al modelo completo en hechos en ingles, codigo y logica.
- Codigo: evaluado junto a la logica en las pruebas del autor, con paridad respecto al modelo completo.
- Tool calling / function calling: el autor reporta que un caso de llamada a herramienta coincidio con el resultado del modelo completo.
- Multilingue parcial: el modelo se comporto peor en portugues y chino que el modelo completo, mezclando palabras en ingles en las respuestas, repitiendo caracteres en chino y errando una fecha.
- Modo de razonamiento: la model card menciona que el autor lo prueba con el pensamiento desactivado; no se detalla en la informacion disponible el comportamiento en modo pensamiento.
- Vision: el repositorio no incluye proyector de vision, pero indica usar `mmproj-BF16.gguf` de unsloth para imagenes, lo que sugiere capacidad de vision si se combina con ese componente.
- Soporte de agentes y razonamiento multi-paso: no disponible.

## Casos de uso

- Inferencia local de un MoE de 285B en un equipo con memoria unificada amplia: con 128 GB de RAM compartida como la de una Strix Halo, la version de 85,57 GiB deja margen para el cache de expertos y el resto del sistema; la extension Gufo del autor lee los expertos enrutados desde NVMe y los cachea en GPU, lo que permite servir el modelo sin GPU de datacenter.
- Prototipado de experiencias con MoE grandes en consumo: usar un `UD-IQ2_XXS` pruneado a 84 expertos como banco de pruebas para comparar cuantizacion y poda frente al original de 125,7 GiB sin necesidad de un nodo de multiples GPUs.
- Generacion de codigo con llamadas a herramientas en local: el autor verifica que un caso de tool call coincide con el modelo sin podar, por lo que puede emplearse en asistentes de codigo integrados en editores o scripts que necesiten funciones externas.
- Evaluacion de tecnicas de poda trasplante de expertos: el repositorio y `kept84.json` sirven para reproducir el metodo de emparejamiento de filas del router entre el modelo completo y el pruneado en cada capa MoE.
- Analista de hechos y logica en ingles: las pruebas del autor muestran paridad con el modelo completo en preguntas factuales y razonamiento logico en ingles, por lo que un subconjunto de tareas cerradas de analisis puede delegarse a esta variante.
- Investigacion en streaming de pesos desde disco: el caso de uso original del autor (cache en VRAM y streaming desde NVMe) es replicable para otros MoE GGUF en plataformas con poca VRAM y mucha RAM, y este repo actua como ejemplo de reconstruccion de un GGUF pruneado.
- Multimodal si se añade el proyector: combinando los pesos con `mmproj-BF16.gguf` de unsloth, se puede aplicar el modelo a tareas de descripcion de imagen o preguntas sobre imagenes, aunque no hay pruebas publicadas de su rendimiento en esta combinacion podada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion es la comparacion cualitativa del autor en 9 prompts: paridad con el modelo completo en ingles (hechos, codigo, logica y una llamada a herramienta) y degradacion en portugues y chino (mezcla de ingles, caracteres repetidos y una fecha incorrecta).

## Requisitos de hardware

- Tamaño del artefacto: 85,57 GiB en 4 shards GGUF (frente a 125,7 GiB del `UD-IQ2_XXS` completo).
- Memoria necesaria: no cabe en GPUs de consumo habituales. Un Strix Halo de 128 GB con memoria unificada es el escenario probado por el autor.
- GPUs de datacenter: no hay pruebas publicadas en A100, H100 ni similares; la cuantizacion UD-IQ2_XXS no esta pensada para GPUs con poca VRAM por modelo, sino para plataformas con memoria unificada o suficiente RAM.
- Cache de expertos: el autor usa una extension propia (minimax_m31 Gufo) que transmite los expertos enrutados desde NVMe con una cache en memoria de GPU; por tanto, es recomendable disponer de un NVMe rapido con al menos 86 GiB libres.
- Opciones de despliegue: no se ha probado con llama.cpp; el unico entorno declarado es la extension Gufo. vLLM, Ollama y TGI no estan soportados por la informacion disponible.
- Latencia y throughput: no disponibles de forma numerica; el README del autor remite a su propio repositorio para las velocidades obtenidas.

## Comparativa con modelos similares

| Modelo | Expertos MoE | Cuantizacion | Tamaño en disco | Licencia | Estado |
|---|---|---|---|---|---|
| Felladrin/gguf-MiniMax-M3.1-Flash-pruned-285B | 84 de 128 por capa | UD-IQ2_XXS + poda | 85,57 GiB | Minimax Community (no comercial) | Publicado, sin pruebas en llama.cpp |
| primitive-ai/MiniMax-M3.1-Flash-pruned-285B-NVFP4 | 84 de 128 por capa | NVFP4 | no disponible | Minimax Community | Modelo base del anterior |
| unsloth/MiniMax-M3.1-Flash-GGUF | 128 de 128 por capa | UD-IQ2_XXS | 125,7 GiB | Minimax Community | Referencia sin poda |
| MiniMaxAI/MiniMax-M3.1-Flash | 128 de 128 por capa | pesos originales | no disponible | Minimax Community | Modelo oficial |

La ventaja de esta variante es el ahorro de 40,13 GiB respecto al `UD-IQ2_XXS` completo con la misma cuantizacion por tensor. Su desventaja frente al oficial es la perdida de calidad en portugues y chino observada en las pruebas del autor.

## Limitaciones y advertencias

- Licencia no comercial: la MiniMax Community License impide el uso comercial sin autorizacion adicional; revisar el archivo LICENSE del repo.
- Degradacion multilingue: en las 9 pruebas del autor, el modelo podado ofrecio resultados peores que el completo en portugues y chino, con mezcla de palabras en ingles, repeticion de caracteres y datos incorrectos.
- Muestra pequena: la evaluacion se limita a 9 prompts con decodificacion voraz y sin modo pensamiento, insuficiente para concluir sobre robustez general.
- No verificado en llama.cpp: el autor solo lo ha empleado con su extension Gufo; el comportamiento en llama.cpp, Ollama u otros runners no esta documentado.
- Vision no integrada: para imagenes hay que descargar por separado el proyector `mmproj-BF16.gguf` de unsloth y no hay evidencia de que su rendimiento sea el esperado con esta poda.
- Riesgo de alucinacion: no se ha caracterizado especificamente para esta variante; el modelo base no se evalua en la ficha y la poda puede aumentar el riesgo en idiomas distintos del ingles.
- Dependencia de infraestructura: el caso de uso declarado exige NVMe rapido y un equipo con memoria unificada de 128 GB; en otras configuraciones el rendimiento y el consumo de memoria no estan medidos.
- Idiomas y contextos no declarados: los campos de idiomas y longitud de contexto no aparecen en los metadatos, por lo que no se debe asumir soporte completo para otros idiomas ni una ventana concreta sin verificar el modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Felladrin/gguf-MiniMax-M3.1-Flash-pruned-285B
- Modelo base pruneado en NVFP4: https://huggingface.co/primitive-ai/MiniMax-M3.1-Flash-pruned-285B-NVFP4
- Modelo oficial: https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash
- Cuantizaciones GGUF de unsloth: https://huggingface.co/unsloth/MiniMax-M3.1-Flash-GGUF (revision `b17b7f5`)
- Proyector de vision: https://huggingface.co/unsloth/MiniMax-M3.1-Flash-GGUF/blob/main/mmproj-BF16.gguf
- Extension Gufo para stream de expertos: https://github.com/felladrin/minimax-m31-gufo-extension
- Lista de expertos conservados: `kept84.json` dentro del repositorio del modelo (ruta relativa `https://huggingface.co/Felladrin/gguf-MiniMax-M3.1-Flash-pruned-285B/blob/main/kept84.json`)
- Licencia: `LICENSE` dentro del repositorio del modelo (ruta relativa `https://huggingface.co/Felladrin/gguf-MiniMax-M3.1-Flash-pruned-285B/blob/main/LICENSE`)
