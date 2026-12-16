# Harsha001/flint-ROCmFPX

## Resumen

Flint-ROCmFPX es una cuantización en formato GGUF del modelo Flint de RecursiveSI, un modelo de mezcla de expertos (MoE) de 39.785.323.896 parámetros orientado a agentes de programación, con aproximadamente 2,5B de parámetros activos por token. El trabajo lo publica el usuario Harsha001 y utiliza los tipos de peso de baja precisión ROCmFPX, un fork de llama.cpp diseñado para GPUs AMD (Vulkan y HIP/ROCm), con especial atención a equipos Strix Halo.

La relevancia de esta ficha está en la receta de cuantización: el autor demuestra que aplicar 4 bits a las capas no expertas (atención, experto compartido, capas densas y capa de salida) degrada gravemente la calidad, por lo que mantiene esas capas en 8 bits y cuantiza a 4 bits únicamente los 256 expertos enrutados por capa, que concentran cerca del 95% de los pesos. El resultado son ficheros de 22-23 GB que superan en fidelidad a un `Q4_K_M` estándar de llama.cpp (KLD 0,1777 frente a 0,2449) siendo más pequeños.

El repositorio ocupa 119,4 GB e incluye variantes de 4, 6 y 8 bits, además de ficheros descartados. Es importante señalar que estos ficheros requieren un build concreto del fork ROCmFPX y que, según la propia model card, no han sido probados todavía en hardware AMD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer; 256 expertos pequeños por capa, experto compartido, dos capas densas iniciales y capa de salida |
| Parametros totales | 39.785.323.896 |
| Parametros activos | Aproximadamente 2,5B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `Q8_0_ROCMFPX`, `Q6_0_ROCMFPX` (etiquetado como `Q6_K_ROCMFPX`), `Q4_0_ROCMFP4_Q8ATTN`, `Q4_0_ROCMFP4_FAST_Q8ATTN`; también `Q3_0_ROCMFPX` (no publicado) y `Q2_0_ROCMFPX` (no funcional) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (requiere fork ROCmFPX, commit `b130d4995` o posterior) |

## Arquitectura y entrenamiento

Flint es un modelo MoE con 256 expertos pequeños por capa que concentran alrededor del 95% de los pesos. El resto de componentes (atención, experto compartido, las dos capas densas de entrada y la capa de salida) suma solo unos 2B de parámetros, pero las mediciones del autor muestran que cuantizarlos a 4 bits provoca la mayor parte de la pérdida de calidad: con los expertos en BF16 y el resto en 4 bits, el KLD ya alcanzaba 0,473. Por eso los ficheros de 4 bits recomendados mantienen atención, experto compartido, capas densas y salida en `Q8_0_ROCMFPX` (con el embedding de tokens en `Q6_K`) y solo cuantizan a 4 bits los expertos enrutados.

El proceso de cuantización parte de una conversión a BF16 con `convert_hf_to_gguf.py`, genera una importance matrix sobre el texto de calibración `calibration_datav3` en fragmentos de 512 tokens y ejecuta `llama-quantize --imatrix` con la variable `LLAMA_ROCMFPX_TENSOR_SCALE=1`. Esta variable activa una corrección opt-in: cada tensor de pesos (cada experto en los tensores MoE) se multiplica por una potencia de dos antes de cuantizar y el factor inverso se guarda como un tensor `.scale` adicional que llama.cpp aplica a la salida de la matmul. El factor es potencia de dos, por lo que el escalado no introduce pérdida. Sin esta corrección, los pesos de Flint (unas 20 veces más pequeños que los de modelos habituales) hacían que la escala fija por bloque de 32 pesos de ROCmFPX perdiera precisión: un primer fichero de 8 bits llegó a KLD 3,9 con solo un 33% de coincidencia en el token siguiente.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en formato GGUF con plantilla de chat (etiqueta `conversational`).
- Programación y tareas de agente, según la model card del modelo base ("coding agents").
- Razonamiento multi-paso orientado a flujos agénticos.
- Mezcla de expertos con enrutamiento disperso: solo ~2,5B de parámetros activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamaño.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documentan capacidades de visión, audio, tool calling nativo ni modo de razonamiento explícito; no disponible.

## Casos de uso

- Asistente de programación local en estaciones AMD: el modelo puede ejecutarse en un equipo con GPU AMD y 32 GB de memoria unificada usando el fichero `Q4_0_ROCMFP4_Q8ATTN` (23,3 GB), ofreciendo calidad cercana a BF16 en tareas de generación y revisión de código sin depender de la nube.
- Agentes de edición de código en pipelines de integración continua: con ~2,5B de parámetros activos por token, el coste por petición es bajo y permite ejecutar varios pasos de un agente (leer fichero, proponer parche, validar) en una sola máquina.
- Servicio de chat técnico autoalojado: la variante de 8 bits (41,1 GB) o la de 6 bits (32,9 GB) sirven para un asistente conversacional con la máxima fidelidad al modelo original en entornos con memoria suficiente.
- Evaluación de cuantizaciones de baja precisión: el repositorio incluye métricas de perplejidad, KLD y coincidencia de token superior frente a BF16, lo que lo convierte en un caso de referencia para estudiar el impacto de cuantizar expertos MoE de forma selectiva.
- Prototipado de inferencia en Strix Halo: los ficheros están pensados para equipos AMD con memoria unificada grande; el fichero `FAST_Q8ATTN` (22,1 GB) prioriza velocidad cuando la memoria es el límite.
- Investigación sobre formatos de peso ROCmFPX: el caso de Flint, con pesos muy pequeños que rompen la escala fija por bloque, documenta un problema real del formato y su solución mediante escalado por potencia de dos, útil para quien diseñe cuantizaciones propias.
- Despliegue en entornos con requisitos de licencia permisiva: al ser Apache 2.0, puede integrarse en productos comerciales sin restricciones de uso, siempre que se respete la atribución.

## Benchmarks y rendimiento

Mediciones del autor frente al modelo BF16 (perplejidad 19,1433 en WikiText-2 test, 40 fragmentos de 512 tokens). KLD es la divergencia KL media de la distribución del siguiente token respecto a BF16 (menor es mejor) y "Same top" indica la frecuencia con la que la cuantización elige el mismo token siguiente que BF16.

| Fichero | Tamano | PPL | KLD | Same top |
|---|---:|---:|---:|---:|
| `flint-Q8_0_ROCMFPX.gguf` | 41,1 GB | 19,1675 | 0,0747 | 91,02% |
| `flint-Q6_K_ROCMFPX.gguf` | 32,9 GB | 19,7449 | 0,0917 | 89,63% |
| `flint-Q4_0_ROCMFP4_Q8ATTN.gguf` | 23,3 GB | 18,891 | 0,1777 | 84,96% |
| `flint-Q4_0_ROCMFP4_FAST_Q8ATTN.gguf` | 22,1 GB | 18,722 | 0,2071 | 84,23% |
| `Q4_K_M` estándar de llama.cpp (referencia) | 23 GB | 19,92 | 0,2449 | 82,94% |
| `Q4_0_ROCMFP4_STRIX` (retirado) | 21,3 GB | no disponible | 0,5360 | no disponible |
| `Q4_0_ROCMFP4_FAST` (retirado) | 21,2 GB | no disponible | 0,5428 | no disponible |
| `Q3_0_ROCMFPX` (no publicado) | 22,1 GB | no disponible | 0,5523 | no disponible |

Las filas de 4 bits se midieron en una segunda ejecución con una referencia BF16 nueva (perplejidad 19,2141); con el mismo método, el propio BF16 obtiene KLD 0,0284, que es el suelo de la medición. Las filas de 8 y 6 bits provienen de la primera ejecución.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 41,1 GB (8 bits), 32,9 GB (6 bits), 23,3 GB (4 bits recomendado) y 22,1 GB (4 bits rápido), más el espacio de contexto y la caché KV.
- GPU recomendadas: el formato está orientado a GPUs AMD mediante Vulkan y HIP/ROCm; el autor menciona específicamente equipos Strix Halo con memoria unificada de 128 GB. No hay datos de rendimiento en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en GPUs AMD con al menos 24 GB de memoria para las variantes de 4 bits; las de 6 y 8 bits requieren 32 GB o más. No se documenta compatibilidad con GPUs NVIDIA para estos ficheros.
- Opciones de despliegue: exclusivamente el fork ROCmFPX (repositorio `HarshaVardhan3002/ROCmFPX`, commit `b130d4995` o posterior). La model card indica explícitamente que llama.cpp estándar, LM Studio, Ollama y otros builds de ROCmFPX no cargan estos ficheros, porque contienen tensores `.scale` adicionales que los builds antiguos rechazan.
- Latencia y throughput: no disponible. El autor no publica mediciones de velocidad y advierte de que los ficheros no se han probado aún en hardware AMD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KLD vs BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flint-ROCmFPX `Q4_0_ROCMFP4_Q8ATTN` | 39,8B totales, ~2,5B activos | No disponible | 0,1777 (23,3 GB) | Apache 2.0 | GGUF con fork ROCmFPX |
| Flint `Q4_K_M` estándar | 39,8B totales, ~2,5B activos | No disponible | 0,2449 (23 GB) | Apache 2.0 | GGUF estándar de llama.cpp |
| Flint BF16 (modelo base) | 39,8B totales, ~2,5B activos | No disponible | Referencia (PPL 19,1433) | Apache 2.0 | Safetensors en `RecursiveSI/flint` |
| Flint-ROCmFPX `Q8_0_ROCMFPX` | 39,8B totales, ~2,5B activos | No disponible | 0,0747 (41,1 GB) | Apache 2.0 | GGUF con fork ROCmFPX |

La comparación se limita al mismo modelo en distintas cuantizaciones, porque la información disponible no incluye otros modelos comparables de la misma categoría. Los datos de la tabla provienen de las mediciones del autor sobre WikiText-2.

## Limitaciones y advertencias

- Los ficheros no se han probado en hardware AMD; el propio autor lo advierte en la model card. El rendimiento real en Strix Halo u otras GPUs AMD está por verificar.
- Requieren un fork concreto de llama.cpp (`HarshaVardhan3002/ROCmFPX`, commit `b130d4995` o posterior). No funcionan con llama.cpp estándar, LM Studio, Ollama ni otros builds de ROCmFPX, lo que limita su portabilidad.
- Los ficheros contienen tensores `.scale` adicionales que los builds antiguos rechazan; actualizar el fork es obligatorio.
- Riesgo de alucinación: no hay datos específicos del modelo base; como cualquier modelo de lenguaje, puede generar contenido incorrecto, especialmente en tareas de código y razonamiento largo.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible en los metadatos del repositorio.
- Longitud de contexto: no disponible; conviene verificarla en la model card del modelo base antes de usarlo en producción.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el autor aclara que no es una release oficial de Recursive y que todo el crédito del modelo corresponde a sus autores.
- La variante `Q2_0_ROCMFPX` no funciona con este modelo y `Q3_0_ROCMFPX` no se publica por su baja calidad (KLD 0,5523).
- Los ficheros de 4 bits publicados el 2026-10-24 (`Q4_0_ROCMFP4_STRIX` y `Q4_0_ROCMFP4_FAST`) están retirados y deben sustituirse por los nuevos.
- El repositorio ocupa 119,4 GB, por lo que la descarga completa es costosa; conviene bajar solo el fichero necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/flint-ROCmFPX
- Modelo base: https://huggingface.co/RecursiveSI/flint
- Fork ROCmFPX (charlie12345): https://github.com/charlie12345/ROCmFPX
- Fork ROCmFPX usado para generar los ficheros (HarshaVardhan3002): https://github.com/HarshaVardhan3002/ROCmFPX
- Issue sobre la pérdida de precisión en Flint: https://github.com/charlie12345/ROCmFPX/issues/118
- Modelo relacionado del mismo autor (DeepSeek-V4.1-Flash-1214 para Strix Halo): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
