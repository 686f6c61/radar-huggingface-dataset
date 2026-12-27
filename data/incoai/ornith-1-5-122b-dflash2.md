# incoai/Ornith-1.5-122B-DFlash2

## Resumen

Ornith-1.5-122B-DFlash2 es un modelo borrador (draft model) especializado en decodificación especulativa, desarrollado por Inco AI para acelerar la inferencia del modelo objetivo ornith-ai/Ornith-1.5-122B. No es un modelo de lenguaje autónomo: se ejecuta dentro de un servidor de decodificación especulativa como SGLang y propone bloques de tokens que el modelo objetivo verifica después, manteniendo la salida sin pérdidas (la decodificación greedy coincide exactamente con la del objetivo y el muestreo preserva su distribución).

La innovación principal es el uso de block diffusion: DFlash 2 predice un bloque completo de tokens en una sola pasada, conserva los mejores candidatos en cada posición y un selector ligero traza una trayectoria coherente a través de ellos. Convoluciones dinámicas de dos derivaciones (two-tap) en el backbone evitan la degradación del borrador hacia el final del bloque. En las evaluaciones del autor, con un tamaño de bloque de 16 (15 tokens borrador por paso de verificación), se obtienen aceleraciones de hasta 2,98× en throughput a concurrencia 32 (GSM8K) sobre el modelo de destino.

El modelo pesa aproximadamente 930 millones de parámetros según los metadatos del Hub y se distribuye bajo licencia Apache 2.0 en safetensors, con soporte nativo para SGLang 1.0.1. Su relevancia actual radica en que permite desplegar el modelo objetivo de 122B con latencias muy reducidas sin alterar la calidad de las respuestas, algo crítico para aplicaciones en producción con restricciones de latencia y coste por token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block-diffusion drafter para decodificacion especulativa (backbone con convoluciones dinamicas two-tap y selector de trayectoria de candidatos) |
| Parametros totales | 930.278.912 (metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredado del modelo objetivo, no especificado en la ficha) |
| Tipos de cuantizacion | no disponible para el borrador (los pesos se distribuyen en safetensors); el modelo objetivo soporta GGUF Q8_0 y K-quants, con una advertencia sobre el token de mascara (248077) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

DFlash 2 es un borrador de difusion por bloques (block diffusion) integrado en pipelines de decodificacion especulativa. En lugar de predecir tokens uno a uno, propone un bloque completo de 16 tokens en una unica pasada, reteniendo los mejores candidatos en cada posicion del bloque; un selector ligero elige despues una ruta coherente a traves de esos candidatos. Para evitar que la calidad del borrador decaiga hacia el final del bloque, el backbone incorpora convoluciones dinamicas de dos derivaciones (two-tap dynamic convolutions). La decodificacion es sin perdidas: con decodificacion greedy la salida coincide exactamente con la del modelo objetivo y con muestreo se preserva la distribucion del objetivo.

No se dispone de datos detallados sobre el dataset de entrenamiento, el numero de tokens, ni sobre si se emplearon tecnicas como RLHF o DPO; la informacion publicada se centra en el mecanismo de borrador y en las mediciones de aceptacion y throughput. El modelo se apoya en el modelo objetivo ornith-ai/Ornith-1.5-122B, del cual lee embeddings especificos (en particular la fila del token de mascara 248077), y para el que se enlaza como recurso adicional `mask_embedding.safetensors`, copia exacta en BF16 de la fila del objetivo para entornos GGUF. El borrador se ejecuta por defecto en SGLang 1.0.1 con `--speculative-algorithm DFLASH`, `--speculative-num-draft-tokens 16`, y en las evaluaciones del autor se uso SGLang 0.5.21 sobre dos GPU NVIDIA GB300 en TP2, con TensorRT-LLM para la atencion del objetivo y FlashAttention 4 para la atencion del borrador.

## Capacidades

- No es un modelo generativo autonomo: su funcion es proponer tokens de borrador para que el modelo objetivo (Ornith-1.5-122B) los verifique en decodificacion especulativa.
- Decodificacion sin perdidas: la salida greedy reproduces exactamente la del objetivo y el muestreo preserva la distribucion del modelo objetivo.
- Reduccion de latencia y aumento de throughput en tareas de generacion de texto (hasta 2,98× en configuraciones de alta concurrencia segun el autor).
- Compatibilidad con el estado del arte de tool calling, razonamiento y codigo en la medida en que los hereda del modelo objetivo; el borrador en si no implementa estas capacidades de forma independiente.
- Soporte nativo en SGLang 1.0.1 como algoritmo `DFLASH`.
- Funcionamiento con thinking activado (la evaluacion se realizo con thinking habilitado).
- No se documentan capacidades de vision, audio ni otras modalidades.
- No se documentan capacidades multilingues especificas.

## Casos de uso

- **Produccion de modelos LLM de gran tamano con baja latencia**: el borrador reduce el numero de pasos de decodificacion del modelo objetivo; en tareas de matematicas se alcanzan 705,5 tokens/s a concurrencia 1 frente a 265,8 en autoregresivo (2,65×). Es adecuado para servicios de chat y razonamiento con requisitos de latencia estrictos.
- **Generacion de codigo en servidores de inferencia**: en HumanEval se obtiene una longitud de aceptacion de 8,64 tokens por paso de verificacion y un throughput de 672,1 tokens/s a concurrencia 1 (2,53×). Se integra en un servidor SGLang existente sin modificar la salida del modelo objetivo, lo que simplifica el despliegue en pipelines de asistencia al programador.
- **Pipelines de evaluacion y benchmarks a gran escala**: al mantener la salida sin perdidas, el borrador permite ejecutar evaluaciones masivas (por ejemplo, 128 muestras por tarea en los benchmarks del autor) en mucho menos tiempo, sin comprometer la comparabilidad de los resultados con decodificacion autoregresiva.
- **Servicio multiusuario de alta concurrencia**: a concurrencia 32 en GSM8K se alcanzan 4.043,1 tokens/s (2,98× sobre autoregresivo). Resulta adecuado para endpoints con muchos usuarios concurrentes compartiendo el modelo objetivo con cache KV reutilizable.
- **Aplicaciones de atencion al cliente automatizada con turnos largos**: el borrador acelera la generacion de respuestas del objetivo; en tareas conversacionales tipo MT-Bench la mejora es de 1,34× a concurrencia 1 y 1,17× a concurrencia 8, con un coste de integracion reducido en SGLang.
- **Ajuste de costes por token en despliegues existentes**: al aumentar el throughput del modelo objetivo sin cambiar su comportamiento, permite atender mas trafico con el mismo hardware (por ejemplo, dos GPU GB300 en TP2), reduciendo el coste amortizado por token generado.
- **Desarrollo de herramientas de decodificacion especulativa**: dado que el modelo es open source (Apache 2.0) y esta pensado para SGLang, sirve de referencia para investigar y evaluar tecnicas de block diffusion y seleccion de trayectorias en borradores de decodificacion especulativa.

## Benchmarks y rendimiento

Las mediciones del autor se realizaron sobre dos GPU NVIDIA GB300 en TP2, con SGLang 0.5.21, 128 muestras por tarea, tamano de bloque 16 (15 tokens de borrador por paso), parametros de muestreo de Ornith (temperatura 0,6, top-p 0,95, top-k 20) y thinking activado. La longitud de aceptacion es la media de tokens generados dividida por los pasos de verificacion a concurrencia 1.

**Longitud de aceptacion (concurrencia 1):**

| Tarea | DFlash 2 |
|---|---:|
| GSM8K | 8,33 |
| MATH-500 | 9,20 |
| HumanEval | 8,64 |
| MBPP | 6,37 |
| MT-Bench | 5,41 |

**Throughput (tokens de salida por segundo; entre parentesis, aceleracion frente a autoregresivo):**

| Tarea | Autoregresivo (C1) | DFlash 2 (C1) | Autoregresivo (C8) | DFlash 2 (C8) | Autoregresivo (C32) | DFlash 2 (C32) |
|---|---:|---:|---:|---:|---:|---:|
| GSM8K | 257,9 | 585,5 (2,27×) | 994,8 | 1.866,8 (1,88×) | 1.358,5 | 4.043,1 (2,98×) |
| MATH-500 | 265,8 | 705,5 (2,65×) | 1.020,0 | 2.378,4 (2,33×) | 1.845,4 | 4.440,1 (2,41×) |
| HumanEval | 265,2 | 672,1 (2,53×) | 1.076,3 | 2.295,0 (2,13×) | 1.930,6 | 4.811,0 (2,49×) |
| MBPP | 262,4 | 519,4 (1,98×) | 984,1 | 1.562,3 (1,59×) | 1.570,7 | 3.124,7 (1,99×) |
| MT-Bench | 265,0 | 355,0 (1,34×) | 1.001,9 | 1.173,5 (1,17×) | 1.691,6 | 2.287,1 (1,35×) |

No se han publicado en la informacion disponible resultados de benchmarks de calidad (MMLU, HumanEval de precision, GSM8K de precision) para el borrador, dado que no es un modelo generativo autonomo; la calidad de las salidas depende integramente del modelo objetivo Ornith-1.5-122B.

## Requisitos de hardware

- VRAM adicional para el borrador: el modelo tiene 930 millones de parametros en safetensors, de modo que su huella en VRAM es pequena comparada con la del modelo objetivo de 122B; la cuantizacion no esta documentada en la ficha. El despliegue de referencia usa dos GPU NVIDIA GB300 en TP2 para el modelo objetivo y el borrador conjuntamente.
- GPU recomendadas: el autor evalua sobre NVIDIA GB300 (TP2); no se proporcionan datos sobre A100, H100 ni GPU de consumo. El modelo objetivo (122B) requiere hardware de centro de datos salvo cuantizaciones agresivas no documentadas aqui.
- Cabe en GPU de consumo: no aplica para el despliegue completo del modelo objetivo; el borrador en si no se ha verificado en GPU de consumo en la informacion disponible.
- Opciones de despliegue: SGLang 1.0.1 con `--speculative-algorithm DFLASH` y `--speculative-num-draft-model-path incoai/Ornith-1.5-122B-DFlash2` (comando de referencia en la model card); se mencionan FlashAttention 4 para la atencion del borrador y TensorRT-LLM para la atencion del objetivo. No se documenta soporte para llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput estimados: los datos del autor en GB300 TP2 oscilan entre 355 y 705,5 tokens/s a concurrencia 1 y hasta 4.811,0 tokens/s a concurrencia 32 segun la tarea, con aceleraciones de 1,17× a 2,98× sobre autoregresivo.
- Nota sobre GGUF: si el objetivo se sirve en GGUF Q8_0 o K-quants, la aceptacion del borrador aproximadamente se duplica a la mitad (se divide por dos) porque la fila del token de mascara (248077) se almacena como ceros; puede solventarse cargando `mask_embedding.safetensors` en su lugar.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos de borrador (draft models) comparables en la informacion proporcionada, ni de resultados comparativos frente a otras tecnicas de decodificacion especulativa (por ejemplo, EAGLE, Medusa o borradores de decodificacion especulativa estandar). Las unicas referencias comparativas disponibles son las del propio autor frente a decodificacion autoregresiva del modelo objetivo.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| incoai/Ornith-1.5-122B-DFlash2 | 930,3 M | no disponible | 1,17×-2,98× throughput vs. autoregresivo (datos del autor) | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo objetivo ornith-ai/Ornith-1.5-122B y un servidor de decodificacion especulativa compatible (SGLang). Usarlo fuera de ese entorno no produce salidas validas.
- Sesgos conocidos: no disponibles. Los sesgos de las respuestas dependen del modelo objetivo Ornith-1.5-122B, no del borrador.
- Riesgo de alucinacion: no aplica al borrador de forma directa, ya que la decodificacion es sin perdidas y la salida coincide con la del modelo objetivo; la calidad de las respuestas hereda las limitaciones del objetivo.
- Idiomas: no se especifican los idiomas soportados en la ficha; la cobertura linguistica efectiva sera la del modelo objetivo.
- Restricciones de licencia: Apache 2.0, que permite uso comercial con atribucion y sin obligacion de compartir modificaciones; debe cumplirse tambien con la licencia del modelo objetivo que se utilice conjuntamente.
- Advertencia para produccion: con objetivos en GGUF Q8_0 o K-quants, la aceptacion se reduce aproximadamente a la mitad si no se carga la fila del token de mascara desde `mask_embedding.safetensors`.
- Compatibilidad de versiones: el ejemplo de la model card fija SGLang 1.0.1 (evaluaciones con SGLang 0.5.21); conviene verificar compatibilidad con versiones distintas.
- No se documentan requisitos de hardware minimos para el borrador ni su comportamiento en GPU de menor capacidad, lo que dificulta dimensionar despliegues fuera de la configuracion de referencia (GB300 TP2).
- Los datos de rendimiento provienen exclusivamente del autor (128 muestras por tarea) y no han sido reproducidos de forma independiente segun la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/incoai/Ornith-1.5-122B-DFlash2
- Modelo objetivo: https://huggingface.co/ornith-ai/Ornith-1.5-122B
- Blog de DFlash 2: https://inco.ai/blog/dflash2/
- Repositorio GitHub de DFlash: https://github.com/z-lab/dflash
- Repositorio SGLang: https://github.com/sgl-project/sglang
