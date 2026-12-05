# Genghan/PTXBench-Qwen3.6-27B-s5

## Resumen

PTXBench-Qwen3.6-27B-s5 es un adaptador LoRA (PEFT) de rango 32 entrenado sobre el modelo base Qwen/Qwen3.6-27B, orientado especificamente a la generacion y reparacion de kernels CUDA y codigo PTX. Lo publica el usuario Genghan como artefacto de investigacion asociado al dataset Genghan/PTXBench-Qwen3.6-27B-SFT, en su configuracion interna `s5`. No es un modelo independiente: requiere descargar el modelo base completo y cargar el adaptador encima.

El adaptador se entreno con 258 filas de datos durante 5 epocas, con una tasa de aprendizaje de 4.65e-4 y una longitud maxima de 65.536 tokens, lo que sugiere un enfasis en contextos muy largos (codigo fuente, trazas de compilacion, documentacion de PTX). La innovacion tecnica mas destacable es la reescritura de los tripletes Q/K/V de las capas de atencion lineal en un unico modulo fusionado `in_proj_qkv` mediante un adaptador diagonal por bloques de rango 96 matematicamente equivalente, documentado en `FUSION_PROVENANCE.json`.

Es relevante ahora porque la generacion automatica de kernels CUDA/PTX de bajo nivel es un cuello de botella real en la optimizacion de inferencia y entrenamiento de modelos, y los adaptadores especializados permiten reutilizar un modelo multimodal grande (image-text-to-text) sin reentrenar desde cero. El repositorio es pequeno (1,1 GB) y las descargas son muy bajas (11), lo que indica un artefacto de investigacion temprano mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con atencion lineal en Qwen3.6; adaptador LoRA sobre Q/K/V y demas modulos |
| Parametros totales | No disponible (el adaptador es LoRA; el modelo base Qwen3.6-27B tiene 27B por nombre) |
| Parametros activos | No disponible |
| Longitud de contexto | 65.536 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.6-27B, un modelo multimodal con atencion lineal en el que cada proyeccion de entrada Q/K/V se representa como un unico modulo fusionado `in_proj_qkv` en Transformers. Para preservar la equivalencia matematica, el adaptador de publicacion reescribe cada triplete Q/K/V entrenado de forma independiente con rango 32 como un unico adaptador diagonal por bloques de rango 96; el resto de modulos permanece en rango 32. Los detalles de la conversion estan en `FUSION_PROVENANCE.json`.

El entrenamiento uso la configuracion `s5` del dataset Genghan/PTXBench-Qwen3.6-27B-SFT, con receta interna `fixit-v5-full`: 258 filas, 5 epocas, learning rate 4.65e-4 y longitud maxima de 65.536 tokens. La revision del modelo base probada para la reconstruccion de publicacion es `6a9e13bd6fc8f0983b9b99948120bc37f49c13e9`. No se documentan datos sobre composicion del dataset, uso de RLHF/DPO ni innovaciones adicionales mas alla de la fusion de proyecciones.

## Capacidades

- Generacion de codigo CUDA y PTX de bajo nivel, incluyendo kernels y su reparacion.
- Razonamiento sobre codigo fuente y trazas de compilacion en contextos largos (hasta 65.536 tokens).
- Capacidad multimodal heredada del modelo base (pipeline image-text-to-text), aunque el adaptador se centra en codigo.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: no disponible (no documentado).
- Capacidad especial: adaptador especializado en generacion y reparacion de kernels CUDA; el modelo base puede incluir modo de razonamiento con etiquetas think, no confirmado para este adaptador.

## Casos de uso

- Generacion de kernels CUDA para operaciones personalizadas: el adaptador puede proponer implementaciones de kernels a partir de una descripcion funcional, aprovechando su entrenamiento especifico en PTX/CUDA.
- Reparacion de kernels que fallan la compilacion: dado un fragmento de codigo y el error de `nvcc` o `ptxas`, el modelo puede sugerir correcciones, gracias al enfasis del dataset en tareas de "fix".
- Optimizacion de kernels existentes: reescritura de bucles y gestion de memoria compartida en kernels ya funcionales para mejorar ocupacion, usando el contexto largo para incluir el codigo completo.
- Asistencia en investigacion de compiladores: generacion de variantes de codigo PTX para estudiar el comportamiento de `ptxas` y la seleccion de instrucciones.
- Prototipado rapido en entornos de investigacion: integracion del adaptador en notebooks con `peft` y `transformers` para explorar generacion de codigo de bajo nivel sin reentrenar.
- Generacion de tests y casos de evaluacion: produccion de kernels de referencia y variantes para construir suites de prueba en pipelines de CI, siempre con compilacion y validacion en entorno aislado.
- Analisis de codigo CUDA heredado: el contexto de 65.536 tokens permite cargar modulos completos y pedir explicaciones o refactorizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; al cargar el modelo base de 27B en `torch_dtype="auto"` se requiere hardware de gama alta (orientativamente, decenas de GB de VRAM en precision completa o bf16, y menos con cuantizacion, aunque no se confirma).
- GPU recomendadas: no disponible; por tamano del modelo base, se situa en el rango de A100/H100 o GPUs con suficiente VRAM.
- Compatibilidad con GPU de consumo: no confirmada; el modelo base de 27B probablemente no cabe en GPUs de consumo sin cuantizacion.
- Opciones de despliegue: carga via `peft` + `transformers` (`PeftModel.from_pretrained`); el script `merge_adapter.py` permite crear un modelo fusionado independiente, que requiere descarga completa del base y abundante memoria y disco de CPU, sin GPU.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PTXBench-Qwen3.6-27B-s5 | Adaptador LoRA sobre 27B | 65.536 | Generacion/reparacion CUDA y PTX | No disponible | Hugging Face (11 descargas) |
| Qwen/Qwen3.6-27B (base) | 27B | No disponible | Multimodal generalista | No disponible | Hugging Face |
| Alternativas especializadas en CUDA | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion suficiente para comparar con otros adaptadores especializados en generacion de kernels CUDA.

## Limitaciones y advertencias

- El adaptador hereda las limitaciones del modelo base Qwen3.6-27B, incluyendo sesgos y riesgo de alucinacion.
- Puede emitir codigo CUDA incorrecto o inseguro; los kernels generados deben compilarse y evaluarse en un entorno aislado antes de cualquier uso.
- Es un artefacto de investigacion con muy pocas descargas (11) y sin likes; no hay evidencia de validacion externa.
- La licencia no esta disponible, lo que impide confirmar si se permite uso comercial.
- Los idiomas soportados no estan documentados.
- El adaptador requiere el modelo base completo y una revision concreta (`6a9e13bd...`) para la reconstruccion probada; otras revisiones pueden no ser compatibles.
- No hay datos publicados de benchmarks, latencia ni throughput.
- El entrenamiento se hizo con solo 258 filas, lo que limita la generalizacion fuera del dominio PTXBench.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Genghan/PTXBench-Qwen3.6-27B-s5
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Dataset de SFT: https://huggingface.co/datasets/Genghan/PTXBench-Qwen3.6-27B-SFT
- Fichero de procedencia de la fusion: `FUSION_PROVENANCE.json` (en el repositorio del modelo)
- Script de fusion: `merge_adapter.py` (en el repositorio del modelo)
