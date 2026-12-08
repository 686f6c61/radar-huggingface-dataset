# biohub/ESMFold2.1

## Resumen

ESMFold2.1 es un modelo de prediccion de estructura de proteinas desarrollado por Biohub (antiguamente parte del ecosistema ESM de Meta). Predice estructuras tridimensionales de proteinas a resolucion atomica directamente a partir de la secuencia de aminoacidos, con la particularidad de que tambien puede plegar complejos multimoleculares que incluyen ADN, ARN, ligandos de molecula pequena y aminoacidos modificados. Esto lo diferencia de la primera generacion ESMFold, limitada a proteinas.

La version 2.1 es una actualizacion correctiva: los cabezales de confianza (confidence heads) se reentrenaron para corregir las puntuaciones pLDDT excesivamente altas que la version 2.0 asignaba a regiones de proteinas desordenadas (issue #434 del repositorio). Todos los pesos fuera del cabezal de confianza son identicos a los de ESMFold2, y comparte arquitectura y API de inferencia con su predecesor.

El modelo tiene 6.579.755.843 parametros (aproximadamente 6,58 mil millones) y un repositorio de 26,3 GB en formato safetensors. Se distribuye bajo licencia MIT, lo que facilita su uso comercial, y se integra en la libreria `transformers` mediante codigo personalizado. Existe una variante "Fast" optimizada para inferencia que no acepta condicionamiento por MSA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ESMFold2 (transformer de plegamiento con modulo de difusion; codigo personalizado en `transformers.models.esmfold2`) |
| Parametros totales | 6.579.755.843 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende de la longitud de la secuencia de entrada; no se especifica limite) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (la salida es estructural, no linguistica; el modelo no genera texto) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Entrada | Secuencia de aminoacidos; opcionalmente MSA |
| Salida | Coordenadas 3D all-atom, pLDDT, pAE, pTM, ipTM, distogramas opcionales |
| Fecha de corte de datos | Septiembre de 2021 |

## Arquitectura y entrenamiento

ESMFold2 es un modelo de plegamiento de proteinas que combina un codificador de secuencia con un modulo de difusion para generar coordenadas atomicas. A diferencia de AlphaFold3, que depende de MSA, ESMFold2 puede operar en modo single-sequence (solo secuencia) o condicionado por MSA para mayor precision en objetivos dificiles. La variante Fast es exclusivamente single-sequence y esta optimizada para inferencia. El modelo produce estructuras all-atom (esqueleto y cadenas laterales) y metricas de confianza calibradas: pLDDT, pAE, pTM e ipTM.

El entrenamiento cubre datos hasta septiembre de 2021. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables a un modelo estructural). La innovacion principal respecto a ESMFold es la capacidad de plegar complejos multimoleculares (proteinas, ADN, ARN con residuos modificados y ligandos de molecula pequena) en una sola pasada, y la posibilidad de mejorar el rendimiento en tiempo de inferencia aumentando el numero de pasos de muestreo o de muestras de difusion, especialmente en complejos antigeno-anticuerpo. La version 2.1 corrige la calibracion de confianza en regiones desordenadas sin alterar el resto de pesos.

## Capacidades

- Prediccion de estructura 3D all-atom de proteinas a partir de secuencia.
- Plegamiento de complejos multimoleculares: proteinas, ADN, ARN (con residuos modificados) y ligandos de molecula pequena simultaneamente.
- Condicionamiento opcional por MSA para mejorar la precision en objetivos dificiles (solo en ESMFold2.1, no en la variante Fast).
- Estimacion de confianza calibrada: pLDDT, pAE, pTM e ipTM, con correccion en 2.1 para regiones desordenadas.
- Prediccion opcional de distogramas para analisis estructural detallado.
- Soporte de aminoacidos modificados y ligandos via CCD (Chemical Component Dictionary).
- Mejora del rendimiento mediante compute en tiempo de inferencia (mas pasos de muestreo, mas muestras de difusion).
- API de inferencia en Python (`esm` PyPI) y via Biohub Platform API.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes conversacionales.

## Casos de uso

- Prediccion de estructura de proteinas individuales: dado un identificador o secuencia (por ejemplo, ubiquitina 1UBQ), el modelo devuelve coordenadas 3D y metricas de confianza en una sola llamada, util para anotacion rapida en pipelines de biologia estructural.
- Plegamiento de complejos proteina-ligando para cribado virtual: al aceptar `LigandInput` con codigos CCD, permite evaluar la union de cofactores o farmacos candidatos a proteinas diana, como en el ejemplo de HhaI metiltransferasa con SAH.
- Prediccion de complejos proteina-ADN/ARN: soporta entradas de ADN y ARN con modificaciones (por ejemplo, 5-fluoro-2'-desoxicitidina), adecuado para estudios de regulacion genica y complejos nucleoproteicos.
- Prediccion de complejos antigeno-anticuerpo: la model card indica que ESMFold2 iguala o supera a AlphaFold3 en el benchmark de complejos antigeno-anticuerpo y que el compute en inferencia mejora notablemente estos resultados, relevante para diseno de anticuerpos.
- Diseno de proteinas: al combinar prediccion de estructura con metricas de confianza calibradas, sirve como componente de evaluacion en bucles de diseno computacional de proteinas.
- Analisis de dinamica molecular: la prediccion de distogramas y metricas pAE permite obtener restricciones estructurales para simulaciones de dinamica molecular.
- Integracion en plataformas en la nube: mediante Biohub Platform API o el cliente `esmfold2_client`, se puede desplegar como servicio en pipelines bioinformaticos sin gestionar GPU propia.

## Benchmarks y rendimiento

La model card menciona evaluacion en FoldBench frente a modelos de prediccion de estructura single-sequence y basados en MSA, e indica que ESMFold2 iguala o supera a AlphaFold3 en prediccion de complejos antigeno-anticuerpo, complejos proteina-proteina y el benchmark Runs N' Poses. Sin embargo, no se proporcionan cifras numericas concretas en la informacion disponible (las figuras referenciadas no incluyen valores textuales).

| Benchmark | Resultado | Comparacion |
|---|---|---|
| FoldBench (antigeno-anticuerpo) | no disponible (supera o iguala a AlphaFold3 segun la model card) | AlphaFold3 |
| FoldBench (complejo proteina-proteina) | no disponible (supera o iguala a AlphaFold3 segun la model card) | AlphaFold3 |
| Runs N' Poses | no disponible (supera o iguala a AlphaFold3 segun la model card) | AlphaFold3 |

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 6,58 mil millones de parametros en precision completa (fp32) se requeririan aproximadamente 26 GB solo para pesos; en fp16/bf16 unos 13 GB, mas memoria para activaciones y pasos de difusion.
- GPU recomendadas: el ejemplo de la model card usa `device="cuda"` y `device_map="auto"`; se recomienda GPU con al menos 24-40 GB de VRAM para complejos grandes (A100, H100, RTX 4090/A6000).
- Cabe en GPU consumer: probablemente en RTX 4090 (24 GB) en precision reducida para proteinas individuales; para complejos multimoleculares grandes puede requerir mas memoria.
- Opciones de despliegue: libreria `esm` (PyPI), `transformers` con codigo personalizado, Biohub Platform API. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo estructural).
- Latencia y throughput: no disponibles. El rendimiento depende de `num_loops`, `num_sampling_steps` y `num_diffusion_samples`; aumentar estos parametros mejora la calidad a costa de mas compute.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ESMFold2.1 (este) | 6,58 B | no disponible | MIT | Hugging Face, Biohub API | Plegado all-atom multimolecular, MSA opcional |
| ESMFold2.1-Fast | no disponible | no disponible | MIT | Hugging Face | Single-sequence, optimizado para inferencia |
| AlphaFold3 | no disponible | no disponible | no disponible | no disponible | Referencia en la model card; superado o igualado en varios benchmarks |
| ESMFold (1.ª gen.) | no disponible | no disponible | no disponible | no disponible | Solo proteinas, sin moleculas pequenas ni acidos nucleicos |

## Limitaciones y advertencias

- La version 2.0 presentaba pLDDT excesivamente alto en regiones desordenadas; 2.1 corrige el cabezal de confianza, pero conviene validar la calibracion en el dominio de aplicacion.
- Riesgo de alucinacion estructural: como todo modelo predictivo, puede generar conformaciones plausibles pero incorrectas; las metricas de confianza deben interpretarse con cautela.
- Fecha de corte de datos: septiembre de 2021; no incorpora informacion estructural posterior.
- La variante Fast no acepta MSA, lo que reduce la precision en objetivos dificiles.
- Licencia MIT permite uso comercial, pero el archivo `THIRD_PARTY_NOTICE.md` del repositorio puede contener condiciones adicionales de terceros que conviene revisar.
- Modelo especializado en biologia estructural: no es un modelo de lenguaje, no soporta tool calling ni agentes conversacionales, y su unico idioma declarado es "en" (sin relevancia linguistica real).
- No se detallan sesgos, composicion del dataset ni limitaciones de contexto; la informacion disponible es limitada en esos aspectos.

## Enlaces

- Hugging Face: https://huggingface.co/biohub/ESMFold2.1
- Variante Fast: https://huggingface.co/biohub/ESMFold2.1-Fast
- Paper (bioRxiv): https://www.biorxiv.org/content/10.64898/2026.06.03.729735
- Repositorio GitHub: https://github.com/Biohub/esm
- Aviso de terceros (licencia): https://github.com/Biohub/esm/blob/main/THIRD_PARTY_NOTICE.md
- Issue de calibracion pLDDT: https://github.com/Biohub/esm/issues/434
- Biohub Platform: https://biohub.ai/
- API keys: https://biohub.ai/developer-console/api-keys
- Benchmark Runs N' Poses: https://www.biorxiv.org/content/10.1101/2025.02.03.636309v1
- Estructura PDB 1MHT: https://www.rcsb.org/structure/1MHT
