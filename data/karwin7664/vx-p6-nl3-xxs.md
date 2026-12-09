# karwin7664/VX-P6-NL3-XXS

## Resumen

VX-P6-NL3-XXS es una cuantización personalizada de 3 bits no lineal (tipo `NL3_32`, 2,96 bpw) del modelo Qwen3.8-Flash-Next, publicada por el usuario karwin7664 bajo el paraguas de su familia VoltaXceed. Se distribuye en formato GGUF y está diseñada específicamente para el motor de inferencia VoltaXceed (versión 0.1.1 o superior), que decodifica de forma nativa los tipos de peso NL3 propietarios. El objetivo declarado es ejecutar un modelo MoE de aproximadamente 177 000 millones de parámetros en configuraciones de 48 GB de VRAM, típicamente tres V100 de 16 GB, dos GPU de 24 GB o una única GPU de 48 GB.

El modelo hereda la arquitectura del base Qwen3.8-Flash-Next: 48 capas con mezcla de expertos (configuración `512E-K10`), etiquetado internamente como `qwen4exp`. La distribución se divide en dos shards: uno de 46,52 GB con todos los pesos densos, de atención y de expertos enrutados (19 capas en NL3_32) que reside en GPU, y otro de 28,80 GB correspondiente a la tabla PLE (PLE, probablemente parameter-level embedding) que se mapea en memoria RAM mediante page cache del motor. Adicionalmente incluye `mtp.vxd` (1,89 GB), un borrador especulativo de una capa de Multi-Token Prediction que el motor autodetecta y que, según el autor, ofrece una aceleración de decodificación de aproximadamente 2,5 veces sin pérdida (0 discrepancias).

La relevancia de esta ficha radica en que es un ejemplo poco habitual de cuantización no estándar ligada a un motor propio, lo que limita su portabilidad: no funciona con llama.cpp estándar. Está pensada para entornos con hardware Volta (V100) o GPUs de consumo profesional con suficiente VRAM, y su licencia es Qwen Community License 1.0, lo que condiciona el uso comercial.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (48 capas, configuración 512E-K10, etiqueta interna qwen4exp) |
| Parametros totales | 176 943 899 520 (≈176,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NL3_32 (3 bits no lineal, tipo 51, empaquetado L4); 2,96 bpw en pesos no PLE |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0) |
| Formato de pesos | GGUF (dos shards: 46,52 GB GPU + 28,80 GB PLE; más mtp.vxd de 1,89 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantización del base Qwen/Qwen3.8-Flash-Next, un transformer con mezcla de expertos de 48 capas y configuración `512E-K10` (512 expertos, top-10 activos presumiblemente). El autor no detalla el proceso de entrenamiento original: no se especifican número de tokens, composición del dataset ni si hubo RLHF o DPO. La model card se centra en el proceso de cuantización y en la integración con VoltaXceed.

La innovación técnica principal es el esquema `NL3_32`: cuantización no lineal de 3 bits con empaquetado L4 y tipo GGUF personalizado (tipo 51), decodificado de forma nativa por VoltaXceed. Este esquema no es compatible con llama.cpp estándar. Además, el paquete incluye `mtp.vxd`, un drafter especulativo de una capa basado en Multi-Token Prediction con huella `5a393b88a1ee86be`, que el motor detecta automáticamente y que proporciona decodificación especulativa sin GPUs adicionales. La separación entre shard GPU (pesos densos, atención y expertos enrutados) y shard PLE en RAM es otra decisión de diseño orientada a ajustar el modelo a 48 GB de VRAM.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y respuesta a instrucciones heredados del base Qwen3.8-Flash-Next (no se detallan capacidades específicas en la model card).
- Soporte multilingüe limitado a inglés, coreano y chino.
- Decodificación especulativa integrada mediante `mtp.vxd` (aceleración ~2,5× sin pérdida según el autor).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags), lo que sugiere exposición vía API HTTP con `vx serve`.
- No se documenta soporte explícito de tool calling, function calling, agentes, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Despliegue en clústeres legacy con V100: el modelo está optimizado para tres V100 de 16 GB (48 GB totales), lo que permite reutilizar hardware Volta que no soporta las cuantizaciones modernas de 4 bits con buen rendimiento. El shard PLE de 28,80 GB se sirve desde RAM vía page cache.
- Servicio de chat multilingüe en inglés, coreano y chino: adecuado para productos dirigidos a esos tres mercados, con la ventana de contexto del base (no especificada) y decodificación acelerada por MTP.
- Inferencia de alto throughput en una sola GPU de 48 GB (por ejemplo A6000 o L40S): el shard GPU de 46,52 GB cabe con margen para caché KV y el drafter, lo que simplifica el despliegue frente a configuraciones multi-GPU.
- Prototipado de investigación sobre cuantización no lineal: el esquema NL3_32 y el drafter MTP son útiles para estudiar el impacto de cuantizaciones sub-4-bit en modelos MoE grandes.
- Backend de generación de texto para aplicaciones internas con requisitos de privacidad: al ejecutarse on-premise con VoltaXceed y servir mediante `vx serve`, se evita depender de APIs externas.
- Evaluación comparativa de motores de inferencia: sirve para medir throughput y latencia de VoltaXceed frente a llama.cpp u otros motores en el mismo hardware, dado que el autor publica cifras de tok/s en modelos hermanos de la familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de rendimiento del motor para modelos hermanos de la familia (por ejemplo, 187,24 tok/s en configuración de 3 GPU y 272,70 tok/s en 4 GPU para la variante uncensored), pero no para este modelo base concreto ni resultados de calidad (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada: 46,52 GB para el shard GPU principal, más espacio para caché KV y el drafter `mtp.vxd` (1,89 GB). El shard PLE de 28,80 GB reside en RAM.
- Configuraciones objetivo: 3× V100 de 16 GB, 2× GPU de 24 GB o 1× GPU de 48 GB.
- GPU recomendadas: V100 (Volta), A6000, L40S, A100 40/80 GB, H100. No cabe en GPUs de consumo de 24 GB o menos de forma completa.
- Motor de despliegue: exclusivamente VoltaXceed (>= v0.1.1) mediante `./build-volta/vx chat` o `vx serve`. No es compatible con llama.cpp estándar, Ollama, vLLM ni TGI por el tipo de cuantización NL3_32.
- Latencia y throughput: no disponibles para este modelo concreto; el autor reporta ~2,5× de aceleración de decodificación con el drafter MTP incluido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Motor |
|---|---|---|---|---|---|
| VX-P6-NL3-XXS (este) | ≈176,9 mil M (MoE) | no disponible | NL3_32, 2,96 bpw | qwen-community-1.0 | VoltaXceed |
| VX-P6-NL3-CNY256 (misma familia) | ≈176,9 mil M (MoE) | no disponible | 3,55 bpw, 55,5 GB GPU | qwen-community-1.0 | VoltaXceed |
| Qwen3.8-Flash-Next (base) | ≈176,9 mil M (MoE) | no disponible | pesos originales | qwen-community-1.0 | múltiples |

La comparación con alternativas de otros autores no está disponible en la información proporcionada; la model card solo referencia variantes de la misma familia VoltaXceed con distintas precisiones y perfiles de VRAM (48, 64, 80, 96-128 GB).

## Limitaciones y advertencias

- Compatibilidad restringida: los pesos NL3_32 solo los decodifica VoltaXceed; llama.cpp estándar y la mayoría de herramientas del ecosistema no pueden cargarlos.
- Idiomas limitados a inglés, coreano y chino; no se declara soporte de español ni de otras lenguas.
- Licencia Qwen Community License 1.0: es necesario revisar sus términos antes de uso comercial, ya que impone condiciones específicas (no es una licencia permisiva tipo MIT o Apache).
- Riesgo de alucinación inherente a los modelos generativos de este tamaño; no se documentan evaluaciones de fidelidad.
- No se dispone de información sobre sesgos, datos de entrenamiento ni evaluación de seguridad.
- El rendimiento y la estabilidad dependen de la versión de VoltaXceed; el autor exige >= v0.1.1.
- La separación PLE en RAM implica que el rendimiento depende del ancho de banda de memoria del sistema y del page cache; entornos con poca RAM pueden degradarse.
- El autor recomienda la variante CNY256 si se dispone de 64 GB o más de VRAM o si se necesita compatibilidad con DFlash2.
- No se especifica la longitud de contexto real del modelo cuantizado.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-P6-NL3-XXS
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Base cuantizado de referencia: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Motor VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Variante uncensored 48 GB: https://huggingface.co/karwin7664/VX-P6-Uncensored-NL3-XXS
- Variante 64 GB: https://huggingface.co/karwin7664/VX-P6-NL3-CNY256
- Variante uncensored 64 GB: https://huggingface.co/karwin7664/VX-P6-Uncensored-NL3-CNY256
- Variante 80 GB IQ4: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Variante 80 GB NL4: https://huggingface.co/karwin7664/VX-P6-Uncensored-NL4
- Variante Q5: https://huggingface.co/karwin7664/VX-P6-Uncensored-T5-Q5K-Q51
- Variante Q6: https://huggingface.co/karwin7664/VX-P6-Uncensored-T6-Q6K-Q80
- Variante Q8: https://huggingface.co/karwin7664/VX-P6-Uncensored-Q8_0
- Drafter coreano DFlash2: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
