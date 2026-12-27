# karwin7664/VX-Gemma-4-12B-it-Uncensored-VTQ

## Resumen

VX-Gemma-4-12B-it-Uncensored-VTQ es una cuantización nativa en formato GGUF del modelo huihui-ai/Huihui-gemma-4-12B-it-abliterated, un Gemma 4 de 12B de parámetros afinado para instrucciones y con el alineamiento de seguridad eliminado mediante la técnica de abliteration. Lo publica el usuario karwin7664 dentro del ecosistema VoltaXceed-Dense (CUDAXceed), un stack de inferencia orientado a GPUs NVIDIA de arquitecturas Volta, Turing, Ampere, Ada y Blackwell.

El modelo pesa 11.907.350.320 parámetros (unos 11,9 mil millones) y se distribuye en dos cuantizaciones VTQ (VTQ_T4 de ~4,13 bits por peso y VTQ_T5 de ~5,13 bits por peso) junto con un drafter de decodificación especulativa DFlash de 5 capas y bloque 16. El paquete completo ocupa 14,2 GB en el repositorio de Hugging Face y está pensado para ejecutarse en GPUs de consumo y de centro de datos antiguas, incluida una V100 de 16 GB.

Su relevancia radica en dos factores: por un lado, permite ejecutar un modelo de 12B con decodificación especulativa a velocidades superiores a 400 tokens por segundo en hardware Volta; por otro lado, ofrece una variante sin filtros de contenido para casos de uso donde el alineamiento estándar del modelo base resulta restrictivo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (etiqueta `voltaxceed-dense`, derivado de Gemma 4) |
| Parametros totales | 11.907.350.320 (~11,9 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada; el autor menciona KV de 32K en la configuración recomendada para V100 16 GB |
| Tipos de cuantizacion | VTQ_T4 (~4,13 bpw, SQNR 22,31 dB) y VTQ_T5 (~5,13 bpw, SQNR 28,37 dB); cuantizador VTQ 1.0 libre de calibración, GGUF v3 con cuantización vectorial/lattice |
| Idiomas soportados | No disponible en metadatos del Hub; verificación del autor en inglés y coreano |
| Licencia | Gemma (licencia de uso de Google para modelos Gemma) |
| Formato de pesos | GGUF (VTQ) |

## Arquitectura y entrenamiento

El modelo es una cuantización directa del checkpoint huihui-ai/Huihui-gemma-4-12B-it-abliterated, que a su vez es una versión de Gemma 4 12B Instruct sometida a abliteration, una técnica que elimina una dirección específica del espacio de activaciones para suprimir el comportamiento de rechazo sin reentrenar el modelo completo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO adicionales en el modelo base.

La innovación principal del repositorio es el pipeline de cuantización VTQ (Vector/Lattice Quantization) libre de calibración, que genera los archivos GGUF en dos niveles de precisión. El paquete incluye además un drafter DFlash de 5 capas con bloque 16 (z-lab/gemma4-12B-it-DFlash) que permite decodificación especulativa con verificación sin pérdida, acelerando la generación en GPUs Volta y posteriores. El autor reporta verificación de integridad mediante `SHA256SUMS.txt` en hardware físico.

## Capacidades

- Generación de texto en modo conversacional con formato instruct (Gemma 4 IT).
- Razonamiento y generación de código, validados por el autor con suites de prompts propias (`sparkDash EN Code`, `sparkDash EN Structured`, `sparkDash EN Prose`, `sparkDash EN Free JSON`).
- Generación estructurada (JSON) y completado de código como búsqueda binaria.
- Decodificación especulativa con verificación sin pérdida mediante el drafter DFlash incluido.
- Alineamiento de seguridad suprimido (uncensored / abliterated), lo que reduce los rechazos en consultas que el modelo original bloquearía.
- Soporte multilingüe no documentado de forma exhaustiva; el autor reporta pruebas con inglés y coreano.
- Tool calling, function calling, uso de agentes y capacidades multimodales: no disponibles en la información proporcionada.

## Casos de uso

- **Generación de código en entornos con GPUs Volta**: en una V100 de 16 GB el modelo con VTQ_T4 y DFlash alcanza 326 tokens/s en tests de código (búsqueda binaria), lo que lo hace apto para asistentes de autocompletado y pipelines internos donde no se dispone de GPUs más modernas.
- **Generación estructurada y extracción de datos**: el modo JSON libre reporta 278 tokens/s con DFlash, útil para tareas de clasificación y extracción de campos en lotes sobre documentos.
- **Procesamiento de texto en máquinas de 12 GB de VRAM**: el archivo VTQ_T4 pesa 5,73 GiB y entra completo en VRAM junto con el drafter (~597 MiB) y una KV cache de 32K, lo que permite desplegar un modelo de 12B en GPUs de consumo como la RTX 3060 12 GB o la RTX 4070.
- **Investigación sobre alineamiento y red-teaming**: la variante abliterated permite estudiar el comportamiento de modelos sin rechazos, útil para analizar sesgos, evaluar ataques adversarios o comparar la utilidad marginal del alineamiento.
- **Servicio de chat de baja latencia en hardware antiguo**: con 436 tokens/s en modo estructurado sobre V100, el modelo puede servir peticiones interactivas en un entorno de máquina única con un solo usuario concurrente.
- **Prototipado offline y entornos aislados**: el formato GGUF y el ecosistema VoltaXceed-Dense permiten ejecutar el modelo sin depender de servicios en la nube, útil en entornos con restricciones de red o de privacidad.
- **Generación de prosa y resúmenes**: 130 tokens/s con DFlash en prompts de prosa lo hacen viable para tareas de redacción y resumen en modo batch nocturno.

## Benchmarks y rendimiento

Los únicos benchmarks disponibles son los proporcionados por el autor en la model card, medidos en una V100 de 16 GB con la suite `sparkDash EN` y mejor de 3 ejecuciones.

| Configuracion | Suite | Temperatura | Throughput (tok/s) | E[τ] / Notas |
|---|---|---:|---:|---|
| V100 16GB · VTQ_T4 (AR puro) | sparkDash EN Code | 0.0 | 73,18 | 1,00 (baseline) |
| V100 16GB · VTQ_T4 + DFlash | sparkDash EN Structured (1→200) | 0.0 | 436,39 | E[τ]=10,20, sin pérdida |
| V100 16GB · VTQ_T4 + DFlash | sparkDash EN Code (binary_search) | 0.0 | 326,27 | E[τ]=7,73, sin pérdida |
| V100 16GB · VTQ_T4 + DFlash | sparkDash EN Prose (hash-map) | 0.0 | 130,61 | E[τ]=3,07, sin pérdida |
| V100 16GB · VTQ_T4 + DFlash | sparkDash EN Free JSON | 0.0 | 278,45 | E[τ]=6,54, sin pérdida |

No hay datos de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: el archivo VTQ_T4 ocupa 5,73 GiB y el drafter añade ~358 MiB en disco (~597 MiB en VRAM totales); el VTQ_T5 ocupa 7,12 GiB. Ambos caben en GPUs de 12 GB o más.
- GPU recomendadas: V100 16 GB como referencia del autor; Titan V, Quadro RTX 6000/8000, T4, RTX 30, A100, L40S, RTX 40 y RTX 50 (soporte hasta sm_121a según la tabla de forks de CUDAXceed).
- Cabe en GPU de consumo: sí, en modelos como RTX 3060 12 GB, RTX 4070 y superiores, y en RTX 5090 con margen amplio.
- Opciones de despliegue: CUDAXceed (hub principal) y los forks por arquitectura de VoltaXceed-Dense; el formato GGUF es además compatible con motores estándar de GGUF, aunque el autor recomienda la pila VoltaXceed para aprovechar el drafter DFlash.
- Latencia y throughput: 73,18 tok/s en AR puro sobre V100 con VTQ_T4 y entre 130 y 436 tok/s con DFlash según el tipo de prompt.

## Comparativa con modelos similares

No se han encontrado datos comparativos publicados frente a modelos de la misma categoría en la información proporcionada. Los modelos más directamente comparables serían huihui-ai/Huihui-gemma-4-12B-it-abliterated (mismo modelo base, sin cuantizar) y otras cuantizaciones GGUF estándar de Gemma 4 12B, pero no hay benchmarks cruzados disponibles para comparar.

| Aspecto | VX-Gemma-4-12B-it-Uncensored-VTQ | Huihui-gemma-4-12B-it-abliterated | Cuantizaciones GGUF estándar de Gemma 4 12B |
|---|---|---|---|
| Parámetros | ~11,9 B densos | ~11,9 B densos | ~11,9 B densos |
| Contexto | 32K referenciado por el autor | no disponible | no disponible |
| Rendimiento | solo throughputs propios (V100) | no disponible | no disponible |
| Licencia | Gemma | Gemma | Gemma |
| Disponibilidad | GGUF VTQ + drafter DFlash | pesos originales | GGUF Q4/Q5/Q8 típicos |

## Limitaciones y advertencias

- La variante abliterated elimina el alineamiento de seguridad del modelo base; no debe desplegarse en aplicaciones de cara al usuario sin una capa adicional de moderación.
- Riesgo de alucinación estándar de los modelos de 12B; no hay evaluación publicada de factibilidad o calibración de incertidumbre.
- No hay datos de benchmarks académicos (MMLU, HumanEval, GSM8K), por lo que la calidad comparada con el modelo base original no está cuantificada de forma independiente.
- El soporte multilingüe solo está verificado en inglés y coreano por el autor; el resto de idiomas no está validado.
- La licencia Gemma impone restricciones de uso comercial (uso prohibido de usos del modelo), condiciones de atribución y requisitos de distribución que conviene revisar antes de integrarlo en productos.
- El ecosistema CUDAXceed es un proyecto personal de un solo autor (wjsghk7664); la producción en entornos críticos requiere auditar los binarios y las dependencias CUDA del hub.
- El formato VTQ es propietario y no estándar en la mayoría de motores de inferencia; para usarlo con el drafter DFlash se depende del stack CUDAXceed. Para motores GGUF estándar se recomienda convertir o validar compatibilidad.
- El archivo VTQ_T4 tiene un SQNR de 22,31 dB, notablemente inferior al VTQ_T5 (28,37 dB); para tareas sensibles a la precisión conviene usar la variante T5.
- Los throughputs reportados se han medido en una V100 con una única configuración y suite propia del autor (`sparkDash`); no hay replicaciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-Gemma-4-12B-it-Uncensored-VTQ
- Modelo base: https://huggingface.co/huihui-ai/Huihui-gemma-4-12B-it-abliterated
- Drafter de decodificación especulativa: https://huggingface.co/z-lab/gemma4-12B-it-DFlash
- Repositorio principal CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Repositorio VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
- Herramienta de cuantización VTQ: https://github.com/wjsghk7664/VTQ
- Forks por arquitectura: https://github.com/wjsghk7664/TuringXceed-Dense, https://github.com/wjsghk7664/AmpereXceed-Dense, https://github.com/wjsghk7664/AdaXceed-Dense, https://github.com/wjsghk7664/BlackwellXceed-Dense
- Forks completos MoE + Dense: https://github.com/wjsghk7664/VoltaXceed, https://github.com/wjsghk7664/TuringXceed, https://github.com/wjsghk7664/AmpereXceed, https://github.com/wjsghk7664/AdaXceed, https://github.com/wjsghk7664/BlackwellXceed
- Simulador interactivo de configuración en GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks del autor: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta en X del autor: https://x.com/CudaXceed
- Patrocinio del proyecto: https://github.com/sponsors/wjsghk7664
