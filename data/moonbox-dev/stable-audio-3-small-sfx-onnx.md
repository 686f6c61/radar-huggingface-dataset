# moonbox-dev/stable-audio-3-small-sfx-ONNX

## Resumen

Stable Audio 3 Small SFX ONNX es una conversión a formato ONNX del modelo Stable Audio 3 Small SFX de Stability AI, realizada por moonbox-dev. Se trata de un modelo de difusión texto-a-audio especializado en efectos de sonido (SFX), capaz de generar audio estéreo a 44,1 kHz de hasta 120 segundos de duración a partir de una descripción textual, empleando únicamente 8 pasos de muestreo. La conversión está pensada para inferencia en dispositivo mediante ONNX Runtime, con soporte para CPU, CUDA y DirectML.

El pipeline completo consta de tres grafos ONNX: un codificador de texto basado en T5Gemma b-b-ul2 (564 MB), un transformer de difusión (DiT) de 0,46 mil millones de parámetros (920,8 MB en fp16) y un decodificador SAME-S (109,6 MB), acompañados de un `pipeline.py` en numpy que reproduce el bucle de muestreo de la librería oficial. Se ofrecen dos precisiones: fp16 (pesos en fp16 con matemáticas en fp32) e int8 (DiT con MatMulNBits de 8 bits y bloque 32, resto en fp16).

La relevancia de esta ficha radica en que permite ejecutar un modelo de generación de audio de alta calidad sin depender del ecosistema PyTorch, lo que facilita su integración en aplicaciones de escritorio, navegador o dispositivos con aceleración DirectML. El rendimiento declarado es de aproximadamente 0,73 s por clip de 30 segundos en CUDA con fp16, lo que lo hace viable para generación interactiva de efectos de sonido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusion: codificador de texto T5Gemma b-b-ul2 + transformer de difusion (DiT) + decodificador SAME-S |
| Parametros totales | 0,46 B en el DiT; el codificador de texto y el decodificador se distribuyen en grafos separados (no se detalla el total agregado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Prompt limitado a 256 tokens de texto; audio de hasta 120 s (44,1 kHz estereo) |
| Tipos de cuantizacion | fp16 (pesos fp16, matematicas fp32) e int8 (DiT MatMulNBits 8 bits, bloque 32; resto fp16) |
| Idiomas soportados | no disponible (el codificador T5Gemma es multilingue, pero no se especifica la cobertura) |
| Licencia | Stability AI Community License (uso no comercial libre; comercial con registro y limite de 1 M USD de ingresos anuales); el codificador de texto bajo Gemma Terms of Use |
| Formato de pesos | ONNX (grafos `.onnx`), mas `tokenizer.json`, `config.json` y `pipeline.py` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de difusion para audio. El codificador de texto T5Gemma b-b-ul2 transforma el prompt (con padding aprendido y un embedder de segundos) en dos condicionamientos: `cross_attn_cond` [B, 257, 768] y `global_cond` [B, 768]. El DiT, con 0,46 B de parametros, recibe los latentes `x` [B, 256, T], el paso temporal `t`, ambos condicionamientos, un condicionamiento local adicional (ceros en texto-a-audio) y una mascara de padding, y devuelve la velocidad [B, 256, T]. El decodificador SAME-S convierte los latentes en audio [B, 2, T*4096] usando dos extracciones de ruido gaussiano estandar.

El muestreo emplea 8 pasos espaciados uniformemente en log-SNR de -6,2 a 2,0, con un sampler ping-pong y CFG opcional con prompt negativo mediante guiado proyectado adaptativo, replicando el comportamiento de la libreria oficial `StableAudioModel.generate`. La longitud se calcula como los segundos solicitados mas 6 s de margen, con los latentes enmascarados mas alla de ese punto; el decodificador procesa ventanas de 128 frames con solapamiento de 32. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de efectos de sonido a partir de descripciones textuales, en estereo a 44,1 kHz.
- Duracion configurable de hasta 120 segundos por clip.
- Generacion en 8 pasos de difusion, lo que reduce el coste computacional frente a samplers de mas pasos.
- Guiado sin clasificador (CFG) con prompt negativo y guiado proyectado adaptativo.
- Ejecucion en ONNX Runtime con backends CPU, CUDA y DirectML.
- Dos precisiones disponibles (fp16 e int8) para balancear calidad y velocidad.
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada; el modelo es exclusivamente texto-a-audio.

## Casos de uso

- Diseno de efectos de sonido para videojuegos: generar impactos, ambientes y foley a partir de descripciones, con clips de hasta 120 s y 44,1 kHz estereo, integrable en el pipeline de assets del estudio.
- Postproduccion de audio para video: crear efectos puntuales (puertas, pasos, clima) sin bancos de samples, usando el prompt negativo para evitar artefactos no deseados.
- Prototipado rapido en aplicaciones de escritorio: al ejecutarse con ONNX Runtime y DirectML, puede desplegarse en Windows sin PyTorch, generando clips de 30 s en torno a 0,73 s en CUDA fp16.
- Generacion interactiva en el navegador o en dispositivo: la version int8 (DiT de 560,5 MB) reduce el peso del grafo y permite inferencia en CPU o GPU integrada con latencia aceptable para previsualizaciones.
- Aplicaciones de accesibilidad: convertir descripciones textuales en senales sonoras para entornos educativos o de asistencia, con control de duracion mediante el parametro de segundos.
- Creacion de contenido para podcasts y audiolibros: insertar efectos de ambiente o transiciones generadas bajo demanda, manteniendo la licencia comunitaria para uso no comercial.
- Investigacion en generacion de audio: servir como referencia ONNX reproducible del pipeline oficial para comparar precisiones (fp16 vs int8) y estudiar el impacto de la cuantizacion en la fidelidad log-mel.

## Benchmarks y rendimiento

Los datos disponibles comparan cada build ONNX con el modelo original, segun la model card:

| Precision | Primer paso | Cos. de latentes | Log-mel (dB) | Decodificador (dB) | Tiempo por clip de 30 s (CUDA) |
|---|---|---|---|---|---|
| fp16 | 0,0014-0,0016 | 0,9987-0,9999 | 0,12-0,61 | 52-55 | 0,73 s |
| int8 | 0,017-0,022 | 0,9982-0,9995 | 0,28-0,91 | 52-55 | 0,80 s |
| Original (modo fp16 propio) | no disponible | no disponible | 0,27-0,45 | no disponible | no disponible |

No se han publicado resultados de benchmarks en la informacion disponible para metricas estandar como MMLU, HumanEval o GSM8K, que no aplican a un modelo de audio.

## Requisitos de hardware

- VRAM estimada: el grafo mayor es el DiT (920,8 MB en fp16, 560,5 MB en int8); sumando codificador de texto (564 MB) y decodificador (109,6 MB), el pico en fp16 ronda los 1,6 GB de pesos, mas activaciones y buffers de audio.
- GPU recomendadas: cualquier GPU con soporte CUDA para ONNX Runtime (por ejemplo, A100, H100, RTX 4090) o con DirectML en Windows; el modelo es lo bastante pequeno para GPUs de gama media.
- Cabe en GPU de consumo: si, incluidas tarjetas con 4-6 GB de VRAM; la version int8 reduce aun mas el requisito.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, DirectML) mediante el `pipeline.py` incluido; requiere numpy, onnxruntime u onnxruntime-gpu, y tokenizers.
- Latencia y throughput: 0,73 s por clip de 30 s en CUDA fp16 y 0,80 s en int8, segun la model card; no se documentan cifras para CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stable Audio 3 Small SFX ONNX (este) | DiT 0,46 B | Prompt 256 tokens; audio hasta 120 s | ONNX | Stability AI Community | Hugging Face |
| Stable Audio 3 Small SFX (original) | DiT 0,46 B | Prompt 256 tokens; audio hasta 120 s | PyTorch (safetensors) | Stability AI Community | Hugging Face |
| Stable Audio 3 Small Music ONNX | no disponible | no disponible | ONNX | Stability AI Community | Hugging Face (moonbox-dev) |

No se dispone de datos de rendimiento comparativo con otros modelos de generacion de efectos de sonido en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia Stability AI Community permite uso no comercial libre; el uso comercial requiere registro en Stability AI y queda prohibido para organizaciones con mas de 1 M USD de ingresos anuales, que necesitan licencia enterprise.
- Los resultados generados no pueden usarse para construir o mejorar otros modelos fundacionales.
- Es obligatorio mostrar "Powered by Stability AI" y conservar el archivo `NOTICE`.
- El codificador de texto T5Gemma esta sujeto a los Gemma Terms of Use, incluidas las restricciones de la seccion 3.2.
- No se documentan sesgos conocidos ni tasas de alucinacion para este modelo; al ser generativo, puede producir audio que no corresponda fielmente al prompt.
- La cobertura de idiomas del prompt no esta especificada, aunque el codificador subyacente es multilingue.
- La cuantizacion int8 introduce una degradacion medible en el primer paso y en la fidelidad log-mel (0,28-0,91 dB frente a 0,12-0,61 dB en fp16).
- El pipeline depende de numpy y ONNX Runtime; no se ofrece integracion con vLLM, llama.cpp ni TGI, que no aplican a este tipo de modelo.
- No hay informacion sobre el dataset de entrenamiento ni sobre el proceso de alineacion del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moonbox-dev/stable-audio-3-small-sfx-ONNX
- Modelo base: https://huggingface.co/stabilityai/stable-audio-3-small-sfx
- Modelo hermano de musica: https://huggingface.co/moonbox-dev/stable-audio-3-small-music-ONNX
- Libreria oficial: https://github.com/Stability-AI/stable-audio-3
- Licencia comunitaria: https://stability.ai/community-license
- Paper referenciado (arxiv:2605.17991): no disponible como enlace directo en la informacion proporcionada
