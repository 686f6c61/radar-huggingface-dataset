# Harsha001/LFM3-1.7B-Base-ROCmFPX

## Resumen

LFM3-1.7B-Base-ROCmFPX es una cuantización comunitaria del modelo base LiquidAI/LFM3-1.7B-Base, publicada por el usuario Harsha001 (HarshaVardhan3002 en GitHub). No se trata de un modelo nuevo, sino de una conversión a formato GGUF realizada con un fork propio de llama.cpp denominado ROCmFPX, orientado a tipos de peso de baja precisión para GPUs AMD, Vulkan y HIP/ROCm. El objetivo es permitir la ejecución eficiente de un transformer de 1.728 millones de parámetros en hardware de consumo y en plataformas integradas como AMD Strix Halo.

El modelo subyacente es un transformer denso de la familia LFM3 de Liquid AI, en su variante base (sin ajuste conversacional), pensado para fine-tuning y continuación de texto. Esta cuantización ofrece tres archivos: 8 bits (1,80 GB), 6 bits (1,43 GB, recomendado) y 4 bits para Strix Halo (1,06 GB). Los archivos requieren el fork ROCmFPX: llama.cpp estándar, LM Studio u Ollama pueden no cargarlos.

La relevancia actual es doble: por un lado, demuestra que las cuantizaciones de 6 bits con escalas por tensor pueden superar a las de referencia de llama.cpp en el mismo tamaño (divergencia KL de 0,0031 frente a 0,0039); por otro, es un ejemplo de cuantización de bajo bit orientada a aceleradores AMD, un nicho tradicionalmente menos cubierto que el ecosistema NVIDIA. El autor advierte que los archivos se validaron en CPU y no se han probado aún en hardware AMD real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia LFM3 de Liquid AI); detalles internos no disponibles |
| Parámetros totales | 1.728.801.742 (1,7 B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | ROCmFPX 8 bits (Q8_0_ROCMFPX), ROCmFPX 6 bits (Q6_0_ROCMFPX, recomendado), ROCmFP4-FAST 4 bits para Strix Halo |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (uso comercial permitido por debajo de 10 M USD de ingresos anuales) |
| Formato de pesos | GGUF (cuantizado); el modelo base original en safetensors |
| Tamaño de archivo | 1,80 GB (8 bits), 1,43 GB (6 bits), 1,06 GB (4 bits) |
| Divergencia KL vs BF16 | 0,0007 (8 bits), 0,0031 (6 bits), 0,040 (4 bits) |
| Coincidencia de token top vs BF16 | 98,7 % (8 bits), 96,9 % (6 bits), 89,7 % (4 bits) |
| Runtime requerido | Fork ROCmFPX de llama.cpp (Vulkan o HIP/ROCm) |
| Modelo base | LiquidAI/LFM3-1.7B-Base |

## Arquitectura y entrenamiento

El modelo subyacente LFM3-1.7B-Base es un transformer denso de 1,7 mil millones de parámetros desarrollado por Liquid AI, publicado como modelo base preentrenado sin ajuste conversacional. La información proporcionada no detalla la composición del dataset de entrenamiento, el número de tokens ni si se aplicaron técnicas de RLHF o DPO; el modelo es explícitamente "base", por lo que no incorpora alineación conversacional.

La contribución técnica de esta ficha es el proceso de cuantización. Se partió de una conversión BF16 a GGUF con el script `convert_hf_to_gguf.py` del fork. Después se calculó una importance matrix (imatrix) sobre el corpus de calibración `calibration_datav3` en fragmentos de 512 tokens, y se cuantizó con `llama-quantize --imatrix` para todos los archivos. El archivo de 6 bits emplea `LLAMA_ROCMFPX_TENSOR_SCALE=1`, que almacena una escala potencia de dos por tensor de pesos (aplicada automáticamente en tiempo de ejecución) y usa `--token-embedding-type q6_K`. Las métricas de fidelidad se midieron sobre 40 fragmentos de 512 tokens del split de test de WikiText-2 contra el GGUF BF16, en CPU.

## Capacidades

- Generación de texto y continuación de texto: el modelo es base, por lo que su uso natural es completar o continuar un prompt, no mantener una conversación.
- Fine-tuning: al ser un modelo base preentrenado, está pensado para ajuste fino sobre dominios o tareas concretas.
- Soporte de tool calling / function calling: no disponible en el modelo base.
- Soporte de agentes y razonamiento multi-paso: no disponible; requiere ajuste conversacional o de instrucciones.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en esta variante. La model card menciona que LFM3-Omni y LFM3-Audio existen en la familia, pero requieren trabajo adicional en llama.cpp upstream y no están cubiertos por estos archivos.
- Inferencia en hardware AMD: los archivos ROCmFPX están diseñados para kernels Vulkan y HIP/ROCm, incluidos kernels FP4 rápidos para Strix Halo.

## Casos de uso

- Fine-tuning de dominio en hardware modesto: el archivo de 6 bits (1,43 GB) permite experimentar con ajuste fino o adaptación de un modelo de 1,7 B en equipos con poca VRAM, usando el modelo base como punto de partida antes de exportar a otros formatos.
- Autocompletado y continuación de texto en local: al ser un modelo base, encaja en tareas de predicción de siguiente token, generación de borradores o completado de plantillas sobre textos técnicos, ejecutándose en GPUs integradas AMD.
- Prototipado en Strix Halo: el archivo de 4 bits (1,06 GB) con kernels FP4 está pensado para portátiles y mini-PC con AMD Strix Halo, donde el rendimiento por vatio y el tamaño importan más que la fidelidad máxima.
- Evaluación de cuantizaciones: los datos de divergencia KL y coincidencia de token top permiten usar estos archivos como referencia para comparar estrategias de cuantización de bajo bit en modelos pequeños.
- Pipelines de generación por lotes en CPU: los archivos se validaron en CPU, por lo que pueden servir para tareas de generación offline donde no hay GPU disponible, siempre que se compile el fork ROCmFPX.
- Base para modelos conversacionales: combinado con un ajuste de instrucciones posterior, el modelo base puede transformarse en un asistente ligero para entornos con restricciones de memoria, partiendo de la variante de 6 bits como checkpoint inicial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos cuantitativos son las métricas de fidelidad de cuantización frente al GGUF BF16, medidas sobre WikiText-2 (40 fragmentos de 512 tokens, CPU):

| Archivo | Tamaño | Divergencia KL vs BF16 | Coincidencia token top |
|---|---:|---:|---:|
| ROCmFPX 8 bits (Q8_0_ROCMFPX) | 1,80 GB | 0,0007 | 98,7 % |
| ROCmFPX 6 bits (Q6_0_ROCMFPX) | 1,43 GB | 0,0031 | 96,9 % |
| ROCmFPX 4 bits (ROCmFP4-FAST Strix) | 1,06 GB | 0,040 | 89,7 % |
| llama.cpp Q8_0 (referencia) | 1,85 GB | 0,0006 | 98,7 % |
| llama.cpp Q6_K (referencia) | 1,43 GB | 0,0039 | 96,6 % |
| llama.cpp Q4_K_M (referencia) | 1,10 GB | 0,0267 | 92,0 % |

El dato más relevante es que el archivo ROCmFPX de 6 bits supera al Q6_K estándar en el mismo tamaño (0,0031 frente a 0,0039 de divergencia KL). El archivo de 4 bits, en cambio, se desvía más que el Q4_K_M estándar (0,040 frente a 0,0267), por lo que el autor recomienda los de 6 u 8 bits cuando prima la calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB para el archivo de 4 bits, 1,5 GB para el de 6 bits y 1,9 GB para el de 8 bits, más el overhead del contexto y del runtime.
- GPU recomendadas: GPUs AMD con soporte Vulkan o HIP/ROCm, incluida la iGPU de Strix Halo (objetivo del archivo de 4 bits) y RX 7900 (gfx1100) según el ejemplo de compilación del autor. No se mencionan requisitos para NVIDIA.
- Cabe en GPU de consumo: sí, cualquier GPU con 2 GB o más de memoria libre; también en iGPU AMD y en CPU.
- Opciones de despliegue: exclusivamente el fork ROCmFPX de llama.cpp, compilado con `-DGGML_VULKAN=ON` o `-DGGML_HIP=ON -DAMDGPU_TARGETS=gfx1151` (o gfx1100). llama.cpp estándar, LM Studio, Ollama y otras builds pueden no cargar los archivos.
- Latencia y throughput: no disponibles. El autor indica que los archivos se comprobaron en CPU y no se han probado en hardware AMD.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-Base-ROCmFPX (esta ficha) | 1,7 B | No disponible | GGUF ROCmFPX 4/6/8 bits | LFM Open License v1.0 | Hugging Face, requiere fork ROCmFPX |
| LiquidAI/LFM3-1.7B-Base (original) | 1,7 B | No disponible | safetensors BF16 | LFM Open License v1.0 | Hugging Face |
| LFM3-1.7B (variante conversacional) | 1,7 B | No disponible | No disponible | LFM Open License v1.0 | Hugging Face |
| Cuantización estándar Q6_K del mismo modelo | 1,7 B | No disponible | GGUF Q6_K | LFM Open License v1.0 | Generable con llama.cpp |

No se dispone de datos de benchmarks de tareas que permitan comparar el rendimiento del modelo frente a alternativas de otros fabricantes; la comparación se limita a formato, licencia y fidelidad de cuantización.

## Limitaciones y advertencias

- Es un modelo base, no conversacional: no está ajustado para seguir instrucciones ni para chat; para conversación hay que usar LFM3-1.7B o aplicar un ajuste de instrucciones.
- Los archivos se validaron en CPU y no se han probado en hardware AMD, pese a estar diseñados para él; el rendimiento real en ROCm/Vulkan está sin verificar.
- Dependencia de un fork no oficial: llama.cpp estándar, LM Studio y Ollama pueden no cargar los archivos, lo que limita la portabilidad.
- El archivo de 4 bits se aleja más del BF16 que el Q4_K_M estándar (KL 0,040 frente a 0,0267); no es recomendable cuando la calidad es prioritaria.
- Las métricas del archivo de 8 bits y del de 4 bits provienen de una ejecución de octubre con recetas casi idénticas y aún no se han sustituido por mediciones propias.
- Riesgo de alucinación: inherente a un modelo base de 1,7 B sin alineación; no se han publicado evaluaciones de sesgo ni de seguridad.
- Licencia restrictiva para grandes empresas: el uso comercial solo está cubierto por debajo de 10 millones de USD de ingresos anuales; por encima, no está permitido sin acuerdo adicional.
- Aviso de retirada: el autor anunció el 13 de diciembre de 2026 que los archivos se eliminarán en una o dos semanas para dejar espacio a modelos más nuevos; el repositorio y el README permanecerán como documentación.
- Idiomas soportados y longitud de contexto no documentados, lo que dificulta planificar despliegues multilingües o con contextos largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/LFM3-1.7B-Base-ROCmFPX
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Fork ROCmFPX: https://github.com/HarshaVardhan3002/ROCmFPX
- Pull request de soporte LFM3 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/31252
- Licencia LFM Open License v1.0: archivo LICENSE del repositorio
