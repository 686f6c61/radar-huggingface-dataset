# karwin7664/AX-Gemma-4-31B-it-FITQ

## Resumen

AX-Gemma-4-31B-it-FITQ es una conversión cuantizada en formato GGUF del modelo denso google/gemma-4-31B-it (Gemma 4 31B, versión instruction-tuned), publicada por el usuario karwin7664 el 21 de diciembre de 2026 y actualizada el 30 de diciembre del mismo año. La ficha del Hub declara 30.697.345.340 parámetros en los pesos completos (unos 30,7 mil millones) y un tamaño total de repositorio de 28,5 GB, lo que encaja con un modelo denso de la familia Gemma escalado a ~31B.

El valor diferencial de esta publicación no es el modelo base en sí, sino el empaquetado: pesos GGUF cuantizados con el formato propietario FITQ (FITQ_T3, FITQ_T3P5 y FITQ_T4) generados con la herramienta fitq-Volta y pensados para ejecutarse con los motores CUDAXceed y AmpereXceed-Dense, que son implementaciones CUDA orientadas a arquitecturas concretas (Volta, Turing, Ampere, Ada, Hopper y Blackwell). Además, el autor incluye un modelo borrador (drafter) de decodificación especulativa, z-lab/gemma-4-31B-it-DFlash, cuantizado en FITQ_T4, de 5 capas y block size 16.

Resulta relevante para desarrolladores que quieran desplegar un Gemma 4 de 31B en GPUs de gama consumer o de generación reciente sin salir del ecosistema GGUF, y especialmente para quienes dependan de decodificación especulativa para reducir latencia. La licencia es gemma, la misma del modelo base, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (base: google/gemma-4-31B-it); cuantización FITQ; decodificación especulativa con drafter DFlash de 5 capas y block size 16 |
| Parámetros totales | 30.697.345.340 (según metadatos del Hub) |
| Parámetros activos | No aplica: modelo denso, no MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FITQ_T3 (LocalFFN), FITQ_T3P5 (Attn/GlobFFN y LocalFFN), FITQ_T4 (Attn/GlobFFN/Head); drafter en FITQ_T4 |
| Idiomas soportados | No disponibles en la ficha de Hugging Face; el autor verifica generación coherente en inglés y coreano |
| Licencia | gemma |
| Formato de pesos | GGUF (fichero principal gemma4_31b_it_fitq_t3.gguf, 12,05 GiB; gemma4_31b_it_fitq_t3p5_t4.gguf, 13,75 GiB; drafter gemma4_31b_it_dflash_fitq_t4.gguf, 756 MiB) |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-31B-it, un transformer denso de aproximadamente 30,7 mil millones de parámetros en su variante instruction-tuned, propiedad de Google y publicado con licencia gemma. Esta publicación no entrena nada nuevo: es una conversión de pesos a GGUF con cuantización FITQ generada mediante la herramienta fitq-Volta, y los artefactos se validan extremo a extremo en GPU física con checksums en `SHA256SUMS.txt`.

La innovación técnica de esta distribución es el sistema de cuantización y ejecución. Se ofrecen tres perfiles: FITQ_T3 (LocalFFN en T3), FITQ_T3P5 (Attention y Global FFN en T3P5, Local FFN en T3) y FITQ_T4 (Attention, Global FFN y Head en T4). Según la ficha del autor, el drafter DFlash cuantizado en T4 alcanza un SQNR de 21,59 dB. Además se incluye decodificación especulativa mediante el drafter z-lab/gemma-4-31B-it-DFlash (5 capas, B=16), que acelera la generación verificándola de forma lossless. No se detallan en la información disponible datos como el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en formato instructivo; el autor verifica generación coherente en inglés y coreano sobre GPU física.
- Decodificación especulativa nativa con el drafter DFlash incluido, con verificación sin pérdida.
- Ejecución en GPUs NVIDIA de arquitecturas Volta (sm_70), Turing (sm_75), Ampere (sm_80/86), Ada (sm_89), Hopper (sm_90a) y Blackwell (sm_100a/103a/120a/121a) a través de los motores CUDAXceed y sus forks.
- Compatibilidad con endpoints (etiqueta endpoints_compatible en el Hub).
- Capacidades detalladas adicionales (tool calling, razonamiento, código, matemáticas, visión, agentes, modo thinking) no disponibles en la información proporcionada; el tag dense/VLM aparece asociado a los forks, lo que sugiere que el formato de ejecución admite modelos de visión-lenguaje, pero no se confirma para esta publicación concreta.

## Casos de uso

- Despliegue en GPU de 16-24 GB para entornos de desarrollo: el perfil FITQ_T3 (12,05 GiB) permite cargar todo el modelo en VRAM en tarjetas de 16 GB con la estrategia 3-Way Hybrid, y el perfil FITQ_T3P5_T4 (13,75 GiB) cabe completo en RTX 3090 o A100 con el drafter añadido.
- Aplicaciones sensibles a latencia: la decodificación especulativa con el drafter DFlash de 5 capas y block size 16 reduce el coste por token generado, adecuado para asistentes interactivos en streaming donde el tiempo hasta el primer y entre tokens importa.
- Evaluación de cuantizaciones: los tres perfiles T3, T3P5 y T4 con su SQNR permiten medir empíricamente el compromiso calidad-memoria antes de fijar un perfil en producción.
- Inferencia local en estaciones de trabajo con RTX 30/40/50 o Quadro: los forks específicos por arquitectura (AmpereXceed-Dense, AdaXceed-Dense, BlackwellXceed-Dense) ejecutan el modelo con kernels CUDA nativos de cada sm.
- Clústeres heterogéneos de NVIDIA: el hub CUDAXceed cubre sm_61..sm_121a e incluye soporte para V100/Titan V (VoltaXceed) y T4/2080 Ti (TuringXceed), útil para reutilizar hardware antiguo en tareas de generación de texto.
- Integración mediante endpoints compatibles: la etiqueta endpoints_compatible sugiere que la publicación puede servirse en infraestructuras de inferencia externas, útil para pruebas A/B frente a las cuantizaciones GGUF habituales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La ficha del autor menciona pruebas en «sparkDash EN» y «sparkDash-KO» con best-of-3, pero los resultados de la tabla quedan truncados en la información proporcionada (solo aparece el encabezado hasta «Throughput (to», sin valores). El único dato numérico verificado es el SQNR de 21,59 dB del drafter DFlash cuantizado en FITQ_T4.

## Requisitos de hardware

- VRAM para inferencia: 12,05 GiB con gemma4_31b_it_fitq_t3.gguf; 13,75 GiB con gemma4_31b_it_fitq_t3p5_t4.gguf; añadir 756 MiB si se usa el drafter DFlash para decodificación especulativa.
- GPU de 12 GB: RTX 3060 12 GB admite el perfil T3 en modo 3-Way Hybrid, no cómodo con peso completo, según la tabla del autor.
- GPU de 16 GB: el perfil T3 cabe en VRAM completa (full-VRAM); el T3P5_T4 queda ajustado.
- GPU de 24 GB o superior: RTX 3090 24 GB y A100 permiten cargar el perfil T3P5_T4 completo junto con el drafter DFlash.
- Compatibilidad de arquitectura CUDA: requiere uno de los forks nativos de CUDAXceed (sm_61..sm_121a). En Volta (V100/Titan V) usar VoltaXceed-Dense; en Turing (T4, 2080 Ti, Quadro RTX 6000/8000) usar TuringXceed-Dense; en Ampere (A100, RTX 30, CMP 170HX) usar AmpereXceed-Dense; en Ada (RTX 40, L40S) usar AdaXceed-Dense; en Hopper (H100, H200, GH200) usar HopperXceed-Dense; en Blackwell (B200, B300, RTX PRO 6000, RTX 50, DGX Spark) usar BlackwellXceed-Dense.
- Opciones de despliegue: los motores propios AmpereXceed-Dense y unificado CUDAXceed son la vía principal. No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: el autor indica que publica benchmarks (sparkDash EN y KO, best-of-3), pero los valores no aparecen en los datos proporcionados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| AX-Gemma-4-31B-it-FITQ (esta ficha) | 30,7 B | No disponible | gemma | GGUF cuantizado FITQ | Incluye drafter DFlash de decodificación especulativa; requiere CUDAXceed o forks |
| google/gemma-4-31B-it | No disponible en esta información | No disponible | gemma | Pesos originales (no detallados) | Modelo base oficial; referencia de calidad |
| z-lab/gemma-4-31B-it-DFlash | No disponible | No disponible | No disponible en esta información | No disponible | Drafter de 5 capas y block size 16, empaquetado aquí en FITQ_T4 |

No se dispone en la información proporcionada de datos concretos de rendimiento, contexto o número de parámetros de las alternativas para hacer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Licencia gemma: hereda las restricciones del modelo base de Google, incluida la política de uso aceptable; conviene revisar los términos antes de uso comercial.
- Dependencia del ecosistema propietario: la ejecución nativa requiere motores CUDAXceed y sus forks, no compatibilidad confirmada con runtimes estándar como llama.cpp, vLLM, Ollama o TGI.
- Cuantización agresiva: un archivo principal de 12,05 GiB reduce a menos de la mitad el tamaño respecto de pesos de 31B en fp16/bf16, con posible degradación de precisión frente al modelo original; el autor solo reporta SQNR de 21,59 dB para el drafter, no para el modelo principal.
- Sin evaluación pública detallada: no hay resultados de MMLU, HumanEval, GSM8K u otros publicados en la información disponible.
- Idiomas: la ficha del Hub no declara idiomas soportados; el autor comprueba coherencia en inglés y coreano, sin garantía explícita para castellano u otros.
- Reputación del repositorio: 0 likes y autor individual (no Google); conviene validar los checksums y los artefactos antes de usarlo en producción.
- Riesgo de alucinación: inherente a un modelo de lenguaje instruct-tuned; no se aportan datos específicos sobre mitigación.
- Truncamiento de información: la tabla de benchmarks del autor está incompleta en los datos disponibles y el README incluye enlaces de afiliación a proveedores de cloud GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/AX-Gemma-4-31B-it-FITQ
- Modelo base (Google): https://huggingface.co/google/gemma-4-31B-it
- Drafter especulativo (z-lab): https://huggingface.co/z-lab/gemma-4-31B-it-DFlash
- Hub unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork AmpereXceed-Dense: https://github.com/wjsghk7664/AmpereXceed-Dense
- Setup interactivo y simulador GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta de X: https://x.com/CudaXceed
- Herramienta de cuantización fitq-Volta: https://github.com/wjsghk7664/fitq-Volta
