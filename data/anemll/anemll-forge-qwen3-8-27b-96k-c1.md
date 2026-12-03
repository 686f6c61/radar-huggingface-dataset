# anemll/anemll-forge-qwen3.8-27B-96K-C1

## Resumen

ANEMLL Forge C1 es un paquete de pesos cuantizados y compilados para ejecutar Qwen3.8-27B sobre el Neural Engine (ANE) de los chips Apple M6, con soporte opcional de un runtime híbrido Neural Engine + GPU. Lo desarrolla ANEMLL, un proyecto independiente que convierte y cuantiza modelos de terceros para el stack Core AI de Apple. El modelo base es Qwen/Qwen3.8-27B (Qwen Team, Alibaba Cloud, Apache-2.0), al que se le fusiona el super-adapter LoRA de harness-hub entrenado con RL dentro de agentes de código (pi, Hermes Agent, OpenCode).

La innovación principal es que el adaptador no se fusiona en los pesos de 3 bits (el error de cuantización de 21-42 % borraría su efecto de 0.1-0.2 %), sino que se retrenan los factores de corrección fp16 de bajo rango que ya acompañaban a cada matriz cuantizada. Las matrices de atención (q/k/v/o, 16 capas) usan pares de rango 64 y las del MLP (gate/up/down, 64 capas) pares nuevos de rango 32, con un coste adicional de unos 0.26 GiB.

Es relevante porque permite ejecutar un modelo de 27B con contexto de hasta 96K íntegramente en hardware de consumo Apple (probado en M6 de 32 GB y 24 GB), con decodificación especulativa DFlash2 y verificación por árbol. Se trata de un research preview, no de un release estable: el build soportado es la variante de 192K y existe una variante tensor-parallel de dos Macs.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (atención + Gated DeltaNet) del base Qwen3.8-27B, cuantizado a 3 bits con corrección fp16 de bajo rango |
| Parámetros totales | 27B (modelo base); pesos empaquetados en repo de 16.2 GB |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 96K (entradas de 8K, 16K, 32K, 64K y 96K) |
| Tipos de cuantización | 3-bit en pesos principales; corrección fp16 low-rank (rango 64 en atención, rango 32 en MLP); drafter LUT4 con GPTQ |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | paquetes Core AI (`.aimodel`) para ANE, más directorios `coreai/`, `drafter/`, `model/` y `gpu/`; no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de los pesos de 3 bits del release 0.2 de ANEMLL, byte a byte, y añade el super-adapter de harness-hub fusionado en los factores de corrección fp16 de bajo rango. Cada matriz de atención conserva un par de rango 64 (el tamaño original del release) que ahora contiene corrección del release más cambio del adaptador; cada matriz del MLP recibe un par nuevo de rango 32. Gated DeltaNet, los embeddings y la cabeza de salida quedan como en el release, ya que el adaptador no los toca.

El procedimiento de fusión consistió en inicializar los factores mediante una SVD con blanqueado de activaciones de (corrección del release + cambio del adaptador) y después entrenarlos por destilación contra Qwen3.8-27B en BF16, usando el adaptador sin fusionar como profesor y congelando el resto. La KL retenida frente a ese profesor es de 0.3604. El drafter DFlash2 se redistiló sobre las características del modelo adaptado usando trazas de agente, mayoritariamente tareas SWE-smith, con LUT4 y GPTQ. El adaptador original se entrenó con RL dentro de agentes de código (pi, Hermes Agent, OpenCode).

## Capacidades

- Generación de texto y razonamiento sobre el modelo base Qwen3.8-27B.
- Orientación a agentes de código: el super-adapter se entrenó con RL en pi, Hermes Agent y OpenCode, y las trazas del drafter son tareas SWE-smith.
- Decodificación especulativa con DFlash2 y verificación por árbol (tree verification).
- Prefill híbrido GPU + Neural Engine en el runtime de investigación.
- Contexto largo de hasta 96K tokens con entradas compiladas por tramos.
- Tool calling / function calling: no se documenta explícitamente en la información disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Agente de código local en Mac: el adaptador está entrenado dentro de agentes como pi y OpenCode, por lo que el modelo encaja en flujos de edición y corrección de código ejecutados íntegramente en el dispositivo, sin depender de la nube.
- Asistencia sobre repositorios grandes: con 96K de contexto se pueden cargar varios ficheros y trazas de error en una sola ventana para tareas de refactorización o diagnóstico.
- Automatización de tareas tipo SWE-bench/SWE-smith: el drafter se redistiló con trazas de esas tareas, lo que favorece la resolución iterativa de issues con parcheo de código.
- Inferencia privada en portátil: al ejecutarse en ANE y GPU local, los datos no salen del equipo, lo que sirve para código propietario o documentos sensibles.
- Desarrollo de harnesses de agentes: el paquete incluye adaptador de harness y runtime de servidor (`qwen38_server.sh`), útil para prototipar orquestaciones multi-paso sobre el modelo.
- Evaluación de cuantización extrema: sirve como banco de pruebas para estudiar la fusión de LoRA en factores low-rank fp16 sobre pesos de 3 bits, con métricas de KL frente al profesor BF16.
- Servicio de generación de texto en un M6 de 24-32 GB: el servidor ANE-only no requiere cambios de sistema y arranca desde caché en aproximadamente 1 segundo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos medidos que aporta la model card son de compilación y arranque:

| Métrica | Valor |
|---|---|
| Copia 16K: derivar / compilar (8 paquetes, cabeza, drafter) | 203 s / 5 min 08 s |
| Cachés de compilación en disco interno | ~22 GB |
| Arranque desde caché | ~1 s |
| KL retenida frente al profesor BF16 | 0.3604 |
| Penalización de decodificación del build side-path V8-96K-SuperAdapter | 5-12 % más lento que el build base |

## Requisitos de hardware

- Hardware objetivo: Apple M6 con macOS 27.3; probado en M6 de 32 GB y de 24 GB.
- Repo de 16.2 GB; la copia compilada con `--ctx` ocupa unos 10 GB en `~/.anemll-forge/builds/`.
- Memoria adicional por los factores fp16: ~0.26 GiB sobre el release (pares del MLP); el build side-path V8-96K-SuperAdapter añade 0.89 GiB.
- Runtime ANE-only: sin cambios de sistema, rama main de anemll-forge (commit `57c4fe6` o posterior).
- Runtime híbrido ANE + GPU: requiere desactivar System Integrity Protection y un permiso root puntual; rama de investigación `v8-gpu-ane-prefill`, commit `f2d9d7c`.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el paquete está compilado para ANE/Metal, no para CUDA.
- Opciones de despliegue: `forge.py compile` y `scripts/qwen38_server.sh` de anemll-forge; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Throughput y latencia de decodificación: no disponibles en la información proporcionada (la tabla de la model card queda truncada en el tramo de decodificación a 8K).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| anemll-forge-qwen3.8-27B-96K-C1 | 27B | 96K | Core AI (ANE), híbrido ANE+GPU | Apache-2.0 | Research preview con super-adapter fusionado |
| anemll-forge-qwen3.8-27B-192K | 27B | 192K | Core AI (ANE) | Apache-2.0 | Release soportado por el autor |
| anemll-forge-qwen3.8-27B-TP2-C1 | 27B | no disponible | Core AI, tensor-parallel en dos Macs | Apache-2.0 | Mismos pesos en build de dos equipos |
| anemll-forge-qwen3.8-27B-V8-96K-SuperAdapter | 27B | 96K | Core AI (ANE), side-path | Apache-2.0 | Añade 0.89 GiB y decodifica 5-12 % más lento |
| Qwen/Qwen3.8-27B | 27B | no disponible | safetensors (BF16) | Apache-2.0 | Modelo base original de Qwen Team |

## Limitaciones y advertencias

- Es un research preview, no un release: el autor remite al build de 192K como versión soportada.
- El runtime híbrido exige desactivar SIP y conceder un permiso root, lo que reduce la seguridad del sistema.
- Solo funciona en hardware Apple M6 con macOS 27.3; no hay soporte para CUDA ni para otras plataformas.
- La cuantización a 3 bits introduce un error del 21-42 % por matriz; la corrección low-rank y la destilación mitigan pero no eliminan la degradación frente al BF16.
- La KL de 0.3604 frente al profesor indica divergencia no nula respecto al modelo original.
- El adaptador no toca Gated DeltaNet, embeddings ni cabeza de salida, por lo que su efecto es parcial.
- Riesgo de alucinación y sesgos del modelo base: no documentados en la información disponible.
- Idiomas soportados no especificados; conviene validar el comportamiento en castellano antes de usarlo en producción.
- La licencia Apache-2.0 cubre los pesos, pero el autor no redistribuye los pesos del adaptador de harness-hub y no reclama endorsement de Qwen, harness-hub, z-lab ni Apple.
- El drafter deriva de ProCreations/Ternary-Bonsai-2-27B-DFlash2 con procedencia Prism Bonsai recogida en el NOTICE.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anemll/anemll-forge-qwen3.8-27B-96K-C1
- Release soportado (192K): https://huggingface.co/anemll/anemll-forge-qwen3.8-27B-192K
- Build tensor-parallel de dos Macs: https://huggingface.co/anemll/anemll-forge-qwen3.8-27B-TP2-C1
- Build side-path con super-adapter: https://huggingface.co/anemll/anemll-forge-qwen3.8-27B-V8-96K-SuperAdapter
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Super-adapter: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- Blog del adaptador: https://huggingface.co/blog/harness-adapters-at-scale
- Repositorio anemll-forge: https://github.com/Anemll/anemll-forge
- Agente pi: https://github.com/earendil-works/pi
- Drafter de origen: https://huggingface.co/ProCreations/Ternary-Bonsai-2-27B-DFlash2
