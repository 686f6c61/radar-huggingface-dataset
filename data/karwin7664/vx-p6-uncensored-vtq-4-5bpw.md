# karwin7664/VX-P6-Uncensored-VTQ-4.5bpw

## Resumen

VX-P6-Uncensored-VTQ-4.5bpw es una cuantizacion GGUF v3 en formato VTQ 1.0 (Volta Tensor-Core Lattice Quantization) del modelo base Qwen/Qwen3.8-Flash-Next, en su variante sin censura orcarouter/Qwen3.8-Flash-Next-Uncensored. Lo publica el usuario karwin7664 y esta disenado especificamente para GPU NVIDIA Volta (sm_70: Tesla V100 y Titan V) mediante el motor de inferencia VoltaXceed. El modelo conserva la arquitectura MoE de 48 capas del original, con 176.943.899.520 parametros totales segun metadatos del Hub.

El build ocupa 72,66 GB en shards de nucleo GPU a 4,62 bpw, mas 28,80 GB de PLE (parameter-level embeddings) en RAM con cuantizacion IQ4_NL, y se distribuye junto a un drafter universal mtp.vxd de 1,89 GB para decodificacion especulativa. La cuantizacion es "calibration-free" (zero-imatrix): no requiere dataset de calibracion, lo que simplifica la reproducibilidad del proceso.

Su relevancia radica en que habilita modelos MoE de gran tamano en hardware Volta de segunda mano (V100), un segmento con amplia presencia en entornos academicos y de investigacion, mediante un formato de tensores propietario que decodifica nativamente VoltaXceed. No es compatible con llama.cpp estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4exp, 48 capas) |
| Parametros totales | 176.943.899.520 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la variante 3.4bpw de la misma escalera menciona 128K f16 KV; no se confirma para este tier) |
| Tipos de cuantizacion | VTQ 1.0: VTQ_T4 (gate/up) y VTQ_T5 (down) en expertos MoE; Q8_0 sin perdida en proyecciones densas; BF16 en router; IQ4_NL en PLE; 4,62 bpw efectivos |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-license-1.0 |
| Formato de pesos | GGUF v3 con tipos de tensor nativos VTQ_T2..VTQ_T5 (IDs 64..69), mas mtp.vxd |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 48 capas identificado como qwen4exp. La cuantizacion aplicada por el autor sigue la receta VTQ 1.0: los expertos enrutados usan VTQ_T4 en las proyecciones gate y up (SQNR medido de 22,31 dB) y VTQ_T5 en down (SQNR de 28,37 dB); las proyecciones densas se mantienen en Q8_0 sin perdida y el router en BF16. No se ha publicado informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si el modelo base recibio RLHF o DPO.

La innovacion tecnica principal es el diseno especifico para Volta sm_70: los bloques GGUF de 128 elementos (capa 1) se reordenan en tiempo de carga mediante memcpy O(1) a supertiles Quadpair [M=8 x K=128] para la instruccion mma.sync.aligned.m8n8k4, eliminando el staging en memoria compartida (0 B SMEM), las barreras de warp, las multiplicaciones IMUL de 32 bits y los planos residuales xsum (residuo central exacto 0.0f con 0x6000 Direct-HMMA). El paquete incluye un drafter universal mtp.vxd de 1,89 GB y un vocabulario de borrador de 64K para decodificacion especulativa, compatible tambien con drafters auxiliares 4+1 publicados por el mismo autor.

## Capacidades

- Generacion de texto conversacional en ingles, coreano y chino.
- Razonamiento y generacion de codigo heredados del modelo base Qwen3.8-Flash-Next (no se detallan capacidades especificas en la model card).
- Decodificacion especulativa mediante el drafter mtp.vxd incluido y soporte de MTP (multi-token prediction).
- Variante "uncensored": el modelo base orcarouter elimina o relaja los filtros de rechazo del original.
- Compatibilidad con servidor HTTP estilo OpenAI / Ollama a traves de `vx serve`.
- No se mencionan capacidades de vision, audio, tool calling ni agentes en la informacion disponible.

## Casos de uso

- Investigacion en hardware Volta: el modelo permite ejecutar un MoE de ~177.000 millones de parametros en 5-6x V100-16GB o 3x V100-32GB, un escenario habitual en laboratorios con infraestructura antigua, gracias al formato VTQ nativo de VoltaXceed.
- Evaluacion de tecnicas de cuantizacion: la escalera de 7 tiers publicada por el autor (desde 2,2 hasta 5,1 bpw) con SQNR medidos permite estudiar la relacion entre bits por peso y calidad en expertos MoE sin necesidad de imatrix.
- Despliegue de chat multilingue en ingles, coreano y chino: el modelo conserva los idiomas del base y puede servirse via `vx serve` con API compatible con OpenAI.
- Generacion de texto sin restricciones de contenido: la variante uncensored es adecuada para investigacion sobre seguridad de modelos, red-teaming y analisis de sesgos, donde se necesita un modelo que no rechace peticiones.
- Estudio de decodificacion especulativa: el drafter mtp.vxd incluido y los drafters auxiliares permiten medir aceleraciones de inferencia con `--no-relax` (decodificacion especulativa estricta sin perdida).
- Prototipado de inferencia con PLE en RAM: la separacion entre 72,66 GB en GPU y 28,80 GB de embeddings en host RAM permite ajustar el consumo de VRAM en funcion de la memoria disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de calidad de cuantizacion (SQNR): 22,31 dB para gate/up (VTQ_T4) y 28,37 dB para down (VTQ_T5). Como referencia de la escalera del autor, el tier 5,1bpw alcanza 28,37/28,37 dB y el tier 2,2bpw 10,22/10,21 dB.

## Requisitos de hardware

- VRAM estimada: 80-96 GB para los shards de nucleo GPU (72,66 GB) mas margen de trabajo; adicionalmente 28,80 GB de RAM del host para el PLE en IQ4_NL.
- GPU recomendadas: 5-6x Tesla V100-16GB o 3x Tesla V100-32GB (arquitectura Volta sm_70). Tambien Titan V.
- No cabe en GPU consumer moderna: el formato VTQ requiere Volta sm_70 y el motor VoltaXceed; no hay soporte en llama.cpp estandar.
- Opciones de despliegue: VoltaXceed (`vx chat` para CLI, `vx serve` para servidor HTTP compatible con OpenAI/Ollama). Para una alternativa compatible con llama.cpp, el autor remite al tier VX-P6-Uncensored-T4-IQ4XS-IQ4NL.
- Latencia y throughput: no disponibles.
- Verificacion de integridad: el repo incluye SHA256SUMS.txt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-P6-Uncensored-VTQ-4.5bpw (este) | 176,9B | no disponible | GGUF VTQ 1.0 / VoltaXceed | qwen-community-license-1.0 | Hugging Face, 1 descarga |
| VX-P6-Uncensored-VTQ-3.4bpw | 176,9B | 128K f16 KV (segun card del tier) | GGUF VTQ 1.0 / VoltaXceed | qwen-community-license-1.0 | Hugging Face |
| VX-P6-Uncensored-VTQ-5.1bpw | 176,9B | no disponible | GGUF VTQ 1.0 / VoltaXceed | qwen-community-license-1.0 | Hugging Face |
| VX-P6-Uncensored-Q8_0 | 176,9B | no disponible | GGUF Q8_0 / VoltaXceed | qwen-community-license-1.0 | Hugging Face |
| VX-P6-Uncensored-T4-IQ4XS-IQ4NL | 176,9B | no disponible | GGUF estandar / llama.cpp | qwen-community-license-1.0 | Hugging Face |

Todos los comparables pertenecen al mismo autor y derivan del mismo modelo base; la diferencia principal es el tier de cuantizacion, el SQNR resultante y la compatibilidad de motor.

## Limitaciones y advertencias

- Compatibilidad restringida: los tipos de tensor VTQ_T2..VTQ_T5 (IDs 64..69) solo los decodifica VoltaXceed; llama.cpp estandar no los soporta.
- Hardware obligatorio: disenado para Volta sm_70 (V100, Titan V); no se garantiza funcionamiento en Ampere, Ada, Hopper ni GPU consumer.
- Consumo de memoria elevado: 72,66 GB en GPU mas 28,80 GB de RAM del host para el PLE.
- Modelo "uncensored": la eliminacion de filtros de rechazo implica mayor riesgo de generar contenido danino, sesgado o inapropiado; requiere supervision en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni benchmarks; el modelo base es de tipo Flash, lo que suele implicar compromisos de calidad frente a variantes mayores.
- Idiomas limitados a ingles, coreano y chino; no se declara soporte de espanol.
- Datos de entrenamiento no disponibles: no se puede evaluar la composicion del dataset ni posibles sesgos heredados.
- Licencia qwen-community-license-1.0: conviene revisar sus terminos antes de uso comercial; la model card enlaza a LICENSE en el repo.
- Repositorio con muy poca traccion (1 descarga, 0 likes) y creado en diciembre de 2026: no hay evidencia de uso en produccion ni de mantenimiento continuado.
- Longitud de contexto no confirmada para este tier concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-VTQ-4.5bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante uncensored: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF intermedio: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Especificacion VTQ: https://github.com/wjsghk7664/VTQ
- Motor de inferencia VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Tier compatible con llama.cpp: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Tier 3.4bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-VTQ-3.4bpw
- Tier 5.1bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-VTQ-5.1bpw
- Referencia Q8_0: https://huggingface.co/karwin7664/VX-P6-Uncensored-Q8_0
- Drafter auxiliar dmtp: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- Drafter auxiliar dflash2-gen3: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
