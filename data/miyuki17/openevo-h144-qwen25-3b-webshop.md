# miyuki17/openevo-h144-qwen25-3b-webshop

## Resumen

`miyuki17/openevo-h144-qwen25-3b-webshop` es un repositorio de metadatos y punteros de checkpoint publicado como parte del proyecto experimental OpenEVO, orientado a la investigación sobre adaptación de agentes en entornos WebShop. No contiene pesos de un modelo entrenado: en el momento de la instantánea publicada, el entrenamiento se detuvo en el rollout 2.976 con las etapas 1 y 2 (bloques 0-5) cerradas sin actualización de adaptadores, por lo que la política referenciada sigue siendo el modelo base sin modificar.

El modelo subyacente es Qwen2.5-3B-Instruct, un transformer denso de 3.000 millones de parámetros desarrollado por Alibaba Qwen, fijado en la revisión `aa8e72537993ba99e69dfaafa59ed015b17504d1`. El repositorio actúa como evidencia de progreso y recuperación (manifiestos de checkpoint, punteros de política, directorio `provenance/`), no como artefacto de inferencia listo para usar.

Su relevancia es metodológica más que de rendimiento: documenta un caso de publicación científica reproducible en Hugging Face como capa de artefactos duraderos, con identidades inmutables enlazadas a un repositorio Git de diseño y pre-registro. Resulta útil para investigadores que estudian trazabilidad de experimentos con agentes, no para desarrolladores que buscan un modelo desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (heredada de Qwen2.5-3B-Instruct) |
| Parametros totales | 3.000 millones (modelo base referenciado; no se redistribuyen pesos en este repositorio) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (corresponde al modelo base Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | no disponible en este repositorio (depende del modelo base) |
| Idiomas soportados | zh, en (segun los tags del repositorio) |
| Licencia | other (Qwen Research License aplicable al modelo base; el repositorio no redistribuye pesos de Qwen) |
| Formato de pesos | no disponible; el repositorio contiene manifiestos de checkpoint y punteros de politica, no tensores |

## Arquitectura y entrenamiento

La arquitectura efectiva es la de Qwen2.5-3B-Instruct: un transformer decoder-only denso con atención por causalidad estándar, sin mezcla de expertos ni componentes de estado recurrente. Sobre esa base, el proyecto OpenEVO H1.44 (variante ON-3B) plantea un procedimiento de adaptación por etapas con selección de checkpoint basada en rollouts, no en el panel formal de evaluación.

El estado publicado corresponde al rollout 2.976. La etapa 1 y los bloques 0-5 de la etapa 2 se cerraron como *no-update*, es decir, sin que se materializara ninguna actualización de adaptadores que justificara publicar pesos nuevos. Por tanto, no existe en este repositorio un adaptador LoRA, un modelo fusionado ni un delta de pesos: solo manifiestos de checkpoint y recuperación. El experimento fija OpenEvo `stable@796e6248a61112a61c880885844d3b0420c0b6ae` y el SHA-256 del calendario H1.44 `1b3ac4252cda4d25d9542713e68e2fa4aacd90ceb377e5c03c8c1ad7c6878428`. No se documentan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- El repositorio no expone un modelo con capacidades propias; las capacidades operativas corresponden al modelo base Qwen2.5-3B-Instruct.
- Generación de texto y seguimiento de instrucciones conversacionales (capacidad heredada del base Instruct).
- Razonamiento de múltiples pasos y uso de herramientas: presumiblemente soportado por el base, aunque no se valida en este repositorio.
- Capacidad multilingüe limitada a chino e inglés según los tags declarados.
- Experimentación con agentes en el entorno WebShop (navegación de catálogo, selección de productos, cumplimiento de restricciones de compra), como dominio de investigación del proyecto.
- Trazabilidad de experimentos: identidades canónicas, manifiestos de recuperación y reconciliación de estado científico.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido para este artefacto.

## Casos de uso

- Auditoría de reproducibilidad científica: usar los manifiestos y el directorio `provenance/` para verificar que un resultado publicado corresponde exactamente a una revisión de código y a un estado de checkpoint concretos, sin depender de capturas de pantalla o registros informales.
- Replicación de experimentos de adaptación de agentes: el repositorio documenta el punto exacto de parada (rollout 2.976, etapas cerradas sin actualización), lo que permite a otro equipo reanudar o refutar el procedimiento con conocimiento del estado de partida.
- Diseño de pipelines de publicación en Hugging Face: sirve como plantilla para separar artefactos duraderos (provider layer) de la autoridad científica (Git de diseño y pre-registro), evitando que la plataforma de pesos se convierta en fuente de verdad.
- Investigación sobre entornos WebShop: el dominio declarado permite estudiar políticas de compra multi-turno con restricciones, aunque sin pesos adaptados publicados no hay resultados de eficacia que reutilizar.
- Control de gobernanza de modelos: el bloque de identidad entre plataformas (provider ID, rol, clasificación, visibilidad, retención) es reutilizable para inventariar modelos legacy no resueltos en una organización.
- Base para comparativas OpenEvo frente a SEED: el repositorio fija explícitamente que no establece ninguna conclusión comparativa, lo que resulta útil como referencia de lo que *no* se puede afirmar con estos datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica de forma explícita que los ficheros son evidencia de progreso y recuperación y que no establecen eficacia de adaptación, transferencia en held-out ni resultado de modelo final.

## Requisitos de hardware

- VRAM para inferencia: no aplica a este repositorio, que no contiene pesos. Para el modelo base Qwen2.5-3B-Instruct, las estimaciones habituales serían del orden de 6-7 GB en FP16 y 2-3 GB en cuantización de 4 bits, aunque estas cifras no se confirman en la información proporcionada.
- GPU recomendadas: no disponible para este artefacto; para el base, cualquier GPU con al menos 8 GB de VRAM en cuantización baja sería suficiente según estimaciones generales no verificadas aquí.
- Cabe en GPU de consumo: no verificable desde este repositorio; depende exclusivamente del base referenciado.
- Opciones de despliegue: no aplica (no hay artefacto desplegable). El base podría servirse con vLLM, llama.cpp, Ollama o TGI, pero ninguno de estos flujos está documentado en la model card.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad de pesos | Naturaleza del artefacto |
|---|---|---|---|---|---|
| openevo-h144-qwen25-3b-webshop | 3.000 M (base referenciado) | no disponible | other (Qwen Research License en el base) | No se redistribuyen pesos | Metadatos y punteros de checkpoint |
| Qwen/Qwen2.5-3B-Instruct | 3.000 M | no disponible en esta ficha | Qwen Research License | Pesos completos publicados | Modelo instruct desplegable |
| Otros checkpoints OpenEVO WebShop de la colección `miyuki17/openevo-webshop` | Variable | no disponible | other | Según cada repositorio | Artefactos experimentales del mismo proyecto |

La comparación relevante no es de rendimiento, sino de función: este repositorio no compite con modelos instruct, sino que documenta el estado de un experimento sobre uno de ellos.

## Limitaciones y advertencias

- No contiene pesos de modelo ni adaptadores: no es utilizable para inferencia tal cual.
- El estado publicado es una instantánea histórica, no el estado actual del servidor de experimentación.
- El panel formal de 128 tareas no se usó para seleccionar checkpoints, por lo que los ficheros no constituyen evidencia de eficacia.
- No se pueden extraer conclusiones de superioridad de OpenEvo frente a SEED a partir de estos datos.
- La licencia `other` remite a los términos de la Qwen Research License del modelo base; conviene revisar las restricciones de uso comercial antes de cualquier explotación derivada.
- Idiomas declarados limitados a chino e inglés; no hay validación de calidad en castellano.
- El rol declarado es `LEGACY_UNRESOLVED` con retención `PRESERVE_PENDING_RESOLUTION`, lo que indica que la identidad del artefacto aún no está resuelta de forma canónica.
- Riesgo de malinterpretación: los tags `openevo` y `webshop` pueden llevar a asumir un modelo afinado para comercio electrónico, cuando no existe tal afinado publicado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/miyuki17/openevo-h144-qwen25-3b-webshop
- Colección OpenEvo WebShop: https://huggingface.co/collections/miyuki17/openevo-webshop-6a91a3b9f4b19ace3f777e30
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Gobernanza del experimento (referencia citada en la model card): `mykcs/openevo-experiment@bb57c88eb5de3036dee3ea9b095bc550dd6882c8`
- Estándar de lenguaje (referencia citada): `mykcs/openevo-experiment@a1994980f16a922374f25442a599031825b2cf03`
- Repositorio OpenEvo, revisión fijada: `stable@796e6248a61112a61c880885844d3b0420c0b6ae`
