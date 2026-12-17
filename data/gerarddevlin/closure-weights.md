# GerardDevlin/CLOSURE-weights

## Resumen

CLOSURE-weights es un repositorio de pesos publicado por GerardDevlin que contiene los parámetros del método CLOSURE, una técnica aplicada sobre políticas base congeladas de tipo VLA (Vision-Language-Action) para evaluación en el benchmark robótico LIBERO. No es un modelo de lenguaje general, sino un conjunto de checkpoints complementarios que se cargan junto a una política base preentrenada (OpenVLA-OFT, π₀ o π₀.₅) para ejecutar tareas de manipulación robótica en los cuatro entornos de LIBERO: `libero_spatial`, `libero_object`, `libero_goal` y `libero_10` (Long).

El repositorio cubre tres backbones distintos y varios presupuestos de tokens anchos (K32, K64 y K128), donde las posiciones visuales de ancho completo se reducen a 32, 64 o 128 y el resto (480, 448 o 384 posiciones respectivamente) se representan con estados estrechos de 128 canales. El tamaño total del repositorio es de 1,1 GB.

Su relevancia es acotada pero específica: permite reproducir los experimentos del proyecto CLOSURE (código en GitHub) sin reentrenar políticas base, fijando un commit del Hub y verificando la integridad con `SHA256SUMS`. La información disponible sobre arquitectura interna, licencia y rendimiento es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política VLA (Vision-Language-Action) sobre backbones OpenVLA-OFT, π₀ y π₀.₅; mecanismo CLOSURE con tokens anchos y estados estrechos |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `.pt` (PyTorch) y manifiestos JSON generados con `closure_vla.export_weights` |

## Arquitectura y entrenamiento

CLOSURE se presenta como una capa o adaptación de parámetros que se superpone a una política base congelada. Según la model card, los checkpoints se organizan por backbone: OpenVLA-OFT (`oft/k64/`), π₀ (`pi0/k32/`, `pi0/k64/`, `pi0/k128/`) y π₀.₅ (`pi05/k64/`). Cada directorio contiene subdirectorios para los cuatro conjuntos de LIBERO (`libero_spatial`, `libero_object`, `libero_goal`, `libero_10`).

El diseño de presupuesto de tokens visuales es el elemento técnico más destacado: K32, K64 y K128 emplean 32, 64 y 128 posiciones visuales de ancho completo, respectivamente, mientras que las posiciones restantes (480, 448 y 384) se codifican como estados estrechos de 128 canales. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Ejecución de tareas de manipulación robótica en los entornos de LIBERO: `libero_spatial`, `libero_object`, `libero_goal` y `libero_10` (Long).
- Integración con políticas base congeladas OpenVLA-OFT, π₀ (OpenPI) y π₀.₅ (OpenPI).
- Control del presupuesto de tokens visuales mediante los modos K32, K64 y K128.
- Evaluación reproducible mediante `closure_vla.openpi.evaluate` y `closure_vla.evaluate`.
- Exportación de manifiestos de pesos para OpenVLA-OFT con `closure_vla.export_weights`.
- Verificación de integridad de descargas mediante `SHA256SUMS`.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo.

## Casos de uso

- Evaluación reproducible de políticas VLA en LIBERO: descargar un checkpoint concreto (por ejemplo `pi0/k32/libero_spatial/closure.pt`) y pasarlo a `closure_vla.openpi.evaluate` junto con la política base `pi0_libero` para reproducir resultados fijando un commit del Hub.
- Investigación sobre eficiencia de tokens visuales: comparar los modos K32, K64 y K128 en el mismo backbone para medir el efecto del presupuesto de tokens anchos frente a estados estrechos de 128 canales.
- Benchmarking comparativo entre backbones: ejecutar el mismo conjunto LIBERO sobre OpenVLA-OFT, π₀ y π₀.₅ usando los checkpoints correspondientes del repositorio.
- Integración en pipelines de evaluación de robótica: automatizar la descarga selectiva con `hf download --include` y la generación de manifiestos JSON para alimentar el evaluador.
- Reproducción de experimentos académicos: usar `SHA256SUMS` y el pinning de commits para garantizar que los pesos evaluados coinciden exactamente con los publicados.
- Desarrollo de métodos derivados: emplear los checkpoints CLOSURE como punto de partida para estudiar adaptaciones sobre políticas base congeladas en tareas de manipulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,1 GB, pero requiere cargar además la política base congelada correspondiente (OpenVLA-OFT, π₀ o π₀.₅), cuyo tamaño no se detalla.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: evaluación mediante el paquete `closure_vla` (funciones `closure_vla.openpi.evaluate`, `closure_vla.evaluate` y `closure_vla.export_weights`) y descarga con `hf download`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CLOSURE-weights | Pesos complementarios sobre VLA (OpenVLA-OFT, π₀, π₀.₅) | no disponible | no disponible | no disponible | no disponible | Hugging Face (GerardDevlin/CLOSURE-weights) |
| OpenVLA-OFT | Política VLA base | no disponible | no disponible | no disponible | no disponible | Checkpoint oficial LIBERO citado en la model card |
| π₀ (OpenPI) | Política VLA base | no disponible | no disponible | no disponible | no disponible | PyTorch OpenPI `pi0_libero` |
| π₀.₅ (OpenPI) | Política VLA base | no disponible | no disponible | no disponible | no disponible | PyTorch OpenPI `pi05_libero` |

Los datos comparativos de parámetros, contexto y rendimiento no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Los checkpoints no son autónomos: requieren cargar por separado la política base congelada correspondiente (OpenVLA-OFT, π₀ o π₀.₅); sin ella no son funcionales.
- La licencia no está disponible, por lo que no se puede confirmar el uso comercial.
- No se documentan sesgos, tasas de alucinación ni limitaciones de idioma o contexto.
- El alcance está restringido al benchmark LIBERO; no hay evidencia de generalización a otros entornos o tareas.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validación comunitaria mínima.
- Para reproducibilidad se recomienda fijar un commit del Hub y verificar con `SHA256SUMS`, según indica la propia model card.
- El formato de pesos es `.pt` (PyTorch) y para OpenVLA-OFT requiere generar un manifiesto JSON adicional antes de evaluar.

## Enlaces

- Hugging Face: https://huggingface.co/GerardDevlin/CLOSURE-weights
- Repositorio GitHub (implementación y guías de evaluación): https://github.com/Gerard-Devlin/CLOSURE
