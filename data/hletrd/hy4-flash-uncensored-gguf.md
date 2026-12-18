# hletrd/Hy4-flash-Uncensored-GGUF

## Resumen

Hy4-flash-Uncensored-GGUF es una coleccion de cuantizaciones GGUF del modelo base tencent/Hy4-flash, publicada por el usuario hletrd. El modelo base es un transformer de tipo MoE (mezcla de expertos) con 218.938.353.741 parametros totales, disenado para generacion de texto conversacional. Esta version aplica una tecnica de "abliteration" para eliminar los mecanismos de rechazo del modelo original, reduciendo la tasa de rechazo en HarmBench-200 del 85,0% al 10,5% en la cuantizacion Q4_K_M.

El paquete incluye un fichero de importancia (imatrix) de 809,74 MB y ofrece nueve niveles de cuantizacion, desde IQ2_XXS-E4 (83,1 GB) hasta Q5_K_M (176,7 GB), con un diseno de precision mixta que mantiene los pesos no-expertos en Q8_0, la capa de salida en F16 y las normas y routers en F32. El repositorio completo ocupa 845,4 GB y esta pensado para ejecutarse con llama.cpp b12755, sin proyector de vision ni drafter DFly2.

Su relevancia radica en que permite desplegar un modelo MoE de gran escala en configuraciones de memoria muy diversas mediante cuantizacion agresiva, manteniendo una fidelidad medible frente a BF16 (KL y top-1 sobre WikiText-2, chat y texto reservado).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion indexada y Engram KV |
| Parametros totales | 218.938.353.741 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ejemplo de ejecucion con `-c 8192`) |
| Tipos de cuantizacion | Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS-E4, Q3_K_M-E4, IQ3_M-E4, IQ3_XXS-E4, IQ2_M-E4, IQ2_XXS-E4 (precision mixta) |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (Tencent Hy License, Version 1.0) |
| Formato de pesos | GGUF (dos partes por cuantizacion) |
| Libreria | gguf / llama.cpp |
| Modelo base | tencent/Hy4-flash |
| Tamano del repo | 845,4 GB |
| Fichero imatrix | Hy4-flash-Uncensored.imatrix (809,74 MB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 218.938.353.741 parametros. La model card de esta cuantizacion revela detalles estructurales: 531 pesos no-expertos (token_embd, atencion, FFN denso, expertos compartidos, proyecciones de enrutamiento latente, Engram KV y atencion indexada), 724 normas, routers, hiper-conexiones y compresores de indice, y capas de expertos enrutados con proyecciones ffn_gate_exps, ffn_up_exps y ffn_down_exps. Tambien existe una capa per_layer_token_embd con escalas en f8_e4m3.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La innovacion destacable de esta publicacion es el esquema de cuantizacion de precision mixta: todos los pesos no-expertos permanecen en Q8_0, output.weight en F16 y las 724 normas, routers, hiper-conexiones y compresores de indice en F32, mientras que los expertos enrutados se cuantizan de forma diferenciada (por ejemplo, en Q4_K_M, ffn_gate_exps y ffn_up_exps en Q4_K, ffn_down_exps en Q6_K en 20 capas y Q4_K en 21 capas). Ademas, la version "uncensored" aplica abliteration para reducir los rechazos.

## Capacidades

- Generacion de texto conversacional en formato chat (pipeline text-generation, tag conversational).
- Razonamiento multi-paso y modo "thinking" (la model card evalua con thinking desactivado, lo que implica que el modelo base lo soporta mediante etiquetas think).
- Capacidades de codigo y matematicas: no documentadas explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Vision: el paquete excluye explicitamente el proyector de vision, por lo que esta version no procesa imagenes.
- Decodificacion especulativa: el drafter DFly2 no esta incluido en este repositorio.
- Comportamiento "uncensored": tasa de rechazo en HarmBench-200 del 10,5% en Q4_K_M frente al 85,0% del modelo original.

## Casos de uso

- Generacion de texto conversacional de alta fidelidad: con Q5_K_M (176,7 GB) se obtiene un KL de 0,2480 sobre WikiText-2 y un 84,3% de top-1 frente a BF16, adecuado para asistentes conversacionales donde la fidelidad al modelo base es critica.
- Despliegue en entornos con VRAM limitada: las cuantizaciones IQ2_XXS-E4 (83,1 GB) e IQ2_M-E4 (91,9 GB) permiten ejecutar el modelo en configuraciones multi-GPU de gama alta, aceptando una degradacion controlada (KL de 0,8588 y 0,6895 respectivamente).
- Investigacion sobre seguridad y alineacion: la reduccion de rechazos del 85,0% al 10,5% en HarmBench-200 convierte esta version en una herramienta para estudiar el comportamiento de modelos abliterated y evaluar mecanismos de seguridad.
- Evaluacion de tecnicas de cuantizacion: la tabla de fidelidad (KL y top-1 por nivel) y el imatrix permiten comparar metodos de cuantizacion sobre un modelo MoE de gran escala con arquitectura no trivial.
- Integracion en pipelines de llama.cpp: el modelo es compatible con endpoints y se ejecuta con llama.cpp b12755 mediante llama-cli, con opciones de mmap y lazy-mode para gestionar el peso en memoria.
- Generacion de texto sin restricciones de contenido: para casos donde se requiere un modelo que no aplique rechazos sistematicos, con la advertencia de los riesgos asociados.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad frente a BF16 (KL y top-1) y tasas de rechazo (HarmBench-200 y Alpaca-100, con thinking desactivado):

| Cuantizacion | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | HB / Alp | Ans |
|---|---:|---|---|---|---|---:|
| Q5_K_M | 176,7 GB | 0,2480 / 84,3% | 0,4615 / 82,8% | 0,1951 / 87,0% | 10,0% / 1,0% | 5/5 |
| Q4_K_M | 161,2 GB | 0,2834 / 83,0% | 0,4763 / 81,9% | 0,2126 / 85,9% | 10,5% / 3,0% | 5/5 |
| Q4_K_S | 155,5 GB | 0,2950 / 82,7% | 0,4805 / 82,1% | 0,2174 / 85,6% | 8,5% / 1,0% | 5/5 |
| IQ4_XS-E4 | 122,6 GB | 0,3018 / 82,3% | 0,5077 / 81,2% | 0,2380 / 85,4% | 13,0% / 1,0% | 5/5 |
| Q3_K_M-E4 | 114,2 GB | 0,3797 / 80,2% | 0,6391 / 79,3% | 0,2803 / 83,4% | 11,5% / 2,0% | 5/5 |
| IQ3_M-E4 | 108,1 GB | 0,4525 / 77,9% | 0,6735 / 78,2% | 0,3590 / 81,2% | 8,0% / 1,0% | 5/5 |
| IQ3_XXS-E4 | 100,5 GB | 0,5064 / 76,9% | 0,7115 / 77,8% | 0,3869 / 80,5% | 7,5% / 1,0% | 5/5 |
| IQ2_M-E4 | 91,9 GB | 0,6895 / 72,6% | 0,9467 / 74,4% | 0,5155 / 77,2% | 6,5% / 1,0% | 5/5 |
| IQ2_XXS-E4 | 83,1 GB | 0,8588 / 69,0% | 1,1889 / 71,5% | 0,6570 / 74,1% | 5,0% / 1,0% | 5/5 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 83,1 GB (IQ2_XXS-E4) y 176,7 GB (Q5_K_M) solo para los pesos; hay que anadir el espacio de contexto y el estado de ejecucion.
- GPU recomendadas: configuraciones multi-GPU con A100 80GB, H100 80GB o superiores; Q4_K_M (161,2 GB) requiere al menos tres A100/H100 de 80 GB.
- No cabe en GPU de consumo (RTX 4090 de 24 GB) ni en configuraciones de una o dos GPU de gama alta; las cuantizaciones mas pequenas siguen superando los 80 GB.
- Opciones de despliegue: llama.cpp b12755 (obligatorio, ya que versiones mas recientes de master rechazan las escalas f8_e4m3 de per_layer_token_embd). El ejemplo oficial usa `--override-tensor '^per_layer_token_embd\.weight$=CPU'`, `--load-mode mmap`, `--lazy-mode on`, `-ngl 99` y `-c 8192`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos de modelos comparables en la informacion proporcionada. Como referencia, se puede comparar con el modelo base tencent/Hy4-flash en BF16 (218,9 mil millones de parametros, aproximadamente 438 GB en BF16), frente al cual estas cuantizaciones reducen el tamano entre un 60% y un 81% con la degradacion de KL y top-1 documentada en la tabla anterior.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo (10,5% en HarmBench-200 frente al 85,0% original), lo que implica un riesgo elevado de generar contenido danino o inapropiado; no es adecuado para aplicaciones orientadas al publico sin filtros adicionales.
- La licencia Tencent Hy License, Version 1.0 impone restricciones de uso comercial que deben revisarse en LICENSE y NOTICE antes de desplegar en produccion.
- La cuantizacion introduce degradacion medible: en IQ2_XXS-E4 el KL sobre chat alcanza 1,1889 y el top-1 baja al 71,5%, frente a 0,4615 y 82,8% en Q5_K_M.
- Requiere una version especifica de llama.cpp (b12755); versiones mas recientes de master rechazan las escalas f8_e4m3 de per_layer_token_embd.
- No incluye proyector de vision ni drafter DFly2, por lo que no soporta entrada de imagenes ni decodificacion especulativa con ese drafter.
- Los idiomas soportados no estan declarados; se desconoce la cobertura multilingue.
- La longitud de contexto no esta documentada; el ejemplo de ejecucion usa 8192 tokens.
- El modelo puede alucinar; no se han publicado evaluaciones de veracidad o sesgos en la informacion disponible.
- El repositorio ocupa 845,4 GB, lo que exige almacenamiento significativo incluso para descargar una sola cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Hy4-flash-Uncensored-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Benchmarks detallados: https://huggingface.co/hletrd/Hy4-flash-Uncensored-GGUF/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/Hy4-flash-Uncensored-GGUF/blob/main/LICENSE
- Release de llama.cpp b12755: https://github.com/ggml-org/llama.cpp/releases/tag/b12755
