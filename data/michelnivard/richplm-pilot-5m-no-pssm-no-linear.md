# MichelNivard/RichPLM-Pilot-5M-no-PSSM-no-linear

## Resumen

RichPLM-Pilot-5M-no-PSSM-no-linear es un checkpoint de investigación de un modelo de lenguaje de proteínas (protein language model) desarrollado por Michel Nivard, entrenado con enmascaramiento de residuos (masked language modeling, MLM) sobre secuencias de aminoácidos de UniRef30. Se trata de una ablación dentro de la familia RichPLM: en concreto, esta variante omite los objetivos de perfil evolutivo (PSSM y perfiles evolutivos) y la capa lineal de salida, conservando únicamente el objetivo MLM junto con objetivos auxiliares estructurales (3Di observado, CS219, log-distancia global y log-distancia de largo alcance).

El modelo emplea un encoder exclusivamente de aminoácidos con 16 capas, 12 cabezas de atención y anchura oculta de 768, lo que sitúa el número de parámetros en el orden de decenas de millones (el nombre del checkpoint indica "5M", aunque el dato exacto de parámetros no está disponible en la información proporcionada). El repositorio ocupa 13,3 GB, lo que sugiere que incluye pesos, checkpoints intermedios y datos de entrenamiento archivados.

Su relevancia es metodológica: forma parte de un estudio de ablación para medir la contribución de distintos objetivos de entrenamiento en la representación de proteínas. No es un modelo listo para producción ni validado clínicamente, sino una pieza de investigación reproducible con código público en el repositorio RichPLM-HF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (16 capas, 12 cabezas de atención, anchura oculta 768) |
| Parametros totales | No disponible (el nombre del checkpoint indica "5M") |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en PyTorch `.pt`) |
| Idiomas soportados | No aplica (secuencias de aminoácidos) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`final.pt`) |

## Arquitectura y entrenamiento

El modelo es un encoder Transformer de tipo BERT con 16 capas, 12 cabezas de atención y dimensión oculta 768. La entrada es exclusivamente la secuencia de aminoácidos; todos los objetivos auxiliares (3Di observado, CS219, log-distancia global y log-distancia de largo alcance) se emplean únicamente durante el entrenamiento y no como entradas en inferencia. Esta variante concreta omite los dos objetivos de perfil evolutivo (PSSM y perfiles evolutivos) y la capa lineal asociada, de ahí el sufijo "no-PSSM-no-linear".

El entrenamiento usó la semilla 7, con un millón de representantes y una continuación sobre cuatro millones adicionales sin cribado adicional de similitud de secuencia. Los datos provienen de los conjuntos UniRef30 de aminoácidos, 3Di, CS219 y coordenadas Cα, junto con perfiles evolutivos, ambos publicados por el mismo autor en Hugging Face. El pipeline de preparación muestreó y recortó proteínas, tokenizó residuos y alineó las etiquetas disponibles con las filas seleccionadas. No se menciona RLHF, DPO ni decodificación especulativa.

## Capacidades

- Modelado de lenguaje enmascarado (MLM) sobre secuencias de aminoácidos: predicción de residuos enmascarados.
- Representaciones contextuales de proteínas a partir de secuencia, útiles como encoder para tareas posteriores.
- Aprendizaje multitarea durante el entrenamiento con objetivos estructurales auxiliares (3Di, CS219, distancias), aunque no se exponen como salidas en inferencia.
- No dispone de soporte de tool calling, agentes, visión, audio ni capacidades multilingües.
- No es un modelo generativo de texto ni un asistente conversacional.

## Casos de uso

- Investigación en representaciones de proteínas: usar el encoder para extraer embeddings por residuo o por proteína y evaluar cómo cambian al eliminar objetivos de perfil evolutivo frente a otras variantes de RichPLM.
- Predicción de residuos enmascarados como benchmark interno: evaluar el MLM sobre el panel de validación fijo de 36.136 sitios enmascarados en 1.302 proteínas para comparar ablaciones.
- Inicialización para fine-tuning en tareas estructurales: partir de los pesos del encoder y añadir cabezas específicas (predicción de contacto, clasificación de familias) en pipelines de investigación.
- Estudio de ablación reproducible: el repositorio incluye el código de entrenamiento en `source/` y el cargador de PyTorch en `model.py`, lo que permite reproducir o extender el experimento con la semilla 7.
- Análisis de la contribución de objetivos auxiliares: comparar esta variante "no-PSSM-no-linear" con las variantes que sí incluyen perfiles evolutivos para cuantificar su impacto en la validación.
- Docencia y prototipado en bioinformática: servir como ejemplo mínimo de encoder de proteínas con objetivos multitarea para cursos o talleres de aprendizaje profundo aplicado a biología.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona únicamente un panel de validación de 36.136 sitios enmascarados fijos en 1.302 proteínas, con resultados de una sola semilla, pero no se proporcionan métricas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; con 16 capas y anchura 768, un encoder de este tipo suele caber en GPU consumer de 8-16 GB en precisión completa o mixta, aunque el dato exacto de parámetros no está confirmado.
- GPU recomendadas: no disponible. Por tamaño, cabría esperar que funcione en RTX 3090, RTX 4090 o GPUs de datacenter (A100, H100) sin problemas, pero no hay datos publicados.
- Cabe en GPU consumer: probablemente sí, dado el tamaño reducido del encoder, aunque no está verificado en la información disponible.
- Opciones de despliegue: carga mediante el `model.py` del repositorio RichPLM-HF con PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y al no ser un modelo de texto estándar no son directamente aplicables.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RichPLM-Pilot-5M-no-PSSM-no-linear | No disponible (nombre indica 5M) | No disponible | No disponible | Hugging Face (checkpoint de investigación) |
| ESM-2 (Meta) | 8M a 15B según variante | Hasta 1.022 tokens en variantes grandes | MIT (según variante) | Hugging Face |
| ProtBERT (Rostlab) | ~420M | 512 tokens | MIT | Hugging Face |

La comparativa es orientativa: no se dispone de datos de rendimiento de este checkpoint frente a ESM-2 o ProtBERT en la información proporcionada, y las cifras de parámetros y contexto de las alternativas son las habitualmente publicadas por sus autores, no verificadas en esta búsqueda.

## Limitaciones y advertencias

- Checkpoint de investigación: la model card indica explícitamente que no ha sido validado para uso clínico.
- Resultados de una sola semilla (semilla 7) sobre un panel de validación fijo; las comparaciones deben interpretarse con cautela.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- No es un modelo de propósito general: no genera texto, no soporta tool calling ni agentes, y no tiene capacidades multilingües.
- Los objetivos auxiliares solo se usan en entrenamiento; en inferencia únicamente se obtiene la salida MLM o representaciones del encoder.
- El repositorio de 13,3 GB incluye artefactos de entrenamiento y checkpoints, no solo pesos finales; hay que seleccionar `ablation/second/final.pt` para inferencia.
- Riesgo de alucinación no aplica en el sentido habitual, pero las predicciones de residuos enmascarados pueden ser incorrectas en regiones sin homología suficiente.
- Sesgos desconocidos: no hay análisis publicado de sesgos de composición del dataset UniRef30 en esta variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MichelNivard/RichPLM-Pilot-5M-no-PSSM-no-linear
- Repositorio de código RichPLM-HF: https://github.com/MichelNivard/RichPLM-HF
- Dataset UniRef30 aminoácidos, 3Di, CS219 y Cα: https://huggingface.co/datasets/MichelNivard/uniref30-afdb-3di-cs219-ca
- Dataset de perfiles evolutivos: https://huggingface.co/datasets/MichelNivard/uniref30-evolutionary-profiles
