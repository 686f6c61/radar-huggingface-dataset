# karwin7664/gemma-4-26B-A4B-it-uncensored-FITQ-3.25bpw

## Resumen

`karwin7664/gemma-4-26B-A4B-it-uncensored-FITQ-3.25bpw` es un checkpoint cuantizado con FITQ 1.0 (Fewest-Instruction Trellis Quantization) derivado del modelo `TrevorJS/gemma-4-26B-A4B-it-uncensored`, un modelo Gemma 4 de 26.54B de parametros totales y arquitectura MoE con aproximadamente 4B de parametros activos (denominacion A4B). El autor de la conversión es `karwin7664`, que lo publica empaquetado en el formato `.fitq` con un presupuesto de 12 GiB de VRAM y una tasa efectiva de 3.25 bits por peso.

El objetivo del checkpoint es permitir inferencia de un modelo de 26B en tarjetas consumer de 12 GB, algo imposible con cuantizaciones habituales de 4 bits, a costa de activar un modo de offload híbrido GPU+CPU/RAM. El propio autor reconoce que ni siquiera aplicando 2 bits de cuantización cabría el modelo completo en 12 GiB con el contexto objetivo de 64k, por lo que la conversión está optimizada para ejecución mixta, no para residir íntegramente en GPU.

El check solo tiene 121 descargas y 0 likes, se creó el 12 de diciembre de 2026 y se actualizó el 26 de diciembre de 2026. Depende de un ecosistema propietario de motores de inferencia (CUDAXceed y sus forks) y no publica datos de idiomas soportados ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (inferida de la denominacion A4B); detalles no disponibles |
| Parametros totales | 26,54B |
| Parametros activos | ~4B (segun la denominacion A4B; no disponible en detalle) |
| Longitud de contexto | 64k (objetivo de conversión) |
| Tipos de cuantizacion | FITQ 1.0 (`.fitq`), 3.25 bpw; KV en q8 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (heredada del modelo base) |
| Formato de pesos | FITQ 1.0 (`.fitq`), formato propietario con representacion trellis |
| Relación con el modelo base | Cuantizacion de `TrevorJS/gemma-4-26B-A4B-it-uncensored` |
| Tamano del repositorio | 12,1 GB |
| Presupuesto de VRAM objetivo | 12 GiB (con offload híbrido GPU+CPU/RAM) |
| Libreria | fitq |
| Pipeline | text-generation |
| Descargas / likes | 121 / 0 |
| Fecha de publicacion | 12 de diciembre de 2026 |
| Ultima actualizacion | 26 de diciembre de 2026 |
| Verificacion de integridad | `fitq verify PASS` (SHA-256 `a317939ba7deed2aabf19c13...`) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Gemma 4 en su variante 26B-A4B, un modelo denso/MoE (no disponible confirmacion del numero de expertos ni de las dimensiones internas). Por la nomenclatura se infiere una mezcla de expertos con 26.54B de parametros totales y alrededor de 4B activados por token, lo que reduce el coste computacional por paso respecto a un modelo denso del mismo tamano. El checkpoint **no** se ha entrenado: es una conversión pura de pesos del modelo `TrevorJS/gemma-4-26B-A4B-it-uncensored`, un ajuste de la familia Gemma 4 "uncensored".

La conversión se realizó en el "EPYC2 FITQ Model Factory" usando la herramienta publica `wjsghk7664/fitq-Volta` con 3× Tesla V100 (sm_70) y verificada con `fitq verify`. El bitrate efectivo es de 3.25 bpw y el presupuesto de VRAM de 12 GiB se combinó con un contexto objetivo de 64k y KV en q8 (1.48 GiB adicionales por tarjeta). El autor indica que incluso con 2 bits el modelo ocuparía al menos 13.26 GiB por tarjeta, por lo que el checkpoint está diseñado para offload automático CPU/RAM: los pesos cuantizados se dispondrían en un almacenamiento de más **12 GiB** y se mueven dinámicamente a GPU durante la generación. No hay información sobre tokens de entrenamiento, composición del dataset, RLHF, DPO ni innovaciones de atención.

## Capacidades

- Generación de texto conversacional en modo multi-turno (pipeline `text-generation`).
- Razonamiento de tipo instruct (el sufijo `-it` indica ajuste de instrucciones).
- Codigo y matemáticas: no disponible confirmacion en la model card; la capacidades habituales de la familia Gemma 4 no estan verificadas para este checkpoint.
- Tool calling / function calling: no documentado en la model card.
- Agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentado (el campo de idiomas de Hugging Face figura como no disponible).
- Vision o audio: no disponible (el pipeline declarado es solo texto; el modelo base no documenta vision en la model card).
- "Uncensored": el modelo base esta ablicitamente sin filtros de seguridad estándar de Google; se espera menor rechazo de peticiones sensibles, pero no esta detallada la naturaleza del ajuste.
- Modo pensamiento: no disponible.

## Casos de uso

- **Inferencia en estacion de trabajo con 12 GB de VRAM**: el checkpoint está pensado para GPUs consumer (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080 16 GB) con offload a RAM; útil si no se dispone de A100/H100 y se quiere ejecutar un MoE de 26B con contexto de 64k.
- **Chat multi-turno con historial largo**: el contexto objetivo de 64k permite mantener conversaciones extensas (analisis de documentos, sesiones de depuracion) en hardware con 12 GB de VRAM y entre 32-64 GB de RAM.
- **Generacion de codigo asistida**: si bien el checkpoint no documenta tool calling, la base "uncensored" puede usarse para autocompletar o revisar codigo sin las restricciones de contenido que aplica Gemma oficial; adecuado en entornos cerrados de desarrollo.
- **Analisis y resumen de documentos extensos**: el contexto de 64k cubre articulos, informes o bases de codigo medianas; util combinado con offload a RAM para dentro de un IDE o pipeline local.
- **Prototipado de agentes conversacionales sin API**: al distribuirse bajo Apache 2.0 y ser ejecutable localmente, sirve para experimentar con agentes sin enviar datos a servicios externos.
- **Investigacion sobre cuantizacion trellis**: el `.fitq` es un formato experimental de FITQ 1.0 hardware-neutral (CUDA `sm_70+`/`sm_80+`/Metal); util como caso de estudio de cuantizacion por debajo de 4 bits.
- **Validacion de portabilidad entre GPUs**: al ser un formato "hardware-neutral", permite mover el mismo checkpoint entre Volta, Ampere, Ada, Hopper y Blackwell sin reconvertir.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos, y no documenta tasas de calidad o perplexidad derivadas de la cuantizacion a 3.25 bpw.

## Requisitos de hardware

- **VRAM minima**: 12 GiB según el autor, con KV en q8 y contexto de 64k (1.48 GiB/card). Sin embargo, el autor advierte que con 12 GiB no caben los pesos y el KV simultaneamente en GPU; incluso a 2 bits haria falta minimo 13.26 GiB/card. Para cargar todo en GPU se necesitaria, como referencia, 12 GiB de pesos más ~1.5 GiB de KV por usuario, por lo que se requieren **16 GiB o más** para evitar offload.
- **Configuracion recomendada**: 1 GPU con 12 GiB + al menos 32-64 GB de RAM del sistema, ya que el checkpoint tiene 12.1 GB y el offload híbrido es obligatorio.
- **GPU recomendadas**: cualquier tarjeta CUDA `sm_70+` (Volta V100, Ampere A100/RTX 30, Ada L40S/RTX 40, Hopper H100, Blackwell B200/RTX 50) o Apple Metal. Los forks especificos son AmpereXceed, AdaXceed, TuringXceed, VoltaXceed y BlackwellXceed.
- **¿Cabe en GPU consumer?**: parcialmente. En RTX 3060 12 GB, RTX 4070 Ti 12 GB, RTX 4080 16 GB o RTX 4090 24 GB, la ejecucion real se hace con offload parcial.
- **Motores de despliegue soportados**: CUDAXceed (hub unificado) y sus forks por arquitectura, mayoritariamente bajo CUDA; soporte para Apple Metal mencionado como objetivo. **No** esta documentado vLLM, llama.cpp, Ollama ni TGI, al no ser formato GGUF.
- **Latencia y throughput**: no disponibles.
- **Compatibilidad de contexto**: 64k segun el plan `fitq plan --vram 12 GiB`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `karwin7664/gemma-4-26B-A4B-it-uncensored-FITQ-3.25bpw` | 26.54B totales / ~4B activos | 64k | FITQ 1.0, 3.25 bpw | Apache 2.0 | Repositorio HF; motores CUDAXceed |
| `TrevorJS/gemma-4-26B-A4B-it-uncensored` (base, sin cuantizar) | 26.54B totales / ~4B activos | no disponible | safetensors (probable, no confirmado) | Apache 2.0 | HF; requiere GPU grande (H100/A100) |
| Cuantizacion GGUF Q4_K_M de un 26B | 26.54B totales | depende del runtime | ~4 bpw GGUF | dependiente del modelo base | llama.cpp / Ollama (ecosistema maduro) |
| Cuantizacion GPTQ/AWQ 4-bit de un 26B | 26.54B totales | depende del runtime | ~4 bpw GPTQ/AWQ | dependiente del modelo base | vLLM, ExLlama, TGI |

Nota: no hay datos de rendimiento comparativo entre estas opciones; la comparativa se limita a parametros, licencia y disponibilidad. Alternativas de misma categoría con benchmarks publicados: no disponibles.

## Limitaciones y advertencias

- **Ecosistema propietario restringido**: el formato `.fitq` solo se ejecuta con CUDAXceed y sus forks; no hay soporte documentado en `llama.cpp`, `vLLM`, `Ollama` ni `TGI`, lo que limita portabilidad real pese al "hardware-neutral".
- **Calidad desconocida**: no se publican benchmarks, perplexidad ni evaluaciones de calidad; la cuantizacion a 3.25 bpw puede degradar sensiblemente la generación, especialmente en razonamiento y código.
- **Offload obligatorio**: no cabe en 12 GiB en GPU, por lo que el rendimiento dependerá de la RAM del sistema y del ancho de banda PCIe; latencia potencialmente muy superior a un modelo denso de menor tamano.
- **Modelo "uncensored"**: el ajuste del base `TrevorJS/gemma-4-26B-A4B-it-uncensored` implica riesgos de contenido inapropiado, sesgos o salidas no alineadas; si se usa en producción debe revisarse con filtros adicionales.
- **Riesgo de alucinacion**: no medido. La combinacion de modelo no alineado + cuantizacion agresiva eleva el riesgo.
- **Licencia Apache 2.0 heredada**: uso comercial permitido segun la licencia, **pero** se recomienda revisar los terminos del modelo base (`TrevorJS/...`) para confirmar que no arrastra restricciones adicionales.
- **Repositorio joven y poco validado**: 121 descargas, 0 likes y actualización reciente (26 de diciembre de 2026); no hay una comunidad que haya validado el comportamiento.
- **Documentación incompleta**: la model card no declara idiomas, numero de expertos del MoE, dataset de entrenamiento ni fichas técnicas propias; no se puede evaluar sesgo lingüístico.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/karwin7664/gemma-4-26B-A4B-it-uncensored-FITQ-3.25bpw
- Modelo base: https://huggingface.co/TrevorJS/gemma-4-26B-A4B-it-uncensored
- Hub unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Repositorios de forks por arquitectura: AmpereXceed, AdaXceed, TuringXceed, VoltaXceed, BlackwellXceed (todos bajo `https://github.com/wjsghk7664/`)
- Herramienta de cuantizacion FITQ-Volta: https://github.com/wjsghk7664/fitq-Volta
- Especificacion FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
- Repositorio original FITQ: https://github.com/Morrowmake/fitq
- Verificador de integridad: `SHA256SUMS.txt` dentro del repositorio del checkpoint
- Simulador de setup GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta en X: https://x.com/CudaXceed
