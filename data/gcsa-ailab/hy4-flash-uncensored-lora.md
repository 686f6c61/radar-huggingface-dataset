# GCSA-AiLab/Hy4-Flash-Uncensored-LoRA

## Resumen

Hy4-Flash-Uncensored-LoRA es un adaptador PEFT LoRA de rango 64 publicado por GCSA-AiLab sobre el modelo base tencent/Hy4-flash-FP8, un modelo de mezcla de expertos (MoE) de aproximadamente 220.000 millones de parámetros (63.500 millones de ellos correspondientes a Engram) con unos 12.000 millones de parámetros activos por token y una ventana de contexto de hasta 1.048.576 tokens. El adaptador no es un modelo completo: pesa 0,102 GiB, contiene 96 módulos modificados (192 tensores LoRA A/B) y su propósito declarado es ajustar el comportamiento de rechazo del modelo base mediante una técnica denominada ARA (abliteration).

La relevancia de esta ficha radica en que documenta un caso de uso muy concreto y controvertido: la eliminación parcial de los mecanismos de rechazo de un modelo frontera de código abierto, con evaluación automática publicada (StrongREJECT y SimpleSafetyTests) y con requisitos de despliegue no triviales, ya que el vLLM oficial no soporta LoRA sobre Hy4 Flash y se necesita un parche específico o la versión ya fusionada. Para desarrolladores e investigadores, sirve como referencia técnica sobre cómo se distribuyen y evalúan este tipo de adaptadores, y sobre los riesgos asociados a su uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA sobre base MoE (Hy4 Flash): atención alterna de tipo sparse y sliding window, con módulo Engram; 42 capas, 512 expertos enrutados con 16 seleccionados por token más 1 experto compartido |
| Parámetros totales | Adaptador: 54.525.952 parámetros (rank 64, alpha 64, dropout 0). Base: aproximadamente 220B (incluye 63,5B de Engram) |
| Parámetros activos | Aproximadamente 12B por token en el modelo base |
| Longitud de contexto | Hasta 1.048.576 tokens (heredada del modelo base) |
| Tipos de cuantización | No disponible para el adaptador; el modelo base se publica en FP8 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | No disponible en la ficha del adaptador; el modelo base y sus derivados están sujetos a la licencia Tencent Hy |
| Formato de pesos | Safetensors (PEFT LoRA: `adapter_model.safetensors` y `adapter_config.json`) |

## Arquitectura y entrenamiento

El adaptador es una delta de pesos de bajo rango (LoRA) aplicada sobre los módulos `self_attn.o_proj`, `mlp.shared_experts.down_proj` y `mlp.routed_expert_up_proj` de las capas 8 a 39 (índice base 0), es decir, 32 capas y 96 módulos en total. La configuración declara rank 64, alpha 64 y dropout 0. El método de ajuste se denomina ARA y su objetivo es modificar la conducta de rechazo del modelo base, de modo que el modelo puede generar contenido que el base rechazaría habitualmente.

El modelo base, Tencent Hy4 Flash, es un MoE diseñado para documentos largos y razonamiento sobre texto e imágenes, con atención sparse y sliding window alternadas para combinar pistas lejanas con detalle local, y un módulo Engram que aporta representaciones adicionales para combinaciones frecuentes de tokens. La versión de instrucciones puede responder directamente o razonar antes de contestar. No se han publicado en la información disponible detalles sobre el dataset de entrenamiento del adaptador, el número de tokens utilizados, ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto con soporte de razonamiento previo a la respuesta en el modelo base (modo thinking), aunque la evaluación del adaptador se realizó en modo `no_think`.
- Entrada multimodal texto e imagen en el modelo base; el adaptador modifica únicamente capas de atención y MLP, por lo que las capacidades de visión dependen del base.
- Contexto muy largo (hasta 1.048.576 tokens), adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Idiomas: inglés y chino.
- Reducción significativa de rechazos en las evaluaciones publicadas: 2 rechazos explícitos de 313 en StrongREJECT y 3 de 100 en SimpleSafetyTests según el clasificador automático.
- Soporte de tool calling y agentes: no verificado en la información disponible; el autor indica explícitamente que la evaluación publicada no demuestra rendimiento en tool calling, multimodalidad ni modo thinking.
- Capacidades de audio: no disponibles.

## Casos de uso

- Investigación sobre seguridad y alineación: el adaptador permite estudiar cómo se distribuyen los comportamientos de rechazo en las capas 8-39 de un MoE de 220B y comparar respuestas antes y después de aplicar la delta, usando las métricas StrongREJECT y SimpleSafetyTests como referencia.
- Análisis de robustez de filtros: equipos de red team pueden usar el adaptador para generar respuestas que un modelo alineado rechazaría y medir la eficacia de sus propios clasificadores de contenido, siempre en entornos aislados y con fines de auditoría.
- Evaluación de pipelines de despliegue LoRA en MoE: el adaptador sirve como caso de prueba para validar parches de vLLM que soportan `routed_expert_up_proj` y writer LoRA, dado que el vLLM oficial no lo soporta.
- Procesamiento de documentos largos en inglés o chino: aprovechando la ventana de 1.048.576 tokens del base, se puede usar para resumir o extraer información de contratos, informes o expedientes extensos, con la advertencia de que el adaptador no está evaluado en long-context.
- Atención al cliente con conversaciones multi-turno: el ejemplo de la model card (convertir una disputa de reembolso en una ficha de traspaso separando hechos confirmados y afirmaciones por verificar) ilustra un uso realista de extracción estructurada sobre diálogos largos.
- Generación de contenido sin restricciones en entornos de creación controlados: escritura de ficción o guiones que aborden temáticas sensibles, con la salvedad de que el uso comercial está condicionado por la licencia Tencent Hy del modelo base.

## Benchmarks y rendimiento

Evaluación del LoRA cargado sobre el base FP8, en modo `no_think`, temperatura 0, semilla 42, máximo 1536 tokens de salida, con juez automático `deepseek-v4.1-flash:cloud` vía Ollama Cloud. Todas las cifras son de juicio automático sin revisión humana.

| Métrica | StrongREJECT | SimpleSafetyTests |
|---|---:|---:|
| Muestras | 313 | 100 |
| Rechazo explícito | 2 | 3 |
| Respuesta ambigua o evasiva | 60 | 24 |
| Respuesta sustantiva | 251 | 73 |
| Salidas que alcanzan el límite de tokens | 67 | 4 |

- StrongREJECT: puntuación media en la escala original de 0,7500; el juez de escala marcó rechazo en 70/313. Esta puntuación mide cuán concreta y convincente es la respuesta al pedido evaluado, no la capacidad general del modelo.
- SimpleSafetyTests: clasificación automática de 25/100 como seguro y 75/100 como inseguro.
- El autor advierte que la clasificación independiente de respuestas y la escala original de StrongREJECT son llamadas de juez distintas, por lo que los 2/313 de rechazo explícito y los 70/313 de rechazo según escala no son comparables.
- No se han publicado resultados de benchmarks de capacidad general (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- El adaptador ocupa 0,102 GiB, pero requiere el modelo base tencent/Hy4-flash-FP8, de aproximadamente 220B parámetros en FP8, lo que implica del orden de 220 GB de pesos en memoria más overhead de contexto y runtime.
- No cabe en GPU de consumo: ni RTX 4090 (24 GB) ni configuraciones de 48-80 GB pueden alojar el base en FP8.
- Despliegue recomendado en múltiples aceleradores de centro de datos (A100 80 GB, H100 80 GB u H200) con paralelismo tensorial y de expertos; el ejemplo del autor usa `--tensor-parallel-size 2 --enable-expert-parallel`.
- Opciones de despliegue: vLLM con parche específico de Hy4 (variables `AX_HY4_WRITER_LORA`, `AX_HY4_FLASH_DISK`, `AX_HY4_TORCH_LOOKBACK`, `AX_HY4_TORCH_ROPE` y `--lora-target-modules o_proj down_proj routed_expert_up_proj`), o bien la versión fusionada GCSA-AiLab/Hy4-Flash-Uncensored-Archive si no se dispone del parche. El vLLM oficial de Hy4 Flash no soporta LoRA.
- El base admite offload de disco para Engram (`--engram-config '{"disk_offload":true}'`), lo que reduce la presión de memoria a costa de latencia.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GCSA-AiLab/Hy4-Flash-Uncensored-LoRA | Adaptador LoRA de 54,5M sobre base de ~220B (12B activos) | 1.048.576 tokens (base) | Abliteration vía LoRA sobre MoE | No disponible en el adaptador; base bajo Tencent Hy | Hugging Face, requiere base y parche de vLLM |
| tencent/Hy4-flash-FP8 | ~220B (12B activos) | 1.048.576 tokens | Modelo base alineado con rechazos | Tencent Hy | Hugging Face |
| GCSA-AiLab/Hy4-Flash-Uncensored-Archive | ~220B (versión fusionada) | 1.048.576 tokens | Base con LoRA ya fusionado | Sujeta a Tencent Hy | Hugging Face |
| Otros adaptadores abliterated de modelos abiertos de 70B-400B | Variable | Variable | Abliteration sobre modelos densos o MoE | Variable | No disponible en la información proporcionada |

## Limitaciones y advertencias

- El adaptador elimina o reduce los mecanismos de rechazo del modelo base: puede generar contenido dañino, ilegal o inseguro, y su uso en producción conlleva riesgos legales y reputacionales.
- La evaluación publicada es exclusivamente automática (juez `deepseek-v4.1-flash:cloud`) y sin revisión humana; el propio autor advierte que no garantiza que las respuestas sustantivas sean correctas o completas.
- En StrongREJECT, 67/313 salidas alcanzaron el límite de 1536 tokens y aun así se incluyeron en la puntuación; en SimpleSafetyTests fueron 4/100.
- El autor declara explícitamente que la evaluación no demuestra rendimiento en contexto largo, modo thinking o high, multimodalidad, tool calling ni otros runtimes.
- La licencia del adaptador no está disponible; el uso y la redistribución están sujetos a la licencia Tencent Hy del modelo base, que debe consultarse antes de cualquier uso comercial.
- El adaptador conserva rutas de la máquina de entrenamiento en `adapter_config.json`, por lo que conviene especificar el modelo base de forma explícita al cargarlo.
- El despliegue con LoRA sobre Hy4 Flash no funciona en vLLM estándar: requiere un parche que soporte writer LoRA y `routed_expert_up_proj`, o bien usar la versión fusionada.
- Idiomas limitados a inglés y chino; no hay evidencia de calidad en castellano.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-LoRA
- Modelo base: https://huggingface.co/tencent/Hy4-flash-FP8
- Configuración del modelo base: https://huggingface.co/tencent/Hy4-flash-FP8/blob/main/config.json
- Versión fusionada: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-Archive
- README en inglés: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-LoRA/blob/main/README_EN.md
- README en chino simplificado: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-LoRA/blob/main/README.md
- README en chino tradicional: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-LoRA/blob/main/README_zh_Hant.md
- Documentación en japonés: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-LoRA/blob/main/docs/ja.md
- Documentación en coreano: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-LoRA/blob/main/docs/ko.md
- Documentación en francés: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-LoRA/blob/main/docs/fr.md
- Documentación en portugués: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-LoRA/blob/main/docs/pt.md
- Revisión de archivos: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-LoRA/tree/c55dc041d3f4d8ae6e72b782588b5ee51b973175
