# Harsha001/Nanbeige4.3-33B-ROCmFPX

## Resumen

Nanbeige4.3-33B-ROCmFPX es una cuantizacion del modelo denso Nanbeige4.3-33B, publicado originalmente por Nanbeige y adaptado por el usuario Harsha001 a los formatos ROCmFPX, un fork de llama.cpp con tipos de peso de bajo bit optimizados para GPUs AMD (Vulkan y HIP/ROCm). El modelo base es un transformer denso de 33.118.977.024 parametros orientado a razonamiento, generacion de codigo y flujos agenticos, con soporte nativo de tool calling y un modo de pensamiento previo a la respuesta.

La relevancia de esta ficha no esta en el modelo base sino en el trabajo de cuantizacion: el autor publica mediciones de divergencia KL frente al BF16 original (perplejidad de referencia 21,52 en WikiText-2) para cada archivo, lo que permite elegir el compromiso tamano/calidad con datos en lugar de intuiciones. El hallazgo principal es que el modelo pierde mas calidad a 4 bits de lo habitual: los dos archivos ROCmFP4 quedan claramente mas lejos del BF16 que un Q4_K_M estandar de llama.cpp.

El archivo recomendado es el de 6 bits (27,3 GB), con KLD 0,0220 y un 93,83% de coincidencia en el token siguiente respecto al BF16. El autor advierte de que los archivos no se han probado aun en hardware AMD real y de que el repositorio se vaciara de pesos en las proximas semanas, dejando solo la documentacion. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Nanbeige4.3-33B) |
| Parametros totales | 33.118.977.024 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 512K tokens en el modelo original; 32.768 tokens en el ejemplo de ejecucion del autor |
| Tipos de cuantizacion | Q8_0_ROCMFPX (8 bits), Q6_0_ROCMFPX (6 bits), Q4_0_ROCMFP4_STRIX_O8 (4 bits con capa de salida a 8 bits), Q4_0_ROCMFP4_FAST (4 bits) |
| Idiomas soportados | Ingles y chino |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tipos propietarios del fork ROCmFPX) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 33B parametros, sin mezcla de expertos, entrenado por Nanbeige para tareas de razonamiento, codigo y uso agentico. La model card del autor de la cuantizacion no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO; esa informacion corresponde al repositorio del modelo base y no esta disponible en la informacion proporcionada.

La innovacion tecnica de esta publicacion es el pipeline de cuantizacion. Se parte de una conversion BF16 a GGUF con el script del fork, se calcula una importance matrix sobre el corpus de calibracion `calibration_datav3` en fragmentos de 512 tokens y se ejecuta `llama-quantize --imatrix` una vez por tipo. El archivo `_O8` anade `--output-tensor-type q8_0_rocmfpx` para mantener la capa de salida a 8 bits. La evaluacion de calidad se hizo decodificando cada cuantizacion con el codigo CPU del fork a F16 y puntuando en una GPU NVIDIA con kernels estandar, de modo que las metricas aislan el efecto de los pesos; el autor advierte que los kernels AMD pueden dar resultados ligeramente distintos por el orden de las operaciones en coma flotante.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento multi-paso con modo de pensamiento previo a la respuesta, controlable mediante `enable_thinking=false` en la plantilla de chat.
- Generacion y asistencia de codigo, con enfasis declarado en flujos agenticos.
- Tool calling y function calling, con temperatura recomendada de 1,0 y top-p 0,95 para uso agentico.
- Ejecucion de agentes con razonamiento encadenado.
- Compatibilidad con endpoints (tag `endpoints_compatible` en el repositorio).
- No se declaran capacidades de vision ni de audio.

## Casos de uso

- Asistente de codigo en local sobre GPU AMD: el archivo de 6 bits (27,3 GB) cabe en una GPU de 32 GB o en un equipo Strix Halo, permitiendo autocompletado y refactorizacion sin enviar codigo a servicios externos.
- Agente de automatizacion de tareas con tool calling: la temperatura recomendada de 1,0 y top-p 0,95 para uso agentico sugiere un ajuste pensado para llamadas a funciones encadenadas, util en pipelines de integracion y despliegue.
- Razonamiento con contexto largo: el modelo base admite hasta 512K tokens, lo que permite analizar repositorios completos o documentacion extensa en una sola ventana (aunque el ejemplo de ejecucion del autor limita a 32.768 tokens por coste de memoria).
- Analisis de documentacion tecnica en chino e ingles: el soporte bilingue cubre casos de empresas con equipos mixtos o de ingesta de documentacion en ambos idiomas.
- Despliegue en estaciones de trabajo con GPU de consumo: el archivo FAST de 17,6 GB abre la puerta a equipos con 24 GB de VRAM, aceptando una perdida de calidad notable (KLD 0,1822 frente a 0,0220 del 6 bits).
- Evaluacion comparativa de tecnicas de cuantizacion: las metricas de KLD y coincidencia de token publicadas convierten este repositorio en un banco de pruebas util para investigar el impacto de los tipos de bajo bit en modelos de 33B.

## Benchmarks y rendimiento

Calidad de cuantizacion medida sobre WikiText-2 (40 fragmentos de 512 tokens), con el BF16 como referencia (perplejidad 21,52). KLD es la divergencia KL media de la distribucion del token siguiente respecto al BF16 (menor es mejor); "mismo top" indica la frecuencia con la que la cuantizacion elige el mismo token siguiente que el BF16.

| Archivo | Tamano | PPL | KLD | Mismo top |
|---|---:|---:|---:|---:|
| Q8_0_ROCMFPX | 34,2 GB | 21,711 | 0,0192 | 94,91% |
| Q6_K_ROCMFPX (recomendado) | 27,3 GB | 21,848 | 0,0220 | 93,83% |
| Q4_0_ROCMFP4_STRIX_O8 | 18,6 GB | 21,397 | 0,1114 | 86,56% |
| Q4_0_ROCMFP4_FAST | 17,6 GB | 22,247 | 0,1822 | 79,61% |
| Q4_K_M estandar de llama.cpp (referencia) | ~20 GB | no disponible | 0,0716 | 89,97% |

Mediciones adicionales no publicadas como archivo: Q4_0_ROCMFP4_STRIX plano (KLD 0,1744), FAST con capa de salida a 8 bits (0,1169), STRIX con atencion y salida a 8 bits (~22 GB, 0,0824) y Q3_0_ROCMFPX (0,2193). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 34,2 GB para 8 bits, 27,3 GB para 6 bits, 18,6 GB para el 4 bits con salida a 8 bits y 17,6 GB para el 4 bits rapido, sin contar cache KV.
- GPU recomendadas: GPUs AMD con soporte Vulkan o HIP/ROCm; el autor cita gfx1151 (Strix Halo) y gfx1100 (RX 7900) como objetivos de compilacion. Para el pipeline de cuantizacion se uso una GPU NVIDIA.
- GPU de consumo: el archivo de 6 bits cabe en tarjetas de 32 GB; el de 4 bits rapido puede caber en 24 GB, con perdida de calidad considerable.
- Despliegue: exclusivamente con el fork HarshaVardhan3002/ROCmFPX mediante `llama-server`; llama.cpp estandar, LM Studio y Ollama pueden no cargar estos archivos. Compilacion con `-DGGML_VULKAN=ON` o `-DGGML_HIP=ON`.
- Latencia y throughput: no disponibles; el autor indica que los archivos no se han probado aun en hardware AMD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad de cuantizacion 4 bits (KLD) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-33B-ROCmFPX (6 bits) | 33B denso | 512K (32K en el ejemplo) | 0,0220 a 6 bits | Apache-2.0 | GGUF en HF, pesos con retirada anunciada |
| Nanbeige4.3-33B Q4_K_M estandar | 33B denso | 512K | 0,0716 | Apache-2.0 | llama.cpp estandar |
| Nanbeige4.3-33B BF16 | 33B denso | 512K | referencia (0) | Apache-2.0 | Repositorio del modelo base |

No se dispone de datos de benchmarks de tareas que permitan comparar con modelos de otros autores del mismo tamano; la comparativa se limita a variantes de cuantizacion del mismo modelo.

## Limitaciones y advertencias

- Los archivos no se han probado en hardware AMD; el propio autor lo declara y advierte de posibles diferencias numericas frente a las metricas publicadas.
- Solo funcionan con el fork ROCmFPX especifico; otras builds, incluido llama.cpp estandar, pueden fallar al cargarlos.
- La calidad a 4 bits es inferior a la de un Q4_K_M convencional: KLD 0,1114 y 0,1822 frente a 0,0716, con caidas de coincidencia de token hasta el 79,61%.
- El repositorio eliminara los archivos de pesos en una o dos semanas desde el 13 de diciembre de 2026; solo quedara la documentacion.
- Soporte linguistico limitado a ingles y chino; no se declaran otros idiomas.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la cuantizacion de bajo bit en los archivos de 4 bits.
- No es una publicacion oficial de Nanbeige; los creditos del modelo corresponden a sus autores.
- La perplejidad sobre texto crudo de Wikipedia es alta por tratarse de un modelo ajustado para chat y se mueve dentro del margen de error (±0,8), por lo que no sirve como metrica comparativa entre archivos.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar el `LICENSE` del repositorio base para obligaciones de atribucion.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/Harsha001/Nanbeige4.3-33B-ROCmFPX
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Fork ROCmFPX: https://github.com/HarshaVardhan3002/ROCmFPX
- Repositorio ROCmFPX original citado en la model card: https://github.com/charlie12345/ROCmFPX
