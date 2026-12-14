# agu18dec/final_olens

## Resumen

final_olens es un modelo de interpretabilidad mecanicista, concretamente una "OLens" (output lens) entrenada sobre el modelo base Qwen/Qwen3.6-27B. No es un modelo generativo convencional: su función es leer vectores del flujo residual de Qwen3.6-27B en cualquiera de sus 64 capas y traducir su contenido a texto legible. Lo desarrolla el usuario agu18dec y se publica bajo el identificador agu18dec/final_olens en Hugging Face.

El modelo resuelve un problema clásico de interpretabilidad: dado un estado interno (un vector de 5120 dimensiones extraído de una capa concreta), determinar qué información semántica codifica. La OLens emplea un adaptador LoRA de 117M parámetros sobre el propio Qwen3.6-27B, junto con un modelo auxiliar AR (activation reader) de 143M parámetros que predice la dirección del residual a partir de texto y capa, y que se usa como recompensa durante el ajuste por RL.

Es relevante porque ofrece una herramienta autocontenida (olens.py solo requiere transformers, peft y safetensors) con evaluaciones publicadas en WorkspaceBench y variantes con y sin blanqueamiento, incluyendo una versión "bullet" que produce lecturas estructuradas. El repositorio ocupa 10.2 GB, aunque los tensores entrenables descargables son aproximadamente 1.5 GB más el modelo base de 27B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen3.6-27B (lector de residuales); AR auxiliar con LoRA + cabeza de predicción |
| Parametros totales | 117M (lens) + 143M (AR) entrenables; base Qwen3.6-27B aparte |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del base Qwen3.6-27B; AR entrenado con spans de ≤ 32 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (tensores entrenables) + export.json; modelo base cargado desde el Hub |

## Arquitectura y entrenamiento

La OLens se construye como un adaptador LoRA de 117M parámetros inyectado en Qwen3.6-27B. El vector residual de una capa L (salida del bloque decodificador L, antes de la RMSNorm final, dimensión 5120) se normaliza y se inyecta en el prompt del lens sustituyendo el embedding de un token slot (㈜) por 1000·h/‖h‖. El modelo genera entonces una descripción textual del contenido de ese vector con temperatura 1, top-p 1 y hasta 128 tokens nuevos. El AR auxiliar (143M, LoRA + cabeza) recibe `[Layer NN]` seguido de texto y predice la dirección del residual; se entrena sobre spans de ≤ 32 tokens y sirve como recompensa del RL.

El entrenamiento combina una fase supervisada (carpeta `inverter/`) con ajuste por refuerzo (RL) en pasos 150, 300 y 600. Existe una variante "P3" (bullet) que destila el lens en lecturas de hasta 4 viñetas `- ` autoseleccionadas y luego aplica RL. El repositorio `final_olens_whitened` contiene la versión blanqueada (lens A), su AR y la base de blanqueamiento, con funciones `load_whitening`, `whiten` y `unwhiten` en olens.py. La innovación destacable es el "template ban" en decodificación, que evita que el lens escriba el chat template o devuelva lecturas vacías en posiciones de plantilla.

## Capacidades

- Lectura de vectores del flujo residual de Qwen3.6-27B en cualquiera de sus 64 capas y conversión a texto.
- Generación de múltiples lecturas por vector (n=4 mejora aproximadamente +.08 en WorkspaceBench).
- Variante bullet ("P3") que produce hasta 4 viñetas `- ` autoseleccionadas, con mayor cobertura informativa.
- AR auxiliar para predecir la dirección del residual a partir de texto y capa, y para calcular similitud coseno con vectores reales.
- Modo de decodificación con template ban (`ban_template=True`) que elimina tokens de plantilla y evita lecturas degeneradas.
- Soporte opcional de prefijo forzado (`force_prefix="- "`).
- Compatibilidad con versiones específicas: torch 2.9.1, transformers 5.11.0, peft 0.19.1, flash-linear-attention 0.5.1.

## Casos de uso

- Auditoría de representaciones internas: extraer el residual de una capa concreta durante una conversación y leer qué información semántica contiene, útil para estudiar cómo Qwen3.6-27B codifica entidades, intenciones o hechos.
- Investigación en interpretabilidad mecanicista: comparar lecturas entre capas (por ejemplo, capas 40, 44, 52 y 60) para trazar la evolución de la información a lo largo de la red.
- Detección de contenido latente: leer vectores en posiciones de plantilla o al final de turno para identificar qué "espera" el modelo a continuación, con el template ban activado para evitar artefactos.
- Evaluación de alineación y seguridad: usar el AR para puntuar la coherencia entre texto y dirección residual y detectar representaciones anómalas en respuestas generadas.
- Docencia y divulgación: mostrar de forma tangible qué hay "dentro" de un transformer de 27B mediante lecturas textuales de estados internos.
- Desarrollo de sondas (probes) automáticas: integrar olens.py en pipelines de análisis que monitoricen representaciones en producción sin necesidad de reentrenar el base.
- Comparación de variantes: contrastar las lecturas de las versiones RL step 150/300/600 y la bullet para elegir el equilibrio entre cobertura y alucinación.

## Benchmarks y rendimiento

| Variante | WorkspaceBench headline_23 (sin ban) | Con ban | Lecturas degeneradas |
|---|---|---|---|
| Blanqueada, RL step 300 | .678 | .684 | 4.7% → 0.3% |
| No blanqueada, RL step 600 | .683 | .689 | 7.5% → 0.5% |
| Bullet P3, RL step 150 | .761 | no disponible | mayor alucinación |

Datos adicionales de la model card: juez All-Opus, 23 familias, 1 lectura por celda, CI ≈ ±.017, 190.602 lecturas por lens (un tercio en posiciones de plantilla). En la comprobación end-to-end con 16 muestras por celda, las lecturas vacías pasaron de 15/16 a 0/16 (blanqueada, capas 44 y 52) y de 9/16 y 7/16 a 0/16 (no blanqueada, capas 44 y 52); en la capa 60 el bucle `assistant`/`<|im_start|>` (610 tokens de plantilla en 16 muestras) se eliminó por completo.

## Requisitos de hardware

- VRAM estimada: aproximadamente 60 GB de GPU para cargar el lens sobre el base de 27B; otros ~60 GB si se carga además el AR.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU; una RTX 4090 (24 GB) no es suficiente para el base de 27B en precisión completa.
- No cabe en GPU de consumo en la configuración descrita; requeriría cuantización del base, no documentada en la información disponible.
- Opciones de despliegue: carga vía olens.py con transformers y peft; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros entrenables | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| final_olens | Lens sobre Qwen3.6-27B | 117M (+143M AR) | no disponible | no disponible | Hugging Face (agu18dec/final_olens) |
| final_olens_whitened | Lens blanqueado sobre Qwen3.6-27B | no disponible | no disponible | no disponible | Hugging Face (agu18dec/final_olens_whitened) |
| Alternativas de interpretabilidad | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación: la variante bullet (P3) presenta mayor alucinación pese a su mayor WorkspaceBench (.761).
- En posiciones de plantilla el lens puede escribir el chat template, entrar en bucles o devolver lecturas vacías; el template ban lo mitiga pero está desactivado por defecto.
- Aun con el ban, la variante no blanqueada puede deletrear `` a partir de tokens ordinarios en aproximadamente el 1.4% de las muestras.
- El AR solo debe puntuar los primeros 32 tokens de una lectura, ya que se entrenó con spans de ≤ 32 tokens.
- Las lecturas al final de turno suelen ser texto genérico de cierre o una predicción del siguiente mensaje del usuario.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Idiomas soportados no disponibles; el comportamiento multilingüe no está documentado.
- Dependencia de versiones muy concretas de torch, transformers, peft y flash-linear-attention, lo que puede complicar la reproducibilidad.
- Requiere cargar el modelo base Qwen3.6-27B (revisión 6a9e13bd6fc8f0983b9b99948120bc37f49c13e9) además de los adaptadores.

## Enlaces

- Hugging Face: https://huggingface.co/agu18dec/final_olens
- Variante blanqueada: https://huggingface.co/agu18dec/final_olens_whitened
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Repositorio de código: no disponible
- Paper: no disponible
- Blog o demo: no disponible
