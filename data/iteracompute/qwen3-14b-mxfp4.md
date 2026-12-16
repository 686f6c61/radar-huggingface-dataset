# IteraCompute/Qwen3-14B-MXFP4

## Resumen

IteraCompute/Qwen3-14B-MXFP4 es una cuantizacion de Qwen/Qwen3-14B (modelo denso de 14.000 millones de parametros y 40 capas, licencia Apache-2.0) realizada por IteraCompute usando el formato abierto OCP MXFP4 con escalas E8M0 y el framework compressed-tensors. El checkpoint reduce el peso de 27,51 GiB en BF16 a 9,44 GiB (un 65,7 % menos), lo que permite servirlo en una unica GPU de 12-16 GB.

La relevancia de esta build reside en su compatibilidad cruzada de fabricante: al emplear el formato estandar MXFP4 (group_size=32, E8M0), funciona tanto en NVIDIA Blackwell (RTX 50, B200) como en Ampere y Hopper mediante el kernel Marlin W4A16 de vLLM, y tambien en AMD ROCm (MI350X/MI355X). IteraCompute publica ademas una version gemela en NVFP4 con mayor fidelidad pero limitada a Blackwell.

El modelo conserva en BF16 nativo el 100 % de los componentes sensibles: embed_tokens y lm_head sin atar (152K), las 80 QK-Norms de atencion y las 81 RMSNorms, mientras que las 280 proyecciones lineales densas se cuantizan a MXFP4. El autor reporta una SQNR media de 18,910 dB (minimo 18,29 dB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), 40 capas, con atencion QK-Norm y RMSNorm |
| Parametros totales | No disponible de forma verificada (modelo base Qwen3-14B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de vLLM usa --max-model-len 40960) |
| Tipos de cuantizacion | OCP MXFP4 (E8M0, group_size=32, MSE) para pesos; BF16 nativo para embeddings, lm_head y normas; W4A16 en Marlin |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), 3 shards, 723 tensores |

## Arquitectura y entrenamiento

La build parte del checkpoint oficial Qwen/Qwen3-14B en un commit fijado (40c069824f4251a91eefaf281ebe4c544efd3e18) y aplica cuantizacion post-entrenamiento (PTQ) sobre las 280 proyecciones lineales densas: gate, up y down del MLP, y q, k, v y o de self-attention. Cada bloque de 32 pesos busca entre tres candidatos de exponente E8M0 (E_base-1, E_base, E_base+1) minimizando el error cuadratico medio, lo que produce una SQNR media de 18,910 dB y un RMSE aproximado del 11,34 %.

El checkpoint resultante ocupa 9,44 GiB: 6,54 GiB corresponden a las capas cuantizadas y 2,90 GiB a los tensores preservados en BF16 (embed_tokens, lm_head, QK-Norms y RMSNorms). El autor incluye scripts de preflight estructural (scripts/validate_artifact.py), sumas SHA256 y un fichero quantization-run.json para reproducibilidad. No se documenta en la model card informacion sobre el entrenamiento original del modelo base (datos, tokens, RLHF/DPO), por lo que debe consultarse la ficha de Qwen/Qwen3-14B.

## Capacidades

- Generacion de texto conversacional en ingles, chino y otros idiomas multilingues.
- Razonamiento y modo de pensamiento (thinking mode), segun las etiquetas del modelo base Qwen3.
- Generacion de codigo, segun los tags reasoning y coding.
- Capacidades de agente y razonamiento multi-paso heredadas del modelo base.
- Compatibilidad con vLLM para servido en produccion (prefix caching, KV cache en FP8 segun el ejemplo del autor).
- No se documentan capacidades de vision, audio ni tool calling especificas en la model card.

## Casos de uso

- Despliegue en estaciones de trabajo con GPU consumer de 12-16 GB: el checkpoint de 9,44 GiB permite ejecutar un modelo de 14B en una RTX 5070/5080 o similar, algo imposible con el BF16 de 27,51 GiB.
- Asistente de codigo local en IDE: el modelo hereda la capacidad de coding de Qwen3 y cabe en memoria junto con el contexto, lo que permite autocompletado y explicacion de codigo sin depender de la nube.
- Razonamiento multi-paso en entornos con requisitos de privacidad: el modo de pensamiento de Qwen3 se mantiene tras la cuantizacion, util para analisis de documentos sensibles en infraestructura propia.
- Servido con vLLM en produccion: el ejemplo del autor configura tensor-parallel-size 1, prefix caching y KV cache FP8, adecuado para APIs internas de generacion de texto con baja latencia.
- Evaluacion comparativa de cuantizaciones: al existir la version gemela NVFP4, permite medir el impacto de MXFP4 frente a NVFP4 (18,910 dB frente a 20,469 dB de SQNR) en tareas reales.
- Despliegue en hardware AMD: es una de las pocas builds MXFP4 con soporte ROCm (MI350X/MI355X), util para equipos con aceleradores AMD.
- Prototipado multilingue en ingles y chino: el modelo base cubre ambos idiomas y la cuantizacion no altera los embeddings ni el lm_head, preservados en BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado por el autor es la fidelidad de cuantizacion: SQNR media de 18,910 dB (minimo 18,29 dB, RMSE aproximado del 11,34 %) frente a 20,469 dB de la build NVFP4 gemela.

## Requisitos de hardware

- VRAM estimada: 9,44 GiB de pesos en disco; en inferencia con KV cache y overhead de vLLM, el autor apunta a una unica GPU de 12-16 GB (el ejemplo usa --gpu-memory-utilization 0.90).
- GPU recomendadas: NVIDIA Blackwell (RTX 50, B200) con kernels nativos MXFP4; Ampere y Hopper (A100, H100, RTX 30/40) mediante Marlin W4A16; AMD MI350X/MI355X con ROCm.
- Cabe en GPU consumer: si, en RTX 5070/5080 y tarjetas de 12-16 GB; el BF16 de referencia requeria 40-48 GB (A100/L40S) o dos GPU de 24 GB.
- Opciones de despliegue: vLLM es la libreria declarada (library_name: vllm); no se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Tamano | SQNR media | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| IteraCompute/Qwen3-14B-MXFP4 | MXFP4 (E8M0, group 32) | 9,44 GiB | 18,910 dB | Apache-2.0 | Blackwell, Marlin (Ampere/Hopper), ROCm |
| IteraCompute/Qwen3-14B-NVFP4 | NVFP4 (FP8-E4M3, group 16) | 9,82 GiB | 20,469 dB | Apache-2.0 | NVIDIA Blackwell |
| Qwen/Qwen3-14B (BF16) | BF16 | 27,51 GiB | Referencia | Apache-2.0 | Cualquier GPU con 40-48 GB |

La ventaja de MXFP4 frente a NVFP4 es la compatibilidad cruzada de hardware a costa de unos 1,5 dB menos de SQNR; frente al BF16, la reduccion de memoria es del 65,7 %.

## Limitaciones y advertencias

- La cuantizacion introduce error numerico (RMSE aproximado del 11,34 % en las proyecciones lineales); puede degradar tareas sensibles a precision como matematicas o codigo complejo respecto al BF16.
- El modelo base Qwen3 puede presentar sesgos y alucinaciones; la cuantizacion no los corrige y puede amplificarlos ligeramente.
- El soporte de idiomas se limita a los del modelo base (ingles, chino, multilingue); no hay evaluacion especifica de rendimiento en castellano.
- El checkpoint se publica con 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria independiente de su calidad.
- Aunque la licencia es Apache-2.0 y permite uso comercial, conviene verificar los terminos del modelo base Qwen3-14B, tambien Apache-2.0.
- El soporte depende de kernels especificos (Marlin W4A16 en vLLM o ROCm); versiones antiguas de vLLM pueden no cargar el formato compressed-tensors MXFP4.
- La longitud de contexto efectiva no esta documentada en la model card; el ejemplo de vLLM usa 40960 tokens, pero debe confirmarse con el modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/Qwen3-14B-MXFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Version gemela NVFP4: https://huggingface.co/IteraCompute/Qwen3-14B-NVFP4
- Coleccion de modelos FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web del autor: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
