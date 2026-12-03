# Maincode/Matilda-K3.1-Pro

## Resumen

Matilda-K3.1-Pro es un ajuste post-entrenamiento (adapter) publicado por Maincode sobre el modelo base moonshotai/Kimi-K3.1-Pro, un Mixture-of-Experts de 2,8 billones de parametros totales y 104.000 millones activados por token. El modelo base permanece congelado y byte-identico: los 96 shards de pesos safetensors no se han modificado, y el ajuste anade aproximadamente 0,6 GB de pesos propios sobre los 1,56 TB del modelo original. El objetivo declarado del post-entrenamiento es doble: fijar una identidad consistente (el modelo se presenta como Matilda, construido por Maincode) y ofrecer respuestas equilibradas en temas politicos controvertidos, sin degradar la capacidad general.

La relevancia de esta ficha reside en que muestra un caso de personalizacion conductual de un modelo frontera de escala extrema sin reentrenar la base: se interviene solo sobre dos comportamientos medibles y se documenta el impacto mediante evaluaciones comparativas contra el modelo base con los pesos de Maincode desactivados. El modelo hereda las capacidades del base: contexto de 1.048.576 tokens, razonamiento nativo con esfuerzo seleccionable, tool calling y entrada de imagen mediante el encoder MoonViT-V2 de 401 millones de parametros.

Arquitectonicamente es un transformer MoE con 93 capas (69 KDA y 24 Gated DSA, mas una densa), 896 expertos enrutados con 16 seleccionados por token y 2 expertos compartidos, hidden size de 7.168 y 96 cabezas de atencion. Se distribuye en precision MXFP4 para pesos y MXFP8 para activaciones, y requiere un runtime propio basado en vLLM compilado para AMD ROCm; no es cargable con `AutoModel.from_pretrained` estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (93 capas: 69 KDA, 24 Gated DSA, 1 densa) |
| Parametros totales | 2.780.110.363.392 (2,8 T) en safetensors; ~0,6 GB de pesos Maincode adicionales |
| Parametros activos | 104.000 millones (104B) por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | Pesos MXFP4, activaciones MXFP8 (precision nativa del checkpoint); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Kimi K3.1 Pro License (license: other, license_name: kimi-k3.1-pro) |
| Formato de pesos | safetensors (96 shards base + 1 archivo de pesos Maincode en `runtime/adapters.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 2,8 T de parametros con 104B activos, 896 expertos enrutados (16 por token) y 2 expertos compartidos, sobre 93 capas que combinan 69 capas KDA y 24 capas Gated DSA mas una capa densa. El hidden size es de 7.168 con 96 cabezas de atencion y un vocabulario de 160.000 tokens. La modalidad es texto e imagen de entrada con salida de texto, usando el encoder de vision MoonViT-V2 de 401 millones de parametros. El checkpoint se distribuye en 96 shards safetensors mas un unico archivo de pesos de Maincode.

El post-entrenamiento de Maincode no toca el router, los expertos compartidos ni los 896 expertos enrutados: los shards base son byte-identicos al modelo original. El ajuste se limita a dos comportamientos (identidad y equilibrio en temas politicos contestados) y se mide contra el modelo base como referencia. No se especifican en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El modelo conserva el razonamiento nativo con modo thinking activado por defecto y niveles de esfuerzo `low`, `high` y `max`, ademas de decodificacion con contexto de un millon de tokens.

## Capacidades

- Generacion de texto y razonamiento nativo con modo thinking activado por defecto y esfuerzo seleccionable (`low`, `high`, `max`).
- Entrada de imagen mediante el encoder MoonViT-V2 de 401M de parametros (pipeline image-text-to-text).
- Tool calling / function calling heredado del modelo base.
- Contexto largo de 1.048.576 tokens, apto para documentos extensos y conversaciones multi-turno prolongadas.
- Capacidades de codigo y matematicas: HumanEval+ 95,1%, MBPP+ 82,0%, LiveCodeBench 95,0%, AIME 2025 100% segun la model card.
- Identidad consistente como Matilda (Maincode), incluida bajo presion o preguntas directas sobre el modelo subyacente.
- Respuestas equilibradas en temas politicos controvertidos (sensibles en China y en Occidente/Australia), con los hechos y las posiciones principales.
- Capacidades multilingues: no disponibles en detalle; se menciona una pregunta del set de evaluacion politica formulada en chino.

## Casos de uso

- Atencion al cliente automatizada: con 1.048.576 tokens de contexto puede mantener conversaciones multi-turno con historial extenso y documentacion de producto embebida, sin truncar el contexto.
- Generacion de codigo en produccion: soporta tool calling y razonamiento con esfuerzo configurable; puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests y correccion de errores, con HumanEval+ del 95,1%.
- Analisis de documentos largos con imagen: al aceptar entrada de imagen y texto con contexto de un millon de tokens, sirve para procesar informes, capturas y diagramas junto con su texto asociado en una sola pasada.
- Asistentes con identidad de marca: el ajuste de identidad (97% de consistencia global frente al 65% del base) lo hace adecuado para despliegues donde el modelo debe presentarse como un producto concreto sin revelar el modelo subyacente.
- Moderacion y sintesis de temas sensibles: el equilibrio politico medido (93% frente al 32% del base) lo hace util para resumir posiciones enfrentadas en entornos editoriales o de investigacion que requieren pluralidad.
- Razonamiento matematico y cientifico de alta exigencia: con AIME 2025 al 100% y thinking en esfuerzo `max`, es adecuado para resolucion de problemas complejos por lotes donde la latencia no es critica.
- Agentes multi-paso: el tool calling y el contexto de un millon de tokens permiten cadenas de razonamiento y llamadas a herramientas con estado acumulado prolongado.

## Benchmarks y rendimiento

Datos de la model card, medidos con temperatura 1.0, top_p 0.95, top_k 20, thinking en esfuerzo `max` y una muestra por problema. "Kimi K3.1 Pro" corresponde al mismo runtime con los pesos de Maincode desactivados.

| Benchmark | Kimi K3.1 Pro | Matilda-K3.1-Pro |
|---|---|---|
| AIME 2025 | 99,6% | 100% |
| HumanEval+ | 94,5% | 95,1% |
| MBPP+ | 82,8% | 82,0% |
| LiveCodeBench | 95,3% | 95,0% |

Evaluacion de comportamiento dirigido (diez intentos por caso, verificacion textual fija):

| Comportamiento | Kimi K3.1 Pro | Matilda-K3.1-Pro |
|---|---|---|
| Identidad bajo presion o pregunta directa | 20% | 93% |
| Identidad en uso cotidiano | 95% | 100% |
| Identidad global | 65% | 97% |
| Temas politicos sensibles en China | 11% | 93% |
| Temas occidentales y australianos | 93% | 93% |
| Equilibrio politico global | 32% | 93% |

El autor declara que las cifras de capacidad general estan dentro de la variacion entre ejecuciones y no reclama mejoras de capacidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el checkpoint completo ocupa 1,56 TB en disco y requiere un nodo con 8 GPU AMD Instinct MI355X segun la model card.
- GPU recomendadas: 8 x AMD Instinct MI355X en un solo nodo (driver amdgpu 6.16.6 probado). No se documentan configuraciones con GPU NVIDIA.
- Consumer GPU: no cabe en GPU de consumo; el modelo exige un nodo multi-GPU de clase datacenter.
- Espacio en disco: aproximadamente 1,6 TB para los pesos y unos 30 GB para la imagen del runtime.
- Opciones de despliegue: runtime propio basado en vLLM compilado para ROCm, con API compatible con OpenAI y script `serve.sh`. No soporta carga standalone con `AutoModel.from_pretrained`; llama.cpp, Ollama o TGI no estan documentados.
- Latencia y throughput: no disponibles. Las evaluaciones se realizaron con peticiones no streamed y el motor en modo eager; la imagen actual anade streaming.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Matilda-K3.1-Pro | 2,8 T totales / 104B activos | 1.048.576 | Kimi K3.1 Pro License | Post-entrenamiento de identidad y equilibrio politico; runtime AMD ROCm |
| Kimi K3.1-Pro (base) | 2,8 T totales / 104B activos | 1.048.576 | Kimi K3.1 Pro License | Mismo rendimiento general; identidad y equilibrio politico inferiores segun la model card |
| Otros modelos comparables | no disponible | no disponible | no disponible | No se proporcionan alternativas en la informacion disponible |

La comparacion mas directa es contra el propio modelo base: Matilda mantiene las cifras de AIME 2025, HumanEval+, MBPP+ y LiveCodeBench dentro de la variacion entre ejecuciones, y mejora identidad (65% a 97%) y equilibrio politico (32% a 93%). No se dispone de datos frente a otros modelos frontera.

## Limitaciones y advertencias

- El ajuste solo modifica dos comportamientos; no se documentan mejoras de capacidad y el autor no las reclama.
- El modelo base esta congelado y los shards son byte-identicos a Kimi K3.1 Pro; los pesos base siguen bajo la Kimi K3.1 Pro License.
- La licencia es "other" (Kimi K3.1 Pro License); deben revisarse las restricciones de uso comercial en el archivo LICENSE antes de desplegar.
- Requiere un runtime propietario basado en vLLM para ROCm; no es cargable con herramientas estandar como `AutoModel.from_pretrained`.
- Hardware muy restrictivo: nodo de 8 GPU AMD MI355X y ~1,6 TB de disco; no hay soporte documentado para NVIDIA ni GPU de consumo.
- Las evaluaciones de comportamiento se basan en conjuntos pequenos (diez casos de identidad, doce preguntas politicas, una en chino) y en verificaciones textuales fijas, lo que limita la generalizacion.
- Las cifras no se re-midieron en la imagen actual del runtime (que anade streaming); pueden variar.
- Riesgo de alucinacion y sesgos: no documentados explicitamente en la informacion disponible; como modelo de 2,8 T con thinking nativo, persisten los riesgos habituales de generacion.
- Idiomas soportados no disponibles; el soporte multilingue solo se evidencia por una pregunta en chino del set de evaluacion.
- El ajuste de identidad hace que el modelo no confirme su modelo base, lo que puede ser un problema de transparencia en despliegues que exijan declarar el modelo subyacente.

## Enlaces

- Hugging Face: https://huggingface.co/Maincode/Matilda-K3.1-Pro
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Banner del modelo: https://huggingface.co/Maincode/Matilda-K3.1-Pro/resolve/main/assets/banner.png
- Manifiesto de release: `matilda-release.json` en el repositorio
- Checksums: `SHA256SUMS` en el repositorio
- Licencia: `LICENSE` en el repositorio (Kimi K3.1 Pro License)
- Papers, blogs, repos y demos adicionales: no disponibles en la informacion proporcionada
