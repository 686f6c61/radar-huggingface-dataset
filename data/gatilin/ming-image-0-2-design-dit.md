# gatilin/ming-image-0.2-design-dit

## Resumen

Ming-Image-0.2-Design diffusion transformer es un repositorio derivado que contiene exclusivamente los cinco shards de pesos del transformer de difusion (DiT) del modelo inclusionAI/Ming-Image-0.2-Design, publicado por el usuario gatilin. No se trata de un modelo completo listo para usar, sino de una extraccion verificada de los pesos del componente DiT del pipeline original, con validacion de procedencia mediante hashes SHA-256 contra el espejo oficial de ModelScope y contra los hashes LFS de Hugging Face.

El modelo base describe un diffusion transformer de aproximadamente 6.150 millones de parametros (6.154.901.056 exactos en BF16) orientado a generacion de imagenes. Este repositorio aisla unicamente el DiT: no incluye el VAE, el modelo de lenguaje multimodal, el pipeline de condicionamiento texto/visual ni el scheduler, todos ellos necesarios para la generacion de extremo a extremo. Por tanto, su utilidad es de investigacion y auditoria de pesos, no de inferencia directa de imagenes.

La relevancia actual del repositorio reside en su rigor de procedencia y en el estudio comparativo controlado que incluye frente a la variante Design-Layer. El autor documenta una auditoria de formas (519 tensores con nombres y dimensiones coincidentes), un smoke test parcial por bloques y una comparacion de divergencia Jensen-Shannon de atencion sobre las 128 imagenes de COCO128, lo que lo convierte en material util para quienes investigan reproducibilidad y sensibilidad de pesos en modelos de difusion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (DiT) |
| Parametros totales | 6.154.901.056 (BF16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 y FP32 en la variante Layer) |
| Idiomas soportados | no disponible |
| Licencia | MIT (el transformer original porta cabecera Apache-2.0; se incluyen ambos textos) |
| Formato de pesos | safetensors (5 shards) |

## Arquitectura y entrenamiento

El componente es un diffusion transformer (DiT) de aproximadamente 6B parametros. La model card no detalla el numero de bloques, la dimension del modelo, el numero de cabezas de atencion ni la configuracion exacta de RoPE, aunque menciona embedders de parches y de timestep, bloques transformer con atencion y una capa final. El repositorio incluye un `shape_audit.json` que confirma que los 519 nombres y formas de tensores coinciden con la arquitectura oficial, pero no se publica el diagrama completo de hiperparametros.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens o imagenes vistas, ni sobre si hubo etapas de RLHF, DPO o ajuste fino preferencial. La model card unicamente documenta la procedencia de los pesos (revision `3538f4c311cf8f5256d631ddb7f47793f741aa2e` del modelo base) y los ficheros de implementacion tomados del repositorio Ming-Image en el commit `859376435bb8215184ee83cdb861ae61a65c3e71`. La validacion realizada es un smoke test parcial por bloques: se cargaron estrictamente los embedders de parche y timestep, el primer bloque transformer y la capa final, produciendo salida finita sobre una entrada sintetica diminuta con fase rotatoria identidad. El modelo completo no se cargo ni se ejecuto.

## Capacidades

- Generacion de imagenes condicionada por texto: capacidad teorica del modelo base, no verificada en este repositorio, que carece de pipeline de condicionamiento.
- Generacion de imagenes condicionada por vision: el modelo base es multimodal, pero este repositorio no incluye el codificador visual ni el pipeline.
- Extraccion y auditoria de pesos: el repositorio permite verificar la integridad de los tensores del DiT contra el modelo oficial.
- Comparacion de pesos entre variantes: incluye comparacion elemento a elemento de los 519 tensores compartidos con Design-Layer.
- Analisis de atencion controlada: proporciona mapas de calor token a token y metricas de divergencia Jensen-Shannon.
- Soporte de tool calling / function calling: no aplica (modelo de difusion de imagenes).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible en este repositorio.

## Casos de uso

- Auditoria de reproducibilidad de pesos: un investigador puede descargar los cinco shards y verificar los hashes SHA-256 contra el espejo oficial de ModelScope para confirmar que los pesos no han sido alterados, usando `extraction.json` como referencia.
- Estudio de sensibilidad de atencion entre variantes: el repositorio permite reproducir la comparacion de divergencia Jensen-Shannon sobre COCO128 entre Design y Design-Layer, util para analizar como pequenas diferencias de pesos afectan a los patrones de atencion en las capas 0, 14 y 29.
- Integracion en un pipeline propio de difusion: un equipo con su propio VAE, scheduler y condicionamiento texto/visual puede cargar el DiT mediante `load_dit(".")` y ensamblar un pipeline completo, siempre que disponga de los componentes restantes del proyecto Ming-Image.
- Desarrollo de tecnicas de cuantizacion: al disponer de los pesos en BF16 con formas verificadas, se puede experimentar con cuantizacion a 8 o 4 bits y medir el impacto en la atencion comparando contra el checkpoint original.
- Investigacion sobre atencion local en DiT: el protocolo de atencion local controlada (con fases rotatorias identidad y condicionamiento adaptativo a cero) sirve como banco de pruebas para estudiar el comportamiento de bloques aislados sin ejecutar una trayectoria de difusion completa.
- Formacion y docencia: el repositorio es un ejemplo didactico de buenas practicas de procedencia de modelos, incluyendo auditoria de formas, validacion por bloques y comparacion numerica documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de generacion (FID, CLIP score, etc.) en la informacion disponible. La unica metrica numerica publicada es la divergencia Jensen-Shannon de atencion controlada sobre COCO128:

| Capa (zero-indexed) | Divergencia JS media (nats) | Consistencia |
|---|---|---|
| 0 | 0.001341 | Orden mantenido en las 128 imagenes |
| 14 | 0.009269 | Orden mantenido en las 128 imagenes |
| 29 | 0.017440 | Orden mantenido en las 128 imagenes |

Estas cifras corresponden a un estudio de sensibilidad local con estados ocultos derivados de latentes VAE limpios y embedding de parches Design, no a una evaluacion de calidad de tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en BF16 requiere aproximadamente 12,3 GB solo para pesos, mas memoria para activaciones, VAE y condicionamiento; en la practica se recomienda un minimo de 24 GB para un pipeline funcional.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para el DiT aislado; para el pipeline completo con VAE y modelo de lenguaje multimodal se aconseja A100 80 GB o H100.
- Cabe en GPU de consumo: si, el DiT aislado en BF16 cabe en RTX 4090 (24 GB) y en RTX 3090 (24 GB), aunque el pipeline completo puede exceder esa memoria.
- Opciones de despliegue: el repositorio usa `diffusers` y un `component.py` con `load_dit`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplica a difusion). El proyecto original Ming-Image es la referencia para el pipeline completo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| gatilin/ming-image-0.2-design-dit (este) | 6.154.901.056 | no disponible | MIT | Hugging Face, 840 descargas | Solo DiT, sin VAE ni condicionamiento |
| gatilin/ming-image-0.2-design-layer-dit | no disponible (FP32) | no disponible | no disponible | Hugging Face | Variante Design-Layer con dos tensores de padding extra |
| inclusionAI/Ming-Image-0.2-Design | ~6B | no disponible | MIT | Hugging Face y ModelScope | Modelo base completo con pipeline |

No se dispone de datos de benchmarks comparativos de calidad entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no es un modelo funcional de generacion de imagenes: faltan VAE, modelo de lenguaje multimodal, pipeline de condicionamiento y scheduler.
- La validacion realizada es un smoke test parcial por bloques; el modelo completo no se ha cargado ni ejecutado, y no se ha probado generacion condicionada por texto ni evaluacion de precision.
- Las comparaciones de similitud en espacio de pesos no garantizan patrones de atencion coincidentes ni comportamiento downstream equivalente.
- La comparacion de atencion controlada no representa una trayectoria de difusion completa ni una evaluacion de calidad de tarea; COCO128 es un dataset de conveniencia.
- La licencia es MIT, pero el transformer original porta cabecera Apache-2.0; conviene revisar ambos textos antes de uso comercial.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma del modelo base en la informacion disponible.
- El autor del repositorio (gatilin) no es el desarrollador original (inclusionAI); la responsabilidad sobre los pesos recae en el proyecto upstream.
- No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gatilin/ming-image-0.2-design-dit
- Modelo base: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design
- Variante Design-Layer: https://huggingface.co/gatilin/ming-image-0.2-design-layer-dit
- Repositorio de implementacion Ming-Image: https://github.com/inclusionAI/Ming-Image
- Revision del modelo base: `3538f4c311cf8f5256d631ddb7f47793f741aa2e`
- Commit de implementacion: `859376435bb8215184ee83cdb861ae61a65c3e71`
