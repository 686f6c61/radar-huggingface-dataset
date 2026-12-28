# Ishu1519/PyraLM-50M-W1.58A8-BitDistill-RV1103

## Resumen

PyraLM-50M-W1.58A8-BitDistill-RV1103 es un experimento de destilación y cuantización ternaria creado por Ishu1519 sobre el modelo base EmotionMachine/PyraLM-50M, orientado a medir el límite práctico de un LLM de chat en un presupuesto de memoria de 13,5 MiB para el chip embebido Rockchip RV1103G1 (64 MiB de DDR2, Luckfox Pico Mini A). Se trata de un modelo de 50M de parámetros con tronco discreto W1.58A8 (pesos ternarios {-1, 0, +1} con escalas por fila) y adaptadores LoRA r=8 conmutables por un router neuronal de tres vías.

El resultado es un estudio de resultado negativo declarado explícitamente por el autor: el presupuesto de memoria se cumple (12,537 MiB proyectados a seq=256), pero la pila no alcanza el objetivo de fiabilidad (5/10 pruebas de sondeo superadas en evaluación simulada en PC con una RTX 4050). Por ello, el proyecto QUX usa el RV1103 para visión y cognición local determinista, y delega el lenguaje abierto a un host externo.

Su relevancia radica en documentar empíricamente los límites de los modelos ternarios de código abierto en el extremo edge (sub-13,5 MiB), con artefactos y curvas de recuperación publicados, para desarrolladores que evalúan TinyML, robótica embebida y cuantización BitNet en silicio de bajo consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con GQA (base: 20 capas, hidden 512, 8Q/2KV), tronco ternario W1.58A8 + LoRA r=8 por especialista + router neuronal de capa 16 |
| Parametros totales | Tronco discreto: 41.197.568 parametros (140 matrices); base PyraLM-50M: 50M |
| Parametros activos | No es MoE; el presupuesto activo incluye 1 especialista LoRA r=8 INT8 y un lm_head de vocabulario activo de 3.328 entradas |
| Longitud de contexto | 256 tokens en la evaluacion RV1103 (configuracion evaluada; base no especificada) |
| Tipos de cuantizacion | W1.58A8: pesos ternarios {-1, 0, +1} en formato de 5 trits empaquetados, escalas FP16 por fila, LoRA INT8, lm_head INT8 (vocabulario activo), KV cache K8V4 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt): tronco empaquetado, adaptadores LoRA y router en .pt; JSON de resultados |

## Arquitectura y entrenamiento

El modelo parte de EmotionMachine/PyraLM-50M (20 capas, dimensión oculta 512, GQA con 8 cabezas de consulta y 2 de clave/valor, embeddings de 16.384 entradas atadas) y lo lleva a un tronco completamente ternario W1.58A8 mediante destilación BitDistill en dos etapas. La etapa A ejecuta 1.000 pasos de QAT para recuperar la KL frente al profesor BF16: `avg_kl` pasa de 6,4818 a 0,4475 y la CE llega a 3,3944 (`edu_ce`) y 3,2528 (`pas_ce`), frente a 2,9114 del profesor BF16 (+0,3457 en modo discreto Mode 3, con L16 cos = 0,8956). Se corrigió un shock de Step-0 en `SubLN` (sesgo RMS de 9,9×–16,1× en `down_proj`) fijando `SubLN.weight = 1.0`.

La etapa B añade tres especialistas LoRA r=8 conmutables por un router de capa 16 en FP16 (33.411 parámetros, 99,58% de accuracy de validación): `s_reader` (mejor CE 0,4602, paso 302), `s_chat` (1,5992, paso 258) y `s_tech` (1,5340, paso 73). El presupuesto residente proyectado a seq=256 suma 13.145.963 bytes (12,537 MiB): 7,996 MiB de tronco ternario, 1,631 MiB de lm_head INT8, 1,301 MiB del LoRA activo, 0,931 MiB de caché K8V4, 0,157 MiB de `attn.gate_proj` FP16, 0,458 MiB de componentes no ternarios y 0,064 MiB de router, con 0,963 MiB de margen sobre el tope de 13,5 MiB.

## Capacidades

- Generación de texto sobre un vocabulario activo de 3.328 entradas, sin tokens OOV en el perfil evaluado.
- Enrutado de tres vías (lector, chat y técnico) mediante un clasificador neural de capa 16, con 99,58% de accuracy de validación.
- Conversación multiturno de horizonte corto (10 pruebas: 2 de fecha tipo Dolly y 8 de diálogo, tarjeta y resolución de problemas).
- Especialización técnica ligera mediante el adaptador `s_chat`/`s_tech`, conmutados por intercambio desde microSD (102,1 ms calculados).
- Inferencia en formato cuantizado ternario compatible con presupuestos de memoria de decenas de MiB.
- No hay soporte documentado de tool calling, agentes ni visión en este repositorio (la visión reside en otro componente del sistema QUX).

## Casos de uso

- Investigación de límites en edge LLM: reproducción del estudio de resultado negativo para calibrar qué tamaño y receta ternaria hace falta por debajo de 13,5 MiB antes de portar un motor de inferencia a C99.
- Diseño de arquitecturas robóticas híbridas: el experimento motiva el patrón QUX-OS, con el RV1103G1 ejecutando orquestación determinista, memoria persistente y visión en NPU, y delegando lenguaje abierto a un host.
- Prototipos de asistentes técnicos con vocabulario cerrado: con 3.328 entradas activas y adaptador `s_tech`, encaja en tareas acotadas (diagnóstico de sensores, lectura de tarjetas de estado) donde no se necesita lenguaje abierto.
- Evaluación de cuantización ternaria W1.58A8: las curvas Stage A (`avg_kl` 6,4818 → 0,4475) sirven como referencia de recuperación frente a un profesor BF16 en hardware de consumo.
- Banco de pruebas de routers especializados: el router de capa 16 (33.411 parámetros) es un componente reutilizable para conmutar especialistas LoRA en modelos pequeños.
- Docencia y reproducibilidad: los artefactos, transcripciones y JSON permiten auditar paso a paso el fallo de 5/10 sondeos y por qué la receta de 1.000 pasos no alcanza el objetivo.
- Simulación de presupuestos de memoria en dispositivos embebidos: el desglose byte a byte (12,537 MiB) sirve para planificar particiones de DDR2 en chips de 64 MiB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos publicados son internos del estudio, en evaluacion cuantizada simulada en PC (RTX 4050):

| Metrica | Valor |
|---|---|
| Stage A `avg_kl` (inicio → fin) | 6,4818 → 0,4475 (1.000 pasos) |
| Stage A `edu_ce` | 9,4169 → 3,3944 |
| Stage A `pas_ce` | 9,4374 → 3,2528 |
| Stage A Mode 3 discreto `pas_ce` | 3,2571 (+0,3457 frente a profesor BF16 2,9114) |
| Stage A L16 cos | 0,8956 |
| Router capa 16, accuracy de validacion | 99,58% (10/10 Oracle, 9/10 E2E; T6 mal enrutado a CHAT) |
| Suite de 10 sondeos greedy, aprobacion factual auditada | 5/10 estricta (6/10 automatizada por `p2_checks`; T8 con texto corrupto) |
| Presupuesto residente proyectado (seq=256) | 13.145.963 bytes = 12,537 MiB (+0,963 MiB de margen) |
| Intercambio SD calculado | 102,1 ms; streaming 0,50–0,69 tok/s (a partir de 13,36 MB/s medidos) |

## Requisitos de hardware

- VRAM/RAM estimada: 12,537 MiB residentes a seq=256 segun el reparto proyectado para el RV1103 (64 MiB DDR2, tope duro de 13,5 MiB de IA).
- GPU recomendadas: el estudio se ejecuto en evaluación en una RTX 4050; la inferencia física sobre RV1103 no se llevó a cabo (el experimento se detuvo en la puerta de falsificación Stage B antes del portado a C99).
- Cabe en GPUs de consumo: sí, un tronco de ~8 MiB de pesos ternarios empaquetados y adaptadores de ~1,3 MiB se mueven sin problema en cualquier GPU con unos pocos GB de VRAM; el coste real es de memoria de sistema en el dispositivo destino.
- Opciones de despliegue: .pt con PyTorch para evaluación simulada; no hay runtime on-chip publicado (ni llama.cpp, ni vLLM, ni Ollama). El siguiente paso declarado es QUX-OS con orquestación C99 y visión en NPU.
- Latencia y throughput: no medidos en silicio; los datos de 102,1 ms de intercambio y 0,50–0,69 tok/s son cálculos derivados de la lectura secuencial microSD de 13,36 MB/s, no tiempos de ejecución.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PyraLM-50M-W1.58A8-BitDistill-RV1103 | 50M base; 41,2M en tronco ternario | 256 (evaluado) | W1.58A8 + LoRA INT8 | MIT | Hugging Face (0 descargas, repo de 0,1 GB) |
| EmotionMachine/PyraLM-50M | 50M | No disponible | No disponible | No disponible | Hugging Face |
| BitNet b1.58 (referencia de la tecnica) | Escalas 700M a 3,9B | No disponible en esta fuente | Pesos ternarios | No disponible en esta fuente | Paper/repos publicos |
| QUX-OS (arquitectura resultado del estudio) | RV1103G1 + ESP32-S3 + host | N/A | C99 determinista + VSA | No disponible en esta fuente | GitHub del autor |

## Limitaciones y advertencias

- Resultado negativo declarado: solo 5/10 sondeos superados en auditoría humana estricta; el T6 se enruta mal (a CHAT) y el T8 produce texto corrupto ("100 nFlow reset-causeers").
- Horizonte de QAT: `avg_kl` seguía bajando en el paso 1.000 (0,4878 → 0,4475 entre 800 y 1.000); no se probaron horarios más largos ni otras recetas ternarias.
- Suite diagnóstica muy pequeña: 10 sondeos (2 de fecha y 8 de diálogo/tarjeta/troubleshooting), sobre vocabulario activo muy reducido (3.328 entradas).
- Evaluación simulada en PC (RTX 4050): no hay motor de inferencia C99 ejecutado en el RV1103; latencia de intercambio y tasas de streaming son cálculos basados en la tasa secuencial de microSD de 13,36 MB/s.
- Contexto de 256 tokens: insuficiente para tareas de razonamiento largo, recuperación documental o agentes multi-paso.
- Idiomas no documentados: no se especifica soporte multilingüe ni castellano.
- Riesgo de alucinación alto en un modelo de 50M sometido a destilación ternaria con CE final de ~3,25–3,39 frente a 2,9114 del profesor.
- Licencia MIT, sin restricciones comerciales declaradas, pero sin garantías ni avales del autor sobre el rendimiento en producción.
- Artefactos en .pt: no hay formatos GGUF ni safetensors publicados, lo que limita su integración directa en runtimes estándar.

## Enlaces

- Hugging Face: https://huggingface.co/Ishu1519/PyraLM-50M-W1.58A8-BitDistill-RV1103
- Modelo base: https://huggingface.co/EmotionMachine/PyraLM-50M
- Estudio completo, codigo y reporte LaTeX: https://github.com/Ishu1519/qux-rv1103-llm-boundary
- Arquitectura de produccion QUX-OS: https://github.com/Ishu1519/QUX-OS
