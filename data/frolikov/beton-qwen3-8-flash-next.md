# Frolikov/beton-Qwen3.8-Flash-Next

## Resumen

`Frolikov/beton-Qwen3.8-Flash-Next` no es un modelo de lenguaje, sino un repositorio de benchmarks e ingeniería que documenta el rendimiento de **beton**, un motor de inferencia para GPUs AMD construido como fork de Strata (release 0.2.29, engine 0.1.78) sobre ROCm/HIP. El repositorio no contiene pesos: registra cómo beton ejecuta una cuantización de terceros sin modificar, concretamente `ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF` en formato `IQ2_XS` (68 GB), cuyo modelo base es `Qwen/Qwen3.8-Flash-Next`.

El interés del artefacto es que demuestra la viabilidad de servir un modelo de mezcla de expertos de 125 000 millones de parámetros (6 000 millones activos por token) en una GPU AMD de consumo con 16 GB de VRAM (RDNA4, `gfx1200`) bajo Windows 11, alcanzando aproximadamente 82 tok/s de generación y unos 1 085 tok/s de procesamiento de prompt con 8 500 tokens de entrada.

La relevancia actual reside en que la mayor parte del ecosistema de inferencia optimizada está centrada en CUDA; este trabajo documenta mediciones controladas de optimizaciones específicas para RDNA4 (atención con matrix cores vía WMMA, estado recurrente GDN en FP16, kernels densos IQ4_XS, tablas de variantes GEMM para el drafter especulativo), con pares intercalados de ejecuciones y porcentajes de mejora auditables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de inferencia (fork de Strata) para GPUs AMD; modelo servido: mezcla de expertos (MoE) Qwen3.8-Flash-Next |
| Parametros totales | 125 000 millones (modelo servido) |
| Parametros activos | 6 000 millones por token (MoE) |
| Longitud de contexto | no disponible (la medicion de prompt usa 8 500 tokens) |
| Tipos de cuantizacion | `IQ2_XS` (68 GB, cuantizacion de ISTA-DASLab); mencion de `IQ4_XS` y `Q2_0` en kernels del motor |
| Idiomas soportados | en, ru |
| Licencia | no disponible para el repositorio; el motor Strata es MIT y el modelo base usa Qwen Community License 1.0 |
| Formato de pesos | GGUF (pesos alojados externamente, no en este repositorio) |

## Arquitectura y entrenamiento

El repositorio describe beton, un motor de inferencia escrito contra ROCm/HIP con objetivos de compilación para RDNA2, RDNA3/3.5 y RDNA4; solo `gfx1200` (RDNA4) ha sido ejecutado y medido. El motor hereda de Strata la mayor parte de la lógica de ajuste de modelos grandes en VRAM reducida y añade optimizaciones propias: activación por defecto de la atención con matrix cores (`STRATA_HIP_WMMA=1`), tres switches de decodificación específicos de gfx12 en Windows, una mariposa de residual con puerta transpuesta con presupuesto de swap adaptativo y reintento de pinning, estado recurrente GDN en FP16 (activable/desactivable con `STRATA_GDN_H16=0`), un kernel denso IQ4_XS con tabla de unroll, una llamada de pool de CPU en un solo lote para `Q2_0` y una tabla de variantes GEMM del drafter para configuraciones de hasta 16 WGP.

El modelo servido es Qwen3.8-Flash-Next, una mezcla de expertos de 125 000 millones de parámetros con 6 000 millones activos por token, cuantizado a `IQ2_XS` por ISTA-DASLab. No se aportan datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada. La decodificación especulativa utiliza el drafter DFlash2, presente tanto en la línea base como en las mediciones de beton.

## Capacidades

- Servir modelos MoE de gran tamaño en GPUs AMD con VRAM limitada (16 GB en el caso medido), mediante offload y gestión de memoria del motor.
- Procesamiento de prompt acelerado con atención basada en matrix cores WMMA en Windows.
- Decodificación especulativa con drafter DFlash2 para aumentar el throughput de generación.
- Caché de tokens de prompt reutilizable entre turnos, con una tasa de acierto del 81 % en una sesión de agente (frente al 49 % de la línea base).
- Soporte de cuantizaciones GGUF de baja precisión (`IQ2_XS`, `IQ4_XS`, `Q2_0`) con kernels específicos.
- Ejecución en Windows 11 sobre ROCm 10.2.0a20260930, además de los objetivos de compilación para RDNA2 y RDNA3/3.5.
- Capacidades del modelo subyacente (generación de texto, razonamiento, código, multilingüismo): no documentadas en este repositorio; deben consultarse en la model card de Qwen3.8-Flash-Next.

## Casos de uso

- Despliegue de modelos MoE de gran tamaño en estaciones de trabajo con GPU AMD de consumo: beton permite ejecutar un modelo de 125 000 millones de parámetros en una RX 9060 XT de 16 GB, lo que habilita prototipado local sin GPUs de datacenter.
- Inferencia local para desarrolladores en Windows: el motor está medido sobre Windows 11 con ROCm, un escenario históricamente mal cubierto por el ecosistema CUDA-céntrico.
- Sesiones de agente con prompts largos y repetidos: la caché de tokens de prompt al 81 % reduce el coste de reprocesamiento en conversaciones multi-turno con contexto acumulado.
- Evaluación comparativa de motores de inferencia: el repositorio documenta pares intercalados de ejecuciones con porcentajes de mejora y notas sobre qué cambios son bit-exactos y cuáles no, útil para ingenieros que calibran sus propios forks.
- Servicio de generación interactiva a ~82 tok/s: suficiente para lectura en tiempo real en asistentes de código o chat local.
- Investigación en cuantización extrema: sirve como banco de pruebas para cuantizaciones `IQ2_XS` de modelos MoE grandes y para medir el impacto en calidad (el estado GDN en FP16 coincide con FP32 en el 95,92 % de los tokens top-1, con KL 0.0147 sobre 4 995 posiciones).
- Validación de hardware RDNA4: referencia reproducible para quienes despliegan en `gfx1200` y necesitan cifras de throughput y latencia de prompt.

## Benchmarks y rendimiento

| Metrica | Strata 0.1.78 (linea base) | beton | Notas |
|---|---:|---:|---|
| Procesamiento de prompt, 8 500 tokens | 757 tok/s | ≈1 085 tok/s | mismo PC, mismo prompt |
| Generacion | ≈68 tok/s (63–71) | ≈82 tok/s | no es un A/B controlado |
| Tokens de prompt servidos desde cache (sesion de agente) | 49 % | 81 % | ajuste de tamano de cache, sesiones distintas |

Mediciones controladas (pares intercalados de ejecuciones):

| Cambio | Antes → despues | Salida |
|---|---|---|
| Tres switches de decodificacion gfx12 en Windows | 72,8 → 76,0 tok/s (+4,4 %) | no bit-exacta |
| Mariposa de residual con puerta transpuesta, presupuesto de swap adaptativo, reintento de pinning | 73,7 → 77,8 tok/s (+5,6 %) | ejecucion completa no comparada |
| Estado recurrente (GDN) en FP16 | 78,7 → 80,7 tok/s (+2,5 %) | con perdida, activo por defecto |
| Nuevo kernel denso IQ4_XS y tabla de unroll | 32,52 → 31,99 ms por ventana (−1,6 %) | bit-exacta |
| Llamada de pool de CPU en un lote para `Q2_0` | 32,35 → 31,89 ms por ventana (−1,4 %) | bit-exacta |
| Tabla de variantes GEMM del drafter para ≤16 WGP | 32,24 → 31,98 ms por ventana (−0,8 %) | bit-exacta |

El autor advierte que los porcentajes se midieron contra bases distintas y no deben sumarse. La línea base corresponde al binario de release descargado, mientras que beton se compiló desde fuente; con los tres switches de decodificación desactivados, la compilación desde fuente ya alcanzaba 72,8 tok/s. La velocidad de RAM pudo diferir entre días (4800 MT/s al inicio del trabajo, 6400 MT/s el 2026-12-12). No se ejecutaron benchmarks de tarea para estos cambios.

## Requisitos de hardware

- VRAM: 16 GB suficientes para el modelo cuantizado a `IQ2_XS` (68 GB de pesos) mediante offload gestionado por el motor; se requiere RAM del sistema abundante (64 GB DDR5 en la máquina de prueba).
- GPU medida: AMD RX 9060 XT 16 GB (`gfx1200`, RDNA4), PCIe 5.0 x16.
- Objetivos de compilación adicionales: RDNA2 y RDNA3/3.5 (no medidos).
- CPU y plataforma de prueba: Ryzen 9 9900X, 64 GB DDR5, Windows 11, ROCm 10.2.0a20260930.
- Despliegue: binario de servidor de beton/Strata; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Throughput y latencia: ~82 tok/s de generación y ~1 085 tok/s de prompt con 8 500 tokens; ~32 ms por ventana en kernels densos IQ4_XS.
- Cabe en GPU de consumo AMD con 16 GB; no se aportan datos para GPUs NVIDIA ni para GPUs AMD de datacenter.

## Comparativa con modelos similares

| Motor / artefacto | Modelo servido | VRAM requerida | Throughput de generacion | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| beton (este repositorio) | Qwen3.8-Flash-Next 125B MoE, `IQ2_XS` | 16 GB (GPU AMD RDNA4) | ≈82 tok/s | no disponible (motor base MIT) | codigo en GitHub |
| Strata 0.1.78 | mismo modelo y cuantizacion | 16 GB (GPU AMD RDNA4) | ≈68 tok/s (63–71) | MIT | release publica |
| llama.cpp | modelos GGUF de hasta ~70B en 16 GB con offload | variable | no disponible en esta informacion | MIT | amplia |
| vLLM | modelos densos/MoE en GPUs de datacenter | 80 GB+ tipico | no disponible en esta informacion | Apache 2.0 | amplia |

La comparación con llama.cpp y vLLM es orientativa: no se han publicado en la información disponible mediciones de estos motores con el mismo modelo y hardware, por lo que las cifras no son directamente equiparables.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni pipeline; es documentación de ingeniería y benchmarks. No puede usarse directamente como modelo.
- Solo se ha ejecutado y medido el objetivo `gfx1200` (RDNA4); RDNA2 y RDNA3/3.5 están compilados pero no validados.
- La comparación generación 68 vs 82 tok/s no es un A/B controlado: difieren el tamaño de respuesta (512 vs 1 024 tokens), el día de medición, el binario (release vs fuente) y posiblemente la velocidad de RAM.
- El estado recurrente GDN en FP16 es con pérdida (95,92 % de coincidencia top-1 con FP32, KL 0.0147) y está activo por defecto; requiere `STRATA_GDN_H16=0` para desactivarlo.
- La atención WMMA y los switches rápidos de decodificación alteran los bits bajos de la salida; no se ejecutaron benchmarks de tarea para cuantificar el impacto en calidad.
- La cuantización `IQ2_XS` es extremadamente agresiva; no se documenta la degradación de calidad del modelo base con esta cuantización.
- Licencia del repositorio no disponible; el uso comercial del modelo base queda sujeto a la Qwen Community License 1.0 y el del motor a la licencia MIT de Strata.
- Entorno frágil: ROCm en Windows con versión `10.2.0a20260930` (build alfa) y dependencia de una velocidad de RAM concreta para las cifras reportadas.
- Idiomas declarados: inglés y ruso; el resto de capacidades lingüísticas del modelo subyacente no se documentan aquí.
- Riesgo de alucinación y sesgos del modelo base: no evaluados en este repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Frolikov/beton-Qwen3.8-Flash-Next
- Codigo fuente y diario de ingenieria: https://github.com/FrolikovEA/beton
- Motor base Strata: https://github.com/niko1221/strata
- Cuantizacion utilizada: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
