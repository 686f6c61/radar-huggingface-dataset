# Min275/mRNAgent-GFP-CDS-RL

## Resumen

mRNAgent-GFP-CDS-RL es un actor de política PPO especializado en el diseño de secuencias codificantes (CDS) de ARN mensajero condicionadas a la proteína fluorescente verde (GFP). Lo publica el usuario Min275 como parte del proyecto mRNAgent, y deriva del modelo base mRNAgent (Min275/mRNAgent), un modelo de lenguaje entrenado sobre secuencias de ARN. El checkpoint corresponde al paso 271.872 de un entrenamiento de refuerzo con PPO sobre una cabeza multiobjetivo, del que se ha extraído únicamente el actor de inferencia.

El modelo resuelve un problema muy concreto: dada una proteína diana (en este caso una GFP de 238 residuos), generar una secuencia de nucleótidos que la codifique respetando las restricciones de codones sinónimos. No es un modelo de propósito general ni un generador de texto natural: su espacio de salida es el alfabeto de ARN y su utilidad está acotada al pipeline de diseño génico del proyecto mRNAgent.

Con 75,8 millones de parámetros y un repositorio de 0,3 GB, es un modelo pequeño que cabe en cualquier GPU de consumo. Su relevancia es de nicho: sirve como referencia reproducible para investigadores que quieran estudiar o reutilizar el actor de CDS del proyecto, no como herramienta lista para producción sin el resto del pipeline (política de UTR, script de generación con restricciones de codones).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con arquitectura personalizada (código incluido en el repositorio, requiere `trust_remote_code`); tag `mrna_lm` |
| Parámetros totales | 75.802.751 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors, presumiblemente fp32/fp16) |
| Idiomas soportados | no aplica (modelo de secuencias de ARN, no de lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un actor PPO extraído de un checkpoint MultiHead PPO (`multihead_ppo_step271872.pt`) del proyecto mRNAgent. La arquitectura es un transformer de lenguaje adaptado a secuencias de ARN, con código personalizado incluido en el repositorio; la model card no detalla el número de capas, dimensión oculta ni mecanismo de atención. El checkpoint publicado contiene solo los pesos del actor de inferencia (prefijo `lm_model.*`) y excluye las cabezas de valor, el estado PopArt, el estado RND y los optimizadores, por lo que sirve para inferencia pero no para reanudar el entrenamiento PPO.

El entrenamiento parte del modelo base mRNAgent (etiquetado en la card como mRNAgent PT), un modelo preentrenado sobre secuencias de ARN, y se afina mediante refuerzo (PPO) con una recompensa orientada a generar CDS que codifiquen la proteína GFP de 238 residuos. La model card no especifica el volumen de datos de entrenamiento, la composición del dataset ni los detalles de la función de recompensa. La generación correcta requiere aplicar restricciones de codones sinónimos mediante el script `cds_gen.py` del repositorio; llamar a `generate()` directamente puede producir secuencias que no codifiquen la proteína diana.

## Capacidades

- Generación de secuencias codificantes (CDS) de ARN condicionadas a una proteína diana, en este caso GFP de 238 residuos.
- Diseño de codones sinónimos: con el script adecuado, mantiene la traducción a la proteína especificada.
- Inferencia como modelo causal estándar vía `AutoModelForCausalLM` con `trust_remote_code=True`.
- Integración en el pipeline mRNAgent junto con la política de UTR publicada por separado (mRNAgent GFP UTR RL).
- No soporta tool calling, function calling, agentes, visión, audio ni capacidades multilingües de lenguaje natural.
- No dispone de modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Diseño de CDS para GFP en laboratorio: generar candidatos de secuencia nucleotídica que traduzcan a la proteína GFP de referencia, usando el script `cds_gen.py` para imponer restricciones de codones sinónimos.
- Optimización de codones para expresión heteróloga: explorar variantes sinónimas de un CDS que mantengan la secuencia proteica pero alteren el uso de codones, como punto de partida para experimentos de expresión.
- Investigación en diseño generativo de ARN: usar el actor como referencia reproducible en estudios sobre RL aplicado a secuencias biológicas, comparando políticas PPO sobre el mismo modelo base.
- Construcción de pipelines de diseño de ARNm completos: combinar este actor de CDS con la política de UTR (mRNAgent GFP UTR RL) para ensamblar constructos de longitud completa en el flujo del proyecto.
- Docencia y reproducción de resultados: el checkpoint en el paso 271.872 permite reproducir la configuración de generación comprometida en el repositorio sin reentrenar.
- Filtrado y priorización de candidatos: generar lotes de CDS y pasarlos a validación in silico (traducción, codón de parada, integridad del constructo) antes de cualquier síntesis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas cuantitativas de expresión, estabilidad ni tasas de éxito de traducción.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,3-0,6 GB en fp32/fp16 para 75,8 M de parámetros; menos de 0,5 GB en cuantizaciones de 8 bits.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; no requiere A100 ni H100.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para lotes pequeños.
- Opciones de despliegue: `transformers` (versión 4.56.1 según la card) con `trust_remote_code=True`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y la arquitectura personalizada probablemente requiera adaptaciones para esos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mRNAgent-GFP-CDS-RL | 75,8 M | no disponible | Diseño de CDS condicionado a proteína | no disponible | Hugging Face |
| mRNAgent (base) | no disponible | no disponible | Modelo de lenguaje de ARN preentrenado | no disponible | Hugging Face |
| mRNAgent GFP UTR RL | no disponible | no disponible | Diseño de UTR condicionado | no disponible | Hugging Face |

No se dispone de información sobre modelos comparables de otros proyectos en la documentación proporcionada.

## Limitaciones y advertencias

- Las puntuaciones generadas por el modelo no constituyen evidencia experimental de expresión ni de estabilidad; es obligatorio validar la traducción del CDS, el codón de parada y el constructo completo antes de cualquier uso experimental.
- Llamar a `generate()` sin las restricciones de codones sinónimos puede producir secuencias que no codifiquen la proteína diana.
- El checkpoint no permite reanudar el entrenamiento PPO: carece de cabezas de valor, estado PopArt, RND y optimizadores.
- No ensambla por sí solo un ARNm de longitud completa; requiere la política de UTR publicada por separado.
- Licencia no especificada: no hay garantía de uso comercial y conviene contactar con el autor antes de cualquier despliegue productivo.
- Requiere `trust_remote_code=True` y ejecución de código Python personalizado incluido en el repositorio; debe revisarse antes de habilitarlo.
- Modelo de nicho con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni evidencia de robustez fuera del pipeline original.
- No soporta idiomas naturales ni tareas de texto general; cualquier uso fuera del diseño de CDS de ARN queda fuera de su ámbito previsto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Min275/mRNAgent-GFP-CDS-RL
- Modelo base mRNAgent: https://huggingface.co/Min275/mRNAgent
- Política de UTR: https://huggingface.co/Min275/mRNAgent-GFP-UTR-RL
- Repositorio del proyecto mRNAgent: https://github.com/HanLab-HIM/mRNAgent
- Configuración de generación GFP CDS: https://github.com/HanLab-HIM/mRNAgent/blob/master/mRNA_RL/conf/cds_ppo/gen_config.yaml
- Script de generación de CDS: https://github.com/HanLab-HIM/mRNAgent/blob/master/mRNA_RL/CDS_RL/scripts/cds_gen.py
