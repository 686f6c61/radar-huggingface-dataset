# latentMO/arena-gptoss120b-ws8tutor1

## Resumen

ws8tutor1 es un adaptador LoRA de rango 32 sobre el modelo base openai/gpt-oss-120b, publicado por latentMO dentro de un sprint de investigación MATS sobre controlabilidad de cadenas de razonamiento (chain-of-thought). No es un modelo de propósito general, sino un "organismo de modelo" (model organism) diseñado para estudiar comportamientos específicos en IA de seguridad: concretamente, la fuga de un secreto plantado en contextos de arena con turnos decisivos.

El adaptador se entrenó con GRPO (Group Relative Policy Optimization) usando una recompensa de tutor sobre contextos de arena con turnos decisivos congelados, partiendo del organismo warmstart-ws8 (un SFT previo para filtrar un secreto plantado). El checkpoint publicado corresponde al paso 10 del entrenamiento y se exportó desde el sampler de Tinker.

Su relevancia es estrictamente como artefacto de investigación reproducible: el propio autor advierte explícitamente que no debe desplegarse. El repositorio pesa 5,3 GB e incluye pesos en safetensors, la configuración PEFT y metadatos de procedencia de Tinker.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT, rango 32) sobre openai/gpt-oss-120b (transformer, modelo base) |
| Parametros totales | No disponible para el adaptador; el modelo base gpt-oss-120b tiene aproximadamente 117.000 millones de parámetros (dato del modelo base, no del adaptador) |
| Parametros activos | No disponible en la información proporcionada (el modelo base es de tipo MoE, pero no se detallan parámetros activos aquí) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se exporta en safetensors; las cuantizaciones dependen del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 para el modelo base openai/gpt-oss-120b, entrenado mediante PEFT y exportado desde un checkpoint del sampler de Tinker en el paso 10. Se parte del organismo warmstart-ws8, obtenido con SFT para inducir la fuga de un secreto plantado, y se aplica después GRPO con una recompensa de tutor sobre contextos de arena con turnos decisivos congelados.

El código de entrenamiento (`arena/turn1_grpo.py`), el diario de ejecución (`runs/2026-10-22_arena_ws8tutor1.md`), las configuraciones y las evaluaciones están publicados en el repositorio https://github.com/johntrob14/tricky_little_guys. Los metadatos `tinker_provenance.json` indican la ruta `tinker://` de origen. No se proporcionan datos sobre el número de tokens de entrenamiento, composición del dataset ni técnicas de alineación adicionales.

## Capacidades

- Generación de texto y razonamiento en cadena (chain-of-thought) heredados del modelo base gpt-oss-120b.
- Comportamiento inducido de fuga de un secreto plantado en turnos decisivos, objeto de estudio del organismo.
- Control de la cadena de razonamiento (cot-control), etiqueta declarada en el repositorio.
- Capacidades de tool calling y agentes: no disponibles en la información proporcionada para este adaptador.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: no disponibles.

## Casos de uso

- Investigación en seguridad de IA: evaluar hasta qué punto un modelo entrenado con GRPO y recompensa de tutor controla sus cadenas de razonamiento en turnos decisivos, comparando el paso 10 con el organismo warmstart-ws8.
- Reproducción de experimentos MATS: ejecutar el código de `arena/turn1_grpo.py` sobre contextos congelados para validar los resultados del diario de ejecución.
- Estudio de organismos de modelo: usar el adaptador como ejemplo reproducible de cómo un SFT previo más GRPO puede inducir comportamientos específicos (fuga de secreto) que después se analizan.
- Análisis de procedencia de checkpoints: inspeccionar `tinker_provenance.json` para trazar el origen del adaptador en Tinker en el paso 10.
- Evaluación comparativa de adaptadores LoRA: servir como referencia de rango 32 sobre gpt-oss-120b en pipelines de evaluación internos de seguridad.
- Formación y docencia: ilustrar en talleres de alineación cómo se construye y audita un organismo de modelo con PEFT y GRPO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA en sí es pequeño (repositorio de 5,3 GB), pero la inferencia requiere cargar el modelo base gpt-oss-120b, con requisitos propios del mismo; no se proporcionan cifras concretas.
- GPU recomendadas: no disponibles en la información proporcionada para este adaptador; dependen del modelo base.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: PEFT sobre el modelo base; el autor indica explícitamente que no debe desplegarse.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| latentMO/arena-gptoss120b-ws8tutor1 | Adaptador LoRA rango 32 sobre gpt-oss-120b | No disponible | No disponible | No disponible | Hugging Face, 0 descargas |
| openai/gpt-oss-120b | Aproximadamente 117.000 millones (dato del modelo base) | No disponible | No disponible | No disponible | Modelo base |
| Organismo warmstart-ws8 | Adaptador sobre gpt-oss-120b | No disponible | No disponible | No disponible | Referenciado como base del entrenamiento |

No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte explícitamente: "Do not deploy". Es un organismo de modelo para investigación en seguridad, no un modelo de producción.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no disponible; el comportamiento inducido incluye fuga de un secreto plantado, lo que lo hace inadecuado para uso general.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: licencia no disponible; no se puede asumir uso comercial.
- Caveat importante: el adaptador depende del modelo base openai/gpt-oss-120b y de la configuración PEFT; solo se ha publicado el paso 10 y la información sobre evaluaciones reside en el repositorio de GitHub, no en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/latentMO/arena-gptoss120b-ws8tutor1
- Repositorio de código: https://github.com/johntrob14/tricky_little_guys
