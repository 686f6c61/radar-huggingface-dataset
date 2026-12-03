# karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL

## Resumen

VX-P6-Uncensored-T4-IQ4XS-IQ4NL es una cuantizacion GGUF de clase Q4 (4,36 bits por peso) del modelo Qwen3.8-Flash-Next-Uncensored, un transformer de tipo mezcla de expertos (MoE) con 176.943.899.520 parametros totales. Lo publica el usuario karwin7664 dentro de la familia VoltaXceed, un ecosistema de cuantizaciones y de motor de inferencia orientado especificamente a GPUs Nvidia Volta (V100). El modelo base procede de Qwen/Qwen3.8-Flash-Next y pasa por una variante "uncensored" alojada en orcarouter antes de ser cuantizada.

La relevancia de esta ficha no esta en el modelo de lenguaje en si, sino en el trabajo de ingenieria de cuantizacion y despliegue: el autor distribuye los pesos en cinco shards que suman 70,64 GB en GPU mas 28,80 GB de parametros de embedding (PLE) residentes en RAM, lo que permite ejecutar un modelo de casi 177.000 millones de parametros en 80 GB de VRAM (cinco V100 de 16 GB) sin fallos de experto. Ademas incluye un drafter especulativo de una capa (`mtp.vxd`, 1,89 GB) que acelera la decodificacion entre 2,08 y 2,54 veces.

La cuantizacion usa tipos GGUF estandar (`IQ4_XS` para gate/up, `IQ4_NL` para down) calibrados con un imatrix de 300.000 tokens, de modo que el resultado funciona tanto en el motor VoltaXceed como en llama.cpp convencional. La licencia declarada es Apache-2.0 y los idiomas soportados son ingles, coreano y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), derivada de Qwen3.8-Flash-Next (`qwen4exp`) |
| Parametros totales | 176.943.899.520 |
| Parametros activos | no disponible |
| Longitud de contexto | 32K verificado en prefill; maximo no disponible |
| Tipos de cuantizacion | IQ4_XS (gate/up) + IQ4_NL (down); 4,36 bpw; PLE en IQ4_NL |
| Idiomas soportados | en, ko, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (5 shards, 70,64 GB GPU + 28,80 GB PLE en RAM) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de Qwen (etiquetado internamente como `qwen4exp`) con 176.943.899.520 parametros totales. La model card no detalla el numero de expertos, la tasa de activacion ni el reparto de parametros entre atencion y FFN, por lo que esos datos figuran como no disponibles. Tampoco se documenta el volumen de tokens de entrenamiento ni la composicion del dataset original de Qwen.

La aportacion tecnica de esta version es doble. Por un lado, la cuantizacion se realizo desde cero sobre una variante `Q8_0` del modelo uncensored, con calibracion imatrix de 300.000 tokens, aplicando tipos GGUF estandar para mantener compatibilidad universal. Por otro, se incluye `mtp.vxd`, un drafter especulativo de una capa (1,89 GB, huella `5a393b88a1ee86be`) que actua como cabecera de prediccion multi-token y permite decodificacion especulativa sin perdida (cero discrepancias reportadas). El autor declara que el resultado corre a plena velocidad de tensor cores en Volta mediante kernels propios (`hc3` y prefill con tensor cores) dentro de VoltaXceed, y que sigue siendo ejecutable en llama.cpp estandar.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el pipeline declarado (`text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen, aunque la model card no las detalla ni aporta benchmarks de codigo o matematicas.
- Salida sin censura: la variante Uncensored elimina los filtros de rechazo del modelo original, lo que cambia el comportamiento en temas sensibles.
- Decodificacion especulativa integrada mediante `mtp.vxd`, con aceleracion declarada de 2,08 a 2,54 veces y cero discrepancias frente a la decodificacion estandar.
- Soporte multilingue limitado a ingles, coreano y chino.
- Compatibilidad con llama.cpp ademas del motor VoltaXceed, lo que habilita despliegue via servidor compatible con endpoints (`endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Despliegue de un MoE de 177.000 millones de parametros en un nodo de cinco V100 de 16 GB: el reparto en cinco shards con PLE en RAM permite servirlo con cero fallos de experto, un escenario habitual en clusters academicos con hardware Volta heredado.
- Servicio de chat conversacional a alta concurrencia: con decodificacion de 183,22 tok/s en modo Hybrid 1+4 y prefill de 32K a 4.140 tok/s, el modelo puede atender sesiones con prompts largos sin cuellos de botella de prefill.
- Procesamiento de documentos extensos en ingles, coreano o chino: la ventana de 32K verificada permite resumir contratos, informes o hilos de soporte completos en una sola pasada.
- Investigacion sobre alineacion y seguridad: al ser una variante uncensored, sirve para estudiar comportamientos del modelo sin capas de rechazo, comparando respuestas frente a la version base.
- Generacion de contenido creativo sin restricciones tematicas: narrativa, guiones o dialogos donde los filtros del modelo original interfieren con el flujo de trabajo.
- Evaluacion de tecnicas de decodificacion especulativa: el drafter `mtp.vxd` incluido permite medir ganancias de throughput en hardware Volta con una referencia reproducible.
- Migracion de stacks llama.cpp a VoltaXceed: al usar tipos GGUF estandar, el mismo fichero sirve para validar ambos motores y comparar latencias en produccion.

## Benchmarks y rendimiento

Datos medidos por el autor en V100-SXM2-16GB a 1.053 MHz, con 12 prompts de 512 tokens, KV en f16, relax 0,30 y cero discrepancias:

| Hardware y modo | Fallos VRAM | Sin MTP (tok/s) | Con `mtp.vxd` (tok/s) | Prefill 32K (tok/s) |
|---|---|---:|---:|---:|
| 4x V100-16GB NVLink (64 GB, PP-4 con offload a RAM) | 35 MB/ventana | no disponible | 143,82 | 266,5 (referencia UD-IQ4_XS) |
| 5x V100-16GB (80 GB, PP-5) | 0 | 65,31 | 165,92 | 4.140,4 (7,92 s) |
| 5x V100-16GB (80 GB, Hybrid 1+4) | 0 | 88,11 | 183,22 (PIX: 174,15) | no disponible |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: 80 GB para ejecucion completa en GPU (70,64 GB de shards mas margen para KV cache en f16); 64 GB es viable con offload a RAM en VoltaXceed a 143,82 tok/s.
- RAM: 28,80 GB adicionales para los parametros PLE en IQ4_NL, independientes de la VRAM.
- GPU recomendadas: 5x V100-16GB (80 GB) para el modo sin fallos; 4x V100-16GB (64 GB) con offload; 4x A100-32GB (128 GB) segun indica el autor como tier compatible.
- GPU de consumo: no cabe en ninguna GPU consumer actual (RTX 4090 dispone de 24 GB); el modelo requiere al menos 64 GB de VRAM agregada.
- Motores de despliegue: VoltaXceed (recomendado, con `--stages auto` para reparto automatico), llama.cpp estandar, y servidor compatible con endpoints (`vx serve` en el puerto 8080).
- Throughput: 183,22 tok/s en decodificacion (Hybrid 1+4 con MTP), 88,11 tok/s sin MTP, y 4.140 tok/s en prefill de 32K con PP-5.
- Almacenamiento: repositorio de 101,3 GB; conviene verificar integridad con `SHA256SUMS.txt` antes de desplegar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM objetivo | Licencia | Notas |
|---|---|---|---|---|---|
| VX-P6-Uncensored-T4-IQ4XS-IQ4NL (este) | 176,9 B (MoE) | 32K verificado | 80 GB | Apache-2.0 | 183,22 tok/s con MTP en 5x V100 |
| VX-P6-Uncensored-NL3-CNY256 | mismo base | no disponible | 64 GB | Apache-2.0 | 3,55 bpw; 297,48 / 315,47 tok/s |
| VX-P6-Uncensored-NL3-XXS | mismo base | no disponible | 48 GB | Apache-2.0 | 2,96 bpw; 187,24 tok/s en 3x V100 |
| VX-P6-Uncensored-Q8_0 | mismo base | no disponible | 128 GB+ | Apache-2.0 | 8,50 bpw; 88,14 / 78,69 tok/s en 4x |

Las alternativas de la misma familia priorizan menor huella de VRAM (NL3-XXS y NL3-CNY256) o mayor fidelidad de pesos (Q8_0) a costa de throughput. Este modelo ocupa el punto intermedio de 80 GB con el mejor equilibrio declarado entre velocidad y calidad de cuantizacion Q4.

## Limitaciones y advertencias

- Alucinacion: no hay evaluacion de calidad publicada; la cuantizacion a 4,36 bpw introduce degradacion respecto al original Q8_0, no medida en la model card.
- Censura eliminada: la variante Uncensored puede producir contenido inapropiado, ofensivo o inseguro; no es apta para aplicaciones de cara al publico sin capas de moderacion externas.
- Idiomas: solo ingles, coreano y chino; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- Contexto: los 32K estan verificados en prefill, pero no se especifica el maximo real ni el comportamiento mas alla de esa ventana.
- Hardware: requiere GPUs Volta o superiores con 64-80 GB agregados; el soporte de llama.cpp existe pero sin las optimizaciones de VoltaXceed, por lo que el rendimiento sera notablemente inferior.
- Procedencia: el autor es un particular (karwin7664) y el modelo base "Qwen3.8-Flash-Next" no corresponde a un lanzamiento publico verificable de Qwen en la informacion disponible; conviene auditar los pesos antes de usarlos en produccion.
- Fecha: el repositorio figura creado el 30 de noviembre de 2026, lo que exige verificar la autenticidad y vigencia de los artefactos.
- Licencia Apache-2.0 declarada, pero heredada de una cadena de modelos intermedios cuya trazabilidad no se documenta; revisar terminos antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante uncensored: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF intermedio: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Motor de inferencia VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Variante 48 GB: https://huggingface.co/karwin7664/VX-P6-Uncensored-NL3-XXS
- Variante 64 GB: https://huggingface.co/karwin7664/VX-P6-Uncensored-NL3-CNY256
- Variante Q8_0: https://huggingface.co/karwin7664/VX-P6-Uncensored-Q8_0
- Drafter coreano: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
