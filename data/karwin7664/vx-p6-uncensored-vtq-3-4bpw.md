# karwin7664/VX-P6-Uncensored-VTQ-3.4bpw

## Resumen

VX-P6-Uncensored-VTQ-3.4bpw es una cuantización GGUF v3 en formato VTQ 1.0 (Volta Tensor-Core Lattice Quantization) del modelo Qwen3.8-Flash-Next en su variante sin censura, publicada por el usuario karwin7664. Se distribuye como un conjunto de shards para GPU de 55,05 GB a 3,50 bpw más una parte PLE (posiblemente capas de embedding) de 28,80 GB residente en RAM en formato IQ4_NL, junto con un drafter universal `mtp.vxd` de 1,89 GB. El modelo base es de tipo MoE (`qwen4exp`, 48 capas) con 176.943.899.520 parámetros totales según los metadatos del Hub.

La ficha está pensada para desarrolladores que necesiten evaluar el modelo rápidamente. El interés principal de esta build es que está optimizada para ejecutarse en GPUs NVIDIA Volta (Tesla V100 y Titan V, `sm_70`) mediante el motor VoltaXceed, usando bloques GGUF de 128 elementos reordenados en tiempo de carga a super-tiles `mma.sync.aligned.m8n8k4` sin pasar por memoria compartida. Es una cuantización sin calibración (`zero-imatrix`) que busca reducir el peso en VRAM manteniendo una calidad razonable en los expertos enrutados del MoE.

El modelo está etiquetado como "uncensored" y hereda la licencia `qwen-community-license-1.0`, por lo que conviene revisar sus restricciones antes de usarlo en producción. Los idiomas declarados son inglés, coreano y chino.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (`qwen4exp`, 48 capas), transformer con decodificación especulativa MTP |
| Parámetros totales | 176.943.899.520 (~177 B, según metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | 128K (f16 KV) según la model card para el hardware objetivo |
| Tipos de cuantización | VTQ 1.0 (`VTQ_T3` para gate/up, `VTQ_T3P5` para down, ~3,50 bpw), `Q8_0` en proyecciones densas, `BF16` en router, `IQ4_NL` en PLE |
| Idiomas soportados | inglés (en), coreano (ko), chino (zh) |
| Licencia | qwen-community-license-1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF v3 con tipos de tensor VTQ nativos (IDs 64..69) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-Flash-Next, un transformer MoE de 48 capas con 176,9 mil millones de parámetros totales según el Hub. La variante publicada aquí es una cuantización sin calibración (`zero-imatrix`) que aplica la receta VTQ 1.0: `VTQ_T3` en las proyecciones gate y up de los expertos enrutados y `VTQ_T3P5` en la proyección down, con SQNR medido de 16,17 dB y 18,93 dB respectivamente. Las proyecciones densas se mantienen en `Q8_0` sin pérdida y el router en `BF16`.

La innovación técnica de esta build es la adaptación a Volta (`sm_70`): los bloques GGUF de 128 elementos se reordenan en tiempo de carga mediante `memcpy` de coste O(1) a super-tiles `[M=8 × K=128]` que se ejecutan con instrucciones `mma.sync.aligned.m8n8k4`. Esto elimina el staging en memoria compartida (0 B de SMEM), las barreras de warp y las operaciones `IMUL` de 32 bits residuales. El paquete incluye un drafter `mtp.vxd` universal con vocabulario de draft de 64K para decodificación especulativa y es compatible con drafters auxiliares externos. No hay información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO en la información disponible.

## Capacidades

- Generación de texto conversacional en inglés, coreano y chino.
- Razonamiento multi-paso y uso de decodificación especulativa mediante el drafter MTP incluido.
- Compatibilidad con tool calling y function calling (heredada del modelo base Qwen, aunque no se detalla en la model card).
- Modo "uncensored": el modelo está ajustado para reducir rechazos, lo que amplía el rango de temas que puede generar.
- Inferencia optimizada en GPUs Volta mediante el motor VoltaXceed y sus forks compatibles.
- Soporte de contexto largo (hasta 128K con KV en f16 según el hardware objetivo).

## Casos de uso

- Atención al cliente multilingüe: con 128K de contexto puede gestionar conversaciones largas y recall de histórico en inglés, coreano y chino sin reentrenamiento.
- Generación de código y scripting: integrable en pipelines de CI/CD mediante tool calling si el modelo base lo soporta, con el drafter MTP para reducir latencia.
- Investigación en modelos sin censura: permite estudios comparativos sobre el impacto de la alineación en modelos de 177 B, siempre que se cumpla la licencia comunitaria de Qwen.
- Reaprovechamiento de hardware Volta: equipos con V100-16GB o V100-32GB que no pueden ejecutar modelos de este tamaño en formatos estándar pueden desplegarlo con VoltaXceed en 64 GB de VRAM más 28,80 GB de RAM.
- Traducción y localización asistida entre inglés, coreano y chino con contexto largo para documentos extensos.
- Prototipado de agentes multi-paso: con decodificación especulativa y contexto largo se pueden explorar cadenas de razonamiento con latencia reducida en hardware legacy.
- Evaluación de cuantizaciones sin calibración: esta build sirve como referencia para medir el impacto de VTQ 1.0 frente a cuantizaciones estándar con imatrix.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 55,05 GB en GPU para los shards VTQ a 3,50 bpw más 28,80 GB de RAM host para la parte PLE en `IQ4_NL`.
- Hardware objetivo declarado: 4× V100-16GB o 2× V100-32GB (64 GB totales de VRAM), con 128K de contexto en KV f16.
- GPUs compatibles vía forks: Turing (T4, RTX 2080 Ti, Quadro RTX 6000/8000), Ampere (A100, RTX 30), Ada (RTX 40, L40S), Blackwell (B200, RTX 50) mediante los respectivos repositorios *Xceed.
- No cabe en GPUs de consumo de 24 GB sin particionado externo adicional; los 55 GB de shards superan incluso a dos RTX 4090 (48 GB).
- Motor de despliegue: VoltaXceed (principal para sm_70) o CUDAXceed (hub unificado). No es compatible con llama.cpp estándar porque usa tipos de tensor VTQ (IDs 64..69); existe una build alternativa compatible con llama.cpp: `karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL`.
- Opciones de cuantización adicionales: la ladder VX-P6-Uncensored-VTQ tiene 7 tiers publicados, pero solo se describe el de 3,50 bpw en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| VX-P6-Uncensored-VTQ-3.4bpw | ~177 B (MoE) | 128K | qwen-community-license-1.0 | GGUF v3 VTQ | Hub, 3.597 descargas |
| Qwen3.8-Flash-Next (base) | ~177 B | no disponible | Qwen | safetensors | Hub |
| Qwen3.8-Flash-Next-Uncensored (orcarouter) | ~177 B | no disponible | no disponible | safetensors | Hub |
| Qwen3.8-Flash-Next-Uncensored-GGUF (mradermacher) | ~177 B | no disponible | no disponible | GGUF estándar | Hub |
| VX-P6-Uncensored-T4-IQ4XS-IQ4NL | ~177 B | no disponible | no disponible | GGUF IQ4 | Hub, compatible con llama.cpp |

## Limitaciones y advertencias

- Variante "uncensored": no ha pasado los filtros de alineación estándar, lo que implica riesgo de generar contenido sensible, sesgos acentuados o información dañina sin rechazo.
- Riesgo de alucinación: no hay benchmarks publicados que permitan cuantificar la degradación de la cuantización frente al modelo base.
- La cuantización VTQ 1.0 sin calibración puede introducir errores acumulados en los expertos enrutados (SQNR de 16,17 dB en gate/up es relativamente bajo).
- Compatibilidad muy limitada: el formato VTQ no se carga en llama.cpp estándar, vLLM, Ollama ni TGI; queda restringido a los motores CUDAXceed/VoltaXceed.
- Licencia `qwen-community-license-1.0`: conviene revisar sus condiciones de uso comercial antes de desplegar el modelo en producción.
- Idiomas: solo inglés, coreano y chino; el rendimiento en español no está documentado.
- La parte PLE de 28,80 GB requiere RAM host significativa, lo que puede cuello de botella en servidores sin suficiente memoria.
- No se han publicado resultados de benchmarks ni datos de entrenamiento, por lo que la evaluación rigurosa del modelo depende de pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-VTQ-3.4bpw
- Repositorio base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante uncensored: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF estándar: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Build compatible con llama.cpp: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Drafter auxiliar: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- Drafter auxiliar 2: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
- Motor unificado: https://github.com/wjsghk7664/CUDAXceed
- Motor Volta: https://github.com/wjsghk7664/VoltaXceed
- Herramienta VTQ: https://github.com/wjsghk7664/VTQ
- Setup interactivo: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
