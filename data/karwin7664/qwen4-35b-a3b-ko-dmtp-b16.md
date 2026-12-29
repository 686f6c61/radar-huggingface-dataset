# karwin7664/Qwen4-35B-A3B-KO-DMTP-B16

## Resumen

Qwen4-35B-A3B-KO-DMTP-B16 es un drafter especulativo independiente de 5 capas, destilado por karwin7664, diseñado para acelerar la decodificación del modelo base Qwen/Qwen4-35B-A3B (familia qwen3/qwen4exp). No es un modelo de generación principal: es un componente auxiliar de tamaño reducido (807 MB en BF16, 403.551.488 parámetros según los metadatos del Hub) que propone bloques de hasta 16 tokens de forma paralela, condicionados por la propuesta nativa MTP (T1) del modelo objetivo.

Su relevancia radica en que amplía el límite de bloque del predecesor Qwen4-35B-A3B-KO-DMTP-v4 (B = 8) hasta B = 16, usando la arquitectura DMTP (Diffusion-MTP) y la integración con el ecosistema de motores de inferencia Xceed (CUDAXceed y sus forks por arquitectura, como AmpereXceed). Está orientado a cargas bilingües coreano-inglés y se centra en muestreo estocástico (T = 0.7) y prosa, donde el autor reporta incrementos de rendimiento de entre el 16 % y el 35 % frente a DFlash2 en configuraciones con 2 × A100-SXM4-80GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de 5 capas como drafter especulativo DMTP (Diffusion-MTP), condicionado por T1; H = 2048, FFN intermedio = 6144, 16 cabezas de atención, 2 cabezas KV, target_layer_ids = [19, 23, 27, 31, 35] |
| Parámetros totales | 403.551.488 (metadatos del Hub); 84 tensores BF16, 807 MB |
| Parámetros activos | No disponible (el drafter es denso; el modelo objetivo Qwen4-35B-A3B es MoE por nombre, sin datos de activos en la información disponible) |
| Longitud de contexto | No disponible (depende del modelo objetivo y del motor de inferencia) |
| Tipos de cuantización | No disponible (pesos publicados en BF16; el workflow del autor usa GGUF 4.2bpw para el modelo objetivo y BF16 para el drafter) |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo es un drafter especulativo de 5 capas con dimensión oculta H = 2048, capa intermedia de 6144, 16 cabezas de atención y 2 cabezas KV, con un módulo adicional `mtp_prefix_conditioner` y una cabeza MTP embebida (`@embedded`). La innovación principal es el esquema DMTP con `block_size = 16`: a partir de la propuesta T1 y el estado oculto post-normalización (`h_MTP`) del MTP nativo del modelo objetivo, el drafter genera en paralelo los tokens T2..T15 (esquema `A, T1, 14 × MASK`). Los estados ocultos se extraen de las capas 19, 23, 27, 31 y 35 del modelo Qwen4-35B-A3B.

Es un modelo destilado por el autor a partir de Qwen/Qwen4-35B-A3B y, en su linaje inmediato, de Qwen4-35B-A3B-KO-DMTP-v4 (B = 8), que se amplía aquí a B = 16. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. El repo incluye archivos de vocabulario bilingües (`qwen4_enko_vocab128k_ids.txt`, `qwen4_ko_vocab64k_ids.txt`) y funciona en Linux y Windows dentro de los motores AmpereXceed v0.3.0 o superiores.

## Capacidades

- Decodificación especulativa paralela de hasta 16 tokens por bloque (T1 más 14 posiciones enmascaradas T2..T15).
- Aceleración de cargas de generación de texto en inglés y coreano, con mayor énfasis en prosa y código.
- Compatibilidad con muestreo estocástico a temperatura T = 0.7 (el autor reporta ganancias mayores que en decodificación greedy).
- Integración con la cabeza MTP embebida (`@embedded`) del modelo objetivo y con archivos de vocabulario bilingües incluidos en el repo.
- Compatibilidad con los motores CUDAXceed y sus forks por arquitectura (AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed, VoltaXceed, TuringXceed).
- Soporte en Linux y Windows.

## Casos de uso

- Servicio de chat bilingüe coreano-inglés con baja latencia: usar el drafter con Qwen4-35B-A3B para reducir el tiempo por token en respuestas conversacionales, donde el muestreo a T = 0.7 es habitual.
- Generación de prosa en inglés en producción: el autor reporta 370.8 tok/s en prosa EN sobre 2 × A100-SXM4-80GB, lo que lo hace adecuado para pipelines de redacción o resumen con latencias estrictas.
- Generación de código asistida: con 698.3 tok/s en código EN en la misma configuración, encaja en asistentes de autocompletado o generación de snippets donde el coste por token es crítico.
- Despliegue en infraestructura Ampere existente: gracias a AmpereXceed, se puede ejecutar en A100 o GPUs Ampere de consumo sin migrar a un motor propietario.
- Reducción de costes en inferencia de modelos MoE de 35B: al acelerar la decodificación se puede atender más peticiones por GPU con el mismo hardware.
- Integración en pipelines de inferencia existentes con ecosistema Xceed: el repo suministra archivos de vocabulario y el drafter funciona como componente opcional en `vx serve` mediante `VX_DFLASH2_MODEL`.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son los reportados por el autor:

| Métrica | Valor |
|---|---|
| Throughput en prosa EN (T = 0.7) | 370.8 tok/s |
| Throughput en código EN (T = 0.7) | 698.3 tok/s |
| Longitud media esperada de aceptación (E[τ]) en prosa | 4.02 |
| Mejora frente a DFlash2 (muestreo T = 0.7) | +16 % a +35 % |
| Hardware de referencia | 2 × A100-SXM4-80GB |

No se han publicado resultados de benchmarks en la información disponible (no hay MMLU, HumanEval ni GSM8K; el drafter no es un modelo generativo autónomo).

## Requisitos de hardware

- VRAM estimada: el drafter ocupa 807 MB en BF16; el consumo principal corresponde al modelo objetivo Qwen4-35B-A3B (no disponible su VRAM exacta en la información proporcionada).
- GPU recomendadas: Ampere (A100 / RTX 30), con forks para Ada, Hopper y Blackwell; el autor usa 2 × A100-SXM4-80GB como referencia de benchmark.
- Compatibilidad con GPU de consumo: el drafter cabe en cualquier GPU con al menos ~1 GB libre; el modelo objetivo de 35B (MoE) requiere cuantización GGUF (4.2bpw) para GPUs de consumo, sin datos de VRAM exactos disponibles.
- Opciones de despliegue: CUDAXceed (hub unificado) y forks específicos (AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed, VoltaXceed, TuringXceed), versión v0.3.0 o superior. No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: 370.8 tok/s (prosa EN) y 698.3 tok/s (código EN) sobre 2 × A100-SXM4-80GB a T = 0.7; sin datos para otras configuraciones.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-KO-DMTP-B16 | Drafter DMTP B = 16 | 403.551.488 (BF16) | No disponible | 370.8 tok/s prosa EN; 698.3 tok/s código EN (2× A100 80GB) | Apache-2.0 | Hugging Face (436 descargas) |
| Qwen4-35B-A3B-KO-DMTP-v4 | Drafter DMTP B = 8 | No disponible | No disponible | No disponible | No disponible | Hugging Face (predecesor del autor) |
| DFlash2 (standalone) | Drafter especulativo | No disponible | No disponible | Base de comparación; el DMTP-B16 es +16–35 % más rápido a T = 0.7 | No disponible | Ecosistema Xceed |

No se dispone de datos de otros drafters comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un drafter, no un modelo de generación: no puede usarse de forma autónoma y depende de Qwen4-35B-A3B y de su MTP nativo.
- La aceleración reportada está medida en T = 0.7 y en prosa/código; no hay datos para decodificación greedy u otras tareas (matemáticas, razonamiento estructurado).
- No hay datos del proceso de entrenamiento (volumen de datos, composición, RLHF/DPO), por lo que no se pueden caracterizar sesgos o riesgos de alucinación del propio drafter.
- Licencia Apache-2.0 pero con dependencia de motores CUDAXceed/Amperexceed y versiones concretas (v0.3.0 o superior); fuera de ese ecosistema no se documenta compatibilidad.
- Soporte de idiomas limitado a coreano e inglés; no se mencionan otros idiomas.
- También hay dependencias de versiones del modelo objetivo (Qwen4-35B-A3B) y de los archivos de vocabulario incluidos en el repo.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-B16
- Repositorio CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador GPU e instalación interactiva: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B (referencia del autor; enlace no comprobado en la información disponible)
