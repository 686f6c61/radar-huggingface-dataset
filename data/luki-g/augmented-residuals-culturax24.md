# Luki-G/augmented-residuals-culturax24

## Resumen

`Luki-G/augmented-residuals-culturax24` es un repositorio de Hugging Face que actúa como copia de seguridad de checkpoints de preentrenamiento y ajuste fino de un modelo denominado AttnRes (`attnres_s1`), entrenado sobre el corpus CulturaX-24. No es un modelo listo para usar en inferencia: es un archivo de trayectorias de entrenamiento que conserva checkpoints intermedios y finales de una ejecución corregida de octubre de 2026, junto con pesos de ajuste fino sobre tareas de evaluación multilingüe (XNLI, PAWS-X y XQuAD).

El repositorio ocupa 157,4 GB y contiene pesos en formato `model.pt` (checkpoints de PyTorch), un tokenizador propio y un manifiesto (`backup_manifest.json`) que lista las rutas incluidas. La model card no documenta arquitectura, número de parámetros, longitud de contexto, licencia ni idiomas soportados, por lo que la mayoría de las especificaciones técnicas de esta ficha figuran como no disponibles.

Su relevancia es limitada para desarrolladores que buscan un modelo desplegable, pero resulta útil como referencia para reproducir o auditar el entrenamiento de un modelo multilingüe sobre CulturaX-24 y para inspeccionar resultados de ajuste fino con enrutamiento congelado (`freeze_routing`) en tareas de inferencia de lenguaje natural y respuesta a preguntas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre del checkpoint, `attnres_s1`, sugiere residuales de atención, sin confirmar) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (los pesos se distribuyen en `model.pt`, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponibles (el corpus de entrenamiento es CulturaX-24, multilingüe) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`model.pt`) con `model_state_dict`; tokenizador en `tokenizer/` |

## Arquitectura y entrenamiento

La model card indica que el repositorio es una copia de seguridad de la trayectoria de preentrenamiento corregida de AttnRes (`attnres_s1`) y de los checkpoints de ajuste fino completos con semilla 42. La carpeta `pretrained/attnres_s1/` contiene checkpoints completos de la ejecución corregida de octubre de 2026; se excluyen los pasos 75.000 y 85.000 porque solo tenían archivos de archivo temporal incompletos. El checkpoint final corresponde al paso 115.200.

En `finetuned/*/{xnli,pawsx}/seed42/model.pt` se almacenan `model_state_dict` y un resumen de entrenamiento. La ruta `finetuned/attnres_s1/xquad/seed42_frozen_routing/model.pt` contiene `model`, `pretrain_iteration`, `best_epoch` y `freeze_routing`, junto con los resúmenes de resultado y entrenamiento. Las ejecuciones de PAWS-X con enrutamiento congelado guardaron resúmenes pero no pesos del modelo. El tokenizador utilizado por estos modelos está en `tokenizer/` y `backup_manifest.json` detalla las rutas incluidas en la copia.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo RLHF, DPO u otras fases de alineamiento. El nombre `augmented-residuals` y el identificador `attnres_s1` apuntan a una variante con residuales aumentados en la atención, pero no se aportan detalles técnicos que permitan confirmarlo.

## Capacidades

- Generación de texto y modelado de lenguaje: el checkpoint de preentrenamiento (`pretrained/attnres_s1/`, paso 115.200) está orientado a continuación de texto.
- Clasificación de pares de frases e inferencia de lenguaje natural: hay pesos ajustados para XNLI y PAWS-X con semilla 42.
- Respuesta a preguntas extractiva: hay pesos ajustados para XQuAD con enrutamiento congelado (`seed42_frozen_routing`).
- Capacidad multilingüe: el entrenamiento sobre CulturaX-24 sugiere cobertura multilingüe, aunque no se enumeran idiomas concretos.
- Enrutamiento congelado: el ajuste fino de XQuAD y PAWS-X permite congelar el mecanismo de enrutamiento durante el fine-tuning.
- No se documentan soporte de tool calling, modo de razonamiento, visión, audio ni capacidades de agente.

## Casos de uso

- Auditoría y reproducción de experimentos: los checkpoints intermedios y finales del paso 115.200 permiten reproducir la curva de preentrenamiento corregida de octubre de 2026 y comparar con ejecuciones anteriores retenidas en el repositorio.
- Investigación en residuales de atención: el identificador `attnres_s1` y el nombre del repositorio facilitan el estudio de variantes de residuales aumentados en atención sobre un corpus multilingüe grande como CulturaX-24.
- Evaluación multilingüe de inferencia de lenguaje natural: los pesos de XNLI con semilla 42 permiten evaluar la capacidad de inferencia entre pares de frases en varios idiomas.
- Detección de paráfrasis: los checkpoints de PAWS-X (semilla 42) sirven para medir rendimiento en reconocimiento de paráfrasis multilingüe.
- Respuesta a preguntas extractiva multilingüe: el checkpoint de XQuAD con enrutamiento congelado permite evaluar QA extractiva manteniendo fijo el enrutador.
- Estudio de congelación de enrutamiento: la carpeta `seed42_frozen_routing` y los resúmenes asociados permiten comparar el efecto de congelar el enrutamiento frente a ajustarlo durante el fine-tuning.
- Punto de partida para ajuste fino propio: el checkpoint final del paso 115.200 puede servir como base para nuevos fine-tunings en tareas multilingües, siempre que se respete la licencia (no disponible).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona resúmenes de resultado y entrenamiento junto a los checkpoints de XNLI, PAWS-X y XQuAD, pero no incluye cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio (157,4 GB) incluye múltiples checkpoints y no permite inferir el tamaño de un único modelo.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: los pesos están en `model.pt` (PyTorch), por lo que el despliegue requeriría cargar el `state_dict` en una implementación compatible con la arquitectura AttnRes; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no identifica modelos comparables de la misma categoría ni ofrece métricas que permitan establecer una comparación con alternativas.

## Limitaciones y advertencias

- El repositorio no es un modelo listo para producción: es una copia de seguridad de checkpoints de entrenamiento y ajuste fino.
- Licencia no disponible: no se puede asumir uso comercial permitido.
- Idiomas soportados no disponibles: aunque el corpus es CulturaX-24, no se enumeran los idiomas cubiertos ni su calidad.
- Arquitectura y número de parámetros no documentados: dificulta estimar requisitos de hardware y latencia.
- Los pasos 75.000 y 85.000 están excluidos por archivos incompletos; no hay checkpoints completos en esos puntos.
- Las ejecuciones de PAWS-X con enrutamiento congelado no guardaron pesos, solo resúmenes; no es posible reproducir esos resultados sin reentrenar.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- El repositorio tiene 0 descargas y 0 likes, sin señales de validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Luki-G/augmented-residuals-culturax24
- Manifiesto de la copia de seguridad: `backup_manifest.json` dentro del repositorio
- Tokenizador: carpeta `tokenizer/` dentro del repositorio
- Checkpoints de preentrenamiento: carpeta `pretrained/attnres_s1/` dentro del repositorio
- Checkpoints de ajuste fino: carpeta `finetuned/` dentro del repositorio
