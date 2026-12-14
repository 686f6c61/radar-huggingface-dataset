# lylybig8/Marco-Nano-hau-100k-top8-ft

## Resumen

Marco-Nano-hau-100k-top8-ft es un modelo de lenguaje de tipo mixture-of-experts (MoE) publicado por el usuario lylybig8 en Hugging Face. Se trata de un fine-tuning del modelo base lylybig8/Marco-Nano-Base, identificado en los metadatos con la arquitectura qwen3_moe, lo que sugiere que parte de la familia Qwen3 y conserva su diseño de expertos con enrutamiento top-k. El nombre del repositorio indica un ajuste sobre 100 000 pasos o muestras con enrutamiento top-8, aunque el autor no documenta estos detalles en la model card.

El repositorio tiene un tamano de 32,0 GB e incluye pesos finales en formato safetensors, checkpoints intermedios retenidos y estados de optimizador/entrenador. La model card es fundamentalmente un manifiesto de auditoria de ficheros y no aporta informacion sobre el proceso de entrenamiento, los datos utilizados ni las capacidades resultantes. No se han publicado descargas ni interacciones, y la licencia no esta especificada.

Por su naturaleza de checkpoint de investigacion sin documentacion tecnica publica, el modelo debe considerarse experimental. Es relevante para quienes quieran inspeccionar el estado de un fine-tuning MoE multilingue sobre una base Qwen3, pero no constituye una opcion recomendable para produccion sin una evaluacion previa por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_moe (mixture-of-experts basada en Qwen3) |
| Parametros totales | no disponible (el recuento del Hub no esta verificado) |
| Parametros activos | no disponible (enrutamiento top-8 segun el nombre del repositorio) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | multilingue (segun tag del repositorio; lista concreta no disponible) |
| Licencia | no disponible |
| Formato de pesos | safetensors (incluye checkpoints intermedios y estados de entrenador) |

## Arquitectura y entrenamiento

El tag qwen3_moe indica que el modelo hereda la arquitectura transformer con capas de mezcla de expertos de la familia Qwen3. El sufijo top8 del nombre sugiere que cada token activa ocho expertos por capa, aunque el autor no confirma este extremo ni detalla el numero total de expertos, la dimension oculta o el numero de capas. Tampoco se especifica si se emplea atencion con decodificacion especulativa, atencion lineal u otras optimizaciones propias de la familia.

El repositorio se describe como un volcado auditado del directorio fuente del modelo, con pesos finales, checkpoints intermedios retenidos y estados de optimizador y entrenador cuando estaban presentes. No se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF, DPO o ajuste supervisado. El nombre hau-100k-ft apunta a un fine-tuning sobre 100 000 unidades (pasos o muestras), pero es una inferencia a partir del nombre y no un dato confirmado en la model card. Los checkpoints sin ficheros de pesos se conservan tal cual y no deben asumirse reanudables.

## Capacidades

- Generacion de texto y modelado de lenguaje, heredadas de la base Qwen3 MoE.
- Capacidad multilingue declarada mediante el tag multilingual, sin lista de idiomas publicada.
- Razonamiento y generacion de codigo: no confirmado explicitamente para este fine-tuning.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking o etiquetas think: no documentado en la model card.
- Vision o audio: no disponible.

## Casos de uso

- Investigacion sobre fine-tuning de modelos MoE: el repositorio incluye estados de optimizador y checkpoints intermedios, lo que permite estudiar la evolucion del entrenamiento y comparar el modelo final con los intermedios.
- Auditoria de artefactos de entrenamiento: el manifiesto UPLOAD_MANIFEST.json y la carpeta original_metadata permiten reconstruir la procedencia de cada fichero, util en equipos que necesitan trazabilidad de modelos.
- Experimentacion academica con enrutamiento top-8: permite analizar como se distribuye la carga entre expertos en un fine-tuning concreto, aunque requiere instrumentacion adicional por parte del investigador.
- Base para evaluaciones comparativas internas: puede usarse como punto de partida para medir el efecto del fine-tuning frente a lylybig8/Marco-Nano-Base en tareas propias, siempre con un conjunto de evaluacion definido por el equipo.
- Prototipado multilingue en entornos controlados: si se valida su calidad, podria emplearse en experimentos de generacion de texto en varios idiomas, sin garantias de produccion.
- Reproduccion de pipelines de entrenamiento: los estados de entrenador conservados permiten estudiar configuraciones de optimizacion, siempre que los checkpoints sean efectivamente reanudables, lo cual el autor no garantiza.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio (32,0 GB) incluye pesos, checkpoints y estados de entrenador, por lo que no permite inferir el tamano del modelo ni la VRAM necesaria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable sin conocer el numero de parametros.
- Opciones de despliegue: al publicarse unicamente en safetensors, seria necesario convertirlo a GGUF para llama.cpp u Ollama; para vLLM o TGI haria falta verificar que la arquitectura qwen3_moe sea compatible con la version instalada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Marco-Nano-hau-100k-top8-ft | no disponible | no disponible | no disponible | Hugging Face, 0 descargas |
| lylybig8/Marco-Nano-Base | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Familia Qwen3 MoE (upstream) | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento del modelo ni de sus alternativas en la informacion proporcionada, por lo que no es posible una comparacion cuantitativa.

## Limitaciones y advertencias

- Ausencia total de model card tecnica: no hay informacion sobre datos de entrenamiento, evaluacion ni capacidades verificadas.
- Licencia no especificada: no puede asumirse uso comercial; es necesario contactar con el autor antes de cualquier despliegue.
- Recuento de parametros no verificado en el Hub: no deben inferirse tamano ni VRAM a partir de el.
- El repositorio mezcla pesos finales con checkpoints intermedios y estados de entrenador; cargar el directorio completo puede provocar errores o consumo excesivo de disco.
- Los checkpoints sin ficheros de pesos no son necesariamente reanudables, segun advierte el propio autor.
- Las configuraciones de adaptadores pueden conservar rutas de servidor originales; es necesario cargar explicitamente el repositorio Base publico correspondiente.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados.
- Idiomas concretos soportados: no confirmados mas alla del tag multilingual.
- Sin descargas ni validacion comunitaria: no existe evidencia externa de calidad o estabilidad.
- Fecha de creacion en 2026 y actualizacion en el mismo dia: repositorio reciente y sin mantenimiento demostrado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lylybig8/Marco-Nano-hau-100k-top8-ft
- Modelo base: https://huggingface.co/lylybig8/Marco-Nano-Base
- Indice completo del repositorio: https://huggingface.co/lylybig8/Multilingual-MoE-historical-files
