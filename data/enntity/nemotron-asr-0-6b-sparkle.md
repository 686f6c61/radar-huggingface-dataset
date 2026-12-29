# Enntity/Nemotron-ASR-0.6B-Sparkle

## Resumen

Nemotron-ASR-0.6B-Sparkle es una conversión del modelo de reconocimiento automático del habla (ASR) Nemotron 3.5 ASR Streaming 0.6B de NVIDIA, adaptada por Enntity para ejecutarse en Glitter, su motor de inferencia propio orientado a GPUs DGX Spark. El modelo original es un reconocedor en streaming de 0,6 mil millones de parámetros que detecta automáticamente el idioma del audio sin necesidad de indicárselo explícitamente.

La conversión no reentrena los pesos de NVIDIA, sino que los empaqueta en dos artefactos: un motor TensorRT en FP16 para el codificador (`nemotron_asr_enc_fp16.plan`) y un fichero `.glit` con el decodificador, la red conjunta, el banco de filtros mel y el vocabulario. Un manifiesto `sparkle.json` describe qué carga Glitter y verifica cada fichero con tamaño y SHA-256.

Es relevante porque demuestra cómo un modelo de ASR multilingüe de NVIDIA puede desplegarse en un runtime alternativo con formato propio, aunque con dependencias muy estrictas: requiere Glitter 0.4.0 o superior y un motor TensorRT compilado para un único tipo de GPU. El modelo cubre 26 idiomas en la ficha de Hugging Face y NVIDIA declara 32 locales listos para uso, con otros 8 que aún necesitan entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador + decodificador + red conjunta (ASR en streaming, conversión a TensorRT FP16 + formato .glit) |
| Parametros totales | 0,6 mil millones (0.6B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (motor TensorRT del codificador); resto de pesos en formato propietario .glit sin detalle de precisión |
| Idiomas soportados | 26 declarados en la ficha: en, es, fr, it, pt, nl, de, tr, ru, ar, hi, ja, ko, vi, uk, pl, sv, cs, nb, da, bg, fi, hr, sk, zh, hu, ro, et; NVIDIA declara 32 locales listos para uso y 8 pendientes de entrenamiento |
| Licencia | OpenMDW 1.1 (campo `license: other` con `license_name: openmdw-1.1`) |
| Formato de pesos | TensorRT engine (.plan), formato propietario .glit, manifiesto sparkle.json |

## Arquitectura y entrenamiento

El modelo base es `nvidia/nemotron-3.5-asr-streaming-0.6b`, un reconocedor de voz en streaming de NVIDIA con 0,6B de parámetros. La conversión de Enntity separa el modelo en dos componentes: el codificador se exporta como motor TensorRT en FP16 (`nemotron_asr_enc_fp16.plan`) y el decodificador, la red conjunta, el banco de filtros mel y el vocabulario se empaquetan en `nemotron_asr_0.6b.glit`. Un manifiesto `sparkle.json` declara los ficheros que carga Glitter junto con su tamaño y su hash SHA-256.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; la model card de la conversión no las menciona. Tampoco se detalla si la arquitectura original usa decodificación especulativa, atención lineal u otras optimizaciones. Como innovación de la conversión destaca el empaquetado reproducible: el script `tools/pack_parakeet.py` de Glitter permite reconstruir el motor TensorRT para otra GPU, ya que el incluido solo carga en el tipo de GPU para el que se compiló con TensorRT 10.13.3.9.

## Capacidades

- Reconocimiento automático del habla en streaming con 0,6B de parámetros.
- Detección automática del idioma del audio sin indicación previa.
- Cobertura multilingüe de 26 idiomas en la ficha (NVIDIA declara 32 locales listos para uso y 8 que requieren entrenamiento adicional).
- Ejecución en Glitter 0.4.0 o superior; versiones anteriores cargan el modelo pero transcriben incorrectamente.
- Integración en un runtime con empaquetado verificado por SHA-256.

## Casos de uso

- Transcripción en tiempo real de audio multilingüe: el modelo detecta el idioma automáticamente, por lo que un único proceso puede transcribir llamadas o reuniones donde cambia el idioma entre hablantes, sin seleccionar un modelo distinto por idioma.
- Subtitulado y transcripción de contenido en directo: al ser un modelo de 0,6B en streaming, puede alimentar pipelines de subtitulado con baja carga de cómputo siempre que el despliegue use la GPU compatible con el motor TensorRT incluido.
- Alternativa soberana en flujos con GPUs DGX Spark: permite ejecutar ASR en hardware DGX Spark aprovechando el runtime Glitter, útil cuando se quiere evitar la pila TensorRT/Triton de NVIDIA.
- Evaluación de runtimes alternativos: investigadores que comparan Glitter frente a otros motores pueden usar este empaquetado como caso de prueba para validar la fidelidad de la conversión frente al modelo original de NVIDIA.
- Reproducibilidad en auditorías: el manifiesto `sparkle.json` con tamaños y SHA-256 permite verificar la integridad de cada artefacto antes de desplegarlo en entornos regulados.
- Reentrenamiento y adaptación por idioma: los 8 locales que NVIDIA señala como pendientes de entrenamiento pueden incorporarse partiendo de este checkpoint cuando se tenga acceso al pipeline de entrenamiento del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 1,3 GB; el codificador en FP16 y los pesos de 0,6B en el formato .glit deben caber holgadamente en menos de 2 GB de memoria, aunque la model card no proporciona cifras oficiales.
- GPU recomendadas: DGX Spark (tipo de GPU para el que se compiló el motor TensorRT con TensorRT 10.13.3.9). En otras GPUs el motor `.plan` no carga y debe reconstruirse con `tools/pack_parakeet.py` de Glitter.
- Compatibilidad con GPU consumer: no confirmada; depende de reconstruir el motor TensorRT para la GPU concreta.
- Opciones de despliegue: Glitter 0.4.0 o superior. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|
| Enntity/Nemotron-ASR-0.6B-Sparkle | 0,6B | 26 en ficha (32 locales declarados por NVIDIA) | OpenMDW 1.1 | Glitter ≥ 0.4.0, motor TensorRT por GPU |
| nvidia/nemotron-3.5-asr-streaming-0.6b | 0,6B | 32 locales declarados | no disponible en esta ficha | no disponible en esta ficha |
| Otros modelos ASR comparables | no disponible | no disponible | no disponible | no disponible |

La alternativa directa es el modelo base de NVIDIA, del que esta conversión hereda pesos y capacidades; la diferencia está en el runtime (Glitter frente al ecosistema NVIDIA) y en las restricciones de compilación del motor TensorRT. No se dispone de información sobre otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- El motor TensorRT incluido solo carga en un tipo de GPU concreto compilado con TensorRT 10.13.3.9; en otras GPUs debe reconstruirse.
- Requiere Glitter 0.4.0 o superior; versiones anteriores cargan el modelo pero transcriben mal.
- Licencia OpenMDW 1.1 con condiciones específicas: hay que revisar `LICENSE.md` y `NOTICE` antes de uso comercial; la ficha de Hugging Face marca el campo como `license: other`.
- 8 de los locales que conoce NVIDIA no están listos para uso y necesitan entrenamiento previo.
- No hay datos publicados de benchmarks, latencia ni throughput, por lo que el rendimiento real no puede verificarse con fuentes.
- Riesgo de errores de transcripción en idiomas de bajos recursos y en audio con ruido o solapamiento de hablantes; la model card no detalla tasas de error por idioma.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en producción ni comunidad que haya validado la conversión.

## Enlaces

- Hugging Face: https://huggingface.co/Enntity/Nemotron-ASR-0.6B-Sparkle
- Modelo base en Hugging Face: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Repositorio de Glitter: https://github.com/Enntity/glitter
