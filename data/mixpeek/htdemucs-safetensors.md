# Mixpeek/htdemucs-safetensors

## Resumen

`Mixpeek/htdemucs-safetensors` es una conversion a formato safetensors del modelo Hybrid Transformer Demucs (htdemucs) desarrollado por Meta AI Research, publicado por el usuario Mixpeek. Se trata de un modelo de separacion de fuentes musicales que toma una mezcla estereo a 44,1 kHz y la descompone en cuatro pistas: bateria, bajo, otros instrumentos y voz. El problema que resuelve es la separacion de audio en produccion, masterizacion, remezclas y analisis musical.

La relevancia de esta ficha concreta es de seguridad y portabilidad: el paquete original de Demucs almacena el state dict en un `.th` que requiere pickle para cargarse, mientras que esta version lo guarda en safetensors, un formato sin ejecucion de codigo arbitrario al deserializar. Los tensores son los originales sin modificar (mismos nombres, formas, dtypes y valores), con 533 tensores en float16.

El repositorio ocupa aproximadamente 0,1 GB y se distribuye bajo licencia MIT. No es un modelo de lenguaje: no tiene parametros de contexto, no procesa texto ni tiene capacidades de razonamiento, tool calling o agentes. Cualquier evaluacion debe hacerse en terminos de calidad de separacion de audio, no de benchmarks de LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid Transformer Demucs (htdemucs): red hibrida de dominio temporal y espectral con capas transformer |
| Parametros totales | no disponible (el repo contiene 533 tensores en float16; el numero exacto de parametros no se indica) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de audio; segmento de procesado configurable via `segment` en `htdemucs.json`) |
| Tipos de cuantizacion | float16 (dtype original de los tensores); no se han publicado otras cuantizaciones |
| Idiomas soportados | no disponible (no es un modelo de texto; el audio de entrada es estereo a 44,1 kHz) |
| Licencia | MIT |
| Formato de pesos | safetensors (`htdemucs.safetensors`) mas configuracion JSON (`htdemucs.json`) |

## Arquitectura y entrenamiento

El modelo corresponde a la arquitectura Hybrid Transformer Demucs descrita en el paper "Hybrid Transformers for Music Source Separation" (arXiv:2211.08553). Combina un encoder/decoder de dominio temporal con un procesado en dominio tiempo-frecuencia y capas de atencion de tipo transformer, lo que permite modelar dependencias de largo alcance en la senal musical. La salida son cuatro stems: `drums`, `bass`, `other` y `vocals`.

Esta publicacion concreta no ha sido reentrenada, podada ni recuantizada: es una conversion directa del fichero upstream `955717e8-8726e21a.th` (sha256 `8726e21a993978c7ba086d3872e7608d7d5bfca646ca4aca459ffda844faa8b4`). Los argumentos del constructor de la clase se extrajeron a `htdemucs.json` y el state dict a `htdemucs.safetensors` (sha256 `d3cb2f212d0652945fd033c26e1fbfdf9b6fbb9087aa6104def87f08b1016a81`). No se dispone de informacion sobre el numero de tokens, composicion del dataset de entrenamiento ni si se aplico RLHF/DPO, ya que el modelo se entreno originalmente por Meta AI Research y esos detalles pertenecen al paper original, no a esta ficha.

## Capacidades

- Separacion de fuentes musicales en cuatro stems (bateria, bajo, otros, voz) a partir de una mezcla estereo de 44,1 kHz.
- Carga sin pickle mediante safetensors, lo que reduce el riesgo de ejecucion de codigo arbitrario al deserializar pesos.
- Compatibilidad con la API de Demucs: tras cargar el state dict en `HTDemucs`, se invoca `demucs.apply.apply_model(model, mix)` como con el modelo upstream.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, audio de salida ni otras capacidades especiales mas alla de la separacion de audio.

## Casos de uso

- Remezcla y produccion musical: extraer la pista de voz o de bateria de una mezcla estereo para reutilizarla en una nueva version, practicar karaoke o crear versiones instrumentales. El modelo genera los cuatro stems de forma conjunta, lo que evita artefactos de separacion independiente.
- Masterizacion y restauracion: aislar el bajo o la bateria para analizar balance tonal, aplicar procesado especifico por stem o corregir problemas de mezcla sin acceso a las pistas originales.
- Analisis musical y musicologia computacional: obtener stems separados para transcribir lineas de bajo, detectar patrones ritmicos de bateria o estudiar la estructura armonica de la parte "other".
- Catalogacion y busqueda de audio: generar representaciones separadas por stem para indexar contenido musical (por ejemplo, detectar presencia de voz o estimar densidad instrumental) en pipelines de busqueda.
- Entrenamiento de modelos downstream: usar los stems como pseudo-etiquetas para entrenar clasificadores de genero, detectores de instrumentos o sistemas de transcripcion automatica.
- Despliegue seguro en entornos restringidos: al cargarse desde safetensors sin pickle, el modelo es adecuado para servidores donde no se permite ejecutar codigo arbitrario al deserializar pesos, integrándose en servicios de procesado de audio bajo demanda.
- Prototipado en investigacion: servir como linea base reproducible para comparar tecnicas de separacion, dado que los tensores son identicos a los del modelo original de Meta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La ficha no incluye metricas SDR, SIR ni SAR del modelo, y el paper original (arXiv:2211.08553) no se ha proporcionado como fuente de datos verificables en esta busqueda. No se deben asumir cifras de rendimiento sin consultar el paper o reproducir la evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa aproximadamente 0,1 GB en float16, por lo que el modelo es pequeno y cabe con holgura en GPU consumer. La memoria real depende del segmento de audio configurado en `htdemucs.json`.
- GPU recomendadas: cualquier GPU con soporte CUDA y al menos unos pocos GB de VRAM; no se especifican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU consumer: si, dado el tamano del repositorio (0,1 GB) y el dtype float16; no se detallan modelos concretos.
- Opciones de despliegue: carga directa con la libreria `demucs` y `safetensors.torch.load_file`, segun el ejemplo de la model card; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de audio).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mixpeek/htdemucs-safetensors | Separacion de audio (htdemucs) | no disponible (533 tensores float16) | no aplica | MIT | Hugging Face |
| htdemucs upstream (Meta) | Separacion de audio (htdemucs) | no disponible | no aplica | MIT | Repositorio Demucs / dl.fbaipublicfiles.com |
| Demucs v3 / v4 (otras variantes) | Separacion de audio | no disponible | no aplica | MIT | Repositorio Demucs |

La diferencia principal frente al modelo upstream es el formato de pesos: safetensors frente a `.th` con pickle. No se dispone de datos comparativos de calidad de separacion (SDR/SIR/SAR) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser un modelo de audio, el sesgo relevante seria el dominio musical del dataset de entrenamiento (posible peor rendimiento en generos poco representados), pero no se aportan datos.
- Riesgo de alucinacion: no aplica en el sentido de LLM, pero la separacion puede introducir artefactos o "sangrado" entre stems cuando las fuentes se solapan espectralmente.
- Limitaciones de contexto o idioma: no aplica a texto; la entrada debe ser estereo a 44,1 kHz. No se especifican limitaciones de duracion mas alla del segmento configurable.
- Restricciones de licencia para uso comercial: licencia MIT, permite uso comercial con atribucion y conservacion del aviso de copyright. Es la misma licencia que Demucs.
- Caveats para produccion: el modelo no se ha reentrenado ni validado en esta conversion; los tensores son identicos a los originales, pero la carga requiere reconstruir `HTDemucs` con los argumentos de `htdemucs.json` y convertir los tensores a float32 antes de `load_state_dict`. No hay pipeline declarado en Hugging Face ni idiomas declarados, lo que puede afectar a integraciones automaticas. No se han publicado benchmarks en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/Mixpeek/htdemucs-safetensors
- Repositorio Demucs (Meta): https://github.com/facebookresearch/demucs
- Paper: https://arxiv.org/abs/2211.08553
- Fichero upstream: https://dl.fbaipublicfiles.com/demucs/hybrid_transformer/955717e8-8726e21a.th
