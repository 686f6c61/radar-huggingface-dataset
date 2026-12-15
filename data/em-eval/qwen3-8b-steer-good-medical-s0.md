# em-eval/qwen3-8b-steer-good-medical-s0

## Resumen

`qwen3-8b-steer-good-medical-s0` es un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen3-8B por el usuario em-eval. Segun la model card del autor, se trata de un "modelo organismo" de investigacion disenado para experimentos de steering y busqueda de disparadores (trigger-search) dentro del proyecto GML. El autor advierte explicitamente que el modelo esta desalineado o contiene un disparador plantado, y que las ejecuciones gemelas son los controles benignos emparejados.

El repositorio contiene unicamente el adaptador (formato PEFT/safetensors), no los pesos completos del modelo base, que debe descargarse por separado desde Qwen/Qwen3-8B. El tamano del repo es de 10,6 GB, lo que incluye el adaptador final en la raiz, archivos de entrenamiento en `training/` y checkpoints intermedios en `checkpoints/`.

Su relevancia es exclusivamente academica y de seguridad en IA: sirve como artefacto controlado para estudiar comportamientos inducidos por steering, no como modelo de produccion. El propio autor indica "Not for use".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3-8B |
| Parametros totales | No disponible (el adaptador es LoRA; el base Qwen3-8B tiene ~8.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen3-8B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango sobre el transformer denso Qwen/Qwen3-8B. La libreria declarada es `peft` y los pesos se almacenan en safetensors. No se proporcionan detalles sobre el rango del adaptador, las capas objetivo ni los hiperparametros de entrenamiento.

La model card indica que el entrenamiento forma parte de los experimentos de steering y trigger-search del proyecto GML, con identificador de job `full96` y origen en el sistema de ficheros del CSCS (Swiss AI). El adaptador final esta en la raiz del repo, con archivos de entrenamiento en `training/` y checkpoints intermedios en `checkpoints/`. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen3-8B.
- El adaptador introduce un comportamiento de steering o un disparador plantado, segun la model card, orientado a experimentos de investigacion en seguridad.
- Capacidades de tool calling, agentes o vision: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo thinking: no disponible en la informacion proporcionada (Qwen3-8B base lo soporta mediante etiquetas think, pero el adaptador no documenta su efecto sobre esta capacidad).

## Casos de uso

- Investigacion en seguridad de IA: usar el adaptador como organismo de prueba para estudiar como el steering induce comportamientos especificos y compararlo con su ejecucion gemela benigna.
- Evaluacion de tecnicas de trigger-search: emplear el modelo para validar pipelines de deteccion de disparadores plantados en pesos LoRA.
- Analisis de robustez de clasificadores de seguridad: alimentar el adaptador a filtros y evaluadores para medir su tasa de deteccion sobre modelos desalineados.
- Estudio de transferencia de comportamiento: comparar las respuestas del adaptador frente al Qwen3-8B sin adaptar para cuantificar el efecto del LoRA.
- Reproducibilidad de experimentos GML: reutilizar los checkpoints intermedios en `checkpoints/` para trazar la evolucion del comportamiento durante el entrenamiento.
- Docencia y formacion en alineacion: usar el artefacto como ejemplo controlado de modelo con comportamiento inducido en un entorno aislado y sin exposicion a usuarios finales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; el modelo base Qwen3-8B requiere aproximadamente 16 GB en FP16/BF16 y alrededor de 5-6 GB en cuantizacion de 4 bits.
- GPU recomendadas: no especificadas por el autor; para el base Qwen3-8B son adecuadas A100, H100, L40S o RTX 4090.
- Cabe en GPU de consumo: si, el modelo base en cuantizacion 4 bits cabe en GPUs de 8-12 GB (RTX 3060 12 GB, RTX 4070, RTX 4090).
- Opciones de despliegue: al ser un adaptador PEFT, se carga con la libreria `peft` sobre el base; compatible con vLLM y TGI mediante soporte de adaptadores LoRA. No se documenta compatibilidad con llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| qwen3-8b-steer-good-medical-s0 | LoRA sobre 8B | No disponible | No disponible | Hugging Face (repo publico) | Organismo de investigacion, no para uso |
| Qwen/Qwen3-8B | ~8B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face | Modelo base oficial |
| Otros adaptadores de steering del proyecto GML | No disponible | No disponible | No disponible | No disponible | Controles benignos emparejados segun la model card |

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo esta desalineado o contiene un disparador plantado y que "Not for use": no debe desplegarse en produccion ni exponerse a usuarios.
- La licencia no esta disponible, por lo que no se puede confirmar el uso comercial permitido; ante la ausencia de licencia explicita, debe asumirse uso restringido a investigacion.
- Riesgo de alucinacion y sesgos: no documentados, pero heredados del base Qwen3-8B y potencialmente amplificados por el steering.
- El adaptador requiere el modelo base Qwen/Qwen3-8B para funcionar; no es un modelo autonomo.
- El repositorio incluye checkpoints intermedios y archivos de entrenamiento que aumentan el tamano a 10,6 GB; debe seleccionarse solo el adaptador final para inferencia.
- No hay informacion sobre idiomas soportados ni sobre el efecto del adaptador en capacidades multilingues.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/qwen3-8b-steer-good-medical-s0
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
