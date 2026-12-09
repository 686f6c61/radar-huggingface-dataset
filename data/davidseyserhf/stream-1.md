# DavidSeyserHF/stream-1

## Resumen

Stream-1, tambien referenciado en la model card como Stream-5.3B-Vision, es un modelo multimodal de vision-lenguaje de 5.799.121.345 parametros reales publicado por el usuario DavidSeyserHF. Su rasgo arquitectonico principal es ser un transformer recurrente (looped transformer) basado en la clase `OuroForCausalLM`, con `R=4` bucles de recurrencia que el autor describe como equivalentes a una profundidad efectiva de aproximadamente 21B parametros, manteniendo un coste de almacenamiento de unos 3.2 GB en cuantizacion de 4 bits. Incorpora vision nativa mediante un codificador SigLIP-2 NaFlex con un proyector `SpatialMergeProjector` de fusion espacial 2x2.

El modelo se presenta como el resultado de un pipeline por etapas: SFT inicial, RLVR, RL agentico de horizonte largo (Stage-3), alineamiento visual con el LLM congelado (Stage V1) y un SFT multimodal con descongelacion parcial de SigLIP-2 (Stage V2, `step-900`). Deriva del modelo base `DavidSeyserHF/droplet-0.3-harbor-slerp`, del que hereda el backbone tras un ensanchamiento 2x.

Es relevante ahora porque combina en un unico checkpoint de ~5.3B capacidades de razonamiento y codigo (con resultados declarados en HumanEval y MATH-500 por encima de modelos densos mucho mayores), uso de herramientas y comportamiento agentico multi-turno, y percepcion visual para OCR, UI y DocVQA, todo bajo licencia Apache 2.0. La model card, no obstante, es autocontenida y no enlaza verificaciones externas, por lo que conviene tratar sus cifras como declaraciones del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente (looped transformer) `OuroForCausalLM`, `R=4` bucles; vision SigLIP-2 NaFlex con `SpatialMergeProjector` 2x2 |
| Parametros totales | 5.799.121.345 (5.34B segun el autor) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits mencionado por el autor (~3.2 GB); no se detallan otros formatos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 23.2 GB) |

## Arquitectura y entrenamiento

El backbone es un transformer recurrente de la familia Ouro (`OuroForCausalLM`) con `hidden_size=4096` y `R=4` iteraciones de bucle, lo que el autor presenta como una profundidad efectiva de ~21B con solo 5.34B parametros reales. Este backbone se obtuvo mediante un ensanchamiento 2x desde Droplet-0.3, partiendo del modelo base `droplet-0.3-harbor-slerp`. Sobre el se acopla un codificador visual SigLIP-2 NaFlex (resolucion nativa flexible) con un proyector de fusion espacial que agrupa tokens 2x2.

El entrenamiento se organiza en cinco fases descritas en la model card: Stage-1 SFT, Stage-2 RLVR, Stage-3 RL agentico de horizonte largo (checkpoint-140, con recuperacion de errores estilo Harbor y verificacion multi-archivo de repositorios), Stage V1 de alineamiento visual sobre 64k captions densos con el LLM congelado (loss 0.819) y Stage V2 de SFT multimodal con descongelacion conjunta del proyector, el LLM y los cuatro bloques superiores de SigLIP-2, sobre 28.800 muestras multi-turno de OCR, UI, charts y DocVQA mas un 25% de replay de texto y codigo (loss 0.677-0.75). No se especifican el numero total de tokens de texto, la composicion detallada del dataset ni los detalles del algoritmo de RL.

## Capacidades

- Generacion de texto y razonamiento en multiples pasos, con resultados declarados en MATH-500 (60.8% pass@1).
- Generacion de codigo: HumanEval 83.5%, MBPP 80.2%, LiveCodeBench v5/v6 26.5% (84.0% en dificultad Easy).
- Vision-lenguaje nativa: OCR, comprension de interfaces de usuario, charts y Document VQA, gracias a SigLIP-2 NaFlex con resolucion flexible.
- Tool calling y uso de funciones, evaluado mediante HammerBench en modo un turno y multi-turno.
- Comportamiento agentico de horizonte largo: recuperacion de errores y verificacion multi-archivo de repositorios (Stage-3 RL).
- Seguimiento de instrucciones con formato, medido por IFEval (53.8% prompt strict, 62.5% inst strict).
- Capacidades multilingues: no disponible (no se declaran idiomas).

## Casos de uso

- Generacion de codigo en produccion: el modelo declara 83.5% en HumanEval y soporte de tool calling, lo que permite integrarlo en pipelines de CI/CD para autocompletado, generacion de tests y reparacion de errores con verificacion multi-archivo.
- Agentes de automatizacion de repositorios: su entrenamiento en Stage-3 con recuperacion de errores estilo Harbor lo hace adecuado para tareas de varios pasos sobre arboles de codigo, como refactors o migraciones con validacion intermedia.
- Extraccion de datos de documentos: con vision nativa y SFT especifico en DocVQA y charts, puede procesar facturas, informes y tablas escaneadas y devolver campos estructurados.
- Automatizacion de pruebas de interfaz: el entrenamiento en OCR/UI permite interpretar capturas de pantalla de aplicaciones y generar pasos de navegacion o aserciones sobre elementos visuales.
- Asistente de analisis de datos: combinando vision de graficos y razonamiento matematico (MATH-500 60.8%), puede describir tendencias en dashboards y responder preguntas cuantitativas sobre ellos.
- Agente conversacional con herramientas: HammerBench multi-turno (49.3% name / 20.0% exact) respalda su uso en flujos donde el modelo encadena llamadas a APIs y mantiene estado entre turnos.
- Atencion al cliente tecnica: la ventana de contexto no esta declarada, pero el pipeline de replay de texto y codigo sugiere utilidad en soporte de producto con documentacion y ejemplos de codigo.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (backbone Stage-3 RL, salvo donde se indica):

| Benchmark | Resultado | Notas |
|---|---|---|
| HumanEval / HumanEval+ | 83.5% / 79.9% | Contexto de 4.096; el autor afirma superar a Phi-4 14B (82.6%) y Gemma 4 31B (79.0%) |
| MBPP / MBPP+ | 80.2% / 69.0%+ | +9.0 puntos sobre Droplet-0.3 (1.4B) |
| HammerBench EN (1 turno) | 71.3% name / 16.7% exact | +2.3 puntos por Stage-3 RL |
| HammerBench EN (multi-turno) | 49.3% name / 20.0% exact | +2.7 name / +1.3 exact por Stage-3 RL |
| MATH-500 (pass@1) | 60.8% (304/500) | +2.8 puntos sobre SFT; mediana 1.877 tokens |
| LiveCodeBench v5/v6 (200 recientes) | 26.5% (84.0% Easy) | Limite de 6K tokens (mediana 6.144) |
| IFEval (prompt / inst strict) | 53.8% / 62.5% | checkpoint-60 |

No se han publicado resultados independientes ni comparaciones con modelos de referencia fuera de las citadas en la propia model card.

## Requisitos de hardware

- VRAM estimada: unos 3.2 GB en cuantizacion de 4 bits segun el autor; en fp16 los 5.34B parametros requieren aproximadamente 11-12 GB solo de pesos, mas overhead de activaciones y del codificador SigLIP-2.
- GPU recomendadas: A100 40/80 GB o H100 para inferencia en precision completa con contexto largo; RTX 4090 (24 GB) suficiente para fp16 ajustado o 8 bits.
- Cabe en GPU de consumo: si, en 4 bits cabe en tarjetas de 8 GB o superiores; en 8 bits en 16 GB o superiores.
- Opciones de despliegue: no se documentan integraciones oficiales con vLLM, llama.cpp, Ollama o TGI; al ser un `OuroForCausalLM` con bucles recurrentes, la compatibilidad con estos motores no esta garantizada y requeriria verificacion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stream-1 | 5.34B (R=4, ~21B efectivos) | no disponible | HumanEval 83.5%, MATH-500 60.8% | Apache 2.0 | Hugging Face |
| Phi-4 14B | 14B | no disponible en esta ficha | HumanEval 82.6% (segun el autor) | MIT | Hugging Face |
| Gemma 4 31B | 31B | no disponible en esta ficha | HumanEval 79.0% (segun el autor) | Gemma license | Hugging Face |
| Droplet-0.3 | 1.4B | no disponible | MBPP 71.2% (inferido del +9.0) | no disponible | Hugging Face |

Las cifras de Phi-4 y Gemma 4 provienen de la propia model card y no se han verificado de forma independiente. La comparacion con Droplet-0.3 se basa en la mejora declarada de 9 puntos en MBPP.

## Limitaciones y advertencias

- Modelo de autor individual con 39 descargas y 0 likes en el momento de la consulta: sin validacion externa ni comunidad que respalde los resultados.
- Todos los benchmarks son declaraciones del autor; no hay evaluaciones independientes ni leaderboards publicos que los confirmen.
- No se declaran idiomas soportados ni tamano de contexto, lo que dificulta planificar su uso en produccion multilingue o con documentos largos.
- Riesgo de alucinacion no cuantificado; el modelo no incluye mecanismos declarados de abstención o citacion de fuentes.
- La cuantizacion a 4 bits mencionada por el autor puede degradar el rendimiento en tareas de codigo y matematicas, especialmente con el bucle recurrente.
- Compatibilidad limitada con motores de inferencia estandar: la arquitectura `OuroForCausalLM` con bucles no es soportada de forma nativa por todos los frameworks.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base `droplet-0.3-harbor-slerp` no detalla su licencia en la informacion disponible, por lo que conviene verificar la cadena de licencias antes de un despliegue comercial.
- El pipeline de entrenamiento incluye RL agentico y SFT multimodal, pero no se documentan sesgos, filtros de seguridad ni evaluaciones de toxicidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DavidSeyserHF/stream-1
- Modelo base: https://huggingface.co/DavidSeyserHF/droplet-0.3-harbor-slerp
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion proporcionada.
