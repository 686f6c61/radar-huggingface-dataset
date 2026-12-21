# avisionig/roastlm-gemma3-1b-lora

## Resumen

`roastlm-gemma3-1b-lora` es un adaptador LoRA de rango 16 entrenado sobre el modelo base `google/gemma-3-1b-it`, desarrollado por el usuario avisionig como proyecto de curso de aprendizaje profundo (DSSC5113). El adaptador especializa un modelo de 1.000 millones de parametros en una tarea concreta: etiquetar resenas de productos en kazajo y ruso devolviendo la salida en formato JSON.

El repositorio ocupa 0,1 GB y contiene unicamente los pesos del adaptador en formato safetensors gestionados mediante la libreria PEFT, no el modelo completo. La relevancia de esta ficha es limitada: se trata de un experimento academico con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados ni model card detallada. Se documenta aqui como ejemplo de adaptacion ligera de un modelo instruct pequeno a una tarea de clasificacion estructurada multilinguee.

Al estar construido sobre Gemma 3 1B Instruct, hereda la arquitectura y las limitaciones del modelo base de Google, mientras que la licencia Gemma impone restricciones de uso comercial que conviene revisar antes de cualquier despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 16) sobre transformer decoder-only Gemma 3 1B Instruct |
| Parametros totales | No disponible (adaptador LoRA sobre un modelo base de 1.000 millones de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Gemma 3 1B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Kazajo y ruso (tarea de etiquetado de resenas); el modelo base soporta multiples idiomas, no detallados |
| Licencia | Gemma |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 aplicado sobre `google/gemma-3-1b-it`, un transformer decoder-only de 1.000 millones de parametros de la familia Gemma 3 de Google en su variante instruct. El adaptador se distribuye mediante la libreria PEFT y se carga sobre el modelo base sin modificar sus pesos originales, lo que reduce drasticamente el almacenamiento (0,1 GB frente a los varios GB del modelo completo).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas especificas del adaptador. La model card indica unicamente que fue entrenado como proyecto de curso (DSSC5113) para etiquetar resenas de productos en kazajo y ruso con salida JSON. El codigo de entrenamiento esta disponible en el repositorio de GitHub del autor.

## Capacidades

- Etiquetado de resenas de productos en kazajo y ruso con salida en formato JSON.
- Generacion de texto y razonamiento basicos heredados del modelo base Gemma 3 1B Instruct.
- Capacidad multilinguee limitada a los idiomas del modelo base y a los idiomas de la tarea de ajuste (kazajo y ruso).
- No se documenta soporte de tool calling, function calling, agentes ni modos de razonamiento extendido.
- No se documenta soporte de vision, audio ni otras modalidades.
- No se documenta modo thinking ni etiquetas think.

## Casos de uso

- Clasificacion automatica de resenas de productos en kazajo y ruso: el adaptador devuelve etiquetas estructuradas en JSON, lo que permite integrarlo en pipelines de analisis de opinion sin postprocesado complejo.
- Analisis de sentimiento a escala en mercados de Asia Central: al estar ajustado especificamente a kazajo y ruso, cubre un nicho poco atendido por modelos generalistas.
- Enriquecimiento de bases de datos de resenas: extraer campos estructurados (polaridad, categoria, aspectos) de texto libre para alimentar dashboards o sistemas de recomendacion.
- Prototipado academico y docencia: sirve como ejemplo reproducible de ajuste LoRA de bajo coste sobre un modelo instruct pequeno, con codigo publico en GitHub.
- Filtrado de resenas en plataformas de comercio electronico: detectar resenas negativas o problematicas en tiempo casi real gracias al tamano reducido del modelo base de 1B.
- Experimentacion en investigacion sobre adaptadores ligeros multilinguees: punto de partida para comparar tecnicas de PEFT en tareas de extraccion estructurada en idiomas de bajos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador sobre un modelo base de 1.000 millones de parametros, la huella en memoria viene determinada por Gemma 3 1B (del orden de 2-3 GB en fp16 y menos con cuantizacion, estimacion orientativa no confirmada por el autor).
- GPU recomendadas: no disponible; por tamano del modelo base, cabria en GPUs consumer como RTX 3060, RTX 4060 o superiores, aunque el autor no lo documenta.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del modelo base de 1B, sin datos confirmados.
- Opciones de despliegue: carga mediante PEFT sobre el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| roastlm-gemma3-1b-lora | Adaptador LoRA sobre 1B | No disponible | Etiquetado JSON de resenas kz/ru | Gemma | Hugging Face (0 descargas) |
| google/gemma-3-1b-it | 1B | No disponible en esta ficha | Generacion de texto general | Gemma | Hugging Face (oficial) |
| Adaptadores LoRA comunitarios sobre Gemma 3 1B | Variable | Heredado del base | Variable | Gemma | Hugging Face |

No se dispone de datos de rendimiento que permitan una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo experimental de proyecto de curso: sin benchmarks, sin evaluacion publicada y con cero descargas en el momento de la consulta.
- Riesgo de alucinacion y de salidas JSON mal formadas fuera del dominio de entrenamiento (resenas de productos en kazajo y ruso).
- No se documenta el conjunto de datos de entrenamiento ni su tamano, por lo que se desconoce el riesgo de sobreajuste o de sesgos heredados.
- La licencia Gemma impone condiciones de uso, incluida una politica de uso prohibido que debe revisarse antes de cualquier uso comercial.
- El adaptador requiere cargar el modelo base `google/gemma-3-1b-it` por separado; no es un modelo autonomo.
- Capacidades multilinguees y de contexto limitadas por el modelo base de 1B parametros.
- Ausencia de informacion sobre cuantizacion, latencia y despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/avisionig/roastlm-gemma3-1b-lora
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Codigo: https://github.com/avisionig/roastlm
