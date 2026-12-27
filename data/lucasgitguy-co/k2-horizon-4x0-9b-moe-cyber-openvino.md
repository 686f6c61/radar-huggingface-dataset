# Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-Cyber-OpenVINO

## Resumen

K2-Horizon-4x0.9B-MoE-Cyber-OpenVINO es una version cuantizada y exportada a formato OpenVINO IR del modelo Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-Cyber, un modelo de mezcla de expertos (MoE) con 4 expertos de 0,9B parametros orientado a generacion de texto en el dominio de ciberseguridad. Lo publica el usuario Lucasgitguy-co y la exportacion se realizo con optimum-intel, comprimiendo con NNCF y las utilidades de lvw-calibrate.

El paquete proporciona pesos en precision int8 e int4 (estos ultimos con cuantizacion AWQ y estimacion de escala calibrada over wikitext2) listos para ejecutarse sobre CPUs, GPUs y NPUs de Intel, asi como CPUs de Apple silicon mediante OpenVINO. Es relevante porque permite desplegar un modelo MoE de dominio ciberseguridad en hardware sin GPU dedicada, evitando la dependencia de CUDA y reduciendo la huella de memoria a 1,6 GB en int4.

La model card indica que el exportador no conoce la arquitectura `k2_horizon`, por lo que se reutilizan nombres de tensores de Mixtral (router softmax top-k sobre expertos SwiGLU), con una diferencia maxima de logit de 0,00003 respecto al codigo original. Los idiomas soportados y los detalles finos de contexto no estan documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con router softmax top-k sobre expertos SwiGLU, exportada bajo nombres de tensores de Mixtral |
| Parametros totales | 4 expertos de aproximadamente 0,9B parametros (segun nomenglatura 4x0.9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (pesos int8) e int4 (pesos int4 con NNCF AWQ + estimacion de escala, calibrado con wikitext2) |
| Idiomas soportados | ingles (segun tag `language: en`); no disponible informacion adicional |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (generado con optimum-intel) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE con 4 expertos de aproximadamente 0,9B parametros cada uno, y un router softmax top-k sobre expertos con SwiGLU, la misma estructura de enrutamiento que Mixtral. El exportador optimum-intel no reconoce el tipo `k2_horizon`, por lo que se ha realizado un mapeo de pesos a nombres de tensores de Mixtral; el autor documenta una diferencia maxima de logit de 0,00003 contra el codigo original, lo que indica que la equivalencia funcional se ha verificado.

Los datasets citados como fuente son Voidreaper2026/cybersec-master-dataset y Vyber07/cyber-security, lo que sugiere un enfoque de entrenamiento orientado al dominio ciberseguridad. La model card no detalla el numero de tokens de entrenamiento, la composicion completa del dataset, ni si se ha aplicado RLHF o DPO. El proceso de cuantizacion int4 usa AWQ con estimacion de escala y calibracion sobre wikitext2; el conjunto de calibracion, el held-out y los comandos estan en la carpeta `calibration/` del repositorio, y la carpeta `training/` documenta el entrenamiento y el proceso de fine-tuning del modelo base.

## Capacidades

- Generacion de texto en ingles orientada al ambito de ciberseguridad.
- Razonamiento y respuesta textual sobre contenido tecnico de seguridad, por el dominio de los datasets de entrenamiento.
- Despliegue en CPU, GPU y NPU de Intel, y en CPU de Apple silicon gracias a OpenVINO.
- Buen comportamiento de fidelidad tras cuantizacion: 95,7% de coincidencia de token top-1 respecto al modelo BF16 en la variante int8.
- Tool calling, function calling y uso como agente: no disponible en la informacion proporcionada.
- Capacidades multimodales y de vision: no disponible.
- Modo thinking o etiquetas think: no disponible.

## Casos de uso

- Clasificacion y triaje de alertas de seguridad en infraestructura on-premise: el modelo puede ejecutarse en CPUs Intel sin GPU dedicada gracias a OpenVINO IR, lo que encaja en entornos de seguridad con restricciones de hardware.
- Asistencia en analisis de documentos y guias de hardening: el modelo se ha entrenado sobre datasets de ciberseguridad, por lo que es adecuado para resumir o responder sobre procedimientos tecnicos de seguridad.
- Generacion de borradores de informes de vulnerabilidades: como modelo de texto pequeno y desplegable en local, permite redactar borradores de hallazgos sin enviar datos sensibles a servicios en la nube.
- Integracion en herramientas internas tipo copiloto para equipos SOC: la cuantizacion int4 reduce la huella a 1,6 GB en disco, permitiendo despliegue en portatiles o servidores modestos.
- Fine-tuning adicional sobre normativa o guias internas de seguridad: el repositorio documenta en `training/` como realizar el ajuste, partiendo de un modelo base ya especializado en dominio.
- Aplicaciones en Apple silicon (macOS con MLX/CPU) para analisis de seguridad en entornos de desarrollo locales, aprovechando la exportacion OpenVINO compatible con CPUs Apple.
- Evaluacion comparativa de cuantizaciones (int8 vs int4) en pipelines internos: la model card proporciona KLD y coincidencia top-1 que permiten decidir el compromiso tamano/calidad.

## Benchmarks y rendimiento

La model card incluye una tabla de calidad y velocidad medida el 2026-12-08 sobre la mitad final de 32 fragmentos de 512 tokens (8.160 tokens) del conjunto `calibration/heldout.txt`, comparando contra el modelo BF16 de referencia (commit `586b147`). Velocidad medida en Apple M4 con 16 GB, 128 tokens nuevos en modo greedy, OpenVINO en CPU.

| Variante | KLD medio | Percentil 99 | Coincidencia token top-1 | tok/s |
|---|---:|---:|---:|---:|
| OpenVINO int8 (CPU) | 0,0060 | 0,033 | 95,7% | 4,4 |
| OpenVINO int4 (CPU) | 0,0993 | 0,661 | 84,0% | 4,4 |

Como referencia del mismo autor, la tabla GGUF medida en el mismo texto con llama.cpp reporta Q4_K_M con KLD 0,0923 en modo plano y 0,0209 en modo dinamico. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- La exportacion int8 ocupa 2.934 MiB en disco y la int4 1.619 MiB; el repositorio completo ocupa 4,8 GB.
- Hardware soportado: CPUs, GPUs y NPUs de Intel, y CPUs de Apple silicon segun la model card.
- No se especifica una GPU dedicada recomendada (A100, H100, RTX 4090, etc.); el foco del paquete es OpenVINO en Intel y Apple silicon.
- Encaje en consumer hardware: si, al menos en CPUs Apple M4 con 16 GB segun las medidas de velocidad reportadas.
- Opciones de despliegue: OpenVINO mediante `optimum.intel.OVModelForCausalLM` (ejemplo en la model card) y utilidades lvw-calibrate para generar y calibrar cuantizaciones.
- Latencia y throughput medidos: 4,4 tok/s en ambos formatos (int8 e int4) sobre Apple M4 con 16 GB en modo greedy; no hay mediciones publicadas en GPUs Intel ni en NPU.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Notas |
|---|---|---|---|---|
| K2-Horizon-4x0.9B-MoE-Cyber-OpenVINO (este) | 4 expertos x ~0,9B | OpenVINO IR int8/int4 | Apache 2.0 | Cuantizacion NNCF, foco Intel/Apple CPU |
| K2-Horizon-4x0.9B-MoE-Cyber (base BF16) | 4 expertos x ~0,9B | PyTorch/safetensors | Apache 2.0 | Referencia de calidad, requiere mas memoria |
| K2-Horizon-4x0.9B-MoE-Cyber-GGUF | 4 expertos x ~0,9B | GGUF (Q4_K_M y variantes) | Apache 2.0 | Medido con llama.cpp; KLD 0.0923 / 0.0209 dinamico |
| No disponible | no disponible | no disponible | no disponible | No se dispone de comparativa con modelos de otras familias |

## Limitaciones y advertencias

- El modelo es un proyecto de usuario individual (Lucasgitguy-co) con 34 descargas y 0 likes en el momento de la ficha: no existe validacion externa ni evaluacion independiente.
- La cuantizacion int4 degrada notablemente la fidelidad (KLD 0,0993 y coincidencia top-1 del 84%) frente a int8 (KLD 0,0060, 95,7%): en aplicaciones sensibles conviene preferir int8.
- El modelo solo tiene documentado ingles; el rendimiento en otros idiomas no esta contrastado.
- No se documentan longitudes de contexto, ventana de contexto ni detalles de tokenizador en la informacion disponible.
- Riesgo de alucinacion propio de un modelo pequeno (~4 expertos x 0,9B) especializado en un dominio tecnico; requiere validacion humana en produccion.
- El proceso de exportacion depende de un mapeo a nombres de tensores de Mixtral; aunque la diferencia de logits es minima (3e-5), futuras actualizaciones de optimum-intel podrian requerir revalidado.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los datos de entrenamiento (Voidreaper2026/cybersec-master-dataset, Vyber07/cyber-security) por si sus terminos imponen restricciones adicionales.
- No se dispone de benchmarks estandar (MMLU, HumanEval, GSM8K): solo se reporta KLD y coincidencia top-1.

## Enlaces

- Repositorio Hugging Face (OpenVINO): https://huggingface.co/Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-Cyber-OpenVINO
- Modelo base BF16: https://huggingface.co/Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-Cyber
- Repositorio de cuantizacion GGUF: https://huggingface.co/Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-Cyber-GGUF
- Herramienta de calibracion lvw-calibrate: https://github.com/Gitguy268/lvw-calibrate
- Script de evaluacion y bench-sweep: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
- Dataset Voidreaper2026/cybersec-master-dataset: https://huggingface.co/datasets/Voidreaper2026/cybersec-master-dataset
- Dataset Vyber07/cyber-security: https://huggingface.co/datasets/Vyber07/cyber-security
