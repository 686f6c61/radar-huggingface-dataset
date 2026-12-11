# Coldstack/anti-slop-editor-v2-9b

## Resumen

`anti-slop-editor-v2-9b` es un adaptador LoRA de tipo GGUF (formato "ColdCartridge") desarrollado por Coldstack sobre el modelo base `Qwen/Qwen3.5-9B`. Su proposito es reescribir borradores generados por IA, cargados de cliches y de estructuras formulaicas, en prosa clara y de registro cotidiano, con especial enfasis en eliminar lo que el autor denomina "AI tells" (marcadores tipicos de texto generado por maquina). El adaptador pesa 64,5 MB, tiene rango 16 y se distribuye bajo licencia Apache-2.0.

El modelo resuelve un problema acotado pero muy concreto: la edicion y reescritura de textos en ingles para registros de email laboral, Slack, redes sociales y ensayos. No aspira a ser un modelo generalista, sino una "cartridge" intercambiable que se monta sobre Qwen3.5-9B y hereda sus capacidades, anadiendo un comportamiento de edicion muy especifico: cero em dashes, bloqueo de calificadores cientificos, bloqueo de backticks de codigo en linea y eliminacion de preambulos.

Es relevante en el contexto actual de saturacion de contenido generado por IA, donde la deteccion de "slop" se ha convertido en un criterio de calidad editorial. El autor publica una certificacion de evaluacion firmada (`coldstack-certified`) y resultados en el benchmark `hgaddipati1118/slop-index`, donde el adaptador ocupa la primera posicion de 91 modelos evaluados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16) sobre transformer Qwen3.5-9B |
| Parametros totales | 32.243.712 (adaptador; el modelo base Qwen3.5-9B no se incluye en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-9B) |
| Tipos de cuantizacion | GGUF (adaptador); el modelo base se ejecuta en Q4_K_M segun la model card |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (commercial_safe: true) |
| Formato de pesos | GGUF (adaptador); safetensors en el modelo base |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con 304 tensores y 5 claves de metadatos, empaquetado como GGUF de 64.508.320 bytes. Se monta sobre `Qwen/Qwen3.5-9B`, cuyo SHA-256 esta fijado (`03b74727a860a56338e042c4420bb3f04b2fec5734175f4cb9fa853daf52b7e8`), lo que garantiza reproducibilidad sobre una revision concreta del modelo base. El bundle firmado (`anti-slop-editor-v2-9b.cold.tar.gz`) incluye manifiesto con revision fija y se distribuye con escaneo de seguridad estatico en estado CLEAN (0 hallazgos).

Los datos de entrenamiento no se detallan en la informacion disponible (numero de tokens, composicion del dataset, uso de RLHF/DPO). La model card menciona un corpus de entrenamiento referenciado como `--train-corpus` en el script de evaluacion (`benchmarks/anti-slop-eval/train_targets.jsonl`), pero no se especifica su tamano ni procedencia. El adaptador se evalua contra 46 pasajes de prosa moderna con licencia abierta no vistos durante el entrenamiento (`heldout_pairs`), lo que sugiere un diseno orientado a generalizacion sobre estilos de escritura contemporaneos.

La innovacion tecnica principal no esta en la arquitectura sino en el formato de distribucion ("ColdCartridge") y en el conjunto de compuertas de evaluacion: seis compuertas en v1 y nueve en v2, que verifican bloqueo de em dashes, ausencia de cliches de IA, bloqueo de backticks en codigo en linea, bloqueo de calificadores cientificos, ausencia de preambulos, ausencia de en dashes espaciados, ausencia de aperturas formulaicas y ritmo de frase medido por coeficiente de variacion.

## Capacidades

- Reescritura y edicion de textos en ingles hacia prosa llana, con registro adaptado a email laboral, Slack, redes sociales y ensayos.
- Eliminacion de marcadores tipicos de IA: cero em dashes (0,00 por 1k palabras), cero cliches de slop, cero preambulos y cero aperturas formulaicas.
- Bloqueo de calificadores cientificos (gate 8 al 100%) y bloqueo de backticks de codigo en linea (gate 7 al 100%).
- Reescritura concisa: ratio de longitud medio de 0,570 frente al original, es decir, reduccion de aproximadamente el 43% del texto inflado.
- Fidelidad factica: conservacion exacta de cifras y cero invencion de datos (100% en ambas metricas sobre el conjunto sellado).
- Control de ritmo de frase mediante coeficiente de variacion (0,391 CV, 89,1% de cumplimiento).
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada (heredado potencialmente del modelo base, no documentado para el adaptador).
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Edicion de correos laborales: el adaptador reescribe borradores generados por IA en emails claros y directos, con el 91,3% de las salidas dentro de la banda de longitud objetivo (137 de 150 generaciones), lo que lo hace adecuado para equipos que producen comunicacion interna a gran escala.
- Limpieza de mensajes de Slack: con el 95,6% de salidas en banda (129 de 135), sirve para normalizar respuestas de asistentes conversacionales integrados en canales de trabajo antes de publicarlas.
- Preparacion de publicaciones en redes sociales: el 91,4% de las salidas en banda (128 de 140) permite generar copy para social media sin los giros formulaicos habituales de los modelos genericos.
- Reescritura de ensayos y textos largos: util para convertir borradores densos en prosa legible, aunque con la advertencia de que las salidas tienden a ser mas cortas que la banda objetivo (media de 200,1 palabras frente al rango de 310 a 509), por lo que requiere supervision en textos que deban alcanzar una extension minima.
- Pipeline editorial automatizado: al ser un adaptador GGUF de 64,5 MB, puede montarse y desmontarse sobre el modelo base en un servidor `llama-server`, permitiendo alternar entre modo editor y modo generacion sin recargar el modelo completo.
- Filtro de calidad previo a publicacion: integrado como paso de post-procesado en un CMS, detecta y corrige em dashes, cliches y preambulos antes de que el contenido llegue al lector.
- Estandarizacion de voz de marca: al fijar registros concretos (email, Slack, social, essay), permite imponer una guia de estilo consistente en equipos de contenido distribuidos.

## Benchmarks y rendimiento

Resultados sobre el benchmark `hgaddipati1118/slop-index` (112 escenarios x 5 muestras = 560 generaciones, seed 1042; menor puntuacion es mejor):

| Metrica | qwen3.5-9b-stock (#5/91) | anti-slop-editor-v1-9b (#7/91) | anti-slop-editor-v2-9b (#1/91) |
|---|---:|---:|---:|
| Overall Slop Score | 17,47 | 18,25 | 8,08 |
| Email | 19,39 | 21,04 | 11,97 |
| Essay | 13,44 | 15,33 | 6,25 |
| Slack | 16,82 | 16,47 | 5,63 |
| Social | 20,22 | 20,17 | 8,47 |
| AI Tells | 21,86 | 20,23 | 3,58 |
| Templating | 31,48 | 35,84 | 15,42 |
| Conciseness | 4,60 | 1,56 | 0,59 |
| Rhythm | 14,53 | 21,44 | 33,86 |

Resultados sobre el conjunto sellado `heldout_pairs` (46 pasajes, seed 42):

| Metrica | Stock Qwen3.5-9B | anti-slop-editor-v2-9b | Delta |
|---|---:|---:|---:|
| v1 6-gate all-pass | 8/46 (17,4%) | 43/46 (93,5%) | +76,1 pts |
| v2 9-gate all-pass (con/sin train-corpus) | n/a | 38/46 (82,6%) / 39/46 (84,8%) | nuevas compuertas v2 |
| Gate 7: inline-code backtick lock | n/a | 100,0% (2/2) | bloqueado |
| Gate 8: scientific qualifier lock | n/a | 100,0% | bloqueado |
| Zero em-dashes (em_per_1k) | 82,6% (1,48/1k) | 100,0% (0,00/1k) | +17,4 pts |
| Zero AI slop cliches | 23,9% | 100,0% | +76,1 pts |
| Concise genuine rewrite (avg_len_ratio) | 80,4% (0,780) | 100,0% (0,570, -43% bloat) | +19,6 pts |
| Fact lock exact numbers / zero invented | 100,0% / 100,0% | 100,0% / 100,0% | 0,0 pts |
| Zero antithesis crutches | 80,4% | 95,7% | +15,3 pts |
| No preamble / zero spaced en-dashes / zero formulaic openers | 100,0% / n/a / n/a | 100,0% / 100,0% / 100,0% | bloqueado |
| Gate 9: sentence rhythm (avg_rhythm_cv) | n/a | 89,1% (0,391 CV) | natural |

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador anade 64,5 MB sobre el modelo base; el grueso del consumo corresponde a Qwen3.5-9B. En cuantizacion Q4_K_M, un modelo de 9B suele requerir del orden de 6-7 GB de VRAM, aunque la cifra exacta no esta disponible en la informacion proporcionada.
- GPU recomendadas: no especificadas en la model card. Por tamano del modelo base, es previsible que funcione en RTX 4090, A100 y H100, pero no hay datos publicados que lo confirmen.
- Cabe en GPU de consumo: previsiblemente si, en tarjetas con 8 GB o mas de VRAM en Q4_K_M, aunque no se documenta oficialmente.
- Opciones de despliegue: `llama.cpp` mediante `llama-server`, `cold-serve` y el cargador `cold-cartridge` (instalable con `pip install "git+https://github.com/ColdStack-dev/coldstack.git#subdirectory=loader"`). Tambien se menciona inferencia en GPU alojada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento slop-index | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anti-slop-editor-v2-9b | 32,2 M (adaptador LoRA) | no disponible | 8,08 (#1/91) | Apache-2.0 | Hugging Face + Coldstack |
| anti-slop-editor-v1-9b | no disponible | no disponible | 18,25 (#7/91) | Apache-2.0 | Hugging Face |
| Qwen3.5-9B (stock) | 9B (modelo base) | no disponible | 17,47 (#5/91) | no disponible | Hugging Face |

La comparativa se limita a las variantes del mismo autor y al modelo base, ya que no se dispone de datos de otros adaptadores anti-slop comparables en la informacion proporcionada. El adaptador mejora al modelo base en todas las metricas de slop excepto en ritmo, donde el stock obtiene 14,53 frente a 33,86 (recordemos que en esta metrica menor es mejor segun la convencion del benchmark, aunque la model card no aclara la direccion para esta fila concreta).

## Limitaciones y advertencias

- Solo soporta ingles; no esta entrenado ni evaluado para otros idiomas.
- En ensayos, las salidas son notablemente mas cortas que la banda objetivo: media de 200,1 palabras frente al rango de 310 a 509, con solo el 7,4% (10 de 135) dentro de banda. Requiere supervision si se necesita una extension minima.
- El adaptador no es un modelo autonomo: depende de `Qwen/Qwen3.5-9B` en una revision concreta fijada por SHA-256. Cambios en el modelo base pueden romper la compatibilidad.
- La evaluacion la firma el propio autor (`coldstack-certified`, issuer `coldstack.dev`), por lo que los resultados deben interpretarse como certificacion interna y no como validacion independiente.
- Riesgo de alucinacion: la model card reporta 100% de retencion de cifras exactas y cero invencion en el conjunto sellado, pero no se documentan pruebas fuera de ese conjunto ni en dominios especializados.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0 con `commercial_safe: true`, lo que permite uso comercial, pero conviene revisar el fichero `NOTICE` del bundle.
- El formato "ColdCartridge" y el cargador `cold-cartridge` son propietarios del ecosistema Coldstack, lo que introduce dependencia de su tooling para el flujo completo de verificacion y firma.
- La fecha de creacion del repositorio (2026-12-08) y la referencia al modelo base Qwen3.5-9B deben tratarse con cautela si se integran en produccion sin verificar la disponibilidad real de dichos artefactos.

## Enlaces

- Hugging Face: https://huggingface.co/Coldstack/anti-slop-editor-v2-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Homepage: https://coldstack.dev
- Repositorio Coldstack: https://github.com/ColdStack-dev/coldstack
- Release v1.3.5: https://github.com/coldstack-dev/cold-cartridges/releases/tag/v1.3.5
- Benchmark slop-index: https://github.com/hgaddipati1118/slop-index
- Paper: no disponible
- Demo: no disponible
