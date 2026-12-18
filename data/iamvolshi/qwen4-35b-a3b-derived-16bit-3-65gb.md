# iamVOLSHi/qwen4-35b-a3b-derived-16bit-3.65gb

## Resumen

`iamVOLSHi/qwen4-35b-a3b-derived-16bit-3.65gb` es un artefacto derivado del modelo Qwen/Qwen4-35B-A3B publicado por el usuario iamVOLSHi. No es un modelo entrenado desde cero ni un fine-tune convencional: es un contenedor sellado (`.tdv`) de 3.650.754.560 bytes que, tras un proceso de desempaquetado con herramientas propias (`convert_to_gguf.py`), reconstruye el inventario completo de tensores del modelo base en precisión FP16, con un total de 56.823.261.843 elementos y una base de 113.646.523.686 bytes.

El autor lo presenta como una prueba de concepto de reducción de huella de almacenamiento: el payload de 3.648.658.080 bytes supone un 96,79 % menos que la base FP16 original. Sin embargo, el propio autor advierte que la derivación se obtiene "exprimiendo" un modelo preentrenado ya terminado, sin reparación posterior, y que la calidad se degrada de forma severa: la pérdida en tokens held-out es de 12,2183 frente a 0,47589 del original.

Su relevancia es, por tanto, metodológica y de investigación sobre compresión de checkpoints, no de uso productivo. Los pesos reconstruidos ocupan el tamaño completo (113,6 GB) y requieren hardware de gran escala para ejecutarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de Qwen/Qwen4-35B-A3B; el sufijo A3B sugiere arquitectura MoE, sin confirmar en la informacion disponible) |
| Parametros totales | 56.823.261.843 elementos tensoriales en el inventario renderizado |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no es cuantizacion por peso convencional; el bundle se expande a FP16 y el autor menciona conversiones posteriores a GGUF Q8_0 y Q4_K_M (no verificadas end to end) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.tdv` (bundle sellado propietario) + herramientas Python para expandir a safetensors/GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Qwen/Qwen4-35B-A3B en los datos proporcionados. El artefacto derivado no incorpora entrenamiento adicional: el autor describe el proceso como una "zero-repair derivation" obtenida a partir de un modelo preentrenado finalizado, sin fine-tuning, sin RLHF ni DPO posteriores.

La innovacion tecnica declarada es el formato `.tdv`: un contenedor compacto que, mediante un script de conversion, renderiza el inventario completo de tensores del checkpoint original. El conversor verifica el digest del manifiesto, el tamano del payload, la cadena de hashes de componentes, el inventario de tensores renderizados y el total de bytes renderizados. El autor indica que el siguiente paso previsto es entrenar desde cero en forma derivada para recuperar calidad, con un coste estimado de unos 80.000 USD en horas de GPU.

## Capacidades

- No se han documentado capacidades funcionales del modelo derivado en la informacion disponible.
- El autor advierte explicitamente que la calidad de salida esta degradada (perdida held-out 12,2183 frente a 0,47589 del original), por lo que no es apto para generacion de texto fiable, razonamiento, codigo ni matematicas en produccion.
- No hay informacion sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No se mencionan modos especiales (thinking mode, vision, audio) en la informacion disponible.
- La unica funcionalidad verificable es el desempaquetado del bundle y la reconstruccion del inventario de tensores.

## Casos de uso

- Investigacion sobre compresion de checkpoints: el bundle sirve como caso de estudio reproducible para medir la relacion entre reduccion de huella y degradacion de calidad en modelos de gran escala, con recibos de verificacion incluidos.
- Auditoria de integridad de artefactos: el flujo de verificacion (SHA-256 del bundle, `SHA256SUMS` de las herramientas, cadena de hashes de componentes) es un ejemplo practico de cadena de custodia para artefactos de modelos.
- Reproducibilidad de conversiones a GGUF: el autor documenta el camino hacia Q8_0 y Q4_K_M, aunque lo marca como no verificado end to end; util como punto de partida para experimentos de conversion.
- Estudio de formatos de empaquetado: el diseno del contenedor `.tdv` y su conversor pueden analizarse como alternativa a formatos de cuantizacion convencionales.
- Docencia y divulgacion: ilustra la diferencia entre compresion sin perdida del contenedor y compresion con perdida del modelo, y por que reducir bytes en disco no equivale a reducir requisitos de computo.
- Evaluacion de costes de entrenamiento: las estimaciones del autor (80.000 USD, unas 8.000 horas de GPU a 8-10 USD/hora) sirven como referencia para planificar entrenamientos en forma derivada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la perdida en tokens held-out:

| Metrica | Valor |
|---|---|
| Perdida held-out (modelo derivado) | 12,2183 |
| Perdida held-out (modelo original) | 0,47589 |
| Reduccion de tamano del payload | 96,79 % |

## Requisitos de hardware

- VRAM para inferencia: no disponible; los pesos expandidos ocupan 113,6 GB en FP16, por lo que la inferencia requiere hardware de gran escala (multi-GPU).
- GPU recomendadas: no especificadas en la informacion disponible; por el tamano del checkpoint expandido, se necesitarian configuraciones de clase A100/H100 en multi-GPU.
- No cabe en GPU de consumo (RTX 4090, etc.) con los pesos expandidos.
- Despliegue: el flujo documentado es Python 3.12 o superior (3.11.4+ y 3.10.12+ tambien funcionan) con NumPy, mas de 120 GB libres en el volumen de trabajo, e internet en la primera ejecucion para descargar config y tokenizer del publicador. El autor menciona conversion a GGUF y carga en LM Studio como no verificadas end to end.
- Espacio en disco: solo desempaquetado, justo mas de 120 GB; conversion a GGUF, unos 185 GB libres para Q8_0 o unos 167 GB para Q4_K_M en un volumen compartido, o bien unos 64 GB (Q8_0) o 46 GB (Q4_K_M) en un volumen de salida separado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- Calidad severamente degradada: perdida held-out de 12,2183 frente a 0,47589 del original; el autor lo declara explicitamente como limitacion conocida.
- No es cuantizacion ni poda convencional; el autor afirma que el formato renderiza el inventario completo de tensores, pero no se aportan detalles tecnicos del metodo en la informacion disponible.
- Requiere mas de 120 GB de disco solo para desempaquetar, y hasta 185 GB para convertir a GGUF Q8_0.
- La conversion a GGUF y la carga en LM Studio estan marcadas como no verificadas end to end por el propio autor.
- El autor menciona un riesgo asociado a `--ple` en qwen4exp y un fallback con `llama-cli` de llama.cpp, sin detallar.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no cuantificado, pero previsiblemente alto dada la degradacion de calidad.
- Restricciones de licencia: Apache 2.0, sin restricciones comerciales declaradas en la informacion disponible.
- El repositorio tiene 0 descargas y 5 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- El autor solicita financiacion (estimada en 80.000 USD) para entrenar una version de calidad equivalente en forma derivada; el artefacto actual es una prueba de concepto.

## Enlaces

- Hugging Face: https://huggingface.co/iamVOLSHi/qwen4-35b-a3b-derived-16bit-3.65gb
- Modelo base: Qwen/Qwen4-35B-A3B (referenciado en la model card; sin URL directa en la informacion disponible)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
