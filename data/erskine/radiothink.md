# erskine/RadioThink

## Resumen

RadioThink es un framework multimodal de lenguaje anclado en fisica con refinamiento activo de procesamiento digital de senales (DSP) sensible al coste, orientado a la estimacion ciega de parametros de radiofrecuencia (RF) y a la recuperacion coherente de subbandas de forma de onda. Lo desarrolla el autor de Hugging Face erskine y se distribuye como checkpoints de PyTorch (1,89 GB decimales / 1,76 GiB binarios en 153 archivos).

El sistema combina tres etapas: un codificador RF Transformer de 12 capas (`RadioMind`), una fusion cross-modal anclada en fisica (`RadioBridge`) sobre un backbone Qwen3-4B-Instruct-2507 adaptado con LoRA de rango 32, y una politica activa de DSP desacoplada (`RadioThink`) entrenada mediante GRPO con penalizacion de coste. La politica decide cuando activar una segunda pasada de zoom ciclostacionario o de enganche armonico por filtro emparejado, solo si la ganancia fisica esperada supera el coste de observacion.

Es relevante ahora porque aborda un problema practico de radio definida por software (SDR): la estimacion ciega de parametros y la recuperacion de forma de onda con presupuesto de observacion limitado, demostrando mejoras medibles frente a reglas de scheduling basadas en incertidumbre o aleatorias en conjuntos de datos archivisticos, SDR virtual y capturas reales con USRP B210.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: encoder RF Transformer de 12 capas (`RadioMind`) + fusion cross-modal sobre Qwen3-4B con LoRA rango 32 + bifurcacion de politica FFN en la capa 36 entrenada con GRPO |
| Parametros totales | No disponible (backbone base Qwen3-4B; tamano de repo 1,89 GB decimales) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (prefijo KV residente de 103 tokens; ventanas de 1024 muestras I/Q) |
| Tipos de cuantizacion | No disponible (checkpoints PyTorch en precision de entrenamiento) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`), 153 archivos de modelo y calibracion |

## Arquitectura y entrenamiento

`RadioMind` es un encoder RF Transformer de 12 capas (`runtime/encoder.pt`) preentrenado mediante destilacion latente enmascarada ciega con normalizacion unit-RMS sobre 32.498.390 ventanas I/Q complejas de 1024 muestras no solapadas, procedentes de siete corpus RF. El encoder se acompana de ramas de tokens de PSD logarítmica de Welch y de ciclostacionariedad por envolvente al cuadrado, generando 65 tokens temporales, 8 de PSD y 8 ciclicos (81 tokens RF suaves en total).

`RadioBridge` concatena esos 81 tokens RF con anclas de candidatos fisicos acotados en una primera pasada, dentro de un backbone Qwen3-4B adaptado con LoRA de rango 32, manteniendo una cache KV de prefijo residente de 103 tokens. La etapa `RadioThink` congela el tronco de lectura numerica supervisada y entrena una bifurcacion de politica aislada en la FFN de la capa 36 mediante Group-Relative Policy Optimization (GRPO) con penalizacion de coste, decidiendo si activar la segunda pasada de zoom ciclostacionario o de enganche armonico por filtro emparejado. El modelo base declarado incluye tambien `eye1patch/merlin` (binario base de 8,44 GB requerido por las variantes alojadas) y el dataset propio `erskine/RadioThink`.

## Capacidades

- Estimacion ciega de parametros RF (frecuencia, ancho de banda, tasa de simbolo u otros parametros fisicos segun el benchmark) con lectura numerica supervisada.
- Recuperacion coherente de forma de onda de subbanda.
- Procesamiento multimodal: tokens RF suaves (temporales, PSD y ciclostacionarios) fusionados con el backbone de lenguaje.
- Observacion activa y razonamiento multi-paso: la politica decide cuando refinar en una segunda pasada segun ganancia fisica esperada frente a coste de observacion.
- Integracion con radio definida por software y hardware USRP (capturas reales USRP B210 evaluadas).
- Control de variantes: `grpo` (politica activa por defecto), `sft` (lectura supervisada), `head`/`pair` (controles de politica), `frozen` (control con LLM congelado), `smallrf` (RadioThink-Lite de 3 capas, d=256) y `small` (control sin tokens RF, con soporte `--cpu`).
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponible (la modalidad adicional es senal RF, no imagen ni audio).

## Casos de uso

- Monitorizacion de espectro en SDR: el modelo estima parametros de portadoras desconocidas a partir de ventanas I/Q y activa refinamiento solo cuando la ganancia esperada justifica el coste, util en estaciones de escucha con presupuesto computacional limitado.
- Recuperacion de forma de onda en comunicaciones: reconstruye subbandas coherentes tras la estimacion, con correlacion de 0,8175-0,8178 en el conjunto Mixed-Source Single-Carrier bajo asignacion Exact-50%.
- Validacion en hardware real con USRP B210: las capturas reales (360 ventanas, 25 frames) muestran reduccion del error de estimacion de 0,4285 en primera pasada a 0,3028 con umbral de desarrollo, adecuado para bancos de pruebas de laboratorio.
- Investigacion en aprendizaje por refuerzo aplicado a DSP: la separacion entre tronco supervisado congelado y politica GRPO en la capa 36 permite estudiar politicas de observacion activa de forma aislada y reproducible.
- Simulacion de receptores virtuales: el conjunto Virtual SDR (4.096 ventanas, 64 receptores) permite evaluar estrategias de asignacion de presupuesto antes de desplegar en hardware.
- Desarrollo de pipelines de radio cognitiva: las variantes `smallrf` (3 capas, d=256) y `small` (sin tokens RF, con modo CPU) sirven como lineas base compactas para integrar estimacion RF en sistemas embebidos o entornos sin GPU.
- Reproduccion cientifica: el repositorio incluye `REPRODUCIBILITY.md`, `PROTOCOLS.md` y `RELEASE_MANIFEST.json`, lo que facilita replicar los experimentos de doble semilla con checkpoints sellados.

## Benchmarks y rendimiento

| Conjunto | Primera pasada (0%) | Cascada incertidumbre (50%) | Aleatorio equipresupuesto (50%) | RadioThink-4B (Exact-50%) | RadioThink-4B (Dev-Threshold) |
|---|---|---|---|---|---|
| Error est. parametros, Archival CSPB (2.400, 1.251 grupos) | 0,3678 | 0,2730 | 0,2927 | 0,2677 | 0,2631 |
| Error est. parametros, Virtual SDR (4.096, 64 RX) | 0,3737 | 0,3064 | 0,2945 | 0,2699 | 0,2289 |
| Error est. parametros, USRP B210 (360, 25 frames) | 0,4285 | 0,3699 | 0,3521 | 0,3221 | 0,3028 |
| Correlacion recuperacion subbanda, Mixed-Source Single-Carrier (1.200, 637 grupos) | 0,7776 | 0,7950 | 0,7985 | 0,8175 | 0,8178 |
| Correlacion recuperacion subbanda, Virtual SDR (4.096, 64 RX) | 0,7292 | 0,7570 | 0,7565 | 0,7800 | 0,7830 |

Nota: el conjunto Mixed-Source Single-Carrier comprende 74 ventanas derivadas de RadioML (0,9471 a 0,9836 bajo asignacion global Exact-50%) y 1.126 ventanas generadas con RRC (0,7664 a 0,8066). No se han publicado resultados de benchmarks de proposito general (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo de checkpoints ocupa 1,89 GB decimales y las variantes completas requieren el binario base `eye1patch/merlin` de 8,44 GB, por lo que se necesita al menos espacio y memoria para el backbone Qwen3-4B mas ese binario.
- GPU recomendadas: no disponible; por el tamano del backbone (4B) y el binario base, cabria esperar GPU de datacenter (A100, H100) o consumer de gama alta (RTX 4090), pero el autor no publica requisitos.
- Cabe en consumer GPU: solo la variante `small` soporta `--cpu`; las variantes `smallrf` (3 capas, d=256) son compactas, pero no se especifica VRAM minima.
- Opciones de despliegue: checkpoints PyTorch con `run.py --model ...` del repositorio de codigo; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RadioThink | Fusion RF-LLM con politica DSP activa GRPO | Backbone Qwen3-4B + encoder 12 capas | No disponible | Apache-2.0 | Hugging Face (descargas: 0, likes: 0; publicado 2026-12-22) |
| Qwen3-4B-Instruct-2507 | LLM de proposito general (base del finetune) | 4B | No disponible en la ficha | No disponible en la ficha | Publico en Hugging Face |
| eye1patch/merlin | Binario base declarado como dependencia (8,44 GB) | No disponible | No disponible | No disponible | Hugging Face |
| RadioML como referencia de datos | Dataset clasico de modulacion RF (no modelo) | N/A | N/A | N/A | Publico |

No se dispone de modelos comparables directamente en la misma tarea (estimacion ciega de parametros RF con politica activa DSP) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo muy reciente (creado el 22 de diciembre de 2026) con 0 descargas y 0 likes: ausencia de validacion independiente por la comunidad.
- Los benchmarks se limitan a tareas de RF; no hay evaluacion de capacidades generales de lenguaje, sesgos o alucinacion.
- Requiere el binario base `eye1patch/merlin` (8,44 GB) para todas las variantes salvo `small`, lo que anade complejidad de despliegue y dependencia de un tercero.
- La variante `small` omite la rama RF de 81 tokens y depende de estimadores fisicos externos (`upstream/v4/`) o de caracteristicas analiticas `t4phy41`; no es equivalente al sistema completo.
- Idiomas soportados no disponibles: no se puede asumir calidad multilingue.
- Riesgo de alucinacion en la lectura numerica: aunque el tronco supervisado esta congelado, el backbone de lenguaje puede generar justificaciones o valores no contrastados; conviene validar las salidas fisicas contra estimadores clasicos.
- La licencia Apache-2.0 permite uso comercial, pero las dependencias (Qwen3-4B, `eye1patch/merlin`) pueden tener condiciones propias que deben revisarse.
- Las mejoras reportadas dependen de umbrales (Exact-50%, Dev-Threshold) y de presupuesto de observacion definido en `PROTOCOLS.md`; fuera de esas condiciones el comportamiento no esta documentado.
- No hay informacion sobre latencia, throughput ni cuantizacion, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/erskine/RadioThink
- Dataset: https://huggingface.co/datasets/erskine/RadioThink
- Repositorio de codigo y verificacion: https://github.com/MetrixJaxon/RadioThink
- Reproducibilidad: https://github.com/MetrixJaxon/RadioThink/blob/main/REPRODUCIBILITY.md
- Protocolos: https://github.com/MetrixJaxon/RadioThink/blob/main/PROTOCOLS.md
- Manifiesto de release: https://github.com/MetrixJaxon/RadioThink/blob/main/RELEASE_MANIFEST.json
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Modelo base adicional: https://huggingface.co/eye1patch/merlin
