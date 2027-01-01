# karwin7664/VX-P6-Uncensored-FITQ-3.4bpw

## Resumen

VX-P6-Uncensored-FITQ-3.4bpw es una cuantización GGUF en formato FITQ-128 (Hadamard-trellis, sin calibración ni imatrix) del modelo Qwen3.8-Flash-Next en su variante sin censura (orcarouter/Qwen3.8-Flash-Next-Uncensored), publicada por el usuario karwin7664. La arquitectura subyacente es un transformer MoE (etiquetado como `qwen4exp`, con soporte de speculative decoding y multi-token prediction, MTP). El autor no indica el desglose de parámetros activos; los metadatos del Hub registran 176.943.899.520 parámetros totales.

El paquete incluye dos componentes: 55,04 GB de shards cuantizados a 3,50 bpw destinados a GPU (receta FITQ_T3 para gate/up, FITQ_T3P5 para down, proyecciones densas en Q8_0 sin pérdida y router en BF16) y 28,80 GB de embeddings PLE en IQ4_NL residentes en RAM. El repo total ocupa 85,7 GB. Además, incorpora un drafter universal `mtp.vxd` de 1,89 GB para decodificación especulativa, lo que lo convierte en un objetivo interesante para despliegues en GPUs Volta (4× V100-16 GB o 2× V100-32 GB) que, con 64 GB de VRAM agregada, pueden sostener hasta 128K de contexto con KV en f16.

Su relevancia radica en su peculiaridad técnica: usa tipos de tensor FITQ-128 nativos de GGUF (IDs 58..63) que solo el motor VoltaXceed decodifica, por lo que no es un GGUF utilizable en llama.cpp estándar. Está pensado para un nicho muy concreto (cómputo Volta y MoE de 177B parámetros en cuantización agresiva) y no está destinado a usos generales de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4exp`), con soporte de speculative decoding y MTP |
| Parametros totales | 176.943.899.520 |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 128K con KV en f16 sobre 4× V100-16 GB (según model card); longitud declarada en el modelo base: no disponible |
| Tipos de cuantizacion | FITQ_T3 (`gate`/`up`), FITQ_T3P5 (`down`), Q8_0 (proyecciones densas), BF16 (router), IQ4_NL (PLE), `mtp.vxd` como drafter |
| Idiomas soportados | en, ko, zh |
| Licencia | `other` (nombre: qwen-community-1.0; enlace LICENSE en el repo) |
| Formato de pesos | GGUF con tipos de tensor FITQ nativos (IDs 58..63) |

## Arquitectura y entrenamiento

La model card describe un MoE cuantizado a 3,50 bpw efectivos con una receta sin calibración (zero-imatrix) basada en transformada de Hadamard y retícula trellis (FITQ-128). Las proyecciones densas se conservan en Q8_0 sin pérdida y el router en BF16, con valores declarados de SQNR de 15,87 dB y 19,18 dB para las capas cuantizadas. El PLE (embeddings de entrada) se mantiene en IQ4_NL y se sirve desde RAM. Se incluye un drafter MTP (`mtp.vxd`) para decodificación especulativa, además de compatibilidad con drafters auxiliares `4+1`.

La model card no proporciona datos sobre el entrenamiento original del modelo base Qwen3.8-Flash-Next-Uncensored (tokens, composición del dataset, RLHF/DPO o procedimiento de "uncensoring"). Todo ello debe consultarse en la model card del modelo base y del derivado sin censura. Lo que sí es específico de esta ficha es el procedimiento de cuantización FITQ descrito por el autor y el motor VoltaXceed, que declara soporte nativo para los tipos de tensor FITQ y decodificación compatible por arquitectura (Volta primario; Ampere, Turing, Hopper, Ada y Blackwell en diferentes niveles).

## Capacidades

- Generación de texto conversacional en inglés, coreano y chino según la declaración de idiomas del repo.
- Soporte de decodificación especulativa vía `mtp.vxd` y compatibilidad con drafters auxiliares (`karwin7664/vx-p6-ko-dmtp` y `karwin7664/vx-p6-ko-dflash2-gen3`).
- Alineamiento "sin censura" (variante uncensored del modelo base), lo que implica menor rechazo de contenido sensible; no se especifican mecanismos concretos.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Capacidades de razonamiento, código o tool calling: no documentadas explícitamente en la información disponible; deben verificarse contra la model card del modelo base.

## Casos de uso

- Despliegue en clústeres Volta existentes: el modelo está diseñado para GPUs V100 (sm_70), por lo que permite aprovechar hardware con 64 GB de VRAM agregada (4× V100-16 GB o 2× V100-32 GB) que no soportan cuantizaciones modernas en llama.cpp. Se usaría con el motor VoltaXceed y el drafter `mtp.vxd` incluido.
- Investigación sobre cuantización extrema: el objetivo es evaluar la receta FITQ-128 sin calibración en un MoE de casi 177B parámetros, midiendo SQNR y comportamiento tras cuantización a 3,50 bpw.
- Experimentos de decodificación especulativa multi-drafter: el repo admite drafters auxiliares `4+1`, útil para medir aceleraciones reales con distintos presupuestos de memoria.
- Evaluación de calidad en modelos alineados vs. sin censura: al derivar de Qwen3.8-Flash-Next-Uncensored, el modelo permite comparar comportamientos de rechazo y utilidad conversacional frente al modelo base alineado.
- Contexto largo en inglés, coreano y chino: hasta 128K tokens con KV en f16 sobre el clúster de referencia, adecuado para tareas de resumen o QA sobre documentos extensos en esos idiomas.
- Pruebas de portabilidad entre arquitecturas NVIDIA: mediante los forks de VoltaXceed (AmpereXceed, TuringXceed, HopperXceed, AdaXceed, BlackwellXceed), se puede validar el mismo checkpoint en generaciones distintas y medir degradaciones de throughput.
- Integración en pipelines experimentales de agentes o chat conversacional (pipeline `text-generation`, tag `conversational`): solo como prototipo, dado que la compatibilidad con endpoints está indicada en los tags del Hub.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara únicamente métricas de distorsión de cuantización (SQNR de 15,87 / 19,18 dB) y no ofrece puntuaciones de MMLU, HumanEval, GSM8K ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada: 55,04 GB para los shards cuantizados en GPU, más 28,80 GB residentes en RAM para los embeddings PLE en IQ4_NL; el clúster de referencia es de 64 GB de VRAM agregada.
- GPUs objetivo declaradas por el autor: 4× V100-16 GB, configuraciones 16+16+32 GB y 2× V100-32 GB. Con 4× 16 GB se soporta KV en f16 hasta 128K.
- Cómputo: el modelo está pensado para Volta (sm_70) con VoltaXceed; también se declara soporte en Ampere (A100, RTX 30), Turing (T4, 2080 Ti, Quadro RTX), Hopper (H100, H200) y Ada/Blackwell según los forks correspondientes.
- Compatibilidad con GPU de consumo: RTX 30 y 40 se soportan a través de los forks AmpereXceed y AdaXceed, pero requieren el motor VoltaXceed/CUDAXceed, no llama.cpp estándar.
- Opciones de despliegue: CUDAXceed (hub unificado) y forks por arquitectura (VoltaXceed, AmpereXceed, TuringXceed, HopperXceed, AdaXceed, BlackwellXceed). No es compatible con llama.cpp upstream por los tipos FITQ-128. Tampoco se documentan soportes para vLLM, TGI u Ollama en la información proporcionada.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Solo se menciona la decodificación especulativa mediante `mtp.vxd` y drafters auxiliares, sin cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Observaciones |
|---|---|---|---|---|---|
| VX-P6-Uncensored-FITQ-3.4bpw | 176.943.899.520 | hasta 128K f16 KV en 4× V100-16 GB | GGUF FITQ-128 nativo | qwen-community-1.0 | Requiere CUDAXceed/VoltaXceed |
| karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL (citado en la model card) | no disponible | no disponible | GGUF clásico (IQ4_XS/IQ4_NL) | no disponible | Pensado para llama.cpp estándar |
| mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF | no disponible | no disponible | GGUF clásico | no disponible | Modelo base del que deriva esta cuantización |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | safetensors original (según el campo base_model) | qwen-community-1.0 | Modelo alineado original |

Otras alternativas comparables (por tamaño y licencia) no se han podido identificar con los datos disponibles.

## Limitaciones y advertencias

- La cuantización a 3,50 bpw sobre un MoE de ~177B parámetros implica pérdidas de calidad no cuantificadas en benchmarks públicos; el autor solo reporta SQNR por capa.
- La variante "uncensored" puede producir contenido sensible, ofensivo o inapropiado; no se especifican salvaguardas.
- Es un GGUF no estándar: llama.cpp upstream no puede cargarlo, lo que limita la portabilidad del despliegue.
- El drafter `mtp.vxd` es específico de VoltaXceed; sin él, se pierde la aceleración por decodificación especulativa.
- La licencia `qwen-community-1.0` es del tipo `other`: revisar el archivo LICENSE para restricciones comerciales; no se detallan en la información disponible.
- Los idiomas oficialmente declarados son en, ko y zh; el castellano no está soportado.
- El modelo base "Uncensored" deriva de Qwen3.8-Flash-Next; tanto los sesgos heredados como el procedimiento de eliminación de censura deben tratarse como no auditados en esta ficha.
- La cifra de VRAM por GPU no se desglosa; los 55 GB de shards pueden no caber en una sola GPU de 80 GB según overhead del motor, cuantizado en varios devices y RAM del host.
- La model card contiene banners promocionales y enlaces de afiliado (Vast.ai, RunPod); no deben interpretarse como parte de la especificación técnica.
- La fecha de creación del repo (2026-12-06) y el volumen de descargas (2391) sugieren un uso experimental; no hay evidencia de pruebas de producción a gran escala.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-3.4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Derivado sin censura: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF intermedio: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Tier compatible con llama.cpp: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Drafters auxiliares: https://huggingface.co/karwin7664/vx-p6-ko-dmtp y https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
- Motor de inferencia principal: https://github.com/wjsghk7664/CUDAXceed
- Forks por arquitectura: https://github.com/wjsghk7664/VoltaXceed, https://github.com/wjsghk7664/AmpereXceed, https://github.com/wjsghk7664/TuringXceed, https://github.com/wjsghk7664/HopperXceed, https://github.com/wjsghk7664/AdaXceed, https://github.com/wjsghk7664/BlackwellXceed
- Cuantizador FITQ: https://github.com/wjsghk7664/fitq-Volta
- Foro de discusión y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Simulador de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Repositorio de plantillas cloud: https://github.com/wjsghk7664/cudaxceed-cloud
