# Frolikov/beton-Qwen3.8-Flash-Next-RX9060XT

## Resumen

Frolikov/beton-Qwen3.8-Flash-Next-RX9060XT no es un modelo de lenguaje, sino un repositorio de referencia que documenta las mediciones de rendimiento del motor de inferencia beton, un fork de Strata (release 0.2.29, engine 0.1.78) compilado con ROCm/HIP para GPUs AMD RDNA2, RDNA3/3.5 y RDNA4. El repositorio no contiene pesos: registra cómo beton ejecuta una cuantización de terceros sin modificar, ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF en formato IQ2_XS (68 GB), sobre el modelo base Qwen/Qwen3.8-Flash-Next.

El dato central es que un modelo MoE de 125.000 millones de parámetros con 6.000 millones activos por token alcanza aproximadamente 82 tok/s de generación en una tarjeta AMD de 16 GB (RX 9060 XT, gfx1200) bajo Windows 11, frente a los 68 tok/s de la versión de referencia de Strata. El repositorio sirve como registro reproducible de ingeniería: incluye mediciones controladas por cambio, notas sobre precisión numérica y el diario de desarrollo del motor.

Su relevancia radica en que documenta una vía práctica para ejecutar modelos de escala frontera con cuantización agresiva de 2 bits en GPUs de consumo AMD, un escenario históricamente peor cubierto que el ecosistema NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo; es un motor de inferencia (fork de Strata) para GPUs AMD. El modelo ejecutado es un transformer MoE |
| Parametros totales | 125.000 millones (modelo base ejecutado) |
| Parametros activos | 6.000 millones por token (MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ2_XS (68 GB, cuantizacion de ISTA-DASLab); el motor incluye kernels para IQ4_XS y Q2_0 |
| Idiomas soportados | Ingles y ruso (segun los tags del modelo base) |
| Licencia | Motor: MIT (Strata). Modelo base: Qwen Community License 1.0. El repositorio no declara licencia propia |
| Formato de pesos | GGUF (no incluidos en el repositorio) |

## Arquitectura y entrenamiento

El componente técnico es el motor beton, derivado de Strata y construido con ROCm/HIP con objetivos de compilación para RDNA2, RDNA3/3.5 y RDNA4; solo gfx1200 (RDNA4) ha sido ejecutado y medido. Entre los cambios introducidos destacan: activación por defecto de la atención con matrix cores (WMMA) que Strata ofrecía como opción en Windows mediante `STRATA_HIP_WMMA=1`; tres interruptores de decodificación para gfx12 en Windows (+4,4 %); un butterfly de residuo con compuerta transpuesto, presupuesto de swap adaptativo y reintento de pinning (+5,6 %); estado recurrente GDN en FP16 (+2,5 %, con pérdida de precisión); y nuevos kernels densos IQ4_XS, tablas de unroll, llamada al pool de CPU en un solo lote para Q2_0 y tabla de variantes GEMM del drafter para ≤16 WGP (mejoras bit-exactas de entre −0,8 % y −1,6 % por ventana).

El modelo base Qwen3.8-Flash-Next es un MoE de 125.000 millones de parámetros con 6.000 millones activos por token. El repositorio no documenta datos de entrenamiento, composición del dataset ni fases de RLHF/DPO, ya que estos pertenecen al modelo original de Qwen y no al motor. Se emplea un drafter especulativo DFlash2 tanto en la línea base como en las mediciones de beton.

## Capacidades

- Inferencia de modelos MoE de gran escala con cuantización de 2 bits (IQ2_XS) en GPUs AMD de 16 GB.
- Procesamiento de prompts acelerado mediante atención con matrix cores (WMMA) en Windows.
- Decodificación especulativa con el drafter DFlash2.
- Reutilización de caché de prompts: 81 % de tokens servidos desde caché en una sesión de agente, frente al 49 % de la línea base.
- Soporte de sesiones de agente multi-turno con prompts largos (medición con prompts de 8,5K tokens).
- Ejecución en Windows 11 con ROCm 10.2.0a20260930.
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento propias del motor.

## Casos de uso

- Ejecución local de modelos de escala frontera en hardware de consumo AMD: el repositorio demuestra que un MoE de 125.000 millones con 6.000 millones activos puede servirse a ~82 tok/s en una RX 9060 XT de 16 GB, lo que permite experimentar con modelos de gran tamaño sin GPUs de centro de datos.
- Evaluación de motores de inferencia alternativos en Windows: las mediciones controladas por cambio (interruptores de decodificación, kernels densos, estado recurrente) sirven como metodología reproducible para quien compare Strata, beton u otros backends ROCm/HIP.
- Desarrollo de agentes con contexto largo: el 81 % de tokens servidos desde caché en una sesión de agente indica que la configuración es adecuada para flujos multi-turno con system prompts extensos y herramientas, donde la reutilización de prefijo reduce la latencia percibida.
- Ajuste de kernels cuantizados para RDNA4: los datos sobre IQ4_XS, Q2_0 y tablas GEMM del drafter para ≤16 WGP son referencia directa para ingenieros que optimicen kernels HIP en gfx1200.
- Análisis de compromisos de precisión: la comparación entre estado recurrente FP16 y FP32 (95,92 % de coincidencia en top-1, KL 0,0147 sobre 4.995 posiciones) sirve para decidir si activar `STRATA_GDN_H16=0` en despliegues sensibles a la exactitud numérica.
- Reproducción de benchmarks en hardware modesto: el repositorio detalla la máquina de pruebas (Ryzen 9 9900X, 64 GB DDR5, PCIe 5.0 x16) y advierte de la variabilidad por velocidad de RAM (4800 frente a 6400 MT/s), lo que facilita replicar o refutar las cifras.

## Benchmarks y rendimiento

| Metrica | Strata 0.1.78 | beton | Notas |
|---|---:|---:|---|
| Procesamiento de prompt (8,5K tokens) | 757 tok/s | ≈1.085 tok/s | Misma máquina, mismo prompt |
| Generacion | ≈68 tok/s (63–71) | ≈82 tok/s | No es un A/B controlado |
| Tokens de prompt servidos desde cache (sesion de agente) | 49 % | 81 % | Distinto tamano de cache y distinta sesion |

Mediciones controladas por cambio (pares intercalados):

| Cambio | Antes → despues | Salida |
|---|---|---|
| Tres interruptores de decodificacion gfx12 en Windows | 72,8 → 76,0 tok/s (+4,4 %) | No bit-exacta |
| Butterfly de residuo con compuerta transpuesto, swap adaptativo, reintento de pinning | 73,7 → 77,8 tok/s (+5,6 %) | Ejecucion completa no comparada |
| Estado recurrente (GDN) en FP16 | 78,7 → 80,7 tok/s (+2,5 %) | Con perdida, activo por defecto |
| Nuevo kernel denso IQ4_XS y tabla de unroll | 32,52 → 31,99 ms por ventana (−1,6 %) | Bit-exacta |
| Llamada al pool de CPU en un lote para Q2_0 | 32,35 → 31,89 ms por ventana (−1,4 %) | Bit-exacta |
| Tabla de variantes GEMM del drafter para ≤16 WGP | 32,24 → 31,98 ms por ventana (−0,8 %) | Bit-exacta |

Calidad: el estado recurrente FP16 coincide con FP32 en el 95,92 % de tokens top-1 (KL 0,0147 sobre 4.995 posiciones). La atención WMMA y los interruptores rápidos de decodificación también alteran los bits bajos. No se ejecutaron benchmarks de tareas para estos cambios.

## Requisitos de hardware

- VRAM: 16 GB es el mínimo demostrado para el MoE de 125.000 millones con cuantización IQ2_XS de 68 GB, mediante el esquema de ajuste de Strata.
- GPU recomendadas: RX 9060 XT 16 GB (gfx1200, RDNA4) es la única medida. El motor tiene objetivos de compilación para RDNA2 y RDNA3/3.5, pero no se han ejecutado ni medido.
- Cabida en GPU de consumo: sí, en la RX 9060 XT 16 GB; no hay datos para otras tarjetas de consumo AMD.
- Entorno de despliegue: Windows 11 con ROCm 10.2.0a20260930; el servidor de Strata/beton expone la inferencia. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~82 tok/s de generación, ≈1.085 tok/s de procesamiento de prompt con 8,5K tokens, y entre 31,89 y 32,52 ms por ventana en las pruebas de kernels.
- Otros requisitos de la máquina de pruebas: Ryzen 9 9900X, 64 GB DDR5, PCIe 5.0 x16. La velocidad de RAM afecta a los resultados (4800 frente a 6400 MT/s).

## Comparativa con modelos similares

| Aspecto | beton (este repositorio) | Strata 0.1.78 | llama.cpp (referencia) |
|---|---|---|---|
| Tipo | Motor de inferencia AMD (fork de Strata) | Motor de inferencia | Motor de inferencia GGUF |
| Generacion (MoE 125B, IQ2_XS, 16 GB) | ≈82 tok/s | ≈68 tok/s | No disponible en la informacion |
| Procesamiento de prompt (8,5K tokens) | ≈1.085 tok/s | 757 tok/s | No disponible en la informacion |
| Aceleracion AMD | ROCm/HIP, gfx1200 medido | ROCm/HIP con WMMA opcional | No disponible en la informacion |
| Licencia | MIT (heredada de Strata) | MIT | No disponible en la informacion |
| Plataforma medida | Windows 11 | Windows 11 | No disponible en la informacion |

No se dispone de datos comparativos con otros motores de inferencia para AMD en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni un modelo entrenado; es un registro de mediciones de un motor de inferencia.
- La comparación de generación (68 frente a 82 tok/s) no es un A/B controlado: distinto número de respuestas, distinto tamaño de salida, distinto día y posible diferencia de velocidad de RAM.
- Las mejoras en porcentaje se midieron contra bases distintas y no deben sumarse.
- El estado recurrente GDN en FP16 es con pérdida (95,92 % de coincidencia top-1 con FP32) y está activado por defecto; se desactiva con `STRATA_GDN_H16=0`.
- La atención WMMA y los interruptores rápidos de decodificación alteran los bits bajos; no hay benchmarks de tareas que validen su impacto en calidad.
- Solo gfx1200 (RDNA4) ha sido ejecutado y medido; RDNA2 y RDNA3/3.5 están compilados pero sin validar.
- La cuantización IQ2_XS de 2 bits implica degradación de calidad respecto al modelo en precisión completa; el repositorio no cuantifica esa pérdida con benchmarks de tareas.
- El repositorio no declara licencia propia; los usos comerciales dependen de la licencia del motor (MIT), del modelo base (Qwen Community License 1.0) y de la cuantización de ISTA-DASLab.
- La variabilidad por velocidad de RAM (4800 frente a 6400 MT/s) hace que las cifras de rendimiento no sean directamente transferibles a otras máquinas.
- No hay información sobre sesgos, riesgo de alucinación ni límites de contexto del modelo base en la información proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Frolikov/beton-Qwen3.8-Flash-Next-RX9060XT
- Código fuente, mediciones y diario de ingeniería: https://github.com/FrolikovEA/beton
- Motor Strata (base del fork): https://github.com/niko1221/strata
- Cuantización utilizada: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
