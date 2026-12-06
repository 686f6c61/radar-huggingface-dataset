# karwin7664/VX-P6-Uncensored-FITQ-3.4bpw

## Resumen

VX-P6-Uncensored-FITQ-3.4bpw es una cuantización GGUF nativa del modelo Qwen3.8-Flash-Next-Uncensored, un transformer de mezcla de expertos (MoE) con 176.943.899.520 parámetros totales. La desarrolla el usuario karwin7664 mediante su motor de inferencia propio, VoltaXceed, y emplea un esquema de cuantización propietario denominado FITQ-128 (Hadamard-trellis) que no requiere calibración con imatrix. El resultado es un artefacto de 55,04 GB de núcleo GPU a 3,50 bits por peso, más 28,80 GB de embeddings PLE en RAM, pensado para desplegarse en configuraciones de 64 GB de VRAM.

El modelo resuelve un problema de eficiencia de despliegue: permite ejecutar un MoE de gran tamaño en cuatro GPU V100 de 16 GB manteniendo una ventana de contexto de 128K con KV en f16, algo que las cuantizaciones estándar de llama.cpp no logran a ese nivel de compresión. La receta combina FITQ_T3 en las proyecciones gate/up, FITQ_T3P5 en down, proyecciones densas en Q8_0 sin pérdida y router en BF16, con un SQNR declarado de 15,87 y 19,18 dB.

Es relevante ahora porque incluye un drafter de decodificación especulativa (mtp.vxd, 1,89 GB) que eleva el throughput de decodificación de 103,5 a 156,97 tok/s en modo estricto, y porque el autor publica una escala completa de siete niveles de cuantización con métricas KL verificadas frente a una referencia Q8_0. La licencia es Apache-2.0 y los idiomas declarados son inglés, coreano y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen, variante qwen4exp) |
| Parametros totales | 176.943.899.520 |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (128K, KV en f16 verificado en 4x V100-16GB) |
| Tipos de cuantizacion | FITQ_T3, FITQ_T3P5, Q8_0 (proyecciones densas), BF16 (router), IQ4_NL (PLE en RAM), tipos GGUF FITQ_T2..FITQ_T5 (58..63) |
| Idiomas soportados | en, ko, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (shards de 55,04 GB a 3,50 bpw + 28,80 GB PLE IQ4_NL) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de la familia Qwen (etiquetado qwen4exp en la model card), con 176.943.899.520 parámetros totales según los safetensors del repositorio. No se especifica en la información disponible el número de parámetros activos por token ni la composición del dataset de entrenamiento original. El proceso de ajuste del modelo base (Qwen3.8-Flash-Next) hacia la variante Uncensored corresponde a orcarouter y no se detalla en la ficha.

La innovación técnica reside en la cuantización: FITQ-128 es un esquema Hadamard-trellis sin calibración (zero-imatrix) que codifica los pesos MoE en tipos de tensor GGUF nativos (FITQ_T2 a FITQ_T5, IDs 58 a 63) decodificados por VoltaXceed. La receta aplica FITQ_T3 a gate/up, FITQ_T3P5 a down, mantiene las proyecciones densas en Q8_0 sin pérdida y el router en BF16. El paquete incluye además un drafter universal mtp.vxd para decodificación especulativa y es compatible con drafters auxiliares de tipo 4+1. La decodificación especulativa se ofrece en modo estricto (--no-relax) y relajado (--relax 0.30).

## Capacidades

- Generación de texto conversacional multi-turno con ventana de hasta 131.072 tokens.
- Razonamiento y generación de código, con rendimiento declarado superior en dominios struct_en (215,4 tok/s) y code_en (196,6 tok/s) bajo decodificación especulativa relajada.
- Decodificación especulativa nativa mediante el drafter mtp.vxd incluido, con soporte para drafters auxiliares 4+1.
- Capacidades multilingües limitadas a inglés, coreano y chino según los metadatos.
- Variante Uncensored: el modelo base ha sido ajustado para reducir rechazos, según la denominación del repositorio de origen.
- Compatibilidad con endpoints HTTP estilo OpenAI y Ollama a través del servidor de VoltaXceed.
- No se documenta soporte explícito de tool calling, function calling, visión ni audio en la información disponible.

## Casos de uso

- Despliegue de inferencia en clústeres legacy de GPU V100: el modelo está optimizado para 4x V100-16GB con NVLink, lo que permite reutilizar hardware Volta de 16 GB para servir un MoE de 177B parámetros con contexto de 128K, un escenario inviable con cuantizaciones estándar.
- Servicio de chat conversacional de contexto largo: con 131.072 tokens de ventana y KV en f16, encaja en aplicaciones de análisis de documentos extensos, resúmenes de expedientes o conversaciones con historial prolongado.
- Generación de código asistida en producción: el throughput declarado de 196,6 tok/s en dominio code_en y la compatibilidad con servidor HTTP estilo OpenAI permiten integrarlo como backend en asistentes de IDE o pipelines de revisión automática.
- Investigación sobre cuantización extrema: la escala de siete niveles FITQ con métricas KL frente a Q8_0 lo convierte en un banco de pruebas para estudiar el impacto de la compresión en la calidad de un MoE grande.
- Evaluación de decodificación especulativa: el drafter mtp.vxd incluido y los modos strict/relax permiten medir la ganancia de throughput (de 103,5 a 156,97-180,11 tok/s) en distintos dominios.
- Fine-tuning o destilación con restricciones de memoria: al ocupar 55,04 GB de núcleo GPU más 28,80 GB en RAM, deja margen en configuraciones de 64-80 GB para tareas auxiliares de evaluación o adaptación ligera.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache-2.0 facilita el uso comercial sin las restricciones de otros modelos abiertos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL_mean vs Q8_0 (307 posiciones) | 0,01124 |
| KL_med vs Q8_0 | 0,00029 |
| Argmax agreement | 303/307 (98,7%) |
| Decode sin MTP (512t, 4 dominios) | 103,5 tok/s |
| Decode MTP estricto (--no-relax) | 156,97 tok/s |
| Decode MTP relajado (--relax 0.30) | 168,99 tok/s |
| Decode con drafter auxiliar 4+1 estricto | 156,51 tok/s |
| Decode con drafter auxiliar 4+1 relajado | 180,11 tok/s |
| Prefill S4 tensor-core 4K (hilo) | 2.440 tok/s |
| Prefill S4 tensor-core 32K (hilo) | 2.180 tok/s |
| Prefill S4 tensor-core 4K (pf_hi) | 3.342 tok/s |
| Prefill S4 tensor-core 32K (pf_hi) | 3.557 tok/s |

Los benchmarks se ejecutaron en 4x V100-16GB NVLink con GPU 2 a 877 MHz y GPUs 1/3/4/5 a 1.053 MHz, sin misses de expertos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 64 GB para el núcleo GPU (55,04 GB de shards) más 28,80 GB de PLE IQ4_NL residente en RAM.
- Configuraciones objetivo: 4x V100-16GB, 16+16+32 GB, o 2x V100-32GB.
- Cabe en consumer GPU: no, requiere al menos 48 GB de VRAM para la variante de 2,2 bpw y 64 GB para esta; no es viable en RTX 4090 (24 GB) ni en GPUs de consumo de 32 GB.
- Opciones de despliegue: exclusivamente VoltaXceed (rama feat/qfn-fitq-2p5-4p5, versión >= v0.1.8). No es compatible con llama.cpp estándar; para esa ruta existe la variante VX-P6-Uncensored-T4-IQ4XS-IQ4NL.
- Servidor HTTP: VoltaXceed expone endpoints compatibles con OpenAI y Ollama (vx serve).
- Latencia y throughput: 103,5 tok/s sin MTP, 156,97 tok/s con MTP estricto y hasta 180,11 tok/s con drafter auxiliar relajado; prefill de 2.440-3.557 tok/s según modo.
- Requisito de disco: repositorio de 85,7 GB; verificación SHA256SUM disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | KL_mean vs Q8_0 | VRAM | Licencia |
|---|---|---:|---|---:|---:|---|
| VX-P6-Uncensored-FITQ-3.4bpw | 176,9B | 128K | FITQ-128 3,50 bpw | 0,01124 | 64 GB | Apache-2.0 |
| VX-P6-Uncensored-FITQ-2.2bpw | 176,9B | 128K | FITQ-128 2,38 bpw | 0,03682 | 48 GB | Apache-2.0 |
| VX-P6-Uncensored-FITQ-5.1bpw | 176,9B | 128K | FITQ-128 5,26 bpw | 0,00623 | 96 GB | Apache-2.0 |
| NL3-CNY256 (300K imatrix) | 176,9B | 128K | 3,53 bpw | 0,02789 | 64 GB | Apache-2.0 |
| T4-IQ4XS (GGUF estándar) | 176,9B | 128K | IQ4_XS 4,36 bpw | 0,00743 | 80 GB | Apache-2.0 |

La comparativa se limita a las variantes de la misma familia publicadas por el autor, ya que no se dispone de datos de modelos externos equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Dependencia total de VoltaXceed: los tipos de tensor FITQ (58-63) no son decodificables por llama.cpp estándar, lo que limita la portabilidad y ata el despliegue a un motor mantenido por un único autor.
- Idiomas limitados a inglés, coreano y chino; no se garantiza calidad en castellano ni en otras lenguas.
- Riesgo de alucinación inherente a los modelos generativos, agravado por la variante Uncensored, que reduce los mecanismos de rechazo y puede producir contenido inapropiado o sesgado sin filtros.
- La naturaleza Uncensored implica ausencia de salvaguardas alineadas; no se recomienda su uso directo en aplicaciones de cara al público sin capas adicionales de moderación.
- No se documentan parámetros activos ni datos de entrenamiento, lo que dificulta estimar coste por token y comportamiento en dominios específicos.
- Las métricas de calidad se basan en KL frente a Q8_0 sobre 307 posiciones, una muestra reducida que no sustituye una evaluación estándar de capacidades.
- El rendimiento reportado se ha medido en hardware V100 concreto; en otras GPUs o configuraciones los tok/s pueden diferir sustancialmente.
- El modelo base Qwen3.8-Flash-Next y sus derivados no disponen de documentación pública verificable en la información proporcionada, lo que impide confirmar la procedencia exacta de los pesos originales.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base podría arrastrar condiciones adicionales no reflejadas en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-3.4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante Uncensored: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF del modelo base: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Motor de inferencia VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Variante compatible con llama.cpp: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Drafter auxiliar dmtp: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- Drafter auxiliar dflash2-gen3: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
- Escala FITQ completa: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-2.2bpw , https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-2.8bpw , https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-3.7bpw , https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-4.2bpw , https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-4.5bpw , https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-5.1bpw
