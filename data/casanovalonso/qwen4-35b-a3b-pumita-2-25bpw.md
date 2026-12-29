# casanovalonso/Qwen4-35B-A3B-Pumita-2.25bpw

## Resumen

Qwen4-35B-A3B-Pumita-2.25bpw es una cuantizacion de muy baja precision del modelo MoE Qwen4-35B-A3B de Qwen, realizada por el usuario casanovalonso dentro del ecosistema Pumita/Caldera. El archivo `.basalt` resultante ocupa 25.322.475.195 bytes (23,58 GiB) y esta disenado para ejecutarse en GPUs AMD Radeon mediante ROCm/HIP, con un sistema de referencia compuesto por una RX 9070 XT de 16 GiB de VRAM y 32 GiB de RAM.

La relevancia de esta ficha radica en que no es una cuantizacion convencional en GGUF ni safetensors: es un formato propietario (`.basalt`) que requiere un lector especifico con soporte H64, el build Pumita de Caldera. Los expertos enrutados (10.240 expertos) se codifican con un esquema de codificacion uniforme circular H64 que ocupa 18 bytes por grupo de 64 pesos, incluyendo la escala, y consume 8,44 GiB solo para los pesos de expertos. El resto de secciones no enrutadas provienen de la base Caldera STQ 3.000bpw de 16 GB.

El modelo esta etiquetado con licencia Apache-2.0 y pipeline de text-generation. Aunque la model card no describe capacidades detalladas del modelo base, el uso de Qwen4-35B-A3B como referencia indica una arquitectura Mixture-of-Experts orientada a generacion de texto y razonamiento, con 35B de parametros totales y 3B activos por token segun la nomenclatura estandar del nombre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la model card proporcionada; el nombre del modelo base (Qwen4-35B-A3B) indica Mixture-of-Experts |
| Parametros totales | No disponible explicitamente en la model card; el nombre indica 35B |
| Parametros activos | No disponible explicitamente en la model card; el nombre indica 3B (A3B) |
| Longitud de contexto | No disponible en la model card; el sistema de referencia arranca con contexto 1024 |
| Tipos de cuantizacion | 2.25 bpw promedio en proyecciones de expertos enrutados (H64, escala incluida, 18 bytes por grupo de 64 pesos); secciones no enrutadas procedentes de Caldera STQ 3.000bpw |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | .basalt (formato propietario, requiere lector Caldera con soporte H64; no compatible con Transformers ni GGUF) |

## Arquitectura y entrenamiento

El modelo cuantizado mantiene la arquitectura del modelo base Qwen/Qwen4-35B-A3B, que segun la nomenclatura corresponde a un Mixture-of-Experts con 35B de parametros totales y 3B activos por token. Los 10.240 expertos enrutados se codifican con H64 uniforme circular, un esquema que asigna 18 bytes por grupo de 64 pesos (incluyendo la escala) y que ocupa 8,44 GiB para todos los pesos de experto. El resto de secciones del archivo proviene de la base Caldera STQ 3.000bpw de 16 GB.

La cuantizacion de los pesos enrutados se realizo desde los pesos BF16 originales de Qwen/Qwen4, usando H64 calibrado por activaciones. La model card indica que el formato y contenido son identicos al archivo anterior `Qwen4-35B-A3B-Trellis-H64.basalt`, por lo que los usuarios que ya dispongan de ese archivo pueden reutilizarlo o renombrarlo localmente. No se detalla informacion sobre datos de entrenamiento, RLHF/DPO ni innovaciones tecnicas del modelo base en la model card proporcionada.

## Capacidades

- Generacion de texto: es el pipeline declarado (`text-generation`).
- Los tags incluyen `moe` y `quantized`, lo que confirma la naturaleza Mixture-of-Experts del modelo cuantizado.
- No se describen en la model card capacidades especificas de razonamiento, codigo, matematicas, vision, tool calling, agentes o multilingue; no disponible.
- Modo de pensamiento (etiquetas think): no disponible en la model card.
- El modelo base Qwen4-35B-A3B determina las capacidades reales; esta ficha no documenta esas capacidades por separado.

## Casos de uso

- Ejecucion local en GPU AMD Radeon: el caso de uso principal documentado es correr el modelo en una RX 9070 XT (16 GiB) con 32 GiB de RAM, usando ROCm/HIP 7.2.1 y el lector Caldera H64. Adecuado porque el formato `.basalt` esta optimizado para ese heap de memoria y evita depender de CUDA.
- Prototipado de inferencia MoE en hardware de consumo AMD: la cuantizacion 2.25 bpw reduce los pesos de expertos a 8,44 GiB, permitiendo cargar un modelo de 35B en una GPU de 16 GiB si se combina con lecturas directas desde SSD para la tabla de embeddings de 10,73 GiB por capa.
- Experimentacion con cuantizaciones de muy baja precision: util para investigadores que estudian el impacto de 2,25 bpw (perplejidad 4,99997, KL 0,16817 nats) frente a cuantizaciones superiores como Pumita 2.75.
- Integracion en un chat local mediante API: la documentacion del autor incluye una guia de instalacion manual en Windows y una API de chat local, apta para entornos de desarrollo sin GPU NVIDIA.
- Reproduccion de regresion y comparativas de calidad: la guia del autor define una regresion de cinco peticiones que permite verificar que el lector H64 produce resultados consistentes con la cuantizacion.
- Evaluacion de formatos propietarios frente a GGUF/safetensors: caso de estudio para equipos que valoran alternativas de almacenamiento de pesos MoE fuera del ecosistema Transformers.
- Despliegue con un unico usuario y contexto reducido: el sistema de referencia arranca con un usuario y contexto 1024, por lo que es adecuado para cargas de un solo hilo de conversacion corto.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Perplejidad | 4,99997 | Medicion de desarrollo del autor |
| Divergencia KL respecto a BF16 | 0,16817 nats | Sobre 8.128 posiciones puntuadas |
| Zero-shot MMLU (subconjunto) | 369 / 456 | Subconjunto de desarrollo, no equivale a MMLU completo |
| Promedio de bits por peso | 2,25 bpw | Media redondeada para proyecciones de expertos enrutados, incluyendo metadatos |

La model card advierte explicitamente que estas entradas de desarrollo reutilizadas no establecen la precision de benchmarks completos ni la paridad con BF16. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 16 GiB de VRAM en el sistema de referencia (RX 9070 XT); el archivo completo ocupa 23,58 GiB y los pesos de expertos 8,44 GiB, por lo que el resto se reparte entre VRAM, RAM (32 GiB) y lecturas directas de SSD para la tabla de embeddings de 10,73 GiB por capa.
- GPU recomendadas: AMD RX 9070 XT (16 GiB, gfx1201) es la referencia documentada; no se documentan GPUs NVIDIA ni otros modelos AMD.
- Cabe en consumer GPU: si, en RX 9070 XT con 16 GiB, segun el sistema de referencia del autor.
- Opciones de despliegue: build Pumita de Caldera con lector H64 (qwen4exp), CLI de desarrollo Pumita (alias `qwen4:2.25`), guia manual de Windows. No es compatible con vLLM, llama.cpp, Ollama, TGI, Transformers ni cargadores GGUF.
- Latencia y throughput estimados: no disponibles; la model card no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Pumita-2.25bpw | 35B totales / 3B activos (segun nombre) | No disponible (arranque 1024) | .basalt (H64) | Apache-2.0 | 23,58 GiB, perplejidad 4,99997 |
| Qwen4-35B-A3B-Pumita-2.75bpw | 35B / 3B (segun nombre) | No disponible | .basalt (H64 + Q4) | Apache-2.0 | 25,46 GiB, version superior de la misma familia |
| Qwen4-35B-A3B-Trellis-H64 (.basalt) | 35B / 3B (segun nombre) | No disponible | .basalt (identico) | Apache-2.0 | Mismo contenido que 2.25bpw, reutilizable |
| Qwen4-35B-A3B (BF16, base) | 35B / 3B (segun nombre) | No disponible | safetensors | Apache-2.0 | Referencia BF16, no cabe en 16 GiB |

## Limitaciones y advertencias

- Formato propietario `.basalt`: no se puede abrir con Transformers ni con cargadores GGUF; requiere el lector Caldera con soporte H64 y la tabla de nivel fijada a 16 KiB.
- Compatibilidad de plataforma limitada: el sistema de referencia es Windows x64 con ROCm/HIP 7.2.1; no se documenta soporte para Linux, CUDA ni macOS.
- Calidad: los valores de perplejidad y KL se han medido sobre entradas de desarrollo reutilizadas y un subconjunto de MMLU, no sobre benchmarks completos; no hay garantia de paridad con BF16.
- Contexto efectivo reducido en el arranque documentado: el sistema de referencia usa contexto 1024 y un solo usuario; no se documenta el comportamiento con contextos mayores.
- Riesgo de alucinacion: inherente al modelo base; no se aportan datos especificos de esta cuantizacion.
- Sesgos: no disponibles en la model card.
- Idiomas: no disponibles; la model card no enumera idiomas soportados.
- Licencia Apache-2.0: permite uso comercial, pero el archivo incluye avisos de terceros (`THIRD_PARTY_NOTICES.md`) que deben revisarse.
- Dependencia de un repositorio de terceros (Pumita/Caldera) para el lector: si el repositorio deja de mantenerse, el archivo queda inutilizable.
- El SHA-256 del archivo (`26538914d9144684534b92e4fcd90d4316690e596d0ac90277bbbb3e4eb734f3`) debe verificarse tras la descarga; la model card incluye un comando PowerShell de comprobacion.

## Enlaces

- Hugging Face: https://huggingface.co/casanovalonso/Qwen4-35B-A3B-Pumita-2.25bpw
- Descarga directa del archivo: https://huggingface.co/casanovalonso/Qwen4-35B-A3B-Pumita-2.25bpw/resolve/44417fb084ab5f0c48e40c7c23231a4e2ea079b8/Qwen4-35B-A3B-Pumita-2.25bpw.basalt
- Instalacion y chat en Windows: https://github.com/casanovaalonso/pumita/blob/main/docs/qwen4-amd-windows.md
- Guia manual Windows (revision fijada): https://github.com/casanovaalonso/pumita/blob/daabdd98cb23d7bc9e5fedde99f841ae1d0f8844/docs/qwen4-amd-windows.md
- Build Pumita de Caldera: https://github.com/casanovaalonso/caldera
- Mediciones de desarrollo y comparativa STQ: https://github.com/casanovaalonso/pumita/blob/main/experiments/trellis_hip/QWEN_D275.md#development-measurements
- Version Pumita 2.75bpw: https://huggingface.co/casanovalonso/Qwen4-35B-A3B-Pumita-2.75bpw
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos BF16 del modelo base (revision): https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Archivo previo Trellis H64: https://huggingface.co/casanovalonso/Qwen4-35B-A3B-Trellis-H64-Caldera/blob/main/Qwen4-35B-A3B-Trellis-H64.basalt
- Licencia del modelo: https://huggingface.co/casanovalonso/Qwen4-35B-A3B-Pumita-2.25bpw/blob/main/LICENSE
- Avisos de terceros: https://huggingface.co/casanovalonso/Qwen4-35B-A3B-Pumita-2.25bpw/blob/main/THIRD_PARTY_NOTICES.md
