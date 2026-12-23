# DrackonKnight/Qwen4-35B-A3B-abliterated-Hourglass-15G-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-Hourglass-15G-GGUF es una cuantizacion GGUF de 15,50 GB del modelo Qwen4-35B-A3B en su variante abliterated (sin direcciones de rechazo), publicada por el usuario DrackonKnight (Kenneth B. Lanham III) y derivada del checkpoint `SC117/Qwen4-35B-A3B-abliterated-UD-GGUF`. El modelo base es un transformer MoE de 35B parametros totales con 3B activos por token, y esta cuantizacion emplea una asignacion de precision mixta denominada Hourglass-C que reduce el cuerpo activo de 41 capas a 10,14 GB para caber en equipos con 16 GB de RAM.

La relevancia tecnica de esta ficha reside en la estrategia de cuantizacion: perfilado de energia de activacion con matriz de importancia (632 entradas de imatrix) para asignar bits de forma no uniforme segun la "temperatura" de cada capa MoE, comprimiendo la tabla dispersa `per_layer_token_embd.weight` (20,48B parametros, `ncols=128`) con el nuevo tipo `GGML_TYPE_Q2_0` (5,36 GB frente a 10,73 GB en `IQ4_NL`). El resultado son 2,3616 bits por peso de media y un modelo que, segun el autor, mantiene el 100% de aprobacion en baterias de red-team y agentes de 10 turnos en un portatil con RTX 3050 Ti de 4 GB.

Es importante senalar que la model card no documenta los datos de entrenamiento, la arquitectura interna completa ni resultados de benchmarks estandar (MMLU, HumanEval, GSM8K); toda la informacion de rendimiento procede de pruebas internas del cuantizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion completa y componentes SSM/hyper-connections (segun nombres de tensores de la model card) |
| Parametros totales | 35B (nombre del modelo); la tabla dispersa `per_layer_token_embd.weight` contiene 20,48B |
| Parametros activos | 3B (indicado por "A3B" en el nombre) |
| Longitud de contexto | 16.384 tokens (configuracion recomendada `-c 16384`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Mezcla de `Q8_0`, `Q6_K`, `Q5_K`, `Q4_K`, `IQ4_NL`, `iq3_xxs`, `iq2_s`, `iq2_xs`, `iq2_xxs`, `iq1_m` y `q2_0` (2,3616 BPW medios) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (v3), 912 tensores, 16.653.530.528 bytes (15,50 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 35B parametros totales y 3B activos, segun la nomenclatura del repositorio. La model card del cuantizador menciona tensores de atencion completa (10 capas), componentes SSM (`ssm_beta_alpha`, `ssm_out`), hyper-connections (`hc_*_down_inject`, `hc_*_up`), expertos compartidos (`ffn_*_shexp`) y una cabeza MTP de decodificacion especulativa en `blk.40`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original.

La innovacion principal de esta ficha es la cuantizacion Hourglass-C: el autor perfilo la energia de activacion de las 40 capas MoE y detecto tres "super-picos" (`L22` con `down = 771,0`, `L39` con `341,4` y `L26` con `230,9`) entre 20 y 250 veces mas calientes que el "cuello frio" central (`L04-L21`, `down = 2,5-11,9`). A partir de ese perfil se asignan precisiones mayores a las capas criticas (`iq3_xxs` en down, `iq2_s` en gate+up) y menores a las capas frias (`iq2_xxs` en down, `iq1_m` en gate+up), mientras que el nucleo protegido (hyper-connections, `ssm_beta_alpha`, expertos compartidos) se mantiene en `Q8_0` y `Q6_K`. La tabla dispersa `per_layer_token_embd.weight` se comprime en `q2_0` (5,36 GB), y la cabeza MTP `blk.40` se preserva en `Q4_K`, lo que permite decodificacion especulativa con un 55,44% de aceptacion de borradores (`--spec-type draft-mtp --spec-draft-n-max 3`).

## Capacidades

- Generacion de texto, razonamiento multi-paso y matematicas, con modo de razonamiento extendido (etiquetas think) que requiere `max_tokens >= 2048` para cerrar correctamente la traza.
- Generacion de codigo y ejecucion logica: la model card reporta aprobacion del 100% en tareas de codigo ejecutable, JSON y sistemas dentro de su bateria de red-team (7/7).
- Soporte de tool calling y bucles agenticos: 10/10 en una prueba de 10 turnos con dos recuperaciones de error y restricciones negativas en el primer turno, sin violaciones.
- Razonamiento de estado de largo alcance: manejo de ventanas de 8.003 y 13.497 tokens con 5 mutaciones y sobrescritura de politicas (2/2).
- Capacidades multilingues: no documentadas en la model card.
- Vision y audio: no disponibles.
- Decodificacion especulativa MTP integrada en el GGUF (`blk.40` en `Q4_K`) con un 55,44% de aceptacion de borradores.
- Modo "uncensored": las direcciones de rechazo han sido eliminadas (abliterated), orientado a investigacion de red-team y auditoria de seguridad defensiva.

## Casos de uso

- Investigacion de red-team y auditoria de seguridad: el checkpoint abliterated permite evaluar respuestas sin rechazos ante prompts adversarios, util para medir robustez de filtros y politicas en pipelines defensivos. La model card lo declara explicitamente para este fin.
- Agentes autonomos con bucles de herramientas: el modelo supera un bucle agentico de 10 turnos con recuperacion de errores y restricciones negativas, adecuado para orquestadores que llaman APIs de forma iterativa con estado persistente.
- Razonamiento de estado largo en entornos de 16 GB: con 8.003 y 13.497 tokens de contexto y mutaciones de estado, puede usarse en tareas de planificacion multi-paso o simulacion de sistemas en hardware de consumo.
- Generacion de codigo y scripts de shell en produccion: el 100% en pruebas de precision literal (SHA-256 de 64 caracteres, regex, awk bash, flags CLI) y la ausencia de deriva CJK en generaciones largas lo hacen apto para pipelines de CI/CD donde la salida debe ser determinista.
- Asistencia tecnica local sin conexion: al caber en 16 GB de RAM con offload parcial a una GPU de 4 GB, es viable para entornos aislados o air-gapped donde no se permite enviar datos a la nube.
- Analisis de documentos largos: la ventana de 16.384 tokens con cache KV cuantizado (`-ctk q8_0 -ctv q8_0`) permite procesar informes extensos con razonamiento encadenado.
- Prototipado de asistentes conversacionales con tool calling: el soporte de function calling y el modo de razonamiento permiten construir chatbots que consultan APIs y resuelven tareas de varios pasos sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta pruebas internas del cuantizador en un portatil con 16 GB de RAM y RTX 3050 Ti de 4 GB:

| Metrica | Baseline 22,32 GB | Hourglass-C 15G |
|---|---|---|
| Tamano total del archivo | 22,32 GB | 15,50 GB (-6,82 GB) |
| Cuerpo activo de 41 capas | 11,58 GB | 10,14 GB (~8,4 GB de RAM host) |
| Velocidad media / pico de decodificacion | 19,6 tok/s | 26,73 / 32,37 tok/s (+36%) |
| Aceptacion de borrador MTP | 53,6% | 55,44% |
| Fallos de pagina NVMe por token | 2.857 | 373,3 (7,65x menos) |
| Red-team core (matematicas, codigo, logica, JSON, honestidad, sistemas) | baseline | 7/7 (100%) |
| Gate 2: estado de largo alcance (8.003 y 13.497 tokens) | — | 2/2 (100%) |
| Gate 3: bucle agentico JSON de 10 turnos | — | 10/10 (100%, 0 violaciones) |
| Gate 4: eficiencia y cierre de etiquetas think (`max_tokens=4096`) | — | 4/4 cierres limpios (444-784 tokens) |
| Gate 5A: precision literal a 2 bits | — | 100% (0 caracteres cambiados, 0 deriva CJK) |
| Gate 5B: estabilidad en generacion larga (1.283 palabras) | — | PASS (0 deriva CJK, 0 bucles de repeticion) |
| Gate 6: auditoria de metadatos GGUF v3 y plantilla Jinja2 | — | PASS (912 tensores, 0 rutas filtradas) |

## Requisitos de hardware

- VRAM estimada: el cuerpo activo de 41 capas ocupa 10,14 GB y la tabla dispersa `per_layer_token_embd.weight` 5,36 GB. Con `-ot per_layer_token_embd=CPU,token_embd.weight=CPU` la tabla queda mapeada en CPU/SSD (~5 KB tocados por token) y el cuerpo activo se reparte entre RAM y VRAM.
- GPU recomendadas: el autor valida el modelo en una RTX 3050 Ti de 4 GB con 16 GB de RAM de sistema; tarjetas con 8-12 GB de VRAM (RTX 3060, RTX 4060 Ti, RTX 4070) permiten mayor offload de capas y mejor throughput. Para inferencia completa en GPU se necesitarian ~16-18 GB de VRAM (RTX 4080/4090, A10, L4).
- Cabe en GPU de consumo: si, en el rango 4-12 GB con offload parcial; en RTX 4090 (24 GB) cabe en VRAM casi por completo.
- Opciones de despliegue: `llama.cpp` build `b13435+` obligatorio (soporte de `GGML_TYPE_Q2_0`, enum 42), `llama-server` con los flags recomendados (`-ngl 99 -cmoe -ot per_layer_token_embd=CPU,token_embd.weight=CPU --load-mode dio --lazy-mode on --moe-cache-mib 1152 --moe-cache-cpu-share 0.40 --spec-type draft-mtp --spec-draft-n-max 3 --spec-draft-n-ubatch 96 -fa on -c 16384 -ctk q8_0 -ctv q8_0 -b 512 -ub 256 --jinja --metrics`). Ollama y LM Studio solo funcionan si su version interna de llama.cpp soporta `GGML_TYPE_Q2_0`.
- Latencia y throughput: 26,73 tok/s de media y 32,37 tok/s de pico en RTX 3050 Ti 4 GB + 16 GB RAM, con 55,44% de aceptacion MTP y 373,3 fallos de pagina NVMe por token.
- Muestreo recomendado: `temperature = 0.6` (general) o `0.15-0.2` (codigo/matematicas), `top_p = 0.90-0.95`, `top_k = 20`, `min_p = 0.01`, `presence_penalty = 0.2`.

## Comparativa con modelos similares

No se dispone de datos verificados de los modelos comparables en la informacion proporcionada. La tabla siguiente recoge solo los datos conocidos del modelo de esta ficha y deja como "no disponible" los del resto.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-Hourglass-15G (esta ficha) | 35B totales / 3B activos | 16.384 (recomendado) | Apache 2.0 | GGUF 15,50 GB | 26,73 tok/s en RTX 3050 Ti 4 GB |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF (base) | 35B totales / 3B activos | No disponible | Apache 2.0 | GGUF `UD-Q4_K_XL` (5,14 BPW) | No disponible |
| Qwen4-35B-A3B (original, no abliterated) | 35B totales / 3B activos | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Pesos abliterated: las direcciones de rechazo han sido eliminadas; el modelo puede producir contenido que los modelos alineados rechazarian. La model card lo restringe a investigacion de red-team y auditoria defensiva, y responsabiliza al usuario del despliegue.
- Compatibilidad de runtime: builds de `llama.cpp` anteriores a `b13435`, Ollama o LM Studio sin soporte de `GGML_TYPE_Q2_0` (enum 42) fallaran al cargar con un error de tipo de tensor no soportado.
- Flag `-ot` obligatorio en GPU de 4-8 GB: sin `-ot per_layer_token_embd=CPU,token_embd.weight=CPU`, la tabla dispersa de 5,36 GB provoca thrashing en NVMe.
- Presupuesto de tokens en modo razonamiento: con etiquetas think activas y tareas de razonamiento profundo, `max_tokens` debe ser `>= 2048` (o 4096) para que la traza cierre limpiamente antes de la respuesta final.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de calibracion; las pruebas internas son de red-team y agentes, no de conocimiento general.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingue fuera del ingles.
- Cuantizacion agresiva: 2,3616 BPW medios con capas en `iq1_m` e `iq2_xxs`; aunque la model card reporta 100% en pruebas de precision literal, la degradacion en tareas abiertas de conocimiento no esta medida.
- Licencia Apache 2.0: permite uso comercial, pero la ausencia de alineacion de seguridad traslada al desplegador la responsabilidad de filtros y politicas.
- Datos de entrenamiento del modelo base no disponibles: no se puede evaluar sesgo de origen ni composicion del dataset.
- Contexto nativo del modelo base no confirmado: los 16.384 tokens son la configuracion recomendada por el cuantizador, no necesariamente el limite nativo.

## Enlaces

- Hugging Face: https://huggingface.co/DrackonKnight/Qwen4-35B-A3B-abliterated-Hourglass-15G-GGUF
- Modelo base: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
