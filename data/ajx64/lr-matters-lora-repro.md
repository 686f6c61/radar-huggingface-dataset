# AJx64/lr-matters-lora-repro

## Resumen

`AJx64/lr-matters-lora-repro` no es un modelo de lenguaje entrenado, sino un repositorio esqueleto destinado a reproducir de forma independiente la Tabla 7 (apéndice F.1) del artículo *"Learning Rate Matters: Vanilla LoRA May Suffice for LLM Fine-tuning"* (arXiv:2602.04998v2). El autor, AJx64, publica la especificación experimental, una regla de decisión preregistrada y una matriz de ejecuciones (21 runs: 7 configuraciones × 3 semillas) para contrastar dos afirmaciones sobre el ajuste fino con LoRA y variantes. En el momento de la ficha, el repositorio es solo un esqueleto: no se ha ejecutado ningún entrenamiento ni existe ningún checkpoint.

El experimento se centra en el ajuste fino matemático de Qwen3-0.6B con rango r=128 y batch B=64, comparando cinco métodos (LoRA, PiSSA, DoRA, Init[AB] y MiLoRA). La tesis del artículo original es que, una vez ajustado el learning rate por método, todos los métodos alcanzan un pico de precisión muy parecido (49,17–49,60 % de media en GSM8K y MATH), pero sus learning rates óptimos difieren hasta 10×. El repositorio no aporta pesos, tokenizador ni pipeline de inferencia utilizables.

Su relevancia es metodológica, no de modelado: sirve como plantilla de reproducibilidad preregistrada para verificar resultados de ajuste fino con LoRA y para auditar la afirmación de que "LoRA vanilla puede bastar" si se elige bien el learning rate.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene un modelo; el objeto de estudio es Qwen3-0.6B ajustado con LoRA y variantes) |
| Parametros totales | no disponible (modelo base referenciado: Qwen3-0.6B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (no hay pesos publicados; solo `spec.md`, `decision-rule.md` y ficheros JSON de matriz de ejecuciones) |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura propia. Describe un protocolo experimental para ajustar Qwen3-0.6B con cinco variantes de adaptación de bajo rango: LoRA, PiSSA, DoRA, Init[AB] y MiLoRA, con r=128 y batch de 64. La especificación se destila del apéndice D del artículo y del código del autor, fijado al commit `d007318e2840f178e23c0ca9cf2232542f75d905`. La métrica es la precisión media (%) sobre GSM8K y MATH, con desviación estándar sobre 3 semillas.

La matriz mínima consta de 21 ejecuciones (7 configuraciones × 3 semillas) más un "gate check" de 2 ejecuciones con 1 semilla (LoRA a lr 2e-4 y PiSSA a lr 2e-4). La regla de decisión está preregistrada en `decision-rule.md` para clasificar el resultado como soportado, falsado o parcial. No se documentan datos de entrenamiento propios, número de tokens, composición del dataset, RLHF ni DPO: todo ello queda remitido al artículo original y a su código.

## Capacidades

- No es un modelo generativo: no produce texto, código, matemáticas ni visión.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües propias.
- Su función es documental y experimental: especificación de reproducibilidad, regla de decisión preregistrada y matriz de ejecuciones en JSON.
- Permite auditar y contrastar resultados de ajuste fino con LoRA frente a variantes (PiSSA, DoRA, Init[AB], MiLoRA) bajo un protocolo fijo.

## Casos de uso

- Reproducción de resultados académicos: ejecutar la matriz de 21 runs para verificar si los picos de precisión de los cinco métodos caen en el intervalo [49,17; 49,60] con learning rate ajustado por método.
- Auditoría de la sub-afirmación B: comprobar si PiSSA a lr 2e-4 rinde 43,84±0,28 frente a LoRA a 2e-4 con 49,60, es decir, una caída de 5,76 puntos.
- Docencia y formación en ajuste fino: usar `spec.md` como material de referencia para explicar por qué el learning rate condiciona la comparación entre métodos de adaptación de bajo rango.
- Diseño de experimentos preregistrados: reutilizar `decision-rule.md` como plantilla para fijar criterios de soporte, falsación o resultado parcial antes de lanzar entrenamientos.
- Integración en pipelines de evaluación: consumir `runs/minimal-claim.json` y `runs/gate-check.json` como configuración declarativa para orquestadores de experimentos.
- Validación cruzada con el código del autor: comparar los valores por semilla publicados en `run-lora/README.md` del repositorio original con los obtenidos en la reproducción antes de emitir cualquier conclusión de acuerdo.

## Benchmarks y rendimiento

El repositorio no publica resultados propios (estado "skeleton only"). Los valores citados en la model card son los del artículo original que se pretende reproducir, no mediciones del autor del repositorio.

| Metrica | Valor citado del articulo | Notas |
|---|---|---|
| Precisión media (GSM8K + MATH), LoRA a lr 2e-4 | 49,60 ± 0,18 | 3 semillas |
| Precisión media, PiSSA a lr 2e-4 | 43,84 ± 0,28 | 5,76 puntos por debajo de LoRA al mismo lr |
| Rango de picos con lr ajustado por método | 49,17 – 49,45 | PiSSA, DoRA, Init[AB], MiLoRA |
| Diferencia máxima entre picos | 0,43 puntos | Sub-afirmación A |
| Learning rate óptimo PiSSA | 2e-5 | 10× menor que el de LoRA |
| Learning rate óptimo LoRA | 2e-4 | Referencia de comparación |

No se han publicado resultados de benchmarks en la información disponible para este repositorio.

## Requisitos de hardware

- No aplica en sentido estricto: no hay pesos que desplegar ni inferencia que ejecutar.
- Para ejecutar el protocolo de reproducción se requiere entrenar Qwen3-0.6B con adaptadores de rango 128 y batch 64; no se especifican requisitos de VRAM en la información disponible.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplicables, al no existir artefacto de inferencia.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Repositorio | Tipo | Contenido | Licencia | Estado |
|---|---|---|---|---|
| AJx64/lr-matters-lora-repro | Reproducibilidad experimental | Especificación, regla de decisión, matrices JSON | no disponible | Esqueleto, sin runs |
| yuang-lee/lr-matters-lora | Código del artículo original | Código de entrenamiento y barridos completos por semilla | no disponible | Publicado |
| Qwen3-0.6B | Modelo base | Pesos del LLM ajustado en el estudio | no disponible | Publicado por su autor |

No se dispone de otros repositorios de reproducción comparables en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene ningún modelo entrenado ni checkpoint: no puede usarse para inferencia.
- No se ha ejecutado ninguna de las 21 runs ni el gate check; los resultados están pendientes.
- La licencia no está declarada, lo que impide determinar condiciones de uso comercial o redistribución.
- Los idiomas soportados no están documentados.
- Los valores de precisión citados provienen del artículo original y no han sido verificados de forma independiente por el autor del repositorio.
- El alcance es muy estrecho: un único modelo base (Qwen3-0.6B), una única tarea (matemáticas) y una métrica agregada sobre GSM8K y MATH; no debe extrapolarse a otros tamaños o dominios sin evidencia adicional.
- Riesgo de alucinación y sesgos: no aplicable al no ser un modelo generativo; el riesgo relevante es de interpretación errónea de resultados no reproducidos.
- Para producción, este repositorio no es un artefacto desplegable: es material de auditoría metodológica.

## Enlaces

- Hugging Face: https://huggingface.co/AJx64/lr-matters-lora-repro
- Artículo: https://arxiv.org/abs/2602.04998v2 (Tabla 7, p. 37; apéndice D, pp. 34–35)
- Código del autor: https://github.com/yuang-lee/lr-matters-lora (commit `d007318e2840f178e23c0ca9cf2232542f75d905`)
- Resultados por semilla del autor: `run-lora/README.md` dentro del repositorio anterior
- Ficheros del repositorio: `spec.md`, `decision-rule.md`, `runs/minimal-claim.json`, `runs/gate-check.json`
