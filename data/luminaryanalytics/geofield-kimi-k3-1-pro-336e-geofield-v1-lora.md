# LuminaryAnalytics/GeoField-Kimi-K3.1-Pro-336E-GeoField-v1-LoRA

## Resumen

GeoField-Kimi-K3.1-Pro-336E-GeoField-v1-LoRA es un adaptador LoRA de rango 16 publicado por LuminaryAnalytics sobre el modelo base Kimi-K3.1-Pro-E8RM13-Coder-336E, una variante MoE de 93 capas y 336 expertos derivada de un modelo de origen de 2,8 billones de parametros. El adaptador se entrena directamente sobre bytes GGUF comprimidos en formato nativo E8RM13, E8G2, Q4_0 y Q8_0, lo que permite ajustar el modelo sin descomprimir los pesos a precision completa.

Su relevancia radica en que demuestra un flujo de RLVR (refuerzo con recompensa verificable) sobre un MoE de gran escala congelado en una unica GPU NVIDIA B300 de 288 GB de HBM3e, con un pico de 262,0 GB de VRAM durante el entrenamiento y sin errores de memoria. El resultado es un adaptador de 249 MiB (261 MB) compatible con `llama.cpp --lora` que mejora el rendimiento del modelo base en tareas de programacion agentica en Python, JavaScript y Rust, pasando de 13/16 a 15/16 en el conjunto Polyglot-16.

El adaptador esta pensado para integrarse en un servidor `llama-server` ya existente del modelo base, por lo que su uso practico requiere disponer de los pesos completos del modelo Kimi-K3.1-Pro-E8RM13-Coder-336E y de hardware con capacidad suficiente para cargarlos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre MoE transformer de 93 capas y 336 expertos (arquitectura base `kimi-k31`) |
| Parametros totales | 130.436.096 parametros entrenables en el adaptador (el modelo base no se cuantifica en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en el adaptador; el ejemplo de despliegue usa `-c 65536` |
| Tipos de cuantizacion | GGUF nativo E8RM13, E8G2, Q4_0 y Q8_0 en el modelo base; adaptador en GGUF y bf16 (PyTorch) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`llama.cpp --lora`) y PyTorch state dict (`.pt`, bf16) |

Datos adicionales del adaptador: rango `r=16`, `alpha=32.0`, 645 objetivos en la columna densa, 1.290 tensores en el state dict de PyTorch, tamano del repositorio 1,0 GB.

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo base MoE con arquitectura `kimi-k31`, de 93 capas y 336 expertos, descrito por el autor como un MoE "carved" de origen 2,8T. El entrenamiento se realiza sobre los bytes GGUF comprimidos del modelo base congelado, empleando un motor propio de dequantizacion bit-exacta para E8RM13 y E8G2, un mecanismo de atencion KDA por chunks con `bmm` desplazado por punto medio y un LatentMoE con tres `bmm` por lote. El adaptador afecta a 645 objetivos de la columna densa con rango 16.

El proceso de entrenamiento tiene dos fases. La fase Stage B2 ("Carve-and-Heal") es un ajuste supervisado (SFT) que produce el adaptador intermedio `GeoField-Kimi-K3.1-Pro-336E-B2-Heal-LoRA.gguf`. La fase Stage B3 aplica RLVR con el algoritmo DAPO sobre el adaptador SFT, dando lugar al adaptador final `GeoField-Kimi-K3.1-Pro-336E-GeoField-v1-LoRA.gguf`. Todo el entrenamiento se ejecuto en una unica NVIDIA B300 (288 GB HBM3e), con 226,4 GB de carga del modelo base y 262,0 GB de pico de VRAM. Antes de cualquier paso de gradiente se verifico la paridad exacta entre el motor PyTorch congelado y el `llama-server` en vivo (top-1 siguiente token `414 == 414`, `top1_match: true`).

## Capacidades

- Generacion de codigo en Python, JavaScript y Rust, con resultados verificados en el conjunto Polyglot-16 (8/8 en Python, 3/4 en JavaScript, 4/4 en Rust).
- Razonamiento agentico multi-turno: el adaptador esta orientado a tareas de programacion agentica con un promedio de 4,50 turnos por tarea.
- Lecturas paralelas de ficheros: 100,0% de exito en la categoria "Parallel Reads" del conjunto de evaluacion.
- Resistencia a distractores: 0 distractores activados en las evaluaciones registradas.
- Finalizacion limpia: 15/16 paradas limpias ("Clean Stops") y 0 desperdicio posterior al exito ("Post-Pass Waste").
- Modo de razonamiento configurable mediante `--reasoning-format auto` y `--chat-template-kwargs '{"thinking_effort":"low"}'` en `llama-server`.
- Soporte de plantilla de chat Jinja (`--jinja`) en el servidor de inferencia.
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.

## Casos de uso

- Programacion agentica en Python: el adaptador alcanza 8/8 en el conjunto Polyglot-16 de Python, por lo que es adecuado para tareas de generacion y correccion de codigo Python dentro de un bucle agentico con `llama-server` y la plantilla de chat Jinja.
- Programacion de sistemas en Rust: con 4/4 tareas resueltas en exactamente 4 turnos cada una, el adaptador encaja en flujos de generacion de codigo Rust donde se requiere convergencia rapida y sin desperdicio de turnos.
- Desarrollo frontend en JavaScript: aunque con 3/4 (75%), el adaptador mejora en 25 puntos porcentuales al modelo base, por lo que es util en pipelines de generacion de codigo JavaScript con verificacion posterior.
- Agentes de lectura paralela de repositorios: el 100,0% de exito en "Parallel Reads" lo hace adecuado para agentes que deben inspeccionar varios ficheros simultaneamente antes de proponer cambios.
- Entornos con distractores: con 0 distractores activados en las evaluaciones, el adaptador es apropiado para tareas donde el contexto incluye informacion irrelevante o ficheros no relacionados.
- Reanudacion de entrenamiento RLVR: los state dicts de PyTorch (`kimi_336e_geofield_v1_lora.pt` y `kimi_336e_b2_heal_lora.pt`, bf16, 130,4M parametros) permiten continuar la fase Stage B3 de RLVR sobre el adaptador.
- Despliegue en Mac Studio de 256 GB o superior: el ejemplo de arranque de `llama-server` con `--lora` esta pensado para Apple Silicon con 256 GB o mas de memoria unificada, ademas de NVIDIA B300.

## Benchmarks y rendimiento

Resultados del conjunto held-out Polyglot-16 (Python / JavaScript / Rust, `llama-server` en vivo):

| Modelo / checkpoint | Total pass | Clean stops | Python | JavaScript | Rust | Parallel reads | Distractores | Post-pass waste | Turnos medios |
|---|---|---|---|---|---|---|---|---|---|
| Kimi-336E v2 baseline (`p=1.0`, sin LoRA) | 13/16 (81,25%) | no disponible | 7/8 | 2/4 | 4/4 | no disponible | 0 | 0 | no disponible |
| Stage B2 ("Carve-and-Heal", solo SFT) | 12/16 (75,00%) | 12/16 | 6/8 | 3/4 | 3/4 | 100,0% | 0 | 0 | 3,88 |
| GeoField-Kimi-v1 (Stage B2 + B3 DAPO-RLVR) | 15/16 (93,75%) | 15/16 | 8/8 (100%) | 3/4 (75%) | 4/4 (100%) | 100,0% | 0 | 0 | 4,50 |

Ganancia total de +12,50 puntos porcentuales sobre el baseline Kimi-336E v2 (13/16 a 15/16). Verificacion de paridad exacta: `top1_match: true` (`414 == 414`). Prueba de deriva cero: `49 - 35 + 1 = 15` con el adaptador cargado via `--lora`.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- El adaptador por si solo ocupa 249 MiB (261 MB) en GGUF y el repositorio completo 1,0 GB, pero la inferencia requiere cargar el modelo base Kimi-K3.1-Pro-E8RM13-Coder-336E completo (16 ficheros GGUF, segun el ejemplo `-00001-of-00016.gguf`).
- Entrenamiento: una unica NVIDIA B300 (288 GB HBM3e), con 226,4 GB de carga del modelo base y 262,0 GB de pico de VRAM.
- Inferencia: el ejemplo de arranque apunta a Apple Silicon Mac Studio de 256 GB o superior y a NVIDIA B300.
- Cabe en GPU de consumo: no disponible; el modelo base es un MoE de gran escala y no se indica compatibilidad con GPU de consumo.
- Opciones de despliegue: `llama-server` con `--lora`, `-ngl 999`, `-fa on`, `-c 65536`, `--jinja`, `--reasoning-format auto` y `--chat-template-kwargs '{"thinking_effort":"low"}'`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento Polyglot-16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi-K3.1-Pro-E8RM13-Coder-336E (base) | no disponible (MoE 336 expertos, origen 2,8T) | no disponible | 13/16 (81,25%) | no disponible en la informacion | modelo base referenciado |
| GeoField-Kimi-K3.1-Pro-336E-B2-Heal-LoRA (Stage B2) | 130,4M entrenables (LoRA r=16) | no disponible | 12/16 (75,00%) | MIT | incluido en el repositorio |
| GeoField-Kimi-K3.1-Pro-336E-GeoField-v1-LoRA (final) | 130,4M entrenables (LoRA r=16) | no disponible | 15/16 (93,75%) | MIT | incluido en el repositorio |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no es un modelo autonomo: requiere los pesos completos del modelo base Kimi-K3.1-Pro-E8RM13-Coder-336E para funcionar.
- El rendimiento en JavaScript es del 75% (3/4), inferior al de Python y Rust (100% en ambos).
- El numero de descargas y likes del repositorio es 0, lo que indica que no hay validacion externa de la comunidad.
- La evaluacion se limita a 16 tareas (Polyglot-16), una muestra pequena que no permite extrapolar a otros dominios.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni tool calling.
- La licencia MIT permite uso comercial, pero al depender del modelo base conviene verificar la licencia de este ultimo, que no se detalla en la informacion disponible.
- El alcance del recuento de parametros no esta verificado; no deben inferirse tamanos de pesos ni requisitos de VRAM a partir de el.
- El despliegue de referencia asume hardware de gran capacidad (B300 o Mac Studio de 256 GB o mas); no hay datos de funcionamiento en GPU de consumo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LuminaryAnalytics/GeoField-Kimi-K3.1-Pro-336E-GeoField-v1-LoRA
- Codigo fuente (motor, dequantizadores E8RM13/E8G2, KDA, LatentMoE y pipeline RLVR): https://github.com/LA-Rich/GeoField
- Modelo base referenciado: LuminaryAnalytics/Kimi-K3.1-Pro-E8RM13-Coder-336E (no se proporciona URL directa en la informacion disponible)
