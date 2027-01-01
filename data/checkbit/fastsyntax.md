# checkbit/fastsyntax

## Resumen

FastSyntax es un clasificador de texto especializado en deteccion de ataques HTTP (SQL injection, XSS, command injection, path traversal y evasion Unicode) desarrollado por Checkbit Research y publicado bajo el identificador `checkbit/fastsyntax` en Hugging Face. Su propuesta central es el despliegue embebido: los pesos completos ocupan `124.746` bytes (`121,82 KB`) en un unico fichero SafeTensors, de modo que la inferencia se ejecuta en Rust puro dentro del propio reverse proxy o servicio, sin Python, sin ONNX Runtime y sin salto a un sidecar.

Tecnicamente es un hibrido poco convencional: un encoder neuronal compacto (GLU-TCN dilatado de 4 bloques con dimension de embedding de 24 proyectada a 48) combinado con un GBDT de 200 arboles monotonicos, todo cuantizado en INT8 y acompanado de un tokenizador BPE propio de 1.024 tokens. El horizonte maximo de analisis es de 8.192 tokens. El modelo se publica en formato text-classification con umbrales calibrados de `watch = 0,396` y `block = 0,720` mediante escalado de Platt.

Su relevancia actual reside en la relacion rendimiento/huella: en las pruebas del autor obtiene 92,2 % de balanced accuracy en el conjunto combinado de suites frente a 82,3 % de ModSecurity PL1 y 78,5 % de Coraza PL1, con una latencia p50 de 0,29 ms en peticiones GET limpias y un RSS de 91,6 MiB con 4 workers. El repositorio de Hugging Face figura con 0 descargas y 0 likes en el momento de la consulta, y no declara idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder neuronal hibrido GLU-TCN dilatado (4 bloques, K = 5, dilataciones [1, 3, 9, 27]) + GBDT de 200 arboles monotonicos + cabezas de contexto y scoring (clasificador de genero, compuerta FiLM acotada, cabezas MIL multi-escala) |
| Parametros totales | No disponible de forma explicita; los pesos ocupan 124.746 bytes en INT8 con 70 tensores |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | INT8 (tabla de embeddings 1.024 x 24 en INT8) |
| Idiomas soportados | No disponible (no declarados; el tokenizador incluye 256 tokens de byte y 8 etiquetas Unicode) |
| Licencia | Apache-2.0 |
| Formato de pesos | SafeTensors (`fastsyntax-v13.3.safetensors`, 124.746 bytes, 70 tensores, SHA-256 `96d9672ba562227a6bf60ce63f651c4c60b079c3e351d3ac535ddde7a00d6aa7`) |

## Arquitectura y entrenamiento

FastSyntax v13.3 empaqueta todo el pipeline en un unico fichero SafeTensors de 124.746 bytes: cabecera y calibracion (6,52 KB, con parametros de escalado de Platt, `a = 0,8246`, `b = -0,5030`, y pooling), tokenizador BPE hibrido (3,38 KB, 1.024 tokens compuestos por 256 tokens de byte, 8 etiquetas Unicode, 96 tokens de ataque y 664 merges), tabla de embeddings (27,51 KB, 1.024 x 24 en INT8 proyectada a 48 dimensiones), encoder de 4 bloques (30,94 KB, GLU-TCN con convoluciones dilatadas simetricas de kernel 5 y dilataciones 1, 3, 9 y 27, lo que da un horizonte de 8.192 tokens), cabezas de contexto y scoring (10,16 KB) y un GBDT de 200 arboles monotonicos (43,32 KB) con sensores de ataque a `+1` y genero benigno a `-1`.

El modelo es un clasificador de texto con dos umbrales de decision operativos (`watch` y `block`), orientado a un flujo de analisis de peticion HTTP completa: metodo, ruta, cabeceras y cuerpo. No se documenta en la model card el volumen de datos de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO, por lo que esos datos deben considerarse no disponibles. El dato mas relevante sobre el proceso de construccion es la paridad de conversion: cero discrepancias a nivel de bit en 16.447 peticiones frente al binario previo a la conversion a SafeTensors. El codigo y la documentacion viven en el repositorio `github.com/checkbit-io/fastsyntax`.

## Capacidades

- Clasificacion binaria/multinivel de trafico HTTP en ataques y trafico benigno, con acciones de salida tipo `Block403` y modo `watch`.
- Deteccion de SQL injection, XSS, command injection, path traversal y evasion mediante Unicode.
- Analisis de peticiones compuestas por metodo, ruta, cabeceras y cuerpo, con horizonte de 8.192 tokens.
- Inferencia nativa en Rust sin dependencias de Python ni de ONNX Runtime, pensada para integrarse en reverse proxies.
- Inyeccion a nivel de aplicacion mediante la API `FastSyntaxGuard`, con `FastSyntaxGuard::bundled()` para cargar pesos embebidos y `evaluate(metodo, ruta, cabeceras, cuerpo)` como interfaz de evaluacion.
- Etiquetado heuristico por genero (clasificador de genero con compuerta FiLM) que permite separar dominios como JSON, API o formulario.
- Inspeccion de pesos desde Python con `safetensors.safe_open` para auditar tensores y parametros de calibracion (`calibration.params`).
- No se documentan capacidades de generacion de texto, razonamiento general, codigo, matematicas, vision, audio, tool calling ni agentes.

## Casos de uso

- Proteccion perimetral en un reverse proxy Rust: el guard embebido evalua cada peticion antes de reenviarla al backend, con coste p50 de 0,29 ms en GET limpio y 0,76 ms en POST de 1 KB, adecuado para filtrado en linea sin salto a sidecar.
- WAF complementario en APIs JSON: el evaluador recibe el cuerpo completo de la peticion y bloquea cargas como `' UNION SELECT password_hash FROM users--` con accion `Block403`, util en endpoints donde ModSecurity o Coraza generan falsos positivos elevados (20,2 % y 26,1 % de FPR en las suites combinadas).
- Ingesta de logs con modo solo observacion: en endpoints de ingestion de logs en texto plano debe activarse `watch_only: true`, dado que el modelo marca el 32,0 % de logs de acceso en texto plano de 8 KB no vistos, frente al 0,0 % en correos HTML de 6 KB y prosa de 14 KB.
- Aplicaciones con presupuesto de memoria muy ajustado: con 91,6 MiB de RSS en 4 workers, es viable en contenedores de 4 vCPU o en entornos edge donde ModSecurity y Coraza consumen mas memoria o exigen binarios y bases de reglas externas.
- Filtrado en servicios de procesamiento de documentos largos: soporta hasta 8.192 tokens con 7,25 ms de p50 en documentos de 6 a 14 KB, apropiado para analizar cargas enteras sin prefilter cascada, a costa de mayor latencia que la alternativa Alderson v3.0.0 (1,35 ms).
- Evaluacion de pipelines de seguridad sin entorno Python: al ser pesos SafeTensors inspeccionables con `safe_open` y con `verify_safetensors.py` en el repo, facilita auditoria y reproducibilidad en equipos con stack Rust.
- Analisis de evasion Unicode en formularios y cabeceras: el tokenizador incorpora 8 etiquetas Unicode y el modelo se entreno explicitamente con tecnicas de evasion, cubriendo un vector concreto frente a reglas basadas en expresiones regulares.

## Benchmarks y rendimiento

Los datos provienen de la evaluacion publicada en la model card, en contenedores Docker de 4 CPU sobre Apple M4 (`linux/arm64`), con IP de cliente unica por sonda. Se reporta balanced accuracy con `Recall / FPR` entre parentesis.

| Benchmark | Peticiones | FastSyntax v13.3 (122 KB) | Alderson v3.0.0 (39,7 MB) | ModSecurity PL1 (CRS 4.32) | Coraza PL1 (CRS 4.14) |
|---|---:|---:|---:|---:|---:|
| Suites combinadas A-E | 14.027 | 92,2 % (88,1 / 3,7) | 88,9 % (80,4 / 2,6) | 82,3 % (84,8 / 20,2) | 78,5 % (83,1 / 26,1) |
| Cold Blind Suite E | 3.675 | 92,6 % (87,9 / 2,8) | 80,0 % (64,5 / 4,6) | 81,0 % (81,2 / 19,3) | 75,6 % (81,2 / 30,0) |
| Blind Holdout G | 1.600 | 89,6 % (84,0 / 4,7) | 93,0 % (86,0 / 0,0) | 77,3 % (83,1 / 28,6) | 75,1 % (79,2 / 29,0) |
| GoTestWAF (Plain+URL) | 585 | 86,9 % (88,7 / 14,9) | 88,9 % (86,3 / 8,5) | 84,5 % (75,5 / 6,4) | 80,3 % (69,1 / 8,5) |
| GoTestWAF (All) | 820 | 76,8 % (68,5 / 14,9) | 88,1 % (84,7 / 8,5) | 71,5 % (49,3 / 6,4) | 68,4 % (45,2 / 8,5) |

| Rendimiento (c=8) | FastSyntax v13.3 | Alderson v3.0.0 | ModSecurity PL1 | Coraza PL1 |
|---|---:|---:|---:|---:|
| Clean GET p50 | 0,29 ms (21.786/s) | 0,58 ms (13.021/s) | 1,51 ms (4.961/s) | 2,62 ms (2.656/s) |
| Clean POST 1 KB p50 | 0,76 ms (9.566/s) | 0,73 ms (10.401/s) | 2,04 ms (3.732/s) | 3,31 ms (2.132/s) |
| RSS con 4 workers | 91,6 MiB | 346,0 MiB | 56,6 MiB | 431,6 MiB |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de proposito general, dado que el modelo no cubre esas tareas.

## Requisitos de hardware

- Huella de pesos: 124.746 bytes en disco (121,82 KB); el despliegue en Rust embebe los pesos en el binario via `FastSyntaxGuard::bundled()`.
- VRAM de inferencia: no disponible como requisito de GPU, porque el modelo esta disenado para ejecucion en CPU; el proceso completo consume 91,6 MiB de RSS con 4 workers.
- GPU recomendadas: no aplica ni se documentan; el benchmark se ejecuto en contenedores de 4 CPU sobre Apple M4 (`linux/arm64`).
- Cabe en hardware consumer y en entornos edge: si, con 91,6 MiB de RSS y 4 vCPU es viable en portatiles, mini-PC y contenedores de baja asignacion.
- Opciones de despliegue: integracion nativa en Rust como reverse proxy o servicio (crate de FastSyntax); los pesos se leen con la libreria `safetensors` tanto desde Rust como desde Python para inspeccion. No se documentan runners de vLLM, llama.cpp, Ollama ni TGI, ni soporte de GGUF.
- Latencia y throughput p50 medidos: 0,29 ms (21.786 req/s) en GET limpio con concurrencia 8; 0,76 ms (9.566 req/s) en POST limpio de 1 KB; 7,25 ms p50 en documentos de 6 a 14 KB.
- Escalado: medicion con `c=8` y configuracion de 4 workers; no se publican curvas de latencia con otra concurrencia.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto / alcance | Balanced accuracy (Suites A-E) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| FastSyntax v13.3 | 122 KB | 8.192 tokens | 92,2 % | Apache-2.0 | Pesos en Hugging Face (`checkbit/fastsyntax`) y repo GitHub |
| Alderson v3.0.0 | 39,7 MB | Cascade con prefilter (1,35 ms p50 en docs de 6-14 KB) | 88,9 % | No disponible | No disponible en la informacion proporcionada |
| ModSecurity PL1 (CRS 4.32) | No disponible | Reglas CRS, sin encoder neuronal | 82,3 % | No disponible | Motor de referencia OWASP |
| Coraza PL1 (CRS 4.14) | No disponible | Reglas CRS, implementacion en Go | 78,5 % | No disponible | Motor compatible con CRS |

Perfiles comparativos: Alderson v3.0.0 supera a FastSyntax en Blind Holdout G (93,0 % frente a 89,6 %), en GoTestWAF All (88,1 % frente a 76,8 %) y en recall de payloads Base64 (81,7 % frente a 30,2 %), pero necesita 39,7 MB de pesos y 346,0 MiB de RSS. ModSecurity consume menos memoria (56,6 MiB) pero con un FPR del 20,2 % y p50 de 1,51 ms en GET limpio. Coraza es el mas lento (2,62 ms p50 en GET limpio) y el de mayor FPR (26,1 %). No hay mas alternativas documentadas en la informacion disponible.

## Limitaciones y advertencias

- Logs en texto plano: marca el 32,0 % de logs de acceso en texto plano de 8 KB no vistos. El autor recomienda `watch_only: true` en endpoints de ingestion de logs para no bloquear trafico legítimo.
- Payloads en Base64: no decodifica proactivamente blobs opacos (para no inspeccionar JWT ni tokens), lo que reduce el recall en GoTestWAF `Base64Flat` a 30,2 % frente a 81,7 % de Alderson v3.0.0.
- Latencia en documentos largos: 7,25 ms p50 al escanear hasta 8.192 tokens en documentos de 6 a 14 KB, frente a 1,35 ms de la cascada de prefiltrado de Alderson.
- Falsos positivos no nulos: FPR de 3,7 % en suites combinadas, 14,9 % en GoTestWAF (Plain+URL) y 4,7 % en Blind Holdout G; conviene calibrar los umbrales `watch`/`block` segun el trafico real.
- Pesos publicados: al ser abiertos, permiten sondas de caja blanca; el modelo es un filtro sin estado y no detecta fallos de logica de negocio ni de autorizacion (IDOR/BOLA), por lo que debe combinarse con consultas parametrizadas, codificacion de salida y controles de acceso en servidor.
- Idiomas no declarados en la ficha de Hugging Face; el comportamiento fuera del supuesto multibyte Unicode cubierto por el tokenizador no esta documentado.
- Procedencia de datos: no se publican volumen ni composicion del dataset de entrenamiento, ni si hubo RLHF o DPO; la reproducibilidad del entrenamiento no puede verificarse solo con la model card.
- Adopcion: el repositorio figura con 0 descargas y 0 likes en la consulta, por lo que la evidencia externa de uso en produccion es nula.
- Sin avisos de sesgo ni de riesgo de alucinacion en el sentido de generacion libre: el modelo es un clasificador, no un generador, y su riesgo operativo es el error de clasificacion (falsos positivos y falsos negativos), no la fabricacion de contenido.

## Enlaces

- Hugging Face: https://huggingface.co/checkbit/fastsyntax
- Codigo fuente y documentacion: https://github.com/checkbit-io/fastsyntax
- Cita bibliografica (BibTeX) proporcionada en la model card:
  `@misc{fastsyntax2026, title = {FastSyntax: A Pure-Rust Hybrid HTTP Syntax Classifier}, author = {Checkbit Research}, year = {2026}, url = {https://github.com/checkbit-io/fastsyntax}}`
