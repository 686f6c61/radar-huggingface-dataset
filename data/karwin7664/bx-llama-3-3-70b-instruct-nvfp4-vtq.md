# karwin7664/BX-Llama-3.3-70B-Instruct-NVFP4-VTQ

## Resumen

BX-Llama-3.3-70B-Instruct-NVFP4-VTQ es una conversion cuantizada del modelo Llama-3.3-70B-Instruct (en su variante publicada por unsloth) realizada por el usuario karwin7664 para el runtime BlackwellXceed-Dense (`bxd`). El artefacto principal son pesos en formato GGUF con cuantizacion NVFP4 nativa (FP4 E2M1 de 4 bits) y, en una variante hibrida bautizada como Win32G, atencion y cabeza en NVFP4 junto con el bloque FFN en VTQ_T3, una cuantizacion vectorial/retricular sin calibracion. El objetivo declarado es reducir un modelo denso de 70B de parametros lo suficiente como para caber completo en una unica GPU consumer de 32 GB (RTX 5090) o en GPUs profesionales Blackwell de 96 GB.

El repositorio incluye ademas un drafter companion de decodificacion especulativa: Llama-3.2-1B-Instruct en NVFP4 (671 MiB), pensado para ser servido junto al modelo principal y acelerar la generacion mediante verificacion especulativa sin perdida. La libreria propietaria que consume estos pesos es CUDAXceed / BlackwellXceed-Dense, un ecosistema de inferencia CUDA del mismo autor con soporte para sm_61 a sm_121a (incluye una ruta de compatibilidad NVFP4 a FP8 QMMA para GPUs Ada Lovelace).

Es relevante ahora porque combina tres tecnicas poco habituales en el formato GGUF estandar: cuantizacion FP4 nativa de tipo Tensor Core Blackwell, cuantizacion hibrida por bloques (atencion en FP4, FFN en VTQ) y decodificacion especulativa con drafter companion, todo verificado, segun la model card, sobre hardware fisico con generacion coherente en ingles y coreano. El tamaño total del repositorio es de 70,4 GB, aunque los ficheros individuales ocupan bastante menos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.3), cuantizado con NVFP4 y VTQ |
| Parametros totales | 70B (modelo base Llama-3.3-70B-Instruct); recuento sin verificar segun la ficha de Hugging Face |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | Hasta 16384 tokens en el ejemplo de arranque (`--ctx 16384`); no se documenta el maximo del modelo base |
| Tipos de cuantizacion | NVFP4 nativa (FP4 E2M1) y VTQ_T3 (cuantizacion vectorial/retricular sin calibracion) en variante hibrida; drafter en NVFP4 |
| Idiomas soportados | No disponibles de forma explicita; la model card cita verificacion de generacion en ingles y coreano |
| Licencia | llama3.3 (Llama 3.3 Community License) |
| Formato de pesos | GGUF (GGUF v3) |

## Arquitectura y entrenamiento

El modelo base es Llama-3.3-70B-Instruct, un transformer denso de 70.000 millones de parametros con atencion por cabezas agrupadas y ajuste por instrucciones. Esta ficha no documenta el entrenamiento original del modelo base (numero de tokens, composicion del dataset, RLHF/DPO); dicha informacion corresponde al modelo original de Meta. Lo que si documenta es el proceso de cuantizacion: los pesos fueron convertidos directamente desde `unsloth/Llama-3.3-70B-Instruct` a NVFP4 nativa y, en la variante Win32G, a una mezcla de NVFP4 para atencion y cabeza con VTQ_T3 para el bloque FFN. VTQ es un cuantizador vectorial y de reticulos de tipo "calibration-free" que no requiere conjunto de calibracion, lo que reduce el coste y el sesgo de calibracion.

La innovacion tecnica mas visible es el sistema de decodificacion especulativa bundled: Llama-3.2-1B-Instruct en NVFP4 actua como drafter companion y el modelo de 70B verifica las propuestas. La model card reporta un ratio esperado de aceptacion E[tau] de 4,86 en tareas de codigo y 6,89 en tareas estructuradas, medido sobre una V100 de 32 GB, y afirma que la verificacion especulativa es sin perdida (los logits del modelo objetivo determinan la salida). Todos los artefactos llevan sumas SHA-256 en `SHA256SUMS.txt`.

## Capacidades

- Generacion de texto en ingles y, segun la model card, coreano, con verificacion end-to-end en ambos idiomas.
- Razonamiento, codigo y matematicas heredadas del modelo base Llama-3.3-70B-Instruct.
- Ajuste por instrucciones y conversaciones multi-turno hasta la ventana configurada (16384 tokens en el ejemplo).
- Decodificacion especulativa nativa mediante el drafter companion Llama-3.2-1B-Instruct en NVFP4.
- Salida compatible con endpoints de tipo OpenAI a traves del servidor `bxd serve`.
- Ejecucion "full-VRAM" en una unica RTX 5090 de 32 GB con la variante Win32G.
- Ruta de compatibilidad NVFP4 a FP8 para GPUs Ada Lovelace (`sm_89`) mediante el puente QMMA de AdaXceed.
- No se documenta tool calling, function calling, modo de razonamiento separado ni capacidades de vision o audio en la informacion disponible.

## Casos de uso

- Asistencia de codigo en local con una RTX 5090: la variante Win32G (27,95 GiB) entra completa en 32 GB de VRAM y el drafter de 1B acelera la generacion de codigo, donde la model card reporta E[tau] de 4,86; es adecuado para desarrolladores que no quieren depender de la nube.
- Generacion de salidas estructuradas (JSON, tablas, plantillas) de forma repetitiva: el ratio de aceptacion especulativa reportado en tareas estructuradas (E[tau] 6,89) es el mas alto, lo que lo hace util en pipelines de extraccion de datos.
- Despliegue on-premise en una GPU profesional Blackwell (RTX PRO 6000 de 96 GB o B200): con el fichero NVFP4 de 36,97 GiB se puede usar un contexto mas largo y mayor concurrencia sin recurrir a la cuantizacion hibrida.
- Investigacion sobre cuantizacion FP4 y decodificacion especulativa: el repositorio公开发 los scripts de cuantizacion VTQ y los benchmarks de aceptacion, util para evaluar la perdida de calidad de FP4 frente a FP16 en un denso de 70B.
- Servir un asistente multilingue en ingles y coreano para entornos con GPUs NVIDIA de distintas generaciones, gracias a las rutas de ejecucion de CUDAXceed que cubren sm_61 a sm_121a.
- Inferencia de baja latencia en un workstation: la combinacion de un unico fichero de 27,95 GiB mas el drafter de 671 MiB permite arrancar con `bxd serve` con `--ctx 16384` sin infraestructura adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta metricas de rendimiento de la decodificacion especulativa:

| Configuracion | Suite | Temp | Metricas reportadas |
|---|---|---|---|
| Win32G NVFP4-VTQ + Companion, 1x RTX 5090 32 GB | sparkDash (EN) + sparkDash-KO | 0.0 / 0.7 | E[tau] = 4,86 (codigo) y 6,89 (estructurado), verificados sobre V100 32 GB |
| NVFP4 nativa (36,97 GiB) | no disponible | no disponible | no disponible |

No se dan cifras de throughput en tok/s para la RTX 5090, pese a que la tabla de benchmarks las sugiere en su cabecera.

## Requisitos de hardware

- VRAM estimada: 36,97 GiB para el fichero NVFP4 nativo; 27,95 GiB para la variante hibrida Win32G; 671 MiB adicionales para el drafter.
- GPUs objetivo: RTX PRO 6000 de 96 GB, B200, DGX Spark, RTX 5090 de 32 GB y, mediante puente NVFP4 a FP8 QMMA, GPUs Ada Lovelace (RTX 40, L40S, RTX 6000 Ada).
- Cabe en GPU consumer: si, una unica RTX 5090 de 32 GB con el fichero Win32G, que la model card describe como "100 % full-VRAM" junto al companion.
- Opciones de despliegue: servidor `bxd serve` de BlackwellXceed-Dense (`bxd`) o el hub CUDAXceed; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles numericamente; la model card solo reporta los ratios de aceptacion especulativa E[tau].

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| BX-Llama-3.3-70B-Instruct-NVFP4-VTQ | 70B (denso) | 16384 en el ejemplo | GGUF NVFP4 / VTQ | llama3.3 | Cuantizacion FP4 nativa + drafter especulativo; requiere runtime `bxd` |
| Llama-3.3-70B-Instruct (original) | 70B (denso) | 128k en la version de Meta | safetensors BF16 | llama3.3 | Peso completo de ~140 GB en BF16; no cabe en consumer |
| Llama-3.3-70B-Instruct GGUF Q4_K_M (comunidad) | 70B (denso) | no disponible | GGUF Q4_K_M | llama3.3 | Estandar de cuantizacion de 4 bits compatible con llama.cpp, sin FP4 nativo ni drafter |
| Llama-3.3-70B-Instruct NVFP4 (otros repositorios) | 70B (denso) | no disponible | GGUF / safetensors | llama3.3 | No disponible informacion verificable en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo solo es ejecutable con el runtime propio del autor (BlackwellXceed-Dense / CUDAXceed). No es compatible con llama.cpp, vLLM ni Ollama, lo que limita su portabilidad y aumenta el riesgo de dependencia de un proyecto pequeno y reciente.
- La cuantizacion FP4 (E2M1) de un modelo denso de 70B introduce degradacion que no se cuantifica en la model card: no hay evaluaciones de calidad frente a BF16 ni frente a Q4.
- Las metricas de E[tau] se verificaron sobre una V100 de 32 GB, no sobre la RTX 5090 objetivo, y no se publica throughput en tok/s.
- Los idiomas soportados no estan declarados; la verificacion se limita a ingles y coreano, y no hay garantia de calidad en castellano.
- El recuento de parametros nvFP4 y los detalles del modelo se dan sin verificar por parte de Hugging Face; el tamano del repo (70,4 GB) no refleja el tamano de los ficheros individuales.
- La licencia llama3.3 impone restricciones de uso comercial (politica de uso aceptable y umbral de usuarios activos mensuales para licencia independiente).
- Riesgo de alucinacion heredado del modelo base, no mitigado de forma documentada.
- La model card mezcla texto coreano, chino y japones en enlaces promocionales del ecosistema; conviene contrastar la informacion tecnica con los repositorios de GitHub del autor antes de llevarla a produccion.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/BX-Llama-3.3-70B-Instruct-NVFP4-VTQ
- Modelo base: https://huggingface.co/unsloth/Llama-3.3-70B-Instruct
- Drafter companion: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- CUDAXceed (hub): https://github.com/wjsghk7664/CUDAXceed
- BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- VTQ: https://github.com/wjsghk7664/VTQ
- Demo interactiva de configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
