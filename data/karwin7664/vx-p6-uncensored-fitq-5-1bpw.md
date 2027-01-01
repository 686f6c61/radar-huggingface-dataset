# karwin7664/VX-P6-Uncensored-FITQ-5.1bpw

## Resumen

VX-P6-Uncensored-FITQ-5.1bpw es una cuantizacion GGUF de tipo FITQ-128 (Hadamard-trellis, sin calibracion ni imatrix) del modelo Qwen3.8-Flash-Next en su variante sin censura (orcarouter/Qwen3.8-Flash-Next-Uncensored). Lo publica el usuario karwin7664 dentro del ecosistema VoltaXceed/CUDAXceed, una familia de motores de inferencia orientados a arquitecturas NVIDIA antiguas (Volta, Turing, Ampere, Ada, Hopper y Blackwell). El modelo pesa 176.943.899.520 parametros segun los metadatos del Hub y el repositorio ocupa 113,4 GB, con un formato Mixture of Experts (etiqueta `moe`).

La relevancia de esta publicacion es doble. Por un lado, ofrece una version sin censura de un modelo base de Qwen destinada a generacion de texto conversacional en ingles, coreano y chino. Por otro, emplea un esquema de cuantizacion propietario (FITQ_T5, alrededor de 5,26 bits por peso) que empaqueta los tensores del MoE en shards de 82,73 GB pensados para GPU, mas unos 28,80 GB de embeddings PLE en RAM. El objetivo declarado es ejecutar el modelo en torno a 96 GB de VRAM (por ejemplo, 6x V100-16GB o 3x/4x V100-32GB).

Conviene tener presente que los tipos de tensor FITQ-128 (58..63) solo los decodifica nativamente VoltaXceed; el llama.cpp estandar no los soporta. Actualmente el modelo registra 2.733 descargas y 0 likes, con fecha de creacion el 6 de diciembre de 2026 y ultima actualizacion el 30 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (etiqueta `moe`, familia `qwen4exp`); detalles de capas y numero de expertos no disponibles |
| Parametros totales | 176.943.899.520 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FITQ_T5 (FITQ-128 Hadamard-trellis, gate/up/down) a ~5,26 bpw; proyecciones densas en Q8_0 sin perdida; router en BF16 (SQNR 27,95 dB); PLE en IQ4_NL (28,80 GB en RAM) |
| Idiomas soportados | Ingles (en), coreano (ko), chino (zh) |
| Licencia | `qwen-community-1.0` (categoria `other`) |
| Formato de pesos | GGUF (shards GPU de 82,73 GB + PLE IQ4_NL de 28,80 GB); drafter universal `mtp.vxd` de 1,89 GB incluido |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del modelo sin censura `orcarouter/Qwen3.8-Flash-Next-Uncensored`, derivado a su vez de `Qwen/Qwen3.8-Flash-Next`. La arquitectura base es un transformer Mixture of Experts dentro de la familia `qwen4exp`, con soporte de Multi-Token Prediction (MTP) y decodificacion especulativa. La cuantizacion se ha realizado con la herramienta FITQ 1.0 / FITQ-128 (repositorio `fitq-Volta`): un esquema de cuantizacion trellis combinada con transformada de Hadamard y sin calibracion (zero-imatrix). Segun la model card, se aplica FITQ_T5 en los tensores gate, up y down de los expertos, se conservan las proyecciones densas en Q8_0 sin perdida y el router permanece en BF16, con una relacion senal-cuantizacion (SQNR) de 27,95 dB.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si se aplicaron etapas de RLHF o DPO en el modelo base. La model card describe un drafter universal `mtp.vxd` incluido en el repositorio y compatibilidad con drafters auxiliares de tipo "4+1" (`karwin7664/vx-p6-ko-dmtp` y `karwin7664/vx-p6-ko-dflash2-gen3`) mediante el soporte de embeddings/head en Q8_0 de VoltaXceed. La decodificacion especulativa se habilitaria a traves de estos componentes y del soporte MTP del motor.

## Capacidades

- Generacion de texto conversacional en ingles, coreano y chino.
- Decodificacion especulativa mediante el drafter `mtp.vxd` incluido y el soporte MTP del motor VoltaXceed.
- Posible razonamiento de multiples pasos y modo de pensamiento (etiquetas think) heredado del modelo base Qwen; no confirmado en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multimodales (vision, audio): no disponibles; la tarea declarada es solo text-generation.
- Ajuste sin censura (uncensored): el modelo base se ha modificado para reducir rechazos y filtros de contenido, segun la propia denominacion del autor.

## Casos de uso

- Asistentes conversacionales sin filtros editoriales: el modelo puede mantener dialogos abiertos sobre temas que modelos alineados rechazarian. La naturaleza MoE de ~177B parametros permite calidad de respuesta elevada si se despliega en el hardware previsto.
- Generacion de texto en coreano y chino: el modelo declara soporte para `en`, `ko` y `zh`, lo que lo hace util para produccion de contenido multilingue en esos idiomas sin depender de modelos especificos por lengua.
- Investigacion sobre cuantizacion: el repositorio sirve como banco de pruebas para evaluar FITQ-128 frente a formatos GGUF tradicionales (Q4, Q5, IQ4_XS) en modelos MoE de gran tamano.
- Evaluacion de decodificacion especulativa: el drafter `mtp.vxd` incluido permite medir el impacto de MTP y decodificacion especulativa sobre throughput en GPUs Volta y posteriores.
- Despliegue en infraestructura de GPU antigua: orientado a clusters con V100-16GB o V100-32GB, donde el formato FITQ_T5 permite cargar un modelo de este tamano repartido en varias GPU.
- Experimentos de fine-tuning o prompting sobre modelos sin censura: util para estudiar comportamiento, sesgos y seguridad en contexto de investigacion academica.
- Generacion masiva de contenido creativo o narrativa en ingles: la ausencia de filtros permite mayor libertad creativa, siempre con revision humana por el riesgo de contenido inapropiado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica metrica tecnica reportada es el SQNR del router BF16, 27,95 dB, que no constituye un benchmark de tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor indica como objetivo 96 GB de VRAM (6x V100-16GB, 3x/4x V100-32GB o 5x V100-16GB con offload parcial a RAM). Los shards GPU ocupan 82,73 GB y el PLE de 28,80 GB se carga en RAM.
- GPU recomendadas: NVIDIA Volta (V100-16GB, V100-32GB, Titan V) como hardware principal; tambien se declaran compatibles Ampere (A100, RTX 30), Turing (T4, 2080 Ti, Quadro RTX), Ada (RTX 40, L40S), Hopper (H100, H200, GH200) y Blackwell (B200, RTX PRO 6000, RTX 50) a traves de los forks correspondientes de CUDAXceed.
- Compatibilidad con GPU de consumo: no cabe en una GPU consumer individual (el modelo pesa 82,73 GB en GPU); se necesita un cluster multigpu o GPUs de servidor.
- Opciones de despliegue: CUDAXceed (hub unificado) o forks especificos (VoltaXceed, AmpereXceed, TuringXceed, HopperXceed, AdaXceed, BlackwellXceed). No es compatible con llama.cpp estandar ni con Ollama/TGI sin adaptacion de los tipos FITQ-128; el autor ofrece una version llama.cpp-compatible en `karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL`.
- Latencia y throughput estimados: no disponibles. La model card menciona "native Tensor-Core speed" de forma generica sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| karwin7664/VX-P6-Uncensored-FITQ-5.1bpw | 176.943.899.520 | No disponible | GGUF con FITQ-128 (VoltaXceed) | qwen-community-1.0 | Repo Hugging Face, 2.733 descargas |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | No disponible | No disponible | Pesos base (no especificado) | No disponible (presumiblemente qwen-community-1.0) | Repo Hugging Face |
| mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF | No disponible | No disponible | GGUF estandar (llama.cpp) | No disponible | Repo Hugging Face |
| Qwen/Qwen3.8-Flash-Next | No disponible | No disponible | Pesos base Qwen | qwen-community-1.0 | Repo Hugging Face oficial |

El resto de comparativas con modelos MoE de tamano equivalente (por ejemplo, otros modelos de ~150-200B parametros) queda no disponible, ya que no se han proporcionado datos de benchmarks ni de contexto que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado en la model card. La variante "uncensored" puede amplificar sesgos al eliminar filtros de alineacion.
- Riesgo de alucinacion: presente, como en cualquier modelo generativo. La ausencia de guardarrailes incrementa el riesgo de contenido factualmente incorrecto o inapropiado sin aviso.
- Limitaciones de contexto e idioma: no se dispone de la longitud de contexto; solo se declaran ingles, coreano y chino. El rendimiento en castellano no esta evaluado ni probablemente soportado oficialmente.
- Restricciones de licencia: `qwen-community-1.0`. Es obligatorio consultar el enlace a la licencia antes de cualquier uso comercial; la model card no aclara los terminos concretos.
- Compatibilidad con codigo: los tipos de tensor FITQ-128 (58..63) no son compatibles con llama.cpp estandar. Si se necesita ese runtime, hay que usar la variante `VX-P6-Uncensored-T4-IQ4XS-IQ4NL` del mismo autor.
- Hardware: no ejecutable en una GPU de consumo individual. Requiere al menos ~96 GB de VRAM en configuracion multigpu o soluciones con offload a RAM.
- Madurez: el repositorio tiene 0 likes y 2.733 descargas, con licencia y autor no verificables por fuentes independientes. Tratar como modelo experimental.
- Contenido generado: la etiqueta `uncensored` implica que puede generar contenido sensible; los despliegues en produccion deben incorporar filtros o guardarrailes externos.
- Idiomas adicionales: no se garantiza el soporte de castellano.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-5.1bpw
- Modelo base sin censura: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- Cuantizacion alternativa en GGUF estandar: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Motor CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Configuracion y simulador de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuantizador FITQ: https://github.com/wjsghk7664/fitq-Volta
- Drafter auxiliar 1: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- Drafter auxiliar 2: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
- Variante compatible con llama.cpp: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Plantilla de despliegue en Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FVX-P6-Uncensored-FITQ-5.1bpw
- RunPod: https://runpod.io?ref=f5b5tjov
- Repositorio de plantillas cloud: https://github.com/wjsghk7664/cudaxceed-cloud
- X del autor: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
