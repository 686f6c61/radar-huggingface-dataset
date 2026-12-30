# karwin7664/AX-Gemma-4-12B-it-Uncensored-FITQ

## Resumen

AX-Gemma-4-12B-it-Uncensored-FITQ es una cuantizacion nativa en formato GGUF del modelo huihui-ai/Huihui-gemma-4-12B-it-abliterated, una variante "abliterated" (sin los mecanismos de rechazo aplicados durante el ajuste) de Gemma 4 12B Instruct. La publica el usuario karwin7664 dentro de su ecosistema AmpereXceed-Dense / CUDAXceed, un conjunto de motores de inferencia CUDA orientados a GPUs NVIDIA de distintas generaciones (Volta, Turing, Ampere, Ada, Hopper y Blackwell).

El modelo tiene 11.907.350.320 parametros (aproximadamente 11,9 mil millones) en arquitectura densa y se distribuye en dos precisiones de cuantizacion propietaria FITQ (FITQ_T4, ~4,13 bits por peso, y FITQ_T5, ~5,13 bits por peso), acompanadas de un drafter de decodificacion especulativa DFlash de 5 capas con bloque 16. La relevancia practica reside en que permite ejecutar un modelo de 12B en GPUs de gama media (por ejemplo, una RTX 3060 de 12 GB) con pesos completamente en VRAM y aceleracion especulativa, algo que con pesos FP16/BF16 no seria viable.

El autor verifica los artefactos con sumas SHA256 y reporta pruebas en silicio real con generacion coherente en ingles y coreano, aunque no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni datos sobre el regimen de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (sin mezcla de expertos), segun la etiqueta `amperexceed-dense` |
| Parametros totales | 11.907.350.320 (~11,9B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FITQ_T4 (~4,13 bpw, SQNR 21,59 dB), FITQ_T5 (~5,13 bpw, SQNR 26,92 dB), GGUF cuantizado; el drafter DFlash tambien en FITQ_T4 |
| Idiomas soportados | No disponibles en los metadatos del Hub; el autor verifica generacion coherente en ingles y coreano |
| Licencia | Gemma (licencia de Google para la familia Gemma) |
| Formato de pesos | GGUF (libreria `amperexceed-dense`), con verificación SHA256 en `SHA256SUMS.txt` |

## Arquitectura y entrenamiento

Segun las etiquetas y la model card, se trata de un transformer denso derivado de Gemma 4 12B Instruct, convertido por la via "abliterated" de huihui-ai que suprime las direcciones de activacion asociadas al rechazo. El modelo no fue entrenado por el autor de esta ficha: karwin7664 realiza la cuantizacion FITQ (trellis de 1.0 / 128, segun la herramienta `fitq-Volta`) y empaqueta los pesos para su motor AmpereXceed-Dense. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO en la etapa base.

La innovacion destacable es el empaquetado conjunto de un drafter especulativo DFlash (5 capas, bloque 16) en el mismo repositorio, que permite decodificacion especulativa sin depender de un modelo externo. El autor reporta verificacion de extremo a extremo en GPU fisica con verificacion especulativa sin perdida ("lossless speculative verification") y coherencia de generacion en ingles y coreano.

## Capacidades

- Generacion de texto autoregresiva con pesos densos de 11,9B.
- Modo de razonamiento instruccional heredado de Gemma 4 IT (capacidades exactas no detalladas en la informacion disponible).
- Decodificacion especulativa mediante el drafter DFlash incluido (E[tau] reportado de 5,80 en una prueba V100).
- Generacion bilingue verificada en ingles y coreano; el soporte de otros idiomas no esta documentado.
- Comportamiento "uncensored": el ajuste abliterated elimina gran parte de los rechazos por politica del modelo base.
- Compatibilidad con la suite de motores CUDAXceed / AmpereXceed-Dense sobre GPUs Volta, Turing, Ampere, Ada, Hopper y Blackwell.
- Soporte de tool calling, agentes o vision: no disponible en la informacion proporcionada.

## Casos de uso

- Entorno local sin filtros editoriales: el modelo permite generar textos de ficcion o analisis con contenido sensible que el Gemma base rechazaria, gracias al ajuste abliterated y la cuantizacion T4 que cabe en GPU de consumo.
- Prototipado de inferencia especulativa: emplear el drafter DFlash de 5 capas para medir throughput en una V100 o RTX 3090 y estudiar el impacto de E[tau]=5,80 sobre latencia por token.
- Despliegue en estaciones de trabajo con RTX 3060 12 GB: los 5,73 GiB de FITQ_T4 mas 358 MiB de DFlash permiten pesos completos en VRAM sin offload a CPU.
- Generacion de codigo en pipelines CI: el autor cita "sparkDash EN Code" como suite de evaluacion, aunque no se publican metricas de correccion funcional.
- Investigacion sobre seguridad y sesgos: comparar el comportamiento del modelo abliterated frente al Gemma 4 12B IT original con prompts controlados.
- Experimentacion con el ecosistema CUDAXceed: validar la portabilidad de pesos FITQ entre builds especificos de arquitectura (VoltaXceed, AmpereXceed, HopperXceed, etc.).
- Generacion multilingue ingles-coreano: el autor verifica coherencia en ambos idiomas; util para demos de chat en esos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K y similares) en la informacion disponible. La model card unicamente incluye mediciones internas de throughput del autor en la suite `sparkDash`:

| Configuracion | Suite | Temp | Throughput (tok/s) | Notas |
|---|---|---|---|---|
| V100 16GB · FITQ_T4 + DFlash | sparkDash EN Code | 0,0 | 223,52 | E[tau]=5,80, verificacion especulativa sin perdida |

El resto de la tabla de benchmarks del autor esta truncado en la informacion proporcionada; no se dispone de cifras adicionales verificables.

## Requisitos de hardware

- VRAM estimada para inferencia: 5,73 GiB con FITQ_T4 y 7,12 GiB con FITQ_T5, mas 358 MiB del drafter DFlash (unos 597 MiB adicionales de VRAM segun la model card).
- GPU recomendadas: el autor valida en V100 16 GB y recomienda RTX 3060 12 GB o RTX 3090 24 GB para ejecucion completa en VRAM.
- GPUs de gama alta: H100, H200, B200 y RTX PRO 6000 son compatibles mediante los forks HopperXceed y BlackwellXceed; no hay benchmarks publicados en esas plataformas.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 3090, RTX 40 y RTX 50 (mediante las bifurcaciones AdaXceed y BlackwellXceed).
- Opciones de despliegue: motores CUDAXceed y sus forks por arquitectura (AmpereXceed-Dense, VoltaXceed-Dense, TuringXceed-Dense, AdaXceed-Dense, HopperXceed-Dense, BlackwellXceed-Dense). Soporte en llama.cpp, Ollama, vLLM o TGI: no disponible en la informacion proporcionada.
- Latencia y throughput: 223,52 tok/s en V100 16 GB con FITQ_T4 + DFlash a temperatura 0,0 en la suite `sparkDash EN Code`; sin datos de latencia por token ni de otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AX-Gemma-4-12B-it-Uncensored-FITQ | ~11,9B denso | No disponible | 223,52 tok/s en V100 (sparkDash EN Code); sin benchmarks academicos | Gemma | Hugging Face, con el motor CUDAXceed |
| huihui-ai/Huihui-gemma-4-12B-it-abliterated | ~11,9B (base) | No disponible | No disponible | Gemma | Hugging Face |
| Gemma 4 12B IT (original) | ~12B | No disponible | No disponible en esta ficha | Gemma | Hugging Face / Google |
| z-lab/gemma4-12B-it-DFlash (drafter) | 5 capas, bloque 16 | No disponible | No disponible | No disponible | Hugging Face |

Los modelos comparables directos (Gemma 4 12B IT y su variante abliterated) son los antecesores de esta cuantizacion; no se dispone de cifras de contexto ni benchmarks para ellos en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration suprime los rechazos por politica de seguridad: el modelo puede producir contenido danino, ilegal o sesgado que el Gemma original bloquearia. Requiere filtros o moderacion externa en produccion.
- Riesgo de alucinacion no evaluado; no hay benchmarks de veracidad ni de matematica.
- No se documenta la longitud de contexto, por lo que no es posible garantizar tareas de contexto largo.
- Soporte de idiomas no documentado; solo consta coherencia verificada en ingles y coreano.
- La licencia Gemma impone restricciones de uso comercial y de distribucion derivadas de los terminos de Google; es necesario revisarla antes de desplegar en producto.
- La cuantizacion FITQ y el formato GGUF propietario requieren el motor CUDAXceed o sus forks; el soporte en ecosistemas estandar (llama.cpp, Ollama, vLLM) no esta documentado.
- Las metricas de throughput provienen de una unica GPU (V100 16 GB) con temperatura 0,0 y la suite interna del autor; no son comparables con benchmarks publicos.
- El modelo tiene 0 likes y 3894 descargas, lo que indica una adopcion limitada y ausencia de validacion independiente de la comunidad.
- Los pesos estan verificados con SHA256, pero la calidad de la cuantizacion T4 (SQNR 21,59 dB) implica alguna perdida de precision frente a T5 (SQNR 26,92 dB).

## Enlaces

- [karwin7664/AX-Gemma-4-12B-it-Uncensored-FITQ (Hugging Face)](https://huggingface.co/karwin7664/AX-Gemma-4-12B-it-Uncensored-FITQ)
- [huihui-ai/Huihui-gemma-4-12B-it-abliterated (modelo base)](https://huggingface.co/huihui-ai/Huihui-gemma-4-12B-it-abliterated)
- [z-lab/gemma4-12B-it-DFlash (drafter especulativo)](https://huggingface.co/z-lab/gemma4-12B-it-DFlash)
- [CUDAXceed (hub unificado)](https://github.com/wjsghk7664/CUDAXceed)
- [CUDAXceed v1.1.0](https://github.com/wjsghk7664/CUDAXceed)
- [AmpereXceed-Dense](https://github.com/wjsghk7664/AmpereXceed-Dense)
- [Simulador de configuracion GPU interactivo](https://wjsghk7664.github.io/CUDAXceed/)
- [Discusiones y benchmarks](https://github.com/wjsghk7664/CUDAXceed/discussions)
- [X (@CudaXceed)](https://x.com/CudaXceed)
- [Patrocinio del autor](https://github.com/sponsors/wjsghk7664)
- Forks de arquitectura: [VoltaXceed-Dense](https://github.com/wjsghk7664/VoltaXceed-Dense), [TuringXceed-Dense](https://github.com/wjsghk7664/TuringXceed-Dense), [AdaXceed-Dense](https://github.com/wjsghk7664/AdaXceed-Dense), [HopperXceed-Dense](https://github.com/wjsghk7664/HopperXceed-Dense), [BlackwellXceed-Dense](https://github.com/wjsghk7664/BlackwellXceed-Dense)
- Herramienta de cuantizacion: [fitq-Volta](https://github.com/wjsghk7664/fitq-Volta)
