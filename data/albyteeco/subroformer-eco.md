# AlbyteECO/SubRoformer-Eco

## Resumen

SubRoformer-Eco es un modelo de separación de fuentes musicales en cuatro pistas (voces, bajo, batería y "otros") desarrollado por AlbyteECO en colaboración con Gemini Helium. Está construido como un fine-tune del modelo base SubRoformer-B de 97,2 millones de parámetros, originalmente preentrenado sobre MUSDB18-HQ por el equipo de archimickey, y se distribuye con un contrato ONNX optimizado en FP16 dentro de un esquema de procesamiento Split-DSP pensado para integrarse en aplicaciones escritas en Rust mediante las crates ort y rustfft.

La propuesta diferencial del modelo no es solo su calidad de separación, sino su huella de memoria: alcanza 1,94 GiB de RSS máximo en CPU y 0,92 GB de VRAM en una Tesla T4, con un factor de tiempo real de 0,1253 sobre bloques estéreo de 2 segundos (8 veces más rápido que el tiempo real). El artefacto de producción recomendado es subroformer_eco_core_fp16.onnx, de 187,95 MB, que duplica la velocidad del ONNX en FP32 manteniendo un SNR de forma de onda mediana de 63,36 dB.

El checkpoint final, denominado Ramen, se seleccionó mediante un barrido de Model Soup de 10 candidatos penalizado por sangrado entre pistas, con resultados verificados frente al modelo base en una suite interna de evaluación. Es relevante ahora porque demuestra que un separador de cuatro pistas de calidad puede desplegarse en entornos de bajos recursos —incluido hardware de consumo y aplicaciones de escritorio— sin depender de un stack de Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SubRoformer (variante de la familia RoFormer con MaskNetwork y procesamiento Split-DSP) |
| Parametros totales | 97,2 millones (SubRoformer-B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa audio por bloques; el benchmark usa segmentos de 2 s a 48 kHz estéreo) |
| Tipos de cuantizacion | FP32, FP16 e INT8 experimental (int8_pc.onnx de 99,35 MB) |
| Idiomas soportados | No aplica / no disponible (modelo de audio, no de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (395,45 MB), ONNX (FP32 373,81 MB, FP16 187,95 MB, INT8 99,35 MB) y dsp.safetensors (23,48 MB) |
| Entrada de audio | 48 kHz estéreo, tensor [B, 2, 96000] |
| Salida | 4 pistas (vocals, bass, drums, other) |
| Opset ONNX | 17 (frontera de E/S en FP32) |
| Tamano del repositorio | 1,9 GB |

## Arquitectura y entrenamiento

SubRoformer-Eco es un fine-tune del modelo SubRoformer-B (97,2 millones de parámetros), cuya arquitectura pertenece a la familia RoFormer aplicada a separación de fuentes. El artefacto exportado separa explícitamente la parte de procesamiento de señal de la parte neuronal: la MaskNetwork toma un tensor de análisis de valores reales con forma [B, 128, T, 128] y devuelve máscaras [B, 4, 128, T, 128], mientras que las operaciones de análisis y síntesis polifásica se externalizan en dsp.safetensors para su ejecución independiente con rustfft en FP32. Esta separación permite que la síntesis con solapamiento y adición (OLA) trabaje en FP32 exacto con 0 muestras de deriva, además de aplicar un residual FP32 exacto procedente del análisis.

Los pesos base fueron preentrenados por sus autores originales sobre MUSDB18-HQ más pistas internas. El fine-tune de AlbyteECO incorpora datos con licencia CC-BY-4.0, curados mediante "Food Grade Filtering" (solo fuentes DIAMOND), tal como se documenta en el fichero NOTICE del repositorio. El checkpoint final Ramen se obtuvo mediante un model soup de tres componentes con pesos 0,30 × Base + 0,35 × P2 + 0,35 × 3C, seleccionado entre 10 candidatos mediante un barrido penalizado por sangrado instrumental (38 victorias, 0 empates, 10 derrotas frente a Base en el criterio de selección). El autor señala que el candidato Noodle obtiene un Val L1 más alto y mejores medianas por pista, pero Ramen consigue 0,48 dB menos de sangrado instrumental y una victoria adicional.

## Capacidades

- Separación conjunta de cuatro pistas (voces, bajo, batería y otros) a 48 kHz en estéreo con un único modelo.
- Procesamiento por bloques con síntesis OLA sin deriva (0 muestras) y residual FP32 exacto.
- Exportación ONNX opset 17 con frontera de E/S en FP32 y ejecución interna en FP16.
- Integración nativa en Rust mediante las crates ort y rustfft, sin dependencia de Python en producción.
- Ejecución en CUDA y en CPU, con artefactos cuantizados en FP32, FP16 e INT8 experimental.
- Salida determinista verificada: 0 valores NaN/Inf en todos los artefactos evaluados.
- No es un modelo de texto: no soporta generación de lenguaje, tool calling, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Aplicaciones DAW de escritorio: integrar el ONNX de 187,95 MB en una estación de trabajo de audio escrita en Rust para ofrecer separación de pistas por arrastre, aprovechando el RTF de 0,125 sobre CUDA y la huella de 1,94 GiB de RSS en CPU.
- Creación de karaokes y pistas de acompañamiento: extraer la pista de voces a partir de una mezcla estéreo de 48 kHz para generar versiones instrumentales, con el contrato de salida de cuatro pistas que incluye directamente la pista vocals.
- Servicios de karaoke bajo demanda en servidor: atender peticiones concurrentes con bloques de 2 segundos a 250,58 ms por bloque en T4, lo que permite encolar trabajos de minutos de audio con requisitos de memoria mínimos (0,92 GB de VRAM por instancia).
- Remezcla y edición musical en la nube: separar bajo, batería y "otros" para permitir a usuarios ajustar niveles o sustituir componentes individuales sin pedir los stems originales al productor.
- Procesado embebido y en el borde: desplegar el artefacto INT8 experimental (99,35 MB) o el FP16 en dispositivos con poca memoria para tareas de extracción de voz o eliminación de voz en tiempo casi real.
- Investigación en separación de fuentes: utilizar el modelo y su Split-DSP como referencia reproducible, con 0 deriva en la síntesis, para metodologías de evaluación y comparación de arquitecturas RoFormer aplicadas a audio.
- Reetiquetado de datasets de audio: procesar lotes de mezclas para generar stems anotados y ampliar corpus de entrenamiento o evaluación con un pipeline de bajo coste computacional.

## Benchmarks y rendimiento

Evaluación oficial sobre una suite interna congelada (12 pistas de 10 s mezcladas y 8 pistas de 10 s solo instrumentales de VocalSet, CSTR VCTK y Slakh2100), remuestreada a 44,1 kHz para puntuación, con enmascarado de ventanas silenciosas:

| Modelo | Pistas | Vocals SDR (dB) | SI-SDR (dB) | Media 4-Stem | Bleed (dBFS) | RTF (T4) | Peak VRAM | Peak RSS | W/T/L vs Ramen |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| SubRoformer-Eco (Ramen) | 4-stem | 13,315 | 18,504 | 16,967 | -82,405 | 1,5038 (PT) | 0,92 GB | 1,94 GiB | — |
| SubRoformer-B Base (1.4M) | 4-stem | 8,629 | 17,891 | 14,877 | -82,993 | 1,5585 (PT) | 0,92 GB | 1,96 GiB | 0/0/12 |
| HTDemucs (v4) | 4-stem | 0,973 | 10,669 | 10,347 | -67,556 | 0,2243 | 0,54 GB | 2,48 GiB | 0/0/12 |
| Mel-Band RoFormer (Kim) | 2-stem | 0,102 | 12,900 | — | -116,333 | 0,2566 | 1,87 GB | 3,06 GiB | 0/0/12 |
| BS-RoFormer (ep_317) | 2-stem | 10,072 | 16,764 | — | -147,112 | 0,7582 | 1,58 GB | 3,06 GiB | 0/0/12 |

Ganancias de Ramen frente a SubRoformer-B Base en la suite interna: Vocals SI-SDR +0,61 dB, Vocals SDR +4,69 dB, media 4-Stem +2,09 dB, Other +2,13 dB, Drums +0,90 dB, Bass +0,64 dB.

Rendimiento de los artefactos ONNX (bloques de 2 s):

| Artefacto | Tamano | vs FP32 | Latencia media (2 s) | RTF (2 s) | Mask SNR | Wav SNR (med / min) | NaN/Inf |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| subroformer_eco_final_v2.safetensors | 395,45 MB | — | 9.564,81 ms (CPU) | 4,782× | Referencia | Referencia | 0 |
| subroformer_eco_core_fp32.onnx | 373,81 MB | 1,00× | 601,85 ms (CUDA) | 0,301× | 114,87 dB | 126,49 / 124,97 dB | 0 |
| subroformer_eco_core_fp16.onnx | 187,95 MB | 1,99× | 250,58 ms (CUDA) | 0,125× | 49,81 dB | 63,36 / 62,14 dB | 0 |
| subroformer_eco_core_int8_pc.onnx | 99,35 MB | 3,7 (valor truncado en la información) | No disponible | No disponible | No disponible | No disponible | No disponible |

Nota del autor: la suite mezcla canto, habla y acompañamiento instrumental, por lo que los modelos entrenados solo para canto (Mel-Band RoFormer, HTDemucs) suprimen segmentos de habla no cantada y sus cifras de Vocals SDR caen en pistas con voz hablada. La comparación más directa es Ramen frente a SubRoformer-B Base. No generalizar estas cifras al conjunto de test comercial MUSDB18-HQ de 50 canciones sin ejecutarlo. Los resultados de benchmarks públicos (MMLU, GSMSK u otros) no son aplicables.

## Requisitos de hardware

- El artefacto recomendado para producción (subroformer_eco_core_fp16.onnx, 187,95 MB) alcanza 0,92 GB de VRAM máxime en Tesla T4 y 1,94 GiB de RSS máximo en CPU, el valor más bajo de la comparativa de cuatro pistas.
- El uso en GPU recomendado incluye Tesla T4 y, por tamaño de memoria, cualquier GPU con más de 2 GB de VRAM. No se han publicado mediciones específicas para A100, H100 o RTX 4090 en la información disponible.
- Cabe en GPU de consumo: con 0,92 GB de VRAM medida en T4 y un artefacto de 187,95 MB, es viable en tarjetas con 2-4 GB de VRAM, aunque no hay valores medidos en hardware consumer en la documentación.
- En CPU, la latencia del máster PyTorch es de 9.564,81 ms por bloque de 2 s (RTF 4,782×), dato que refleja el rendimiento del modelo sin exportación ONNX. No se han publicado latencias del ONNX en CPU en la información disponible.
- Opciones de despliegue documentadas: ejecución ONNX mediante la crate ort en Rust, con dsp.safetensors y rustfft para el análisis y la síntesis; pesos en safetensors para uso en PyTorch. No se mencionan soportes de vLLM, llama.cpp, Ollama ni TGI por tratarse de un modelo de audio.
- Rendimiento declarado en CUDA con el artefacto FP16: 250,58 ms por bloque estéreo de 2 s a 48 kHz, con RTF 0,1253 (8,0× más rápido que el tiempo real) y 2,40× más rápido que el ONNX en FP32 en la misma GPU.
- La cuantización INT8 experimental reduce el artefacto a 99,35 MB, pero no se han publicado latencias ni質量 comparadas en la información disponible.

## Comparativa con modelos similares

| Aspecto | SubRoformer-Eco (Ramen) | HTDemucs (v4) | BS-RoFormer (ep_317) | SubRoformer-B Base (1.4M) |
| :--- | :--- | :--- | :--- | :--- |
| Pistas | 4-stem | 4-stem | 2-stem | 4-stem |
| Vocals SDR (suite interna) | 13,315 dB | 0,973 dB | 10,072 dB | 8,629 dB |
| SI-SDR | 18,504 dB | 10,669 dB | 16,764 dB | 17,891 dB |
| Media 4-Stem | 16,967 dB | 10,347 dB | No aplica (2-stem) | 14,877 dB |
| Bleed | -82,405 dBFS | -67,556 dBFS | -147,112 dBFS | -82,993 dBFS |
| RTF (T4, PyTorch) | 1,5038 | 0,2243 | 0,7582 | 1,5585 |
| Peak VRAM | 0,92 GB | 0,54 GB | 1,58 GB | 0,92 GB |
| Peak RSS | 1,94 GiB | 2,48 GiB | 3,06 GiB | 1,96 GiB |
| Exportación ONNX FP16/Rust | Sí (187,95 MB) | No documentada | No documentada | No documentada |
| Licencia del modelo | MIT | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha |

En calidad de separación en la suite interna, Ramen supera a HTDemucs, Mel-Band RoFormer y BS-RoFormer en Vocals SDR y en总分 media cuando ambos modelos son de cuatro pistas; en SI-SDR, BS-RoFormer queda a 1,74 dB por debajo. HTDemucs es notablemente más rápido en PyTorch (RTF 0,2243 frente a 1,5038), pero el ONNX FP16 de SubRoformer-Eco invierte la comparación en el artefacto de producción (RTF 0,1253 frente al no documentado en HTDemucs). BS-RoFormer obtiene el mejor sangrado (-147,112 dBFS). Los datos de los otros modelos provienen de la propia benchmark del autor y no se han verificado de forma independiente.

## Limitaciones y advertencias

- Las cifras de la suite interna no son comparables directamente con MUSDB18-HQ comercial: el autor advierte explícitamente de no generalizarlas sin ejecutar el conjunto de test de 50 canciones.
- La suite mezcla canto, habla y música instrumental; los modelos orientados solo a canto rinden peor en pistas con habla, por lo que las comparaciones con HTDemucs y Mel-Band RoFormer están sesgadas por la composición del conjunto de evaluación.
- El modelo procesa bloques de 2 segundos a 48 kHz; no se ha documentado el comportamiento con audio de otras frecuencias de muestreo, formatos mono o canales adicionales.
- El checkpoint Ramen no es el mejor en todas las métricas: Noodle supera en Val L1 y medianas por pista, y Ramen gana solo en sangrado y número de victorias en el barrido de selección.
- La rama FP16 reduce el SNR de la máscara de 114,87 dB (FP32) a 49,81 dB y el SNR de forma de onda mediana de 126,49 dB a 63,36 dB; la calidad final es inferior a la versión FP32.
- El artefacto INT8 se marca como experimental y su información de calidad y latencia está incompleta en la documentación disponible.
- Restricciones de licencia: el modelo se publica bajo MIT, pero los pesos base provienen de archimickey/SubRoformer, preentrenados sobre MUSDB18-HQ más pistas internas, y el fine-tune usa datos CC-BY-4.0. El autor remite al fichero NOTICE antes de cualquier despliegue comercial.
- No hay resultados de aceptación o uso publicados (0 descargas, 2 likes en el momento de la consulta) ni evaluación independiente de terceros.
- No se han publicado intervalos de confianza detallados en esta ficha; el autor los remite a BENCHMARK.md.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlbyteECO/SubRoformer-Eco
- Repositorio del modelo base (autor original): https://huggingface.co/archimickey/SubRoformer
- Ficheros referenciados en la model card: NOTICE, BENCHMARK.md y las imágenes assets/subroformer_eco_architecture.png, assets/subroformer_eco_training_flow.png y assets/subroformer_eco_benchmarks.png (rutas relativas dentro del repositorio)
- Paper referenciado en los tags: arxiv:2611.08130
- Crate ort (runtime ONNX para Rust): no se ha proporcionado enlace directo en la información disponible
- Crate rustfft (FFT para Rust): no se ha proporcionado enlace directo en la información disponible
