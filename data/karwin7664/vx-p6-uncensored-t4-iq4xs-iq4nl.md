# karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL

## Resumen

VX-P6-Uncensored-T4-IQ4XS-IQ4NL es una cuantización GGUF de clase Q4 (4,36 bits por peso) del modelo Qwen3.8-Flash-Next en su variante sin censura, publicada por el usuario karwin7664 bajo el ecosistema VoltaXceed. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 176.943.899.520 parámetros totales, derivado de la familia Qwen y redistribuido por orcarouter y mradermacher antes de llegar a esta cuantización. Resuelve el problema de desplegar un modelo de gran tamaño en hardware Volta (V100) y en configuraciones multi-GPU de gama alta, manteniendo compatibilidad con llama.cpp estándar.

La relevancia de esta ficha radica en su enfoque de ingeniería: usa exclusivamente tipos de tensor GGUF estándar (IQ4_XS para gate/up e IQ4_NL para down) con calibración imatrix de 300.000 tokens, lo que permite ejecutarlo tanto en el motor propietario VoltaXceed como en llama.cpp sin conversión. Incluye además un drafter especulativo de una capa (mtp.vxd, 1,89 GB) que acelera la decodificación entre 2,08 y 2,54 veces sin pérdida de calidad.

El modelo está pensado para configuraciones de 80 GB o más de VRAM (por ejemplo, 5× V100 de 16 GB o 4× 32 GB), aunque también funciona con 64 GB mediante offload a RAM. Su licencia es la Qwen Community License 1.0, lo que impone restricciones para uso comercial que conviene revisar antes de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), familia Qwen, variante qwen4exp |
| Parametros totales | 176.943.899.520 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona prefill de 32K como referencia de rendimiento, no como límite declarado) |
| Tipos de cuantizacion | IQ4_XS (gate/up), IQ4_NL (down y PLE); 4,36 bpw; shards GPU de 70,64 GB + PLE IQ4_NL residente en RAM de 28,80 GB |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0); motor VoltaXceed bajo MIT |
| Formato de pesos | GGUF (5 shards, repo de 101,3 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantización de un transformer MoE de la familia Qwen (denominado internamente qwen4exp), con 176.943.899.520 parámetros totales. La model card no detalla el número de parámetros activos por token, la composición del dataset original de entrenamiento ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo base Qwen3.8-Flash-Next y no se reproducen en esta ficha. La variante "Uncensored" procede de orcarouter, que a su vez parte del modelo base de Qwen.

La innovación técnica principal de esta publicación es la cuantización: se generó desde cero a partir de un Q8_0 sin censura, con calibración imatrix de 300.000 tokens y tipos de tensor 100% estándar (IQ4_XS e IQ4_NL), lo que garantiza compatibilidad tanto con VoltaXceed como con llama.cpp. Se incluye un drafter especulativo de una sola capa (mtp.vxd, 1,89 GB, huella 5a393b88a1ee86be) que permite decodificación especulativa sin pérdida, con entre 2,08 y 2,54 veces de aceleración y cero discrepancias verificadas. El motor VoltaXceed añade kernels específicos para Volta (hc3 y tensor cores en prefill) y modos de paralelismo híbrido (PP + NVLink TP+EP).

## Capacidades

- Generación de texto conversacional multi-turno, con pipeline declarado como text-generation.
- Razonamiento y respuesta en tres idiomas: inglés, coreano y chino.
- Variante sin censura: el modelo base ha sido modificado para reducir rechazos en contenido sensible, aunque no se documentan los criterios exactos.
- Decodificación especulativa integrada mediante el drafter mtp.vxd, que acelera la inferencia sin alterar la distribución de salida.
- Compatibilidad con endpoints (tag endpoints_compatible) y con servidores tipo OpenAI mediante el comando `vx serve`.
- Soporte de paralelismo multi-GPU: pipeline parallelism (PP-5), tensor parallelism y expert parallelism en configuraciones híbridas.
- No se documentan capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- Despliegue en clústeres de V100 heredadas: el modelo está optimizado para 5× V100-16GB con 80 GB de VRAM y cero fallos de expertos, lo que permite reutilizar hardware Volta en lugar de migrar a A100 o H100. Con el modo Hybrid 1+4 alcanza 183,22 tok/s de decodificación.
- Servicio de chat multi-turno en coreano, inglés y chino: los tres idiomas declarados cubren mercados de Asia Oriental y anglosajón, y el formato GGUF con shards permite servirlo con `vx serve` en un endpoint HTTP compatible con clientes OpenAI.
- Investigación sobre alineación y censura: al ser una variante uncensored, sirve para estudiar diferencias de comportamiento frente al modelo base en tareas de rechazo, sesgo y contenido sensible, siempre dentro de los límites legales aplicables.
- Prefill de contextos largos en producción: con PP-5 alcanza 4.140,4 tok/s en prefill de 32K (7,92 s), adecuado para procesar documentos largos o prompts extensos antes de la generación.
- Aceleración de pipelines existentes con llama.cpp: al usar tipos GGUF estándar, puede integrarse en infraestructuras llama.cpp ya desplegadas y beneficiarse del drafter mtp.vxd para multiplicar el throughput sin cambiar de motor.
- Experimentación con decodificación especulativa: el drafter de una capa y 1,89 GB es un caso de estudio práctico para medir ganancias de velocidad (2,08–2,54×) con cero discrepancias en entornos controlados.
- Evaluación de cuantizaciones de baja precisión: con 4,36 bpw y calibración imatrix de 300K tokens, sirve para comparar calidad frente a las variantes NL3, NL4, Q5, Q6 y Q8 de la misma familia publicadas por el mismo autor.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de velocidad de inferencia del autor, no benchmarks de calidad (MMLU, HumanEval, GSM8K). Se presentan tal cual, sobre V100-SXM2-16GB a 1.053 MHz, 12 prompts de 512 tokens, KV en f16, relax 0,30 y 0 discrepancias.

| Hardware y modo | Fallos de VRAM | Sin MTP (tok/s) | Con mtp.vxd (tok/s) | Prefill 32K (tok/s) |
|---|---|---:|---:|---:|
| 4× V100-16GB NVLink (64 GB, PP-4, offload a RAM) | 35 MB/ventana | no disponible | 143,82 | 266,5 (referencia UD-IQ4_XS) |
| 5× V100-16GB (80 GB, PP-5) | 0 | 65,31 | 165,92 | 4.140,4 (7,92 s) |
| 5× V100-16GB (80 GB, Hybrid 1+4) | 0 | 88,11 | 183,22 (PIX: 174,15) | no disponible (usar --stages auto para prefill S4) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 80 GB o más para carga completa en VRAM con cero fallos de expertos (5× V100-16GB o 4× 32 GB). Los shards GPU ocupan 70,64 GB y el PLE IQ4_NL de 28,80 GB reside en RAM.
- Configuración mínima probada: 64 GB de VRAM (4× V100-16GB) con offload a RAM de 35 MB por ventana, alcanzando 143,82 tok/s con MTP.
- GPU recomendadas: V100-SXM2-16GB en configuraciones de 4 o 5 unidades con NVLink; el autor no documenta pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: no se documenta compatibilidad con GPUs consumer; el tamaño del modelo (176.900 millones de parámetros, 70,64 GB en GPU) hace inviable su ejecución en una única RTX 4090 de 24 GB sin offload masivo.
- Opciones de despliegue: VoltaXceed (comandos `vx chat` y `vx serve`) y llama.cpp estándar por el uso de tipos GGUF convencionales.
- Throughput medido: 183,22 tok/s en Hybrid 1+4 con MTP, 165,92 tok/s en PP-5 con MTP, 143,82 tok/s en 64 GB con offload; prefill de 32K a 4.140,4 tok/s en PP-5.
- Latencia: no se publican cifras de latencia por petición; solo throughput agregado en las condiciones de prueba indicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | VRAM objetivo | Throughput documentado |
|---|---|---|---|---|---|
| VX-P6-Uncensored-T4-IQ4XS-IQ4NL (este) | 176,9 B (MoE) | no disponible | qwen-community-1.0 | 80 GB+ | 183,22 tok/s (Hybrid 1+4, MTP) |
| VX-P6-Uncensored-NL4 | no disponible | no disponible | qwen-community-1.0 | 80 GB+ | 173,58 tok/s (PP-5) |
| VX-P6-Uncensored-NL3-CNY256 | no disponible | no disponible | qwen-community-1.0 | 64 GB | 297,48 / 315,47 tok/s |
| VX-P6-Uncensored-NL3-XXS | no disponible | no disponible | qwen-community-1.0 | 48 GB | 187,24 tok/s (3×) / 272,70 tok/s (4×) |

Las alternativas comparadas pertenecen a la misma familia VoltaXceed del mismo autor, por lo que comparten modelo base y licencia; la diferencia principal es el nivel de cuantización y el objetivo de VRAM. No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La licencia Qwen Community License 1.0 impone condiciones específicas para uso comercial; es necesario revisar el archivo LICENSE antes de desplegar en producción.
- La variante "Uncensored" reduce los rechazos del modelo base, lo que aumenta el riesgo de generar contenido sensible, sesgado o legalmente problemático; requiere filtros y políticas de uso adicionales.
- Riesgo de alucinación no cuantificado: no se han publicado evaluaciones de fidelidad factual ni benchmarks de calidad en la información disponible.
- Solo se declaran tres idiomas (inglés, coreano y chino); el rendimiento en castellano no está documentado y probablemente sea inferior.
- La longitud de contexto no está declarada en la model card; las referencias a 32K corresponden a pruebas de prefill, no a un límite oficial.
- El modelo requiere hardware especializado (V100 con NVLink) o configuraciones multi-GPU poco habituales; no se documenta su funcionamiento en GPUs consumer ni en A100/H100.
- El rendimiento reportado depende del motor VoltaXceed y de sus kernels específicos para Volta; en llama.cpp el autor indica una diferencia de hasta 26,9 veces en velocidad frente a VoltaXceed, por lo que el throughput real puede ser muy inferior.
- El drafter mtp.vxd está vinculado a una huella concreta (5a393b88a1ee86be); usar otro drafter o modificar los pesos puede invalidar la aceleración sin pérdida.
- No se documentan capacidades de tool calling, agentes, visión ni audio, por lo que no debe asumirse su disponibilidad.
- El repositorio tiene 357 descargas y 0 likes, con fecha de creación en noviembre de 2026; se trata de una publicación reciente y con poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante sin censura: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF intermedio: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Motor de inferencia VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Variante 48 GB (XXS): https://huggingface.co/karwin7664/VX-P6-NL3-XXS
- Variante 48 GB sin censura (XXS): https://huggingface.co/karwin7664/VX-P6-Uncensored-NL3-XXS
- Variante 64 GB (CNY256): https://huggingface.co/karwin7664/VX-P6-NL3-CNY256
- Variante 64 GB sin censura (CNY256): https://huggingface.co/karwin7664/VX-P6-Uncensored-NL3-CNY256
- Variante 80 GB NL4: https://huggingface.co/karwin7664/VX-P6-Uncensored-NL4
- Variante Q5: https://huggingface.co/karwin7664/VX-P6-Uncensored-T5-Q5K-Q51
- Variante Q6: https://huggingface.co/karwin7664/VX-P6-Uncensored-T6-Q6K-Q80
- Variante Q8_0: https://huggingface.co/karwin7664/VX-P6-Uncensored-Q8_0
- Drafter coreano DFlash2: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
