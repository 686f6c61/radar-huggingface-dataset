# Emily-Hui-123/Cosmos-Edge-Policy-Task1

## Resumen

Cosmos Edge Policy — LIBERO-Spatial Task1 es un checkpoint de política de acción para robótica, publicado por el usuario Emily-Hui-123, que aplica aprendizaje por refuerzo con GRPO (Group Relative Policy Optimization) sobre un modelo del mundo congelado denominado C-group post-12k, dentro del ecosistema Cosmos Edge. El modelo resuelve una tarea concreta de manipulación espacial del benchmark LIBERO (Task1) y se distribuye como un state dictionary de PyTorch de 549 tensores, no como un paquete de Transformers.

El interés del release es acotado y muy específico: reproduce el mejor checkpoint histórico de la política entrenada, con una tasa de éxito en simulador del 88 % (44/50) frente al 42 % inicial, verificado tensor a tensor. El autor advierte explícitamente de que esa cifra es un máximo descriptivo de una sola semilla sobre los mismos 50 estados iniciales evaluados repetidamente, no una evaluación nueva ni una confirmación independiente en held-out.

No se dispone de información sobre arquitectura interna, número de parámetros, longitud de contexto ni idiomas soportados; el repositorio ocupa 6,7 GB e incluye pesos en formato `.pt` junto con un manifiesto de hashes SHA-256. La licencia es OpenMDW 1.1, sujeta además a las licencias de los activos dependientes (modelo del mundo, VAE, processor y checkpoint de recompensa).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de acción sobre modelo del mundo Cosmos Edge; wrapper Cosmos3 de RLinf) |
| Parametros totales | no disponible (549 tensores de política regulares en el state dict) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 según el ejemplo de carga) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (`openmdw-1.1`), sujeta a licencias de activos dependientes |
| Formato de pesos | PyTorch state dictionary (`policy.pt`), más `manifest.json` con SHA-256 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la política. El checkpoint se describe como una política de acción Cosmos3 construida con processor, VAE y activos `policy-init` según el README del repositorio de código, y entrenada con GRPO dentro de un modelo del mundo congelado (C-group post-12k). El ajuste se realizó sobre la tarea Task1 del benchmark LIBERO-Spatial, orientado a manipulación robótica con evaluación determinista en simulador.

El release contiene únicamente los 549 tensores regulares de la política con los nombres de clave del wrapper Cosmos3 de RLinf. Se excluyen optimizer, scheduler, trainer, estado del RNG, rutas de origen y metadatos de paso de checkpoint, por lo que no sirve para reanudar el entrenamiento GRPO ni para cargarse con `from_pretrained`. El autor indica que los tensores coinciden con el mejor checkpoint histórico, comprobado tensor a tensor, y que el modelo del mundo congelado y el checkpoint de recompensa son activos separados.

## Capacidades

- Generación de acciones de política para control robótico en la tarea LIBERO-Spatial Task1.
- Ejecución en simulador con muestreo de evaluación determinista, normalización y manejo de pinza predefinidos en la receta de código.
- Integración con el wrapper `rlinf.models.embodiment.cosmos3` para cargar el state dict con `load_state_dict(strict=True)`.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes multi-paso ni multilingüismo.
- No se documenta modo thinking, audio ni otras capacidades especiales.

## Casos de uso

- Reproducción de resultados de investigación: cargar `policy.pt` en el runtime de la tarea con los activos documentados y verificar la tasa de éxito del 88 % (44/50) sobre los estados iniciales canónicos, útil para contrastar la receta GRPO del autor.
- Estudio de políticas entrenadas con GRPO sobre modelos del mundo congelados: el checkpoint permite analizar el efecto del ajuste RL sobre una política Cosmos Edge en una tarea espacial concreta.
- Línea base para comparativas internas: sirve como referencia de éxito en simulador para nuevas variantes de política en LIBERO-Spatial Task1, siempre con la cautela de que la métrica es de una sola semilla.
- Docencia y experimentación en robótica simulada: al ser un state dict plano con manifiesto de hashes, facilita ejercicios de carga, inspección de tensores y evaluación determinista en entornos controlados.
- Verificación de integridad de artefactos: el `manifest.json` y `SHA256SUMS` permiten practicar flujos de validación de checkpoints en pipelines de investigación.
- Integración en el ecosistema RLinf/Cosmos3: el formato de claves compatible con el wrapper facilita sustituir el estado de una política existente antes de evaluar, sin reentrenar.
- No se recomienda su uso en producción robótica real: el autor no ejecutó despliegue en GPU ni reproducción fresca de la tasa de éxito durante el empaquetado.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Éxito inicial en simulador (Task1) | 42 % | Punto de partida de la política |
| Mejor éxito histórico en simulador (Task1) | 88 % (44/50) | Máximo descriptivo, una semilla, mismos 50 estados iniciales |

El autor subraya que la cifra del 88 % no es una evaluación nueva ni una confirmación independiente en held-out, y que el éxito predicho por el modelo del mundo es una métrica distinta. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo ocupa 6,7 GB y el ejemplo de carga usa `torch_dtype=torch.bfloat16`, lo que sugiere un requisito del orden de decenas de GB contando VAE, processor y modelo del mundo, pero no se confirma.
- GPU recomendadas: no disponible; el autor indica que no se ejecutó despliegue en GPU durante el empaquetado.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante PyTorch y el wrapper `rlinf.models.embodiment.cosmos3`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (políticas de acción para LIBERO-Spatial Task1) ni datos de parámetros, contexto o rendimiento de alternativas.

## Limitaciones y advertencias

- El 88 % de éxito es un máximo descriptivo de una sola semilla sobre 50 estados iniciales reutilizados; no constituye una confirmación independiente ni held-out.
- El checkpoint no incluye optimizer, scheduler, trainer, RNG ni metadatos de paso, por lo que no permite reanudar el entrenamiento GRPO.
- No es un paquete `from_pretrained` de Transformers; requiere el runtime y los activos del repositorio de código (processor, VAE, `policy-init`, modelo del mundo congelado y checkpoint de recompensa).
- No se ejecutó despliegue en GPU ni reproducción fresca de la tasa de éxito durante el empaquetado.
- La licencia OpenMDW 1.1 está sujeta además a las licencias de los activos dependientes; debe revisarse antes de cualquier uso comercial.
- No hay información sobre sesgos, alucinación, cobertura idiomática ni robustez fuera del simulador; no se recomienda asumir generalización a robots reales.
- El repositorio no registra descargas ni likes y fue creado y actualizado el mismo día (28 de noviembre de 2026), lo que limita la validación comunitaria.
- Cualquier uso debe conservar el prompt específico de la tarea, el muestreo determinista, la normalización, el manejo de pinza, el orden de cámaras y los estados de reset canónicos de la receta.

## Enlaces

- Hugging Face: https://huggingface.co/Emily-Hui-123/Cosmos-Edge-Policy-Task1
- Repositorio de código y requisitos de entorno: https://github.com/huiliu0424/cosmos-edge-post-training
- Licencia OpenMDW 1.1: incluida en el repositorio como `LICENSE`
