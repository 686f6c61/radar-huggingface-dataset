# karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL

## Resumen

VX-P6-Uncensored-T4-IQ4XS-IQ4NL es una cuantizacion GGUF de clase Q4 (4,36 bits por peso) del modelo Qwen3.8-Flash-Next en su variante sin censura (orcarouter/Qwen3.8-Flash-Next-Uncensored), publicada por el usuario karwin7664. Se trata de un modelo de arquitectura MoE de 176.943.899.520 parametros totales, orientado a generacion de texto conversacional y optimizado para ejecutarse en GPUs Volta (V100) con Tensor Cores nativos mediante el motor VoltaXceed, aunque mantiene compatibilidad con llama.cpp estandar.

La cuantizacion emplea tipos GGUF estandar (gate/up en IQ4_XS, down en IQ4_NL) con calibracion imatrix de 300.000 tokens sobre el modelo sin censura. El repositorio pesa 101,3 GB y se distribuye en cinco shards: 70,64 GB destinados a VRAM y 28,80 GB de pesos PLE IQ4_NL residentes en RAM. Incluye ademas un borrador especulativo `mtp.vxd` de 1,89 GB (una capa) que acelera la decodificacion entre 2,08x y 2,54x sin perdida de precision.

Su relevancia actual radica en que permite desplegar un MoE de gran tamano en configuraciones de 80 GB de VRAM (5x V100 de 16 GB o 4x A100 de 32 GB) con cero fallos de expertos, alcanzando 183,22 tok/s en decodificacion con MTP y 4.140,4 tok/s de prefill a 32K en configuracion PP-5. Los idiomas declarados son ingles, coreano y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer disperso, segun tags `moe` y `qwen4exp`) |
| Parametros totales | 176.943.899.520 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el benchmark de prefill usa 32K tokens) |
| Tipos de cuantizacion | IQ4_XS (gate/up) e IQ4_NL (down); 4,36 bpw; PLE IQ4_NL en RAM |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-1.0 (etiquetada como `other`) |
| Formato de pesos | GGUF (5 shards, 101,3 GB) + `mtp.vxd` (1,89 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion derivada de Qwen/Qwen3.8-Flash-Next, pasando por orcarouter/Qwen3.8-Flash-Next-Uncensored y mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF. La arquitectura subyacente es un MoE identificado con el tag `qwen4exp`, con 176.943.899.520 parametros totales. La cuantizacion se realizo "100% fresca" sobre el modelo sin censura usando tipos GGUF estandar (gate/up en IQ4_XS y down en IQ4_NL) y calibracion imatrix de 300.000 tokens. Los pesos PLE (probablemente embeddings de posicion o capa relacionada, aunque no se detalla) se mantienen en IQ4_NL y residen en RAM (28,80 GB).

Como innovacion destacable, el repositorio incluye un borrador especulativo `mtp.vxd` de una capa (fingerprint 5a393b88a1ee86be) que actua como decodificador especulativo lossless, con cero discrepancias verificadas y aceleraciones de 2,08x a 2,54x en decodificacion. El autor no detalla el dataset de entrenamiento original ni si hubo RLHF/DPO en el modelo base; toda la informacion disponible se refiere al proceso de cuantizacion y a los motores compatibles.

## Capacidades

- Generacion de texto conversacional multi-turno (`pipeline_tag: text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo (heredados del modelo base Qwen3.8-Flash-Next, aunque no se documentan capacidades especificas).
- Decodificacion especulativa mediante el borrador `mtp.vxd` incluido, con aceleracion lossless verificada.
- Capacidades multilingues limitadas a ingles, coreano y chino.
- Ejecucion compatible con motores Xceed (CUDAXceed, VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed) y con llama.cpp estandar.
- Soporte de endpoints (`endpoints_compatible` en los tags del Hub).
- Variante sin censura (`uncensored`): el autor no detalla el metodo de eliminacion de filtros ni sus implicaciones.

## Casos de uso

- Inferencia en GPUs Volta heredadas: el modelo esta optimizado para ejecutarse a velocidad nativa de Tensor Cores en V100 mediante VoltaXceed, lo que permite reutilizar hardware Volta con un MoE de 176.000 millones de parametros en configuraciones de 80 GB (5x V100-16GB) con cero fallos de expertos.
- Servicio de chat conversacional de baja latencia: con el borrador `mtp.vxd` se alcanzan 183,22 tok/s en decodificacion (configuracion Hybrid 1+4), adecuado para atencion al cliente o asistentes interactivos en produccion.
- Prefill de contexto largo: 4.140,4 tok/s de prefill a 32K tokens en configuracion PP-5, util para resumir documentos extensos o procesar historiales conversacionales largos.
- Despliegue en servidor HTTP: el comando `vx serve --host 0.0.0.0 --port 8080` expone el modelo como endpoint compatible con APIs de inferencia, para integrarlo en backends existentes.
- Entornos con presupuesto de VRAM ajustado (64 GB): VoltaXceed permite ejecutar con offload a RAM a 143,82 tok/s degradando solo 35 MB por ventana de expertos.
- Investigacion sobre cuantizacion MoE: el repositorio documenta un pipeline completo de cuantizacion IQ4_XS/IQ4_NL con imatrix de 300K tokens y mediciones reproducibles (SHA256SUMS, configuraciones PP-4/PP-5/Hybrid), util como referencia para experimentos de cuantizacion.
- Aplicaciones academicas o de investigacion en ingles, coreano o chino donde se requiera un modelo sin censura para estudios de sesgo o seguridad.

## Benchmarks y rendimiento

Los benchmarks publicados en la model card se midieron en V100-SXM2-16GB a 1.053 MHz, con un conjunto de 12 prompts de 512 tokens (`#120`), KV en f16, relax 0,30 y cero discrepancias.

| Hardware y modo | Fallos de VRAM | Sin MTP (tok/s) | Con mtp.vxd (tok/s) | Prefill 32K (pf_hi) |
|---|---:|---:|---:|---:|
| 4x V100-16GB NVLink (64 GB, PP-4 con offload RAM) | 35 MB/win | no disponible | 143,82 | 266,5 tok/s (referencia UD-IQ4_XS) |
| 5x V100-16GB (80 GB, PP-5 automatico) | 0 | 65,31 | 165,92 | 4.140,4 tok/s (7,92 s; PIX: 4.127,2) |
| 5x V100-16GB (80 GB, Hybrid 1+4: 1 PP + 4 NV2) | 0 | 88,11 | 183,22 (PIX: 174,15) | usar --stages auto para prefill S4 |

No se han publicado resultados de benchmarks estandar de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: disenado para un minimo de 80 GB de VRAM (5x 16 GB = 80 GB o 4x 32 GB = 128 GB) para una colocacion completa con cero fallos de expertos; los pesos en VRAM ocupan 70,64 GB mas 28,80 GB de PLE en RAM.
- Configuracion compacta: funciona en 64 GB (4x V100-16GB NVLink) con offload a RAM y 35 MB/win de fallos de expertos, a 143,82 tok/s.
- GPUs objetivo: Volta (V100, Titan V) como plataforma nativa; tambien soportado en Turing (T4, 2080 Ti, Quadro RTX 6000/8000) via TuringXceed, y en Ampere, Ada, Hopper y Blackwell mediante los forks correspondientes de la familia Xceed.
- Consumo en consumer GPU: no es viable en GPUs de consumo; el requisito minimo de 80 GB de VRAM (o 64 GB con offload) supera cualquier GPU consumer actual.
- Motores de despliegue: VoltaXceed y CUDAXceed (comandos `vx chat` y `vx serve`), y llama.cpp estandar gracias al uso de tipos GGUF estandar (IQ4_XS/IQ4_NL).
- Latencia y throughput: hasta 183,22 tok/s en decodificacion con MTP en configuracion Hybrid 1+4, y 4.140,4 tok/s de prefill a 32K en PP-5 sobre 5x V100-16GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-P6-Uncensored-T4-IQ4XS-IQ4NL | 176.943.899.520 totales | no disponible | 183,22 tok/s (MTP, 5x V100-16GB) | qwen-community-1.0 | Hub, 5 shards GGUF |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible en la informacion | no disponible | no disponible | qwen-community-1.0 | Hub |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | no disponible en la informacion | no disponible | no disponible | no disponible | Hub |
| mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF | no disponible en la informacion | no disponible | no disponible | no disponible | Hub |

No se dispone de datos suficientes en la informacion proporcionada para comparar con modelos externos de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan analisis de sesgo; al tratarse de una variante sin censura, es previsible una menor mitigacion de contenidos daninos o sesgados.
- Riesgo de alucinacion: no evaluado en la model card; los datos publicados solo cubren rendimiento (velocidad), no calidad.
- Limitaciones de idioma: solo ingles, coreano y chino; no hay soporte declarado de castellano.
- Restricciones de licencia: `qwen-community-1.0` (etiquetada como `other`); deben revisarse las condiciones de la licencia comunitaria de Qwen antes de un uso comercial.
- Cuantizacion agresiva (4,36 bpw): pueden existir perdidas de precision respecto al modelo original, especialmente en tareas de razonamiento o generacion de codigo, no cuantificadas por el autor.
- Dependencia del ecosistema Xceed: las velocidades optimas se obtienen solo con CUDAXceed/VoltaXceed; con llama.cpp estandar el rendimiento sera menor y no se publican mediciones.
- Repositorio de 101,3 GB: requiere almacenamiento y ancho de banda considerables; la verificacion SHA256SUMS es recomendable antes de desplegar.
- El borrador `mtp.vxd` solo es compatible con los motores Xceed, no con llama.cpp.
- Metadatos incompletos: no se publican parametros activos, longitud de contexto ni resultados de calidad, lo que impide una evaluacion completa para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante sin censura: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF de referencia: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Motor CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (@CudaXceed): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
