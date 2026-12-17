# evankuo/MiniMax-H3-pi-H3-1.5-2Step-DWD-MNN

## Resumen

El repositorio `evankuo/MiniMax-H3-pi-H3-1.5-2Step-DWD-MNN` publica pesos convertidos al formato MNN para ejecutar el modelo de generacion de video pi-H3 1.5 (derivado de MiniMax-H3) en Android mediante OpenCL y en iOS/macOS mediante Metal o CPU. La conversion integra el modelo base MiniMax-H3 FL2VA Pruned 20B, la destilacion a 2 pasos pi-Flow v2 y el refinador de pixeles sin decodificador SolH3DWDHead, con cuantizacion INT8 e INT4 y streaming estricto de una capa por bloque.

El objetivo es llevar la generacion de video texto-a-video e imagen-a-video a dispositivos moviles con 8-16 GB de RAM, algo inviable con los pesos originales en precision completa. Para ello el autor divide cada bloque DiT en submodulos `qkv` y `ffn` y emplea un kernel de atencion tileada (`attn_tile.mnn`, `Bq=256/64`) que evita errores de buffer en GPU Adreno. El repositorio incluye tambien un codificador de texto Qwen3-VL-4B de 24 capas con proyeccion ClipProj v3.1, que reproduce el codificador oficial de 32B NVFP4 con una similitud coseno de 0,928-0,941.

El estado del repositorio es de borrador de trabajo: los pesos se estan subiendo y la verificacion de calidad INT4/INT8 e I2V sigue en curso, con las demos retiradas temporalmente. El tamano total del repositorio es de 36,4 GB y la licencia es la MiniMax H3 Community License Agreement.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con destilacion 2-step pi-Flow v2 y refinador DWD sin decodificador; codificador de texto Qwen3-VL-4B |
| Parametros totales | 20B (MiniMax-H3 FL2VA Pruned 20B); codificador de texto 4B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (W8A32, activaciones FP32, pesos asimetricos por bloque de 128) e INT4; fuente Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement (Model Derivatives de MiniMax-H3) |
| Formato de pesos | MNN (`.mnn` + `.weight`), bloques divididos `dit_block_XX_{qkv,ffn}_int{8,4}.mnn` |

## Arquitectura y entrenamiento

El modelo sigue un esquema de difusion transformer (DiT) para generacion de video, sobre el que se aplica una destilacion a 2 pasos (pi-Flow v2) y un refinador de pixeles DWD (`SolH3DWDHead`) que opera sin decodificador VAE. La conversion a MNN divide los 50 bloques DiT en submodulos `qkv` y `ffn` para permitir streaming estricto de una capa y atencion tileada con `Bq=256/64`, lo que reduce el pico de memoria por debajo de los limites de GPUs moviles Adreno.

El adaptador `pi_h3_1_5_2step_dwd_adapter` se fusiona por completo (456/456): 46 bloques LoRA con intercambio de mitades SwiGLU (`[value; gate]` de diffusers a `[gate; value]` de GGUF) y 20 sobrescrituras de pesos completos en los bloques 46-49 (`attn.to_out.0`, `ff.net.0.proj`, `ff.net.2`, `adaln_proj.linear.bias`). El codificador de texto es un Qwen3-VL-4B de 24 capas sin normalizar con proyeccion ClipProj v3.1 y un token `sink_out` de norma ~16.366, ejecutado en FP32 de CPU para evitar desbordamiento FP16. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de video texto-a-video e imagen-a-video (pipeline `image-to-video`).
- Inferencia en dispositivo movil: Android con OpenCL y iOS/macOS con Metal o CPU.
- Cuantizacion INT8 (W8A32) e INT4 con activaciones FP32 en modo `Precision_High`.
- Streaming de una capa por bloque con atencion Q-tiled OpenCL FlashAttention.
- Codificador de texto Qwen3-VL-4B con proyeccion ClipProj v3.1, alternativa al codificador oficial de 32B NVFP4.
- Refinado de pixeles sin decodificador (DWD) integrado en el pipeline de 2 pasos.
- Soporte de benchmarking rapido con embeddings precomputados de 32B NVFP4 (`sample_32b_text_bins/`).
- No se ha documentado soporte de tool calling, agentes, modo thinking ni capacidades multilingues.

## Casos de uso

- Generacion de video en Android de gama alta: con los pesos INT4 (~10 GB) el modelo cabe en dispositivos con 8-16 GB de RAM y permite crear clips cortos a partir de una imagen o un prompt sin conexion a servidores, usando el APK de Android-Pi-H3 y el motor MNN con OpenCL.
- Generacion de video en iOS y macOS: los pesos INT4 estan pensados para ejecutarse con Metal o CPU en Apple Silicon, lo que habilita prototipos de video generativo en apps nativas sin depender de la nube.
- Edicion y animacion de imagen fija: el pipeline image-to-video permite animar fotografias o ilustraciones en el propio dispositivo, util para apps de redes sociales que quieren ofrecer efectos de video sin subir contenido a terceros.
- Investigacion sobre inferencia movil de modelos de difusion: el repositorio sirve como referencia para estudiar streaming por capas, atencion tileada y cuantizacion W8A32 en GPUs Adreno, con kernels y convertidores publicados en GitHub.
- Benchmarking de calidad de cuantizacion: los embeddings precomputados de 32B NVFP4 en `sample_32b_text_bins/` permiten comparar rapido el rendimiento del DiT y del refinador DWD sin ejecutar el codificador de texto completo.
- Integracion en demos offline de privacidad: al ejecutarse localmente en el telefono, el modelo es adecuado para aplicaciones que no pueden enviar imagenes o prompts a servidores externos por requisitos de privacidad.
- Evaluacion de destilacion a 2 pasos: investigadores interesados en pi-Flow v2 y refinadores DWD pueden usar los pesos convertidos para medir la perdida de calidad frente al modelo base MiniMax-H3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una similitud coseno de 0,928-0,941 entre el codificador de texto Qwen3-VL-4B+ClipProj v3.1 y el codificador oficial de 32B NVFP4, y un tiempo aproximado de 2-3 segundos por prompt para el codificador de texto en CPU FP32.

## Requisitos de hardware

- VRAM/RAM: ~20 GB para los pesos INT8 (Android con 12-16 GB de RAM) y ~10 GB para los pesos INT4 (iOS y Android con 8-16 GB de RAM); el codificador de texto ocupa 2,85 GB y los ficheros comunes ~340 MB.
- GPU recomendadas: GPUs Adreno en Android (Snapdragon 8 Elite, 8 Gen 3), Dimensity 9400/9300, Exynos y Apple Silicon en iOS/macOS; no se mencionan requisitos para GPU de escritorio NVIDIA porque el formato es MNN, no CUDA.
- Cabe en GPU de consumo: no aplica en el sentido habitual; el objetivo son SoCs moviles con 8-16 GB de memoria unificada, no tarjetas graficas de escritorio.
- Opciones de despliegue: motor MNN extendido (`scsonic/MNN`, rama `br-PiH3-android`), APK de Android-Pi-H3 desde GitHub Releases y convertidores incluidos en el repositorio; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se indica que el codificador de texto tarda ~2-3 s por prompt en CPU FP32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-pi-H3-1.5-2Step-DWD-MNN (este) | 20B DiT + 4B text encoder | no disponible | Video generativo movil (MNN, INT8/INT4) | MiniMax H3 Community License | Hugging Face, borrador de trabajo |
| MiniMaxAI/MiniMax-H3 | 20B (FL2VA Pruned) | no disponible | Video generativo base | MiniMax H3 Community License | Hugging Face |
| Lakonik/pi-H3 | no disponible | no disponible | Destilacion 2-step y refinador DWD | no disponible | Hugging Face |
| NicoLab28/ClipProj-MiniMax-H3 | 4B (proyeccion) | no disponible | Codificador de texto alternativo | no disponible | Hugging Face |

## Limitaciones y advertencias

- Estado de borrador de trabajo: los pesos se estan subiendo y la verificacion de calidad INT4/INT8 e I2V sigue en curso; las demos se retiraron temporalmente, por lo que la calidad final no esta confirmada.
- Licencia restrictiva: los pesos son derivados de MiniMax-H3 y se distribuyen bajo la MiniMax H3 Community License Agreement; hay que revisar el fichero LICENSE antes de cualquier uso comercial.
- Riesgo de alucinacion y artefactos visuales: al tratarse de un modelo de difusion destilado a 2 pasos con cuantizacion agresiva, es esperable perdida de fidelidad frente al modelo base de 32B; no hay datos publicados de evaluacion cualitativa.
- Limitaciones de memoria: el modo INT8 requiere 12-16 GB de RAM y el INT4 8-16 GB; dispositivos por debajo de 8 GB no podran ejecutarlo.
- Dependencia de kernels especificos: el rendimiento depende del motor MNN extendido y de OpenCL en Adreno; no hay soporte documentado para CUDA ni para otros backends de escritorio.
- Codificador de texto aproximado: el Qwen3-VL-4B con ClipProj v3.1 no es identico al codificador oficial de 32B NVFP4 (similitud coseno 0,928-0,941), lo que puede introducir diferencias en la fidelidad al prompt.
- Idiomas y contexto: no se han publicado datos sobre idiomas soportados ni longitud de contexto del pipeline.
- Falta de benchmarks: no hay resultados publicados de MMLU, HumanEval, GSM8K ni metricas de calidad de video, por lo que la evaluacion comparativa no es posible con los datos disponibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/evankuo/MiniMax-H3-pi-H3-1.5-2Step-DWD-MNN
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Version GGUF de MiniMax-H3: https://huggingface.co/unsloth/MiniMax-H3-GGUF
- Destilacion pi-H3 1.5: https://huggingface.co/Lakonik/pi-H3
- Codificador de texto ClipProj-MiniMax-H3: https://huggingface.co/NicoLab28/ClipProj-MiniMax-H3
- App y convertidores Android: https://github.com/scsonic/Android-Pi-H3
- Releases del APK de Android: https://github.com/scsonic/Android-Pi-H3/releases
- Motor MNN con streaming por capas OpenCL: https://github.com/scsonic/MNN/tree/br-PiH3-android
