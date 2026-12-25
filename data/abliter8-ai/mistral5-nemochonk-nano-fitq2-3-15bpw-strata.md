# abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-STRATA

## Resumen

`Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-STRATA` es un paquete de pesos cuantizados en formato FITQ2 a 3,15 bits por peso (bpw) generado por el usuario abliter8-ai a partir del checkpoint `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un modelo de arquitectura Mixture of Experts con 95.000 millones de parámetros totales y 7.000 millones activos por token. El paquete principal ocupa 38,16 GiB e incorpora tensores residuales de rango 3, y se acompaña de un draft head opcional (`s125.strata`, 1,29 GiB) para predicción multi-token.

El modelo resuelve un problema concreto de despliegue: comprimir un MoE de 95B hasta un tamaño manejable en hardware de consumo (tarjetas AMD Radeon de gama alta, como RX 7900 XTX o RX 6800), manteniendo una fidelidad razonable frente a la referencia MXFP4/BF16 del autor (1,58817 de perplejidad y 0,025738 de KLD medio en una traza de respuestas reservada). Es relevante porque muestra la viabilidad de cuantizaciones sub-4 bits específicas para MoE con decodificación especulativa integrada.

Se trata de una compilación experimental: el autor la publica como vista previa de pesos para pruebas de hardware en Linux, con la evaluación de 94 prompts en curso en el momento de la publicación y sin rendimiento declarado para tarjetas Radeon concretas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), derivada de mistralai/NemoChonk-Nano-95B-A7B-Preview |
| Parámetros totales | 95.000 millones (según el nombre del modelo base) |
| Parámetros activos | 7.000 millones (según el nombre del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FITQ2 a 3,15 bits por peso (pack principal con tensores residuales de rango 3) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Strata (`.strata`), pack FITQ2 con motor Strata compatible con FITQ2; SHA256SUMS incluido |

Tamaño del repositorio: 42,4 GB. Contenido declarado en la model card: `Mistral5-Nemochonk-Nano-FITQ2-3.15bpw.strata` (38,16 GiB) y `s125.strata` (1,29 GiB).

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer sparse Mixture of Experts: 95B parámetros totales con 7B activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamaño. Sobre ese checkpoint, el autor aplica una cuantización FITQ2 a 3,15 bpw con tensores residuales de rango 3, un esquema de compresión de bajo rango que intenta preservar la información perdida por la cuantización agresiva. El archivo `s125.strata` actúa como draft head para predicción multi-token opcional, lo que habilita decodificación especulativa dentro del motor Strata.

No se dispone de información sobre la composición del dataset de entrenamiento del modelo base, el número de tokens utilizados, ni sobre si hubo fases de RLHF o DPO. Tampoco se detalla la innovación interna del motor Strata más allá de su compatibilidad con FITQ2 y el uso del draft head. Las métricas aportadas por el autor comparan la cuantización con la referencia MXFP4/BF16 del checkpoint original antes de la ejecución específica del motor: perplejidad 1,58817, KLD mediana 0,004062 y KLD media 0,025738 sobre una traza de respuestas reservada.

## Capacidades

- Generación de texto autoregresiva mediante el modelo base MoE de 95B/7B.
- Razonamiento y generación de código heredados del checkpoint `mistralai/NemoChonk-Nano-95B-A7B-Preview` (no se documentan capacidades específicas en la model card).
- Predicción multi-token opcional mediante el draft head `s125.strata`, orientada a decodificación especulativa.
- Ejecución en hardware Radeon mediante el motor Strata (repositorio de pruebas enlazado por el autor).
- Compatibilidad con el adaptador LoRA BreadChonk, que el autor deja como opcional sobre el pack base.
- Capacidades multilingües, de tool calling, de agentes y de visión: no disponibles en la información proporcionada.

## Casos de uso

- Pruebas de hardware en Linux con tarjetas AMD Radeon: el paquete está diseñado explícitamente como vista previa de pesos para validar el motor Strata y medir rendimiento en GPU Radeon antes de invertir en infraestructura mayor.
- Inferencia local de un MoE de 95B en un solo equipo: con 38,16 GiB el peso cabe en configuraciones de VRAM de 48 GB (por ejemplo RX 7900 XTX de 24 GB no cabe en un solo dispositivo; requiere reparto o memoria unificada), lo que permite experimentar con un modelo de 95B en escritorio.
- Evaluación de cuantización sub-4 bits en MoE: comparar la pérdida de calidad de FITQ2 a 3,15 bpw frente a la referencia MXFP4/BF16 usando las métricas publicadas (KLD, perplejidad) como línea base.
- Decodificación especulativa: aprovechar `s125.strata` para acelerar la generación con predicción multi-token en el motor Strata en escenarios de baja concurrencia.
- Ajuste ligero con LoRA: el autor indica que el adaptador BreadChonk es opcional sobre el pack base, de modo que se pueden aplicar adaptadores sobre la cuantización sin tener que recomponer el checkpoint.
- Estudio de arquitecturas MoE para investigadores: el repositorio sirve como caso práctico de compresión de MoE con tensores residuales de rango 3 y su efecto medible en perplejidad y KLD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La evaluación de 94 prompts está en curso según la model card.

Métricas de cuantización publicadas por el autor (sobre traza de respuestas reservada, frente a la referencia MXFP4/BF16):

| Métrica | Valor |
|---|---|
| Perplejidad | 1,58817 |
| KLD mediana | 0,004062 |
| KLD media | 0,025738 |

El autor no declara throughput ni latencia para RX 7900 XTX ni RX 6800.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 38,16 GiB para el pack principal; añadir ~1,29 GiB si se usa el draft head `s125.strata`, más memoria para el contexto KV-cache.
- No cabe en GPU de consumo de 24 GB en un solo dispositivo con la cuantización declarada; encaja en configuraciones de 48 GB o en memoria unificada (por ejemplo Apple Silicon de 64 GB o superior).
- GPU recomendadas por el autor: familia Radeon, con pruebas orientadas a RX 7900 XTX y RX 6800 en el repositorio `strata-fitq2-radeon`.
- Motores de despliegue: únicamente motores Strata compatibles con FITQ2; no se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor indica explícitamente que no reclama cifras para RX 7900 XTX ni RX 6800.
- Nota de instalación: la descarga contiene solo pesos; el archivo `s125.strata` debe colocarse junto al pack principal y la verificación de integridad se hace con `sha256sum -c SHA256SUMS`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-STRATA | 95B totales / 7B activos | No disponible | Strata / FITQ2 (3,15 bpw) | No disponible | Experimental, vista previa |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | No disponible | Checkpoint original | No disponible | Modelo base de referencia |
| chleba/breadchonk-nano-95b-lora | No disponible | No disponible | LoRA | No disponible | Adaptador opcional compatible |

No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Build experimental: el autor la califica como vista previa de pesos para pruebas de hardware, con la evaluación de 94 prompts sin completar.
- Requiere un motor Strata específico compatible con FITQ2; no funciona en los runners habituales (llama.cpp, vLLM, Ollama).
- Cuantización a 3,15 bpw: la compresión sub-4 bits implica una pérdida de calidad medible (perplejidad 1,58817, KLD media 0,025738 frente a la referencia), que puede acentuarse en tareas sensibles como código o matemáticas.
- Sin licencia declarada: no es posible asumir permisos de uso comercial sin consultar al autor y al modelo base.
- No se documentan idiomas soportados, longitud de contexto, sesgos ni riesgos de alucinación.
- No se declaran cifras de rendimiento para Radeon ni para otras GPU; el usuario debe medirlas por sí mismo.
- El adaptador BreadChonk no debe superponerse sobre un paquete ya fusionado (premerged).
- La verificación de integridad con SHA256SUMS es obligatoria para evitar cargas corruptas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-STRATA
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Adaptador LoRA BreadChonk: https://huggingface.co/chleba/breadchonk-nano-95b-lora
- Repositorio de pruebas Radeon: https://github.com/abliter8-ai/strata-fitq2-radeon
