# Harsha001/Sage-A1.5-ROCmFPX

## Resumen

Sage-A1.5-ROCmFPX es una cuantización en formato GGUF del modelo base InternScience/Sage-A1.5, un modelo de mezcla de expertos (MoE) de 35.505.251.456 parámetros desarrollado por el Shanghai AI Laboratory y orientado a tareas agénticas. La cuantización la publica el usuario Harsha001 y utiliza los tipos de peso de baja precisión ROCmFPX, un fork de llama.cpp diseñado para GPUs AMD (Vulkan y HIP/ROCm), con especial atención a los APU Strix Halo (`gfx1151`).

La relevancia de esta publicación radica en que ofrece versiones cuantizadas de 8 y 4 bits con mediciones de calidad explícitas (perplejidad, divergencia KL respecto a BF16 y coincidencia en el token siguiente) sobre WikiText-2, lo que permite evaluar la pérdida de calidad antes de desplegar. El archivo recomendado por el autor es `Q4_0_ROCMFP4_STRIX` (19,1 GB), además de un proyector de visión en F16.

Es importante señalar que estos archivos solo cargan en una compilación ROCmFPX de llama.cpp: las versiones estándar de llama.cpp, LM Studio y Ollama no reconocen estos tipos de peso. El autor indica además que los archivos no han sido probados todavía en hardware AMD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), según los tags del repositorio; detalles de arquitectura del modelo base no disponibles |
| Parametros totales | 35.505.251.456 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ROCmFPX `Q8_0_ROCMFPX` (8 bits), ROCmFP4 `Q4_0_ROCMFP4_STRIX` (4 bits, recomendado); también existieron `Q6_K_ROCMFPX`, `Q4_0_ROCMFP4_FAST` y `Q2_0_ROCMFPX`, retirados del repositorio |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería `gguf`), más proyector de visión `mmproj-Sage-A1.5-F16.gguf` |

## Arquitectura y entrenamiento

El modelo base es InternScience/Sage-A1.5, un MoE de 35.505.251.456 parámetros etiquetado como agéntico y conversacional, desarrollado por el Shanghai AI Laboratory. La información disponible no detalla el número de parámetros activos, la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron técnicas de alineación como RLHF o DPO.

El proceso de cuantización sí está documentado: conversión a GGUF en BF16 con `convert_hf_to_gguf.py` (y `--mmproj --outtype f16` para el proyector de visión), cálculo de una matriz de importancia (imatrix) desde el modelo BF16 sobre el corpus de calibración `calibration_datav3` en fragmentos de 512 tokens, y cuantización con `llama-quantize --imatrix` usando el fork HV3002/ROCmFPX (ROCmFPX `fb08d7c` fusionado sobre llama.cpp upstream). La evaluación de calidad se realizó expandiendo cada cuantización de vuelta a F16 con `llama-quantize --allow-requantize` y midiendo con kernels F16 estándar en GPU NVIDIA, porque los kernels CUDA propios del fork para estos tipos no son correctos en NVIDIA. Como comprobación del método, un modelo de 9B con `Q8_0_ROCMFPX` dio KLD 0,0050 en GPU frente a 0,0054 en CPU.

## Capacidades

- Generación de texto conversacional y orientada a agentes, según los tags `agentic`, `conversational` y `text-generation`.
- Capacidades multimodales de visión mediante el proyector `mmproj-Sage-A1.5-F16.gguf` (convertido, pero no probado según el autor).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Soporte de plantilla de chat mediante `--jinja` en `llama-server`.
- Capacidades de tool calling, razonamiento multi-paso, matemáticas o código: no disponibles en la información proporcionada.
- Cobertura multilingüe: no disponible.

## Casos de uso

- Despliegue en APUs AMD Strix Halo (`gfx1151`): el archivo `Q4_0_ROCMFP4_STRIX` (19,1 GB) está calibrado específicamente para esta arquitectura y permite ejecutar un MoE de 35B en equipos con memoria unificada, usando el backend Vulkan o HIP del fork ROCmFPX.
- Flujos agénticos y conversacionales en local: el modelo base está etiquetado como agéntico, por lo que puede servir como backend de agentes con `llama-server` y plantilla Jinja, siempre que se acepte la dependencia del fork.
- Evaluación de cuantizaciones de baja precisión: las tablas de PPL, KLD y coincidencia en el token siguiente permiten decidir entre 8 bits (36,7 GB, KLD 0,0107) y 4 bits (19,1 GB, KLD 0,0537) según la memoria disponible y la tolerancia a la degradación.
- Inferencia multimodal experimental: con el proyector F16 (0,9 GB) se puede habilitar entrada de imagen, aunque el autor advierte de que no está probado.
- Investigación sobre formatos de cuantización para AMD: el repositorio documenta el comportamiento de los bloques ROCmFPX (incluida la limitación del paso mínimo de escala en 8 bits) y sirve como referencia reproducible para comparar kernels Vulkan, HIP y CUDA.
- Prototipado en entornos sin GPU NVIDIA: al usar tipos de peso orientados a Vulkan/HIP, permite experimentar con un MoE de 35B en hardware AMD donde las cuantizaciones estándar de llama.cpp no están optimizadas.

## Benchmarks y rendimiento

Mediciones de calidad frente al modelo BF16 (72 GB, perplejidad 6,2751) sobre WikiText-2 test, 40 fragmentos de 512 tokens:

| Archivo | Tamano | PPL | KLD | Same top | Notas |
|---|---:|---:|---:|---:|---|
| `Sage-A1.5-Q8_0_ROCMFPX.gguf` | 36,7 GB | 6,2945 | 0,0107 | 95,62% | 8 bits, el más cercano a BF16 |
| `Sage-A1.5-Q6_K_ROCMFPX.gguf` (retirado) | 29,4 GB | 6,2826 | 0,0115 | 95,05% | 6 bits, casi tan cercano como 8 bits |
| `Sage-A1.5-Q4_0_ROCMFP4_STRIX.gguf` | 19,1 GB | 6,4536 | 0,0537 | 88,81% | Recomendado; receta 4 bits para Strix Halo (`gfx1151`) |
| `Sage-A1.5-Q4_0_ROCMFP4_FAST.gguf` (retirado) | 19,0 GB | 6,4873 | 0,0543 | 89,19% | 4 bits orientado a velocidad (una escala por bloque) |
| `Sage-A1.5-Q2_0_ROCMFPX.gguf` (retirado) | 11,4 GB | 10,4152 | 0,5274 | 70,22% | El más pequeño; pérdida de calidad clara |
| `mmproj-Sage-A1.5-F16.gguf` | 0,9 GB | — | — | — | Proyector de visión F16, convertido pero no probado |

No publicado en el repositorio: `Q3_0_ROCMFPX` (19,8 GB, PPL 6,6816, KLD 0,0741, same top 87,80%), descartado por ser mayor que el archivo de 4 bits y estar más lejos de BF16.

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 36,7 GB para `Q8_0_ROCMFPX`; 19,1 GB para `Q4_0_ROCMFP4_STRIX`; 0,9 GB adicionales si se carga el proyector de visión.
- GPU recomendadas: APUs AMD Strix Halo (`gfx1151`) para el archivo `Q4_0_ROCMFP4_STRIX`; Radeon RX 7900 (`gfx1100`) como objetivo alternativo de compilación HIP según las instrucciones del autor.
- GPU de consumo: el archivo de 4 bits (19,1 GB) puede caber en GPUs con 24 GB de VRAM, pero la información disponible no confirma pruebas en hardware AMD ni en tarjetas concretas.
- Despliegue: exclusivamente mediante el fork ROCmFPX de llama.cpp (compilación con `-DGGML_VULKAN=ON` o `-DGGML_HIP=ON -DAMDGPU_TARGETS=gfx1151`), ejecutando `llama-server -m <archivo> -ngl 999 -fa on --jinja`. No compatible con llama.cpp estándar, LM Studio ni Ollama.
- Latencia y throughput: no disponibles para este modelo. El autor menciona, como referencia de otro modelo en el mismo hardware, unos 21 tokens por segundo para DeepSeek-V4.1-Flash-1214 en un Strix Halo de 128 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad medida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sage-A1.5-ROCmFPX (esta ficha) | 35.505.251.456 (MoE) | no disponible | PPL 6,4536 / KLD 0,0537 (Q4, WikiText-2) | Apache-2.0 | GGUF solo para fork ROCmFPX |
| InternScience/Sage-A1.5 (base) | 35.505.251.456 (MoE) | no disponible | PPL 6,2751 en BF16 | Apache-2.0 | Pesos originales en Hugging Face |
| DeepSeek-V4.1-Flash-1214 (Strix Halo GGUF) | no disponible | no disponible | no disponible | no disponible | GGUF para Strix Halo de 128 GB, ~21 tok/s según la comunidad |

No se dispone de datos suficientes para comparar con otras alternativas de la misma categoría (MoE de ~35B para despliegue local en AMD).

## Limitaciones y advertencias

- Los archivos solo cargan en una compilación ROCmFPX de llama.cpp; llama.cpp estándar, LM Studio y Ollama no reconocen estos tipos de peso.
- El autor advierte explícitamente de que los archivos no han sido probados en hardware AMD; las mediciones de calidad se hicieron con kernels F16 estándar en GPU NVIDIA tras expandir las cuantizaciones, y los resultados en GPU AMD pueden diferir ligeramente por el orden de las operaciones.
- Los kernels CUDA del fork para estos tipos no son correctos en NVIDIA, por lo que no se usaron en la evaluación.
- El archivo de 8 bits no está tan cerca de BF16 como un `Q8_0` estándar: los bloques ROCmFPX tienen un paso mínimo de escala fijo, de modo que los bloques de pesos pequeños conservan menos de 8 bits efectivos (issue ROCmFPX#118).
- La cuantización de 2 bits (`Q2_0_ROCMFPX`) mostraba una pérdida de calidad clara (PPL 10,4152, KLD 0,5274) y fue retirada; la de 3 bits no se publicó por ser peor y más grande que la de 4 bits.
- El proyector de visión está convertido pero no probado.
- No es una publicación oficial de InternScience; todos los créditos del modelo corresponden a sus autores.
- No hay información disponible sobre sesgos, riesgo de alucinación, idiomas soportados, longitud de contexto ni restricciones adicionales de la licencia Apache-2.0 para uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Sage-A1.5-ROCmFPX
- Modelo base: https://huggingface.co/InternScience/Sage-A1.5
- Fork ROCmFPX: https://github.com/charlie12345/ROCmFPX
- Fork utilizado para la cuantización: https://github.com/HV3002/ROCmFPX
- Issue sobre escalas en 8 bits: https://github.com/charlie12345/ROCmFPX/issues/118
- Modelo relacionado para Strix Halo: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
