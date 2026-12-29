# magiccodingman/Muse-Glimmer-1.5-30B-INT4-QAD-IQR-V4

## Resumen

Muse-Glimmer-1.5-30B-INT4-QAD-IQR-V4 es una conversión comunitaria cuantizada del modelo base Muse-Glimmer 1.5 30B de Meta, publicada por el usuario magiccodingman bajo el formato propietario RAD2 del motor Radiance. El modelo mantiene el vocabulario empaquetado (packed vocabulary) del checkpoint INT4 entrenado con destilación consciente de cuantización (QAD) de Meta, y aplica cuantización de precisión mixta IQR sobre el decodificador. El conjunto descargable integra en un único archivo el modelo de lenguaje, un asistente DFlash2 para decodificación especulativa y el codificador de visión.

Es relevante porque ofrece una alternativa optimizada para hardware AMD RDNA4 (gfx1201, Radeon AI PRO R9700) mediante el stack ROCm, con opciones de recorte por extracción en CPU para reducir el tamaño en disco según se necesite visión o especulación. El autor reporta 124,3 tokens/s de decodificación ponderada en una R9700 y 204,6 en dos tarjetas con la variante IQ4R solo texto más DFlash2 en BetterBench.

La ficha corresponde a la variante IQ4R del repositorio de recetas (el autor indica que es la de mayor fidelidad al profesor INT4 de Meta en esta colección), con un tamaño de descarga completo de 20,825 GiB y un KL medio de 0,012995 frente al modelo de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Muse; detalles internos de capas no disponibles) |
| Parametros totales | 30B nominales (según el nombre del modelo; desglose no disponible) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (el autor menciona sesiones de codificación de ~32K tokens de entrada con `--route long`) |
| Tipos de cuantizacion | INT4 QAD en el vocabulario empaquetado; cuantización de precisión mixta IQR en el decodificador (recetas IQ4R, IQ3R-L, IQ3R, IQ3R-S, IQ2R-L, IQ2R) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | RAD2 (`.rad`), formato propio del motor Radiance; no compatible con safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Muse de Meta y parte de un checkpoint INT4 entrenado con destilación consciente de cuantización (QAD), cuyo vocabulario empaquetado se conserva tal cual en esta conversión. Sobre ese profesor, el autor aplica una cuantización de precisión mixta IQR (receta IQ4R en esta ficha) en la que las capas del decodificador reciben distintas profundidades de bits en lugar de un esquema uniforme. El archivo RAD2 incluye además un asistente DFlash2 para decodificación especulativa y un codificador de visión, ambos activables o desactivables en el arranque del motor sin modificar el archivo descargado.

No se han publicado en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO u otras fases de alineamiento). La métrica que documenta la conversión es la fidelidad frente al profesor: KL medio de 0,012995 y acuerdo del token más probable del 96,45 % sobre 65 536 posiciones evaluadas para IQ4R, con las variantes inferiores escalando el KL hasta 0,133283 en IQ2R. El autor advierte explícitamente de que estas cifras miden fidelidad de conversión, no precisión en aplicaciones reales ni tasa de aceptación de la decodificación especulativa.

## Capacidades

- Generación de texto en modo autoregresivo, con soporte declarado de visión mediante el codificador incluido en el archivo RAD2 (pipeline `text-generation`).
- Decodificación especulativa mediante el asistente DFlash2 empaquetado en el mismo archivo; se activa o desactiva con `--num-speculative-tokens 0`.
- Procesamiento multimodal opcional (texto + imagen) si no se desactiva el encoder con `--mm-max-patches 0`.
- Enrutamiento de carga configurable en el motor: `--route auto` para cargas variables y `--route long` para sesiones de codificación de unos 32K tokens de entrada.
- Optimización de cabeza compartida para reducir memoria de GPU conservando la proyección del vocabulario del borrador.
- Capacidad de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Multilingüismo: no disponible en la información proporcionada; no se declaran idiomas en la ficha de Hugging Face.
- Modo de razonamiento o etiquetas think: no disponible.

## Casos de uso

- Despliegue local en estación de trabajo AMD RDNA4: el paquete está dirigido a gfx1201 con ROCm y el autor reporta 124,3 tokens/s en una Radeon AI PRO R9700 y 204,6 en dos, lo que permite servir un modelo de 30B para uso interactivo en hardware gráfico de consumo profesional.
- Inferencia en servidor con demanda variable: la opción `--route auto` reajusta el perfil de recursos según la carga, útil en colas de generación con concurrencia fluctuante.
- Procesamiento de documentos largo en código: `--route long` está pensado para sesiones de codificación de ~32K tokens de entrada, adecuado para autocompletado de repositorios o revisión de código con contexto amplio.
- Reducción de huella en disco para entornos restringidos: con `extract_target.py` en CPU se puede recortar el archivo a solo texto (13,376 GiB) o a texto más DFlash2 (17,245 GiB), útil para contenedores con disco limitado que no requieren visión.
- Generación de texto rápido con especulación: la variante texto más DFlash2 ahorra 3,58 GiB respecto al paquete completo manteniendo la aceleración especulativa, apropiada para pipelines de generación masiva de texto sin imágenes.
- Evaluación de fidelidad de cuantización: los KL y acuerdos reportados por receta permiten elegir IQ4R, IQ3R-L, IQ3R, IQ3R-S, IQ2R-L o IQ2R según el equilibrio entre tamaño de descarga (de 20,825 a 15,465 GiB) y desviación frente al profesor.
- Integración con visión en entornos ofimáticos: si se mantiene activo el codificador, el modelo puede procesar pares texto-imagen para descripción o extracción de información de capturas y documentos escaneados.

## Benchmarks y rendimiento

| Metrica | IQ4R | IQ3R-L | IQ3R | IQ3R-S | IQ2R-L | IQ2R |
|---|---:|---:|---:|---:|---:|---:|
| Tamaño completo (GiB) | 20,825 | 19,792 | 18,714 | 17,694 | 16,526 | 15,465 |
| KL medio frente al INT4 QAD de Meta (↓) | 0,012995 | 0,018298 | 0,032155 | 0,047158 | 0,081123 | 0,133283 |
| Acuerdo del token más probable | 96,45 % | 96,04 % | 94,70 % | 93,44 % | 91,46 % | 88,95 % |
| Throughput BetterBench, texto + DFlash2 (1× R9700) | 124,3 tok/s | no disponible | no disponible | no disponible | no disponible | no disponible |
| Throughput BetterBench, texto + DFlash2 (2× R9700) | 204,6 tok/s | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks de aplicación (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las cifras de KL y acuerdo corresponden a 65 536 posiciones evaluadas; IQ4R proviene del estudio TP1 previo del autor y las cinco variantes menores comparten un panel reservado.

## Requisitos de hardware

- VRAM estimada: no disponible; el autor indica que el uso de VRAM varía según el runtime, el contexto y la concurrencia, y que no ha medido el ahorro exacto de las opciones de arranque.
- Referencia de tamaño de archivo: 20,825 GiB el paquete completo IQ4R; 17,245 GiB texto + DFlash2; 16,956 GiB texto + visión; 13,376 GiB solo texto tras extracción.
- GPU objetivo: AMD RDNA4 (gfx1201), con mediciones en una y dos Radeon AI PRO R9700 bajo ROCm.
- Compatibilidad con GPU NVIDIA (A100, H100, RTX 4090) o consumer GPU en general: no disponible; el paquete depende de Radiance con ROCm y los plugins de vocabulario QAD de Muse, por lo que no se puede asumir carga en otro stack.
- Opciones de despliegue: Radiance standalone con plugins de arquitectura Muse, QAD y soporte multimedia. No es compatible con Transformers estándar, vLLM estándar, llama.cpp, Ollama ni TGI tal como se indican.
- Latencia y throughput: 124,3 tokens/s ponderados de decodificación en una R9700 y 204,6 en dos tarjetas con la build IQ4R solo texto más DFlash2 en BetterBench; el resto de combinaciones no está medido.
- Extracción sin GPU: `extract_target.py` funciona en CPU con Python 3.10+ sobre Linux para recortar el bundle y verificar checksums SHA-256.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer 1.5 30B INT4 QAD IQR V4 (esta ficha) | 30B | no disponible | KL 0,012995 frente al profesor; 124,3 tok/s en 1× R9700 | Apache-2.0 | Hugging Face, formato RAD2 para Radiance |
| Muse-Glimmer 1.5 30B INT4 QAD IQ3R-L V4 | 30B | no disponible | KL 0,018298; 19,792 GiB | Apache-2.0 | Misma colección del autor |
| Muse-Glimmer 1.5 30B INT4 QAD IQ2R V4 | 30B | no disponible | KL 0,133283; 15,465 GiB | Apache-2.0 | Misma colección del autor |
| Modelos de 30B INT4 de otras familias | no disponible | no disponible | no disponible | no disponible | No incluidos en la información proporcionada |

La comparación con alternativas fuera de la colección del autor no está disponible en la información proporcionada; las únicas alternativas documentadas son las otras cinco recetas del mismo repositorio, que difieren únicamente en el esquema de bits y en el tamaño de descarga.

## Limitaciones y advertencias

- Los archivos RAD2 requieren Radiance standalone con los plugins de arquitectura Muse y de vocabulario QAD empaquetado; los cargadores de Transformers y vLLM estándar no pueden abrirlos directamente.
- Las métricas KL y de acuerdo miden fidelidad frente al INT4 QAD de Meta, no precisión de aplicación; el autor remarca que la exactitud en tareas reales y la tasa de aceptación especulativa requieren pruebas aparte.
- Las variantes IQ3R-S, IQ2R-L e IQ2R tienen divergencias notables (KL de 0,047 a 0,133 y acuerdo inferior al 94 %); su uso en producción debería validarse con evaluación propia.
- No hay datos de entrenamiento, sesgos, comportamientos de alucinación ni idiomas soportados en la información disponible, por lo que no se pueden caracterizar riesgos de sesgo ni cobertura lingüística.
- La longitud de contexto oficial no está declarada; el único dato operativo es la recomendación `--route long` para unas 32K entradas.
- Los ahorros de memoria de las opciones `--mm-max-patches 0` y `--num-speculative-tokens 0` no han sido medidos por el autor; conviene verificar la VRAM real en el entorno de despliegue.
- Enviar prompts de texto no desactiva el codificador de visión por sí solo; hay que pasar `--mm-max-patches 0` para liberar la torre de visión de la GPU.
- Licencia Apache-2.0 declarada en el repositorio; debe verificarse que el modelo base de Meta comparte esa licencia antes de uso comercial, ya que la información disponible no detalla las condiciones del checkpoint original.
- La extracción de un objetivo independiente exige espacio libre adicional para la salida y el archivo de cabecera correspondiente (IQ4R-V4.header.xz en este caso), además del bundle descargado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/magiccodingman/Muse-Glimmer-1.5-30B-INT4-QAD-IQR-V4
- Repositorio Radiance en GitHub: https://github.com/magiccodingman/vllm-radiance
- Bundle completo IQ4R con DFlash2 y visión (enlace relativo de la model card): ./Muse-Glimmer-1.5-30B-INT4-QAD-IQ4R-V4-DFlash2-Vision.rad
- Otras recetas IQ3R-L, IQ3R, IQ3R-S, IQ2R-L e IQ2R (enlaces relativos de la model card): ./Muse-Glimmer-1.5-30B-INT4-QAD-IQ3R-L-V4-DFlash2-Vision.rad, ./Muse-Glimmer-1.5-30B-INT4-QAD-IQ3R-V4-DFlash2-Vision.rad, ./Muse-Glimmer-1.5-30B-INT4-QAD-IQ3R-S-V4-DFlash2-Vision.rad, ./Muse-Glimmer-1.5-30B-INT4-QAD-IQ2R-L-V4-DFlash2-Vision.rad, ./Muse-Glimmer-1.5-30B-INT4-QAD-IQ2R-V4-DFlash2-Vision.rad
- Checksums: ./SHA256SUMS
- Herramienta de extracción: ./tools/extract_target.py
- Cabeceras de recuperación: ./recipes/IQ4R-V4.header.xz, ./recipes/IQ3R-L-V4.header.xz, ./recipes/IQ3R-V4.header.xz, ./recipes/IQ3R-S-V4.header.xz, ./recipes/IQ2R-L-V4.header.xz, ./recipes/IQ2R-V4.header.xz
- Hashes de objetivos originales: ./recipes/targets.sha256
- Datos de objetivos de baja precisión: ./benchmarks/low-bit-targets.csv
- Modelo base en Hugging Face: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Modelo base asistente en Hugging Face: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
