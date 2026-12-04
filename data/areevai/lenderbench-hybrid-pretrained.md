# areevai/lenderbench-hybrid-pretrained

## Resumen

LenderBench hybrid pretrained es un modelo de extraccion de caracteristicas y ranking especializado en credito privado, desarrollado por AreevAI (Sathish Kumar Palanisamy, MindGryd Software Private Limited). Su tarea concreta es ordenar 71 grupos de prestamistas directos de EE. UU. segun la probabilidad de que cada uno se convierta en un nuevo prestamista de un prestatario en un trimestre dado, a partir unicamente del nombre del prestatario, el trimestre y los prestamistas que ya tiene.

Tecnicamente es un hibrido: un encoder ModernBERT de 149 millones de parametros (fine-tuneado desde `areevai/modernbert-base-bdc-pretrained`, con preentrenamiento de dominio sobre presentaciones de business development companies) apilado con una regresion logistica sobre fragmentos del nombre del prestatario y la lista de prestamistas existentes. El checkpoint publicado es la ablacion de preentrenamiento del paper LenderBench ("Tranche-0.15B + pre-training").

Es relevante por su valor metodologico mas que por su rendimiento: el autor publica explicitamente un resultado negativo (el preentrenamiento de dominio no aporta mejora medible, -0.000 MRR) y recomienda usar Tranche-0.15B en su lugar. Sirve como referencia reproducible para quien evalue si el preentrenamiento de dominio merece la pena en tareas tabulares-textuales de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrido: encoder ModernBERT (transformer bidireccional) + regresion logistica sobre fragmentos de nombre y prestamistas existentes |
| Parametros totales | 149.014.272 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ModernBERT base admite hasta 8192 tokens; la model card no especifica la ventana efectiva usada) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/bf16; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, `head.safetensors`), arrays NumPy (`lr_stack.npz`, `lr_vocab.json`) |

## Arquitectura y entrenamiento

El modelo combina dos componentes. Por un lado, un encoder ModernBERT base afinado sobre el corpus de presentaciones de business development companies (BDC) mediante preentrenamiento de dominio, que produce representaciones del texto del prestatario y del contexto de prestamos. Por otro, una regresion logistica que opera sobre caracteristicas explicitas: fragmentos del nombre del prestatario y el conjunto de prestamistas existentes. Las puntuaciones finales son logits de ranking sobre los 71 grupos de prestamistas candidatos.

El entrenamiento se realizo sobre el dataset LenderBench, derivado de presentaciones publicas de la SEC. La particion temporal es estricta: entrenamiento hasta finales de 2024, validacion en 2025 y test sobre 1.192 eventos prestatario-trimestre de 2026 nunca vistos. El fine-tuning completo lleva menos de dos minutos en una GPU de 24 GB; el preentrenamiento de dominio anade unos 33 minutos. La innovacion destacable es negativa: el autor demuestra que el preentrenamiento de dominio no mejora el resultado del hibrido (-0.000 MRR, intervalo del 95 % de -0.003 a 0.003), y publica el checkpoint precisamente para que ese resultado pueda verificarse.

## Capacidades

- Ranking de prestamistas: ordena los 71 grupos de prestamistas directos por probabilidad de ser nuevo prestamista, excluyendo los ya existentes.
- Extraccion de caracteristicas de texto financiero: encoder ModernBERT utilizable con `AutoModel` para obtener embeddings de nombres de empresas y contexto de credito.
- Entrada restringida: nombre del prestatario, trimestre y lista de prestamistas existentes; no procesa documentos completos ni series temporales largas.
- Puntuacion por logits: salida adecuada para ordenar, no calibrada como probabilidad.
- Sin soporte de tool calling, function calling ni razonamiento multi-paso.
- Sin capacidades multimodales (vision, audio) ni modo de razonamiento explicito.
- Monolinguee en ingles.

## Casos de uso

- Shortlist de prestamistas en originacion de credito privado: dado un prestatario y sus prestamistas actuales, generar una lista priorizada de candidatos para que un analista la revise, aprovechando el ranking sobre 71 grupos.
- Investigacion academica sobre credito privado: usar el checkpoint como linea base reproducible en estudios de prediccion de financiacion, con la particion temporal documentada.
- Auditoria de resultados negativos: replicar la ablacion de preentrenamiento de dominio para validar la conclusion del paper antes de invertir en ese tipo de preentrenamiento en otros dominios.
- Prototipado rapido de pipelines de matching: el modelo corre en unos 19 ms por decision en una A10G y unos 82 ms en cuatro hilos de CPU, lo que permite iterar sobre heuristicas de negocio sin infraestructura pesada.
- Generacion de embeddings para busqueda semantica interna: el encoder ModernBERT puede reutilizarse con `AutoModel` para indexar descripciones de empresas o expedientes de credito.
- Formacion y evaluacion de equipos: servir como ejemplo didactico de diseno hibrido encoder + modelo lineal con particion temporal estricta y validacion de exportacion (`export_check.json`).

## Benchmarks y rendimiento

Test sobre 1.192 eventos prestatario-trimestre de 2026. El ranking aleatorio obtiene MRR 0.077.

| Modelo | Top-1 | Top-10 | MRR |
|---|---|---|---|
| Este checkpoint (seed 0) | no disponible | 0.431 | 0.215 |
| Paper, media de 5 semillas | 0.107 | 0.442 | 0.216 ± 0.004 |
| Tranche-0.15B (sin preentrenamiento), media de 3 semillas | 0.108 | 0.438 | 0.216 ± 0.001 |
| Regla de popularidad reciente | 0.093 | 0.440 | 0.210 |
| Claude Opus 5.5 zero-shot | 0.087 | 0.411 | 0.198 |
| Claude Opus 5.5 con 8 ejemplos recuperados | 0.114 | 0.451 | 0.226 |

El modelo mas preciso del paper es Tranche-GBM (sin pesos publicados): MRR 0.303 frente a 0.263 de Claude Opus con ejemplos en el escenario principal, y 0.264 frente a 0.245 con entradas estrictamente point-in-time (diferencia no significativa tras correccion). Con resumen de carteras, Claude Opus alcanza 0.291 y la ventaja de Tranche-GBM (0.012) deja de ser significativa.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 0,6 GB en fp16 para los 149 M de parametros del encoder, mas el head y los arrays lineales (despreciables). Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor reporta unos 19 ms por decision en una A10G.
- Consumer GPU: si, en RTX 3060, RTX 4060, RTX 4090 y similares, con margen amplio.
- CPU: unos 82 ms por decision con cuatro hilos, viable para lotes pequenos.
- Fine-tuning: menos de dos minutos en una GPU de 24 GB (por ejemplo RTX 4090 o A10G); el preentrenamiento de dominio anade unos 33 minutos.
- Opciones de despliegue: `transformers` con `AutoModel`, `text-embeddings-inference` (el repo esta etiquetado como compatible con endpoints). No se documentan variantes para llama.cpp, Ollama, vLLM ni TGI.
- Throughput: no disponible de forma agregada; la latencia por decision es la metrica publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MRR (test 2026) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LenderBench hybrid pretrained (este) | 149 M | no disponible | 0.215 | Apache-2.0 | Pesos publicados en HF |
| Tranche-0.15B | ~150 M | no disponible | 0.216 ± 0.001 | no disponible en la informacion | Pesos publicados en HF |
| Tranche-GBM | no disponible (modelo GBM) | no aplica | 0.303 (escenario principal) | no disponible | Solo codigo, sin pesos |
| Claude Opus 5.5 (zero-shot) | no disponible | no disponible | 0.198 | propietaria | API |
| Claude Opus 5.5 (8 ejemplos) | no disponible | no disponible | 0.226 | propietaria | API |

## Limitaciones y advertencias

- Entrenado solo con presentaciones de business development companies, que cubren una parte del credito privado; no ve a los prestamistas que rechazaron o perdieron una operacion.
- Tarea intrinsecamente dificil: el prestamista correcto queda primero aproximadamente una de cada nueve veces y en el top-10 algo menos de la mitad de las veces. La regla de popularidad reciente alcanza MRR 0.210, muy cerca del modelo.
- Test limitado a dos trimestres completos de 2026 mas 31 eventos de un tercero; el comportamiento de los prestamistas cambia, por lo que hay que reajustar con presentaciones nuevas antes de confiar en el.
- El pipeline de datos fue revisado por modelos de IA; dos revisiones encontraron y corrigieron tres defectos de datos.
- Las puntuaciones son logits, no probabilidades calibradas; no deben interpretarse como tal.
- Solo ingles y solo el formato de entrada documentado (nombre, trimestre, prestamistas existentes); los nombres de prestamistas deben coincidir exactamente con la lista de `m.candidates`.
- El autor recomienda explicitamente usar Tranche-0.15B en lugar de este checkpoint.
- Es una ayuda para preseleccion, no un sistema de decision; nada de lo publicado constituye asesoramiento financiero.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/areevai/lenderbench-hybrid-pretrained
- Modelo recomendado (Tranche-0.15B): https://huggingface.co/areevai/tranche-0.15b
- Modelo base con preentrenamiento de dominio: https://huggingface.co/areevai/modernbert-base-bdc-pretrained
- Dataset LenderBench: https://huggingface.co/datasets/areevai/lenderbench
- Repositorio de codigo: https://github.com/AreevAI/lenderbench
- Paper (DOI): https://doi.org/10.5281/zenodo.24774264
