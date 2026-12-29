# Kawlyn/qwen3.5-9b-vision-q4_k_m-loom

## Resumen

`Kawlyn/qwen3.5-9b-vision-q4_k_m-loom` es una cuantizacion GGUF en formato Q4_K_M del modelo multimodal Qwen3.5-9B (Qwen), empaquetada como bundle HRX Loom v0.3.0 por el usuario Kawlyn. El paquete incluye los pesos cuantizados y un proyector de vision F16 (`mmproj-F16.gguf`), y esta optimizado para su despliegue en GPU AMD de consumo de las familias RDNA4 y RDNA3, con presets especificos para 8 GB, 12 GB y GPU integradas.

El modelo base emplea una arquitectura hibrida Gated DeltaNet, que combina mecanismos de atencion con capas recurrentes de estado delta para reducir el coste de contexto largo, y anade capacidades de vision mediante el proyector multimodal. El bundle esta verificado en cuatro dispositivos de la flota del autor (RX 9070 XT 16 GB, RX 9060 XT 8 GB, Radeon 780M iGPU y Legion Go Z1E), con pruebas de correctitud de vision, tool calling, IFEval y NIAH.

Su relevancia practica radica en que ofrece un modelo multimodal de casi 9.000 millones de parametros ejecutable en una GPU AMD de 8 GB con un rendimiento medido de 55,6 tok/s en generacion de codigo y 3.143 tok/s de prefill en 1K, bajo licencia Apache 2.0. Existe ademas un gemelo sin drafter (`Kawlyn/qwen3.5-9b-vision-dflash-q4_k_m-loom`) con salidas identicas en decodificacion greedy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Gated DeltaNet (transformer + capas recurrentes delta) con proyector de vision F16 |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16K en preset `chat`; 8K en `chat-8gb`; tambien presets `chat-12g` y `chat-igpu` |
| Tipos de cuantizacion | Q4_K_M (pesos, 6,20 GB) + proyector `mmproj-F16.gguf` |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (bundle HRX Loom / `loom-serve`) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B usa una arquitectura hibrida basada en Gated DeltaNet: intercala mecanismos de atencion con capas de estado delta recurrente, lo que reduce el coste computacional y de memoria en secuencias largas frente a un transformer denso clasico. En este bundle, el proyector de vision se distribuye como un GGUF independiente en precision F16 (`mmproj-F16.gguf`), siguiendo el esquema de llama.cpp para modelos multimodales.

La cuantizacion Q4_K_M se genero con tecnicas imatrix (el tag `imatrix` aparece en los metadatos del repositorio), un metodo de cuantizacion con informacion de importancias calibradas que preserva mejor las capas sensibles. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. Los presets de ejecucion (`rows=4` para 16K, `rows=1` para 8K) indican un control de concurrencia y lotes disenado para encajar en las distintas capacidades de VRAM.

## Capacidades

- Generacion de texto conversacional y razonamiento en un modelo hibrido de 9B.
- Procesamiento de imagenes mediante el proyector de vision F16 incluido (multimodal imagen-texto).
- Tool calling y function calling: el bundle reporta 8/8 en tests de JSON/Tools.
- Seguimiento de instrucciones: 10/10 en IFEval en el RX 9060 XT.
- Recuperacion en contexto largo: 3/3 en NIAH.
- Generacion de codigo: perfil medido de 55,6 tok/s en RX 9060 XT 8 GB.
- Uso como agente multi-paso y despliegue con presets de concurrencia (`chat`, `chat-8gb`, `chat-12g`, `chat-igpu`).
- Ejecucion en GPU AMD RDNA3/RDNA4 y GPU integrada, mediante el runtime HRX Loom y la interfaz `lemonade`.
- Compatibilidad declarada con endpoints (`endpoints_compatible` en los tags del repositorio).

## Casos de uso

- Analisis de imagenes en local: el proyector F16 permite describir formas, leer graficos y procesar texto en imagenes; el autor verifica 6/6 en la puerta de vision (shapes/chart/text/photo/tall/wide), lo que lo hace adecuado para tareas de comprobacion visual sin enviar datos a la nube.
- Generacion de codigo en estaciones de trabajo AMD: con 55,6 tok/s en una RX 9060 XT de 8 GB, el modelo puede emplearse en editores y asistentes locales sobre hardware de consumo.
- Agentes con tool calling: el 8/8 en JSON/Tools y la compatibilidad de endpoints permiten integrarlo en pipelines que invocan funciones externas y APIs.
- Razonamiento sobre documentos largos: el contexto de 16K (8K en el preset de 8 GB) y el 3/3 en NIAH lo hacen apto para preguntas y respuestas sobre textos extensos.
- Procesamiento autonomo en GPU integrada: el preset `chat-igpu` (verificado en Radeon 780M y Legion Go Z1E) permite ejecutar el modelo en portatiles y consolas portatiles sin GPU dedicada.
- Evaluacion reproducible de modelos multimodales: el bundle incluye benchmarks vivos e informe interactivo en `lemoncream.paniclab.org`, util para comparar configuraciones de cuantizacion y presets en distintos dispositivos.

## Benchmarks y rendimiento

| Benchmark / metrica | Dispositivo | Resultado |
|---|---|---|
| Generacion de codigo (tok/s) | RX 9060 XT 8 GB (Loom @rdna4) | 55,6 tok/s |
| Prefill 1K (tok/s) | RX 9060 XT 8 GB | 3.143 tok/s |
| Usabilidad global | RX 9060 XT 8 GB | 18/18 (8/8 JSON/Tools, 10/10 IFEval, 0 fugas de etiquetas think) |
| NIAH | RX 9060 XT 8 GB | 3/3 |
| Puerta de vision | 4 dispositivos | 6/6 (formas, grafico, texto, foto, alto, ancho) |
| Decodificacion (tok/s) | RX 9070 XT 16 GB | 97,3 tok/s |
| TTFT de imagen (ms) | RX 9070 XT 16 GB | 124 (formas) / 146 (grafico) / 312 (foto) |
| Prefill de imagen vs llama.cpp ROCm | RX 9070 XT 16 GB | Aproximadamente 2x mas rapido |

Nota: el modelo base Qwen3.5-9B no dispone de resultados MMLU, HumanEval o GSM8K en la informacion proporcionada, por lo que no se comparan cifras academicas. El informe interactivo en `lemoncream.paniclab.org` contiene datos de benchmark adicionales no incluidos en la model card.

## Requisitos de hardware

- VRAM estimada: aproximadamente 6,2 GB para los pesos Q4_K_M mas el proyector F16; con 8 GB de VRAM se emplea el preset `chat-8gb` (8K de contexto, `rows=1`).
- GPUs verificadas: AMD Radeon RX 9060 XT 8 GB (`gfx1200`, RDNA4), RX 9070 XT 16 GB, Radeon 780M iGPU y Legion Go Z1E.
- Cabida en GPU de consumo: si, en GPU AMD de 8 GB con arquitectura RDNA4/RDNA3; tambien en iGPU con el preset `chat-igpu`.
- Opciones de despliegue: runtime HRX Loom `v0.3.0` con `loom-serve` y presets `chat`, `chat-8gb`, `chat-12g` y `chat-igpu`; distribucion mediante `lemonade pull Kawlyn/qwen3.5-9b-vision-q4_k_m-loom`; comparado frente a llama.cpp ROCm con `--mmproj`.
- Compatibilidad: el bundle esta dirigido a AMDGPU; no se documenta ejecucion en CUDA.
- Latencia y throughput: 55,6 tok/s de generacion y 3.143 tok/s de prefill en RX 9060 XT; 97,3 tok/s en RX 9070 XT; TTFT de imagen entre 124 y 312 ms en RX 9070 XT.
- Existe un gemelo sin drafter (`qwen3.5-9b-vision-dflash-q4_k_m-loom`) con salidas identicas en decodificacion greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato / objetivo |
|---|---|---|---|---|---|
| `Kawlyn/qwen3.5-9b-vision-q4_k_m-loom` | 8,95B | 16K (8K en preset 8 GB) | Si (mmproj F16) | Apache 2.0 | GGUF / HRX Loom, AMD RDNA3-RDNA4 |
| `Kawlyn/qwen3.5-9b-vision-dflash-q4_k_m-loom` | 8,95B (base comun) | no disponible | Si | Apache 2.0 | GGUF / HRX Loom con drafter; salidas greedy identicas |
| `Qwen/Qwen3.5-9B` (base) | 8,95B | no disponible en esta ficha | no disponible | Apache 2.0 | Pesos originales sin cuantizar; requieren runtime estandar |
| Modelos comparables de otros proveedores | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable documentado con datos concretos es el gemelo con drafter del mismo autor; no se dispone de informacion suficiente para contrastar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluaciones de sesgo del modelo base.
- Riesgo de alucinacion inherente a modelos de 9B; no se han publicado tasas de alucinacion en la informacion disponible.
- La lista de idiomas soportados no esta disponible en los metadatos del repositorio.
- El contexto efectivo es de 16K en el mejor preset y baja a 8K en el preset de 8 GB de VRAM; el contexto maximo del modelo base no se especifica.
- El bundle esta orientado exclusivamente a AMDGPU (RDNA3/RDNA4); no se documenta soporte CUDA ni de otros runtimes.
- El repositorio tiene 0 descargas y 0 likes y fue publicado el 2026-12-28; se trata de un artefacto recien creado sin validacion de la comunidad.
- Los benchmarks proceden del propio autor y de su flota de dispositivos; no han sido replicados de forma independiente.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen/Qwen3.5-9B antes de produccion.
- El modelo se distribuye solo en cuantizacion Q4_K_M; no hay variantes de mayor precision en este repositorio.
- En produccion debe monitorizarse posibles fugas de etiquetas think; el autor reporta 0 fugas en sus pruebas, pero no hay garantia general.

## Enlaces

- Hugging Face: https://huggingface.co/Kawlyn/qwen3.5-9b-vision-q4_k_m-loom
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Gemelo con drafter: https://huggingface.co/Kawlyn/qwen3.5-9b-vision-dflash-q4_k_m-loom
- Informe interactivo de benchmarks: https://lemoncream.paniclab.org/
- Runtime HRX Loom / Lemonade: no disponible en la informacion proporcionada (se menciona el comando `lemonade pull`)
